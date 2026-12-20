"""Tests for profile statistics collection and rendering."""

import json
import os
import subprocess
import tempfile
import unittest
from datetime import date
from pathlib import Path
from typing import Any
from unittest import mock
from urllib.request import Request
from xml.etree import ElementTree

from profile_stats.github import GitHubClient
from profile_stats.git_history import GitHistoryAnalyzer, count_added_lines
from profile_stats.models import ProfileStats, Repository, calculate_age
from profile_stats.dossier import LANGUAGES, lab_report, static_tiles
from profile_stats.render import render_profile
from profile_stats.service import ProfileStatsService
from profile_stats.settings import Settings


class FakeResponse:
    def __init__(self, payload: Any, link: str = "") -> None:
        self._body = json.dumps(payload).encode("utf-8")
        self.headers = {"Link": link}

    def __enter__(self) -> "FakeResponse":
        return self

    def __exit__(self, *args: object) -> None:
        return None

    def read(self) -> bytes:
        return self._body


class GitHubClientTests(unittest.TestCase):
    def test_paginates_and_excludes_forks(self) -> None:
        requests: list[Request] = []
        responses = [
            FakeResponse(
                [
                    {"name": "first", "full_name": "joao/first", "fork": False, "stargazers_count": 3},
                    {"name": "fork", "full_name": "joao/fork", "fork": True, "stargazers_count": 20},
                ],
                '<https://api.github.com/user/repos?page=2>; rel="next"',
            ),
            FakeResponse([
                {"name": "second", "full_name": "joao/second", "fork": False, "stargazers_count": 4},
            ]),
        ]

        def opener(request: Request, timeout: int) -> FakeResponse:
            requests.append(request)
            return responses.pop(0)

        repositories = GitHubClient("joao", "test-token", opener).owned_repositories()

        self.assertEqual(
            repositories,
            [
                Repository("first", "joao/first", 3),
                Repository("second", "joao/second", 4),
            ],
        )
        self.assertEqual(len(requests), 2)
        self.assertIsNotNone(requests[0].get_header("Authorization"))

    def test_uses_public_endpoint_without_token(self) -> None:
        requests: list[Request] = []
        response = FakeResponse([
            {"name": "public", "full_name": "joao/public", "fork": False, "stargazers_count": 1},
        ])

        def opener(request: Request, timeout: int) -> FakeResponse:
            requests.append(request)
            return response

        repositories = GitHubClient("joao", opener=opener).owned_repositories()

        self.assertEqual(repositories, [Repository("public", "joao/public", 1)])
        self.assertIn("/users/joao/repos?type=owner&per_page=100", requests[0].full_url)
        self.assertIsNone(requests[0].get_header("Authorization"))


