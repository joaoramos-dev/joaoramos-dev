#!/usr/bin/env python3
"""Write the live GitHub statistics: the lab report of the README and the data card."""

import argparse
import json
from dataclasses import asdict
from pathlib import Path
from typing import Sequence

from profile_stats.git_history import GitHistoryAnalyzer
from profile_stats.github import GitHubClient
from profile_stats.models import ProfileStats
from profile_stats.dossier import LANGUAGES, lab_report
from profile_stats.render import render_profile
from profile_stats.service import ProfileStatsService
from profile_stats.settings import Settings

ASSETS = Path(__file__).resolve().parents[1] / "assets"
# The portfolio (joaoramos-dev/Portfolio) reads its numbers from this card, so its English
# labels must stay as they are. The READMEs show the lab reports.
DATA_CARD = ASSETS / "profile.svg"
LAB_REPORTS = {lang: ASSETS / "dossier" / lang / "lab-report.svg" for lang in LANGUAGES}


def main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--placeholder",
        action="store_true",
        help="render the SVGs with placeholder statistics without using the GitHub API",
    )
    args = parser.parse_args(argv)
    settings = Settings.from_environment()

    if args.placeholder:
        stats = ProfileStats(age=None, repositories=None, commits=None, stars=None, lines_added=None)
    else:
        github = GitHubClient(settings.user, settings.token)
        history = GitHistoryAnalyzer(settings.token, settings.identities)
        stats = ProfileStatsService(github, history).collect(settings.birth_date)

    DATA_CARD.write_text(render_profile(stats, settings.user), encoding="utf-8")
    for lang, path in LAB_REPORTS.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(lab_report(stats, settings.user, lang), encoding="utf-8")
    if args.placeholder:
        written = [DATA_CARD, *LAB_REPORTS.values()]
        print("Profile SVGs written to " + ", ".join(str(path) for path in written))
    else:
        print(json.dumps(asdict(stats), indent=2))


if __name__ == "__main__":
    main()
