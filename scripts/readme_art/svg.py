"""Small helpers for composing SVG markup."""

import math
from html import escape

from . import theme
from .lettering import BODY, GROOVY, HEADLINE, LABEL, Face

STYLE = """
@keyframes rise{from{opacity:0;transform:translateY(34px)}}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes grow{from{transform:scaleY(0)}}
@keyframes show{0%,22%{opacity:1}25%,97%{opacity:0}100%{opacity:1}}
.rise{animation:rise .9s cubic-bezier(.16,1,.3,1) both}
.spin{animation:spin 14s linear infinite;transform-box:fill-box;transform-origin:center}
.grow{animation:grow .9s cubic-bezier(.16,1,.3,1) both;transform-box:fill-box;transform-origin:bottom}
.show{animation:show 12s linear infinite}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def document(width: float, height: float, title: str, body: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width:g}" height="{height:g}" '
        f'viewBox="0 0 {width:g} {height:g}" role="img" aria-label="{escape(title, quote=True)}">'
        f"<title>{escape(title)}</title><style>{STYLE}</style>{body}</svg>\n"
    )


def panel(width: float, height: float, fill: str, radius: float = 28) -> str:
    """Panel background. Dark panels get a hairline so they stand out on GitHub's dark theme."""
    if fill != theme.NIGHT:
        return rect(0, 0, width, height, fill, radius)
    return rect(0.5, 0.5, width - 1, height - 1, fill, radius, f'stroke="{theme.PANEL_EDGE}"')


def rect(x, y, w, h, fill, radius=0, extra="") -> str:
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{radius:g}" fill="{fill}" {extra}/>'


def line(x1, y1, x2, y2, stroke, width=1) -> str:
    return f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{stroke}" stroke-width="{width:g}" fill="none"/>'


def text(face: Face, value: str, x: float, y: float, size: float, fill: str, anchor="start", tracking=0.0) -> str:
    glyphs, width = face.shape(value, size, tracking)
    left = x - {"start": 0, "middle": width / 2, "end": width}[anchor]
    return f'<path fill="{fill}" d="{face.path(glyphs, left, y, size)}"/>'


def paragraph(lines: list[str], x: float, y: float, size: float, leading: float, fill: str, face: Face = BODY) -> str:
    return "".join(text(face, value, x, y + i * leading, size, fill) for i, value in enumerate(lines))


def label(value: str, x: float, y: float, fill: str, size=10.5, anchor="start") -> str:
    return text(LABEL, value.upper(), x, y, size, fill, anchor, tracking=size * 0.09)


def label_width(value: str, size=10.5) -> float:
    return LABEL.width(value.upper(), size, size * 0.09)


def rising_letters(face: Face, value: str, x: float, y: float, size: float, fill: str, tracking=0.0, delay=0.0) -> str:
    glyphs, _ = face.shape(value, size, tracking)
    return "".join(
        f'<path class="rise" style="animation-delay:{delay + i * 0.045:.2f}s" fill="{fill}" '
        f'd="{face.path([glyph], x, y, size)}"/>'
        for i, glyph in enumerate(glyphs)
    )


def groovy_word(value: str, x: float, y: float, size: float, fill: str, delay: float | None = None) -> str:
    """Draw the display face with starbursts in place of its heart-shaped i dots."""
    glyphs, _ = GROOVY.shape(value, size)
    if delay is None:
        letters = text(GROOVY, value, x, y, size, fill)
    else:
        letters = rising_letters(GROOVY, value, x, y, size, fill, delay=delay)
    radius = size * 0.105
    half_i = GROOVY.width("i", size) / 2
    dots = "".join(
        star(x + glyph.x + half_i, y - size * 0.665, radius, radius * 0.74, 12, theme.PAPAYA)
        for glyph, char in zip(glyphs, value) if char == "i"
    )
    return letters + dots


def star(cx, cy, outer, inner, points, fill, cls="") -> str:
    coords = []
    for i in range(points * 2):
        radius = outer if i % 2 == 0 else inner
        angle = math.pi * i / points - math.pi / 2
        coords.append(f"{cx + radius * math.cos(angle):.1f} {cy + radius * math.sin(angle):.1f}")
    return f'<path class="{cls}" fill="{fill}" d="M{"L".join(coords)}Z"/>'


def burst(cx, cy, radius) -> str:
    """The spinning full stop that closes each headline."""
    return star(cx, cy, radius, radius * 0.74, 12, theme.PAPAYA, "spin")


def flower(cx, cy, radius, petals, fill) -> str:
    orbit, petal = radius * 0.58, radius * (0.43 if petals > 4 else 0.5)
    dots = "".join(
        f'<circle cx="{cx + orbit * math.cos(2 * math.pi * i / petals - math.pi / 4):.1f}" '
        f'cy="{cy + orbit * math.sin(2 * math.pi * i / petals - math.pi / 4):.1f}" r="{petal:.1f}"/>'
        for i in range(petals)
    )
    return f'<g fill="{fill}">{dots}<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{radius * 0.42:.1f}"/></g>'


def icon(index: int, cx: float, cy: float, radius: float) -> str:
    """One of four rotating bullet shapes."""
    shapes = (
        lambda: star(cx, cy, radius, radius * 0.8, 8, theme.LIME),
        lambda: flower(cx, cy, radius, 6, theme.SALMON),
        lambda: flower(cx, cy, radius, 4, theme.GREEN),
        lambda: star(cx, cy, radius, radius * 0.45, 8, theme.LAVENDER),
    )
    return shapes[index % len(shapes)]()


def headline(lines: list[list[tuple[str, bool]]], x: float, y: float, size: float, leading: float, fill: str) -> str:
    """Draw lines of (text, is_groovy) runs and finish with a burst."""
    parts, cursor, baseline = [], x, y
    for index, runs in enumerate(lines):
        cursor, baseline = x, y + index * leading
        for value, groovy in runs:
            if groovy:
                parts.append(groovy_word(value, cursor, baseline, size * 0.95, fill))
                advance = GROOVY.width(value, size * 0.95)
            else:
                parts.append(text(HEADLINE, value, cursor, baseline, size, fill, tracking=-size * 0.03))
                advance = HEADLINE.width(value, size, -size * 0.03)
            cursor += advance + size * 0.24
    radius = size * 0.13
    parts.append(burst(cursor - size * 0.24 + radius * 1.5, baseline - radius, radius))
    return "".join(parts)


def arrow(x, y, stroke, size=12.0, width=1.8) -> str:
    head = size * 0.4
    return (
        f'<path d="M{x:.1f} {y:.1f}h{size:.1f}m-{head:.1f} -{head:.1f}l{head:.1f} {head:.1f}l-{head:.1f} {head:.1f}" '
        f'fill="none" stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'
    )
