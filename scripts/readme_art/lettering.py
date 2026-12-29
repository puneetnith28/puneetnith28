"""Turns text into SVG outlines so the panels never depend on installed fonts."""

from dataclasses import dataclass
from functools import cached_property
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

FONT_DIR = Path(__file__).resolve().parent.parent / "fonts"


def _number(value: float) -> str:
    return f"{value:.1f}".rstrip("0").rstrip(".")


@dataclass(frozen=True)
class Glyph:
    name: str
    x: float
    y: float


@dataclass(frozen=True)
class Face:
    """One font file at one fixed set of variation-axis values."""

    filename: str
    axes: tuple[tuple[str, float], ...] = ()
    drop_i_dot: bool = False

    @cached_property
    def _ttfont(self) -> TTFont:
        return TTFont(FONT_DIR / self.filename)

    @cached_property
    def _outlines(self):
        return self._ttfont.getGlyphSet(location=dict(self.axes) or None)

    @cached_property
    def _hb_font(self) -> hb.Font:
        font = hb.Font(hb.Face(hb.Blob.from_file_path(str(FONT_DIR / self.filename))))
        if self.axes:
            font.set_variations(dict(self.axes))
        return font

    def shape(self, text: str, size: float, tracking: float = 0) -> tuple[list[Glyph], float]:
        """Return positioned glyphs and the total advance width in pixels."""
        buffer = hb.Buffer()
        buffer.add_str(text)
        buffer.guess_segment_properties()
        hb.shape(self._hb_font, buffer, {"kern": True, "liga": False})
        scale = size / self._ttfont["head"].unitsPerEm
        order = self._ttfont.getGlyphOrder()
        glyphs, cursor = [], 0.0
        for info, pos in zip(buffer.glyph_infos, buffer.glyph_positions):
            if info.codepoint == 0:
                raise ValueError(f"{self.filename} has no glyph for part of {text!r}")
            glyphs.append(Glyph(order[info.codepoint], cursor + pos.x_offset * scale, pos.y_offset * scale))
            cursor += pos.x_advance * scale + tracking
        return glyphs, max(cursor - tracking, 0.0)

    def width(self, text: str, size: float, tracking: float = 0) -> float:
        return self.shape(text, size, tracking)[1]

    def path(self, glyphs: list[Glyph], x: float, y: float, size: float) -> str:
        scale = size / self._ttfont["head"].unitsPerEm
        pen = SVGPathPen(self._outlines, ntos=_number)
        for glyph in glyphs:
            transform = (scale, 0, 0, -scale, x + glyph.x, y - glyph.y)
            target = TransformPen(pen, transform)
            for contour in self._contours(glyph.name):
                for operator, operands in contour:
                    getattr(target, operator)(*operands)
        return pen.getCommands()

    def _contours(self, name: str) -> list[list[tuple]]:
        """Split a glyph into contours, leaving out the dot of the i when asked to."""
        recording = DecomposingRecordingPen(self._outlines)
        self._outlines[name].draw(recording)
        contours: list[list[tuple]] = []
        for operator, operands in recording.value:
            if operator == "moveTo":
                contours.append([])
            contours[-1].append((operator, operands))
        if not (self.drop_i_dot and name == "i"):
            return contours

        def lowest_point(contour: list[tuple]) -> float:
            return min(point[1] for _, points in contour for point in points if point)

        dot = max(contours, key=lowest_point)
        return [contour for contour in contours if contour is not dot]

    def wrap(self, text: str, size: float, max_width: float) -> list[str]:
        lines: list[str] = []
        for word in text.split():
            candidate = f"{lines[-1]} {word}" if lines else word
            if lines and self.width(candidate, size) <= max_width:
                lines = [*lines[:-1], candidate]
            else:
                lines = [*lines, word]
        return lines


def _bricolage(weight: int, optical_size: int) -> Face:
    return Face("BricolageGrotesque.ttf", (("opsz", optical_size), ("wdth", 100), ("wght", weight)))


BODY = _bricolage(400, 16)
BODY_BOLD = _bricolage(650, 16)
HEADLINE = _bricolage(400, 60)
THIN = _bricolage(250, 90)
HEAVY = _bricolage(800, 96)
GROOVY = Face("Gorditas-Bold.ttf", drop_i_dot=True)
LABEL = Face("Unbounded.ttf", (("wght", 650),))
