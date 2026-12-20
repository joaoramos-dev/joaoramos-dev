"""Small toolkit for the dossier tiles: an SVG builder and the board's materials.

GitHub shows README images through <img>, which loads nothing else, so every tile has to
be self-contained: the fonts are subset to the characters a tile uses and embedded.
"""

import base64
import html
import io
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

FONTS_DIR = Path(__file__).resolve().parent / "fonts"
# Same families as the portfolio. The embedded copies are renamed (PF, DS...) because the
# subsets are modified versions under the SIL Open Font License.
FONT_FILES = {
    "serif": FONTS_DIR / "playfair-display-latin-600-normal.woff2",
    "sans": FONTS_DIR / "dm-sans-latin-400-normal.woff2",
    "sansm": FONTS_DIR / "dm-sans-latin-500-normal.woff2",
    "mono": FONTS_DIR / "dm-mono-latin-400-normal.woff2",
}
FAMILY = {"serif": "PF", "sans": "DS", "sansm": "DSM", "mono": "DM"}

# Palette taken from the portfolio: the room, the mural papers and their ink.
ROOM = "#171511"
ROOM_DEEP = "#0c0a07"
CORK = "#7d5f3d"
INK = "#2a2119"
MUTED = "#5b4b3b"
STAMP = "#8f3a2d"
THREAD = "#a8322a"
GOLD = "#e3b17b"
CREAM = "#e9dfd2"

# One orchestrated moment: the red string draws itself, then the stamp lands.
MOTION = (
    "@media (prefers-reduced-motion:no-preference){"
    ".thread{stroke-dasharray:1;stroke-dashoffset:1;"
    "animation:draw 1.6s .5s cubic-bezier(.6,0,.2,1) forwards}"
    ".stamp{opacity:0;animation:stamp .35s 2.1s cubic-bezier(.2,1.6,.4,1) forwards}"
    "@keyframes draw{to{stroke-dashoffset:0}}"
    "@keyframes stamp{from{opacity:0;transform:scale(1.6)}to{opacity:.9;transform:scale(1)}}}"
)


def esc(text: str) -> str:
    return html.escape(text, quote=True)


class Svg:
    def __init__(self, width: int, height: int, title: str, lang: str) -> None:
        self.w, self.h, self.title, self.lang = width, height, title, lang
        self.parts: list[str] = []
        self.defs: list[str] = []
        self.css: list[str] = []
        self.used: dict[str, set[str]] = {key: set() for key in FONT_FILES}

    def add(self, *parts: str) -> None:
        self.parts.extend(parts)

    def text(self, x, y, content, *, font="sans", size=14, fill=INK, anchor="start",
             spacing=0.0, extra="") -> None:
        self.used[font].update(content)
        letter_spacing = f' letter-spacing="{spacing}"' if spacing else ""
        text_anchor = f' text-anchor="{anchor}"' if anchor != "start" else ""
        self.add(f'<text x="{x}" y="{y}" font-family="{FAMILY[font]}" font-size="{size}" '
                 f'fill="{fill}"{text_anchor}{letter_spacing} {extra}>{esc(content)}</text>')

    def wrap(self, x, y, content, width_chars, *, line=18, **style) -> float:
        """Writes content in lines of at most width_chars; returns the next baseline."""
        row = ""
        for word in content.split():
            if row and len(row) + len(word) + 1 > width_chars:
                self.text(x, y, row, **style)
                y += line
                row = word
            else:
                row = f"{row} {word}".strip()
        if row:
            self.text(x, y, row, **style)
            y += line
        return y

    def _font_face(self, key: str) -> str:
        if not self.used[key]:
            return ""
        font = TTFont(FONT_FILES[key], recalcTimestamp=False)  # same bytes on every build
        options = subset.Options()
        options.flavor = "woff2"
        options.layout_features = ["kern", "liga"]
        subsetter = subset.Subsetter(options)
        subsetter.populate(text="".join(sorted(self.used[key])) + " ")
        subsetter.subset(font)
        buffer = io.BytesIO()
        font.save(buffer)
        data = base64.b64encode(buffer.getvalue()).decode()
        return (f"@font-face{{font-family:{FAMILY[key]};"
                f"src:url(data:font/woff2;base64,{data}) format('woff2')}}")

    def render(self) -> str:
        faces = "".join(self._font_face(key) for key in FONT_FILES)
        style = f"<style>{faces}{''.join(self.css)}</style>"
        defs = f"<defs>{''.join(self.defs)}</defs>" if self.defs else ""
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" '
                f'width="{self.w}" height="{self.h}" role="img" xml:lang="{self.lang}">'
                f'<title>{esc(self.title)}</title>{style}{defs}{"".join(self.parts)}</svg>\n')


