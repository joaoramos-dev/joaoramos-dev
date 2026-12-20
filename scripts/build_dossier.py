#!/usr/bin/env python3
"""Rebuild the static dossier tiles of the profile README (run after changing their copy).

The lab report holds live statistics and is written by update_stats.py instead.
"""

from pathlib import Path

from profile_stats.dossier import LANGUAGES, static_tiles

DOSSIER = Path(__file__).resolve().parents[1] / "assets" / "dossier"


def main() -> None:
    for lang in LANGUAGES:
        folder = DOSSIER / lang
        folder.mkdir(parents=True, exist_ok=True)
        for name, content in static_tiles(lang).items():
            (folder / name).write_text(content, encoding="utf-8")
        print(f"Wrote the {lang} tiles to {folder}")


if __name__ == "__main__":
    main()
