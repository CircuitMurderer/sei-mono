# SPDX-License-Identifier: OFL-1.1
"""Regenerate the 256 geometric Braille glyphs in one Sei Mono TTF."""

from argparse import ArgumentParser
from pathlib import Path

from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont

DOTS_BY_ROW = ((1, 4), (2, 5), (3, 6), (7, 8))
CELL_WIDTH = 600
CELL_METRICS = (1020, -300, 0)


def draw_braille(bits):
    pen = TTGlyphPen(None)
    for row, dots in enumerate(DOTS_BY_ROW):
        for col, dot in enumerate(dots):
            if bits & (1 << (dot - 1)):
                add_dot(pen, x=150 + 300 * col, y=855 - 330 * row)
    return pen.glyph()


def add_dot(pen, x, y):
    left, right = x - 90, x + 90
    bottom, top = y - 99, y + 99
    radius = 50
    pen.moveTo((left + radius, top))
    pen.lineTo((right - radius, top))
    pen.qCurveTo((right, top), (right, top - radius))
    pen.lineTo((right, bottom + radius))
    pen.qCurveTo((right, bottom), (right - radius, bottom))
    pen.lineTo((left + radius, bottom))
    pen.qCurveTo((left, bottom), (left, bottom + radius))
    pen.lineTo((left, top - radius))
    pen.qCurveTo((left, top), (left + radius, top))
    pen.closePath()


def regenerate(source, destination):
    with TTFont(source, recalcBBoxes=False, recalcTimestamp=False) as font:
        hhea = font["hhea"]
        cmap = font.getBestCmap()
        codepoints = range(0x2800, 0x2900)
        if (hhea.ascent, hhea.descent, hhea.lineGap) != CELL_METRICS or any(
            cp not in cmap or font["hmtx"][cmap[cp]][0] != CELL_WIDTH
            for cp in codepoints
        ):
            raise ValueError("Expected a Sei Mono TTF with the full Braille block")

        for codepoint in codepoints:
            name = cmap[codepoint]
            glyph = draw_braille(codepoint - 0x2800)
            glyph.recalcBounds(font["glyf"])
            font["glyf"][name] = glyph
            font["hmtx"][name] = (CELL_WIDTH, glyph.xMin)
        font.save(destination)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    if args.source.resolve() == args.destination.resolve():
        parser.error("Choose a destination distinct from the input TTF.")
    regenerate(args.source, args.destination)