class ProfileStatsTests(unittest.TestCase):
    def test_calculates_age_before_and_on_birthday(self) -> None:
        birth_date = date(2000, 7, 10)
        self.assertEqual(calculate_age(birth_date, date(2026, 7, 9)), 25)
        self.assertEqual(calculate_age(birth_date, date(2026, 7, 10)), 26)

    def test_settings_normalize_environment_values(self) -> None:
        settings = Settings.from_environment({
            "GH_USER": " joao ",
            "GH_TOKEN": " token ",
            "GH_NAMES": " João Silva ",
            "GH_EMAILS": " one@example.com, ,two@example.com ",
            "BIRTH_DATE": "2000-07-10",
        })
        self.assertEqual(settings.user, "joao")
        self.assertEqual(settings.token, "token")
        self.assertEqual(settings.identities, ("joao", "João Silva", "one@example.com", "two@example.com"))
        self.assertEqual(settings.birth_date, date(2000, 7, 10))

    def test_counts_only_numeric_non_generated_additions(self) -> None:
        numstat = (
            "4\t0\tsrc/app.py\n"
            "12\t1\tassets/app.min.js\n"
            "-\t-\tassets/logo.png\n"
            "3\t0\tCargo.lock\n"
        )
        self.assertEqual(count_added_lines(numstat), 4)

    def test_counts_commits_by_any_identity_and_merges(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "joao" / "one.git"
            source.mkdir(parents=True)

            def git(*arguments: str, author: str = "João Silva <home@example.com>") -> None:
                name, email = author.rstrip(">").split(" <")
                identity = ["-c", f"user.name={name}", "-c", f"user.email={email}", "-c", "commit.gpgsign=false"]
                subprocess.run(["git", "-C", str(source), *identity, *arguments], check=True, capture_output=True)

            def commit(file: str, author: str) -> None:
                (source / file).write_text("one\ntwo\n", encoding="utf-8")
                git("add", file)
                git("commit", "-m", file, author=author)

            git("init", "-b", "main")
            commit("by_login.py", "Someone <1+joao@users.noreply.github.com>")
            git("switch", "-c", "feature")
            commit("by_name.py", "João Silva <home@example.com>")
            git("switch", "main")
            commit("by_bot.py", "bot <bot@example.com>")
            git("merge", "--no-ff", "-m", "merge", "feature")

            # Clones of https://github.com/ read the local folder instead.
            redirect = {
                "GIT_CONFIG_COUNT": "1",
                "GIT_CONFIG_KEY_0": f"url.{Path(directory).as_uri()}/.insteadOf",
                "GIT_CONFIG_VALUE_0": "https://github.com/",
            }
            with mock.patch.dict(os.environ, redirect):
                result = GitHistoryAnalyzer(None, ("joao", "João Silva")).analyze([Repository("one", "joao/one", 0)])

        self.assertEqual(result, (3, 4))

    def test_service_aggregates_repository_and_history_stats(self) -> None:
        class FakeGitHub:
            def owned_repositories(self) -> list[Repository]:
                return [Repository("one", "joao/one", 3), Repository("two", "joao/two", 4)]

        class FakeHistory:
            def analyze(self, repositories: list[Repository]) -> tuple[int, int]:
                self.repositories = repositories
                return 12, 340

        service = ProfileStatsService(FakeGitHub(), FakeHistory())
        stats = service.collect(date(2000, 7, 10), date(2026, 7, 10))

        self.assertEqual(stats, ProfileStats(26, 2, 12, 7, 340))

    def test_renderer_outputs_valid_svg_with_metric_icons_and_links(self) -> None:
        stats = ProfileStats(26, 2, 12, 7, 340)
        svg = render_profile(stats, "joao<&")
        root = ElementTree.fromstring(svg)
        namespace = {"svg": "http://www.w3.org/2000/svg"}
        visible_text = "".join(node.text or "" for node in root.iter())

        self.assertIn("stats --user joao&lt;&amp;", svg)
        self.assertIn("STARS", visible_text)
        self.assertEqual(len(root.findall(".//svg:a", namespace)), 2)
        self.assertEqual(
            len([
                group for group in root.findall(".//svg:g", namespace)
                if group.attrib.get("transform", "").startswith("translate(")
            ]),
            5,
        )
        self.assertEqual(len(root.findall(".//svg:animate", namespace)), 2)

    def test_data_card_keeps_the_labels_the_portfolio_reads(self) -> None:
        root = ElementTree.fromstring(render_profile(ProfileStats(26, 2, 12, 7, 70156), "joao"))
        texts = [node.text for node in root.iter() if node.text]

        for label in ("AGE", "REPOSITORIES", "COMMITS", "STARS", "LINES ADDED"):
            self.assertIn(label, texts)
        self.assertIn("70,156", texts)


SVG = "{http://www.w3.org/2000/svg}"


def svg_texts(markup: str) -> list[str]:
    return [node.text for node in ElementTree.fromstring(markup).iter(f"{SVG}text") if node.text]


class DossierTests(unittest.TestCase):
    def test_lab_report_formats_numbers_for_each_language(self) -> None:
        stats = ProfileStats(26, 2, 12, 7, 70156)

        english = svg_texts(lab_report(stats, "joao", "en"))
        portuguese = svg_texts(lab_report(stats, "joao", "pt-BR"))

        self.assertIn("70,156", english)
        self.assertIn("Lines added", english)
        self.assertIn("70.156", portuguese)
        self.assertIn("Linhas adicionadas", portuguese)
        self.assertIn("github.com/joao", english)

    def test_lab_report_shows_a_dash_for_missing_statistics(self) -> None:
        texts = svg_texts(lab_report(ProfileStats(None, None, None, None, None), "joao", "en"))

        self.assertEqual(texts.count("-"), 5)

    def test_tiles_are_self_contained_svgs_in_both_languages(self) -> None:
        names = None
        for lang in LANGUAGES:
            tiles = static_tiles(lang)
            names = names or set(tiles)
            self.assertEqual(set(tiles), names, "both languages need the same tiles")
            for name, markup in tiles.items():
                with self.subTest(lang=lang, tile=name):
                    root = ElementTree.fromstring(markup)
                    self.assertEqual(root.attrib["{http://www.w3.org/XML/1998/namespace}lang"], lang)
                    self.assertTrue(root.findtext(f"{SVG}title"))
                    self.assertIn("data:font/woff2;base64,", markup)
                    # <img> loads nothing else, so no external references.
                    self.assertNotRegex(markup, r'(href|src)="https?:')
                    self.assertNotIn("url(http", markup)

if __name__ == "__main__":
    unittest.main()