def grain_filter(svg: Svg, fid: str, freq: float, opacity: float, seed: int) -> None:
    """Paper grain multiplied over the fill, with the drop shadow in the same filter
    (chaining CSS filters on an SVG element is unreliable in Safari)."""
    svg.defs.append(
        f'<filter id="{fid}" x="-5%" y="-5%" width="115%" height="120%">'
        f'<feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="3" seed="{seed}"/>'
        f'<feColorMatrix values="0 0 0 0 .16  0 0 0 0 .11  0 0 0 0 .06  0 0 0 {opacity} 0"/>'
        '<feComposite in2="SourceGraphic" operator="in"/>'
        '<feBlend in2="SourceGraphic" mode="multiply"/>'
        '<feDropShadow dx="2" dy="5" stdDeviation="4" flood-color="#000" flood-opacity=".55"/>'
        "</filter>")


def cork(svg: Svg, seed: int = 3) -> None:
    svg.defs.append(
        '<filter id="cork" x="0" y="0" width="100%" height="100%">'
        f'<feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="{seed}" result="n"/>'
        '<feColorMatrix in="n" values="0 0 0 0 .30  0 0 0 0 .21  0 0 0 0 .12  0 0 0 1.6 -.55"/>'
        '<feComposite in2="SourceGraphic" operator="in"/>'
        '<feBlend in2="SourceGraphic" mode="multiply"/></filter>'
        # desk lamp: a warm pool top-left, falling off into the dark room
        '<radialGradient id="lamp" cx="38%" cy="30%" r="78%">'
        '<stop offset="0" stop-color="#ffd9a0" stop-opacity=".22"/>'
        '<stop offset=".55" stop-color="#000" stop-opacity="0"/>'
        f'<stop offset="1" stop-color="{ROOM_DEEP}" stop-opacity=".78"/></radialGradient>')
    svg.add(f'<rect width="{svg.w}" height="{svg.h}" fill="{CORK}" filter="url(#cork)"/>')


def lamp_overlay(svg: Svg) -> None:
    svg.add(f'<rect width="{svg.w}" height="{svg.h}" fill="url(#lamp)" pointer-events="none"/>')


def frame(svg: Svg, inset: int = 10) -> None:
    """Dark wooden frame of the board."""
    w, h = svg.w, svg.h
    svg.add(f'<rect x="{inset / 2}" y="{inset / 2}" width="{w - inset}" height="{h - inset}" rx="6" '
            f'fill="none" stroke="#2b1d12" stroke-width="{inset}"/>',
            f'<rect x="{inset}" y="{inset}" width="{w - 2 * inset}" height="{h - 2 * inset}" rx="2" '
            'fill="none" stroke="#000" stroke-opacity=".45" stroke-width="2"/>')


def pin(svg: Svg, x, y, color: str = THREAD) -> None:
    svg.add(f'<g><ellipse cx="{x + 2.5}" cy="{y + 5}" rx="6" ry="3.2" fill="#000" opacity=".45"/>'
            f'<circle cx="{x}" cy="{y}" r="6" fill="{color}"/>'
            f'<circle cx="{x - 1.8}" cy="{y - 2}" r="2" fill="#fff" opacity=".45"/></g>')


def paper(svg: Svg, x, y, w, h, color, *, rot=0.0, grain="pgrain", folder=False) -> str:
    """Opens a rotated group holding a sheet of paper; the caller adds the returned '</g>'."""
    cx, cy = x + w / 2, y + h / 2
    svg.add(f'<g transform="rotate({rot} {cx} {cy})">',
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}" filter="url(#{grain})"/>')
    if folder:
        svg.add(f'<path d="M{x} {y} h{w * 0.34} l10 -14 h{w * 0.3} l10 14 Z" fill="{color}" '
                f'filter="url(#{grain})"/>')
    return "</g>"


def thread(svg: Svg, points: list[tuple[float, float]]) -> None:
    """Red string between pins, sagging a little between each pair."""
    d = f"M{points[0][0]} {points[0][1]}"
    for (x1, y1), (x2, y2) in zip(points, points[1:]):
        d += f" Q{(x1 + x2) / 2} {(y1 + y2) / 2 + 10} {x2} {y2}"
    svg.add(f'<path d="{d}" fill="none" stroke="#000" stroke-opacity=".35" stroke-width="2.4" '
            'transform="translate(2 4)" class="thread" pathLength="1"/>',
            f'<path d="{d}" fill="none" stroke="{THREAD}" stroke-width="2" stroke-linecap="round" '
            'class="thread" pathLength="1"/>')
