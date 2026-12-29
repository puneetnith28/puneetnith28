"""Each function returns one finished SVG panel. `compact` selects the phone layout."""

from datetime import date

from . import theme
from .artwork import ART
from .artwork import HEIGHT as ART_H
from .artwork import WIDTH as ART_W
from .content import ABOUT_BODY, ABOUT_LEAD, PROJECTS, STACK, UPSTREAMS, Project
from .lettering import BODY, BODY_BOLD, GROOVY, HEADLINE, HEAVY, THIN
from .stats import Stats
from .svg import (arrow, burst, document, groovy_word, headline, icon, label, label_width, line, panel, paragraph, rect,
                  rising_letters, text)

WIDE, NARROW = 880, 440
CARD_W, CARD_H = 412, 486


def _frame(compact: bool) -> tuple[int, int]:
    return (NARROW, 28) if compact else (WIDE, 48)


def _art_stack(cx: float, cy: float, size: float) -> str:
    """Tilted deck of cards that cycles through the project artwork."""
    half, radius = size / 2, size * 0.17
    deck = "".join(
        rect(cx - half + offset, cy - half + offset, size, size, colour, radius)
        for offset, colour in ((size * 0.09, theme.LAVENDER), (size * 0.06, theme.GREEN), (size * 0.03, theme.LIME))
    )
    scale = size / ART_H
    shift = cx - half - (ART_W * scale - size) / 2
    faces = "".join(
        f'<g class="show" style="animation-delay:{(i - len(PROJECTS)) * 3 if i else 0}s" opacity="{0 if i else 1}">'
        f'<g transform="translate({shift:.1f} {cy - half:.1f}) scale({scale:.4f})">{ART[project.slug]()}</g></g>'
        for i, project in reversed(list(enumerate(PROJECTS)))
    )
    clip = f'<clipPath id="deck">{rect(cx - half, cy - half, size, size, "#000", radius)}</clipPath>'
    return f'<g transform="rotate(4 {cx:.1f} {cy:.1f})">{deck}{clip}<g clip-path="url(#deck)">{faces}</g></g>'


def hero(stats: Stats, compact: bool = False) -> str:
    width, margin = _frame(compact)
    height = 420 if compact else 500
    intro, first, second, groovy = "Puneet Yadav, the full-stack developer who", "SHIPS", "CODE", "in the open"
    size, groovy_size, art = (70, 66, 66) if compact else (136, 128, 126)
    intro_size = 18 if compact else 27
    row1, row2 = (186, 262) if compact else (232, 360)
    tracking = -size * 0.035
    size *= min(1, (width - margin * 1.6 - art * 1.45) / sum(HEAVY.width(v, size, tracking) for v in (first, second)))
    tracking = -size * 0.035
    first_w, second_w = (HEAVY.width(value, size, tracking) for value in (first, second))
    gap = art * 0.2
    left = (width - first_w - second_w - art * 1.05 - gap * 2) / 2
    groovy_w = GROOVY.width(groovy, groovy_size)
    dot = groovy_size * 0.15
    groovy_left = (width - groovy_w - dot * 3) / 2
    body = [
        panel(width, height, theme.NIGHT),
        text(HEADLINE, intro, width / 2, row1 - size * 0.98, intro_size, theme.WHITE, "middle", -0.3),
        rising_letters(HEAVY, first, left, row1, size, theme.WHITE, tracking),
        rising_letters(HEAVY, second, left + first_w + art * 1.05 + gap * 2, row1, size, theme.WHITE, tracking, 0.2),
        groovy_word(groovy, groovy_left, row2, groovy_size, theme.WHITE, delay=0.4),
        burst(groovy_left + groovy_w + dot * 1.8, row2 - dot, dot),
        _art_stack(left + first_w + gap + art / 2, row1 - size * 0.36, art),
    ]
    items = [(name, stats.merged[org]) for name, org in
             (("Jitsi", "jitsi"), ("Open Food Facts", "openfoodfacts"), ("Node.js", "nodejs"),
              ("webpack", "webpack"), ("Jenkins", "jenkins-infra"))]
    rule = height - (100 if compact else 62)
    body.append(line(margin, rule, width - margin, rule, theme.LINE_ON_NIGHT))
    body.append(_ticker(items, margin, width - margin, rule, compact))
    return document(width, height, f"{intro} ships code in the open", "".join(body))


def _ticker(items: list[tuple[str, int]], left: float, right: float, rule: float, compact: bool) -> str:
    """Merged pull request counts, laid out like a departures board."""
    size = 9.5 if compact else 10
    rows = [[("Merged PRs", None), *items[:2]], [*items[2:]]] if compact else [[("Merged PRs", None), *items]]
    parts = []
    for index, row in enumerate(rows):
        widths = [label_width(name, size) + (0 if count is None else 8 + label_width(str(count), size)) for name, count in row]
        gap = (right - left - sum(widths)) / max(len(row) - 1, 1)
        x, y = left, rule + 34 + index * 30
        for (name, count), item_width in zip(row, widths):
            parts.append(label(name, x, y, theme.WHITE if count is not None else theme.MUTED_ON_NIGHT, size))
            if count is not None:
                parts.append(label(str(count), x + item_width, y, theme.PAPAYA, size, "end"))
            x += item_width + gap
    return "".join(parts)


def about(stats: Stats, compact: bool = False) -> str:
    width, margin = _frame(compact)
    size = 38 if compact else 58
    title = [[("I learn by building", False)], [("real", True), ("things", False)]]
    text_w = width - margin * 2 if compact else 330
    lead_size, body_size = (21, 17) if compact else (22, 17)
    lead = BODY.wrap(ABOUT_LEAD, lead_size, text_w)
    copy = BODY.wrap(ABOUT_BODY, body_size, text_w)
    top = 72 if compact else 96
    lead_y = top + size + (62 if compact else 84)
    copy_y = lead_y + len(lead) * 29 + 14
    grid_x = margin if compact else 440
    grid_y = copy_y + len(copy) * 26 + 14 if compact else lead_y - 24
    cell_w, cell_h = (width - margin - grid_x) / 2, 118 if compact else 124
    height = grid_y + cell_h * 2 + (34 if compact else 52)
    cells = (
        (f"{stats.contributions:,}", "Contributions / year"),
        (str(stats.merged_total), "Merged upstream PRs"),
        (str(stats.upstream_count), "Projects helped"),
        (str(len(PROJECTS)), "Live projects"),
    )
    number_size, label_size = (56, 8.5) if compact else (68, 9)
    body = [
        panel(width, height, theme.CREAM),
        headline(title, margin, top, size, size * 1.08, theme.NIGHT),
        paragraph(lead, margin, lead_y, lead_size, 29, theme.NIGHT),
        paragraph(copy, margin, copy_y, body_size, 26, theme.MUTED_ON_CREAM),
        *(line(grid_x, grid_y + row * cell_h, width - margin, grid_y + row * cell_h, theme.CREAM_LINE) for row in range(3)),
        line(grid_x + cell_w, grid_y, grid_x + cell_w, grid_y + cell_h * 2, theme.CREAM_LINE),
    ]
    for index, (value, caption) in enumerate(cells):
        x = grid_x + (index % 2) * cell_w + (18 if index % 2 else 0)
        y = grid_y + (index // 2) * cell_h
        body.append(text(THIN, value, x - 3, y + number_size * 1.08, number_size, theme.NIGHT, tracking=-2))
        body.append(label(caption, x, y + cell_h - 16, theme.MUTED_ON_CREAM, label_size))
    summary = f"{ABOUT_LEAD} {ABOUT_BODY} " + ", ".join(f"{value} {caption.lower()}" for value, caption in cells)
    return document(width, height, summary, "".join(body))


def open_source(stats: Stats, compact: bool = False) -> str:
    width, margin = _frame(compact)
    size = 38 if compact else 58
    title = [[("Merged into projects", False)], [("people", False), ("rely on", True)]]
    top, row_h = (72, 82) if compact else (96, 68)
    start = top + size * 1.08 + (40 if compact else 52)
    height = start + row_h * len(UPSTREAMS) + (30 if compact else 44)
    body = [panel(width, height, theme.NIGHT), headline(title, margin, top, size, size * 1.08, theme.WHITE)]
    body.append(line(margin, start, width - margin, start, theme.LINE_ON_NIGHT))
    for index, item in enumerate(UPSTREAMS):
        y = start + index * row_h
        middle = y + row_h / 2
        body.append(icon(index, margin + 12, middle, 12))
        name_x = margin + (40 if compact else 50)
        if compact:
            body.append(text(BODY, item.name, name_x, middle - 3, 22, theme.WHITE))
            body.append(text(BODY, item.summary, name_x, middle + 21, 15.5, theme.MUTED_ON_NIGHT))
        else:
            body.append(text(HEADLINE, item.name, name_x, middle + 9, 27, theme.WHITE, tracking=-0.6))
            body.append(text(BODY, item.summary, 372, middle + 7, 17, theme.MUTED_ON_NIGHT))
        body.append(text(THIN, str(stats.merged[item.org]), width - margin, middle + 14, 40, theme.WHITE, "end", -1))
        body.append(line(margin, y + row_h, width - margin, y + row_h, theme.LINE_ON_NIGHT))
    summary = "Merged pull requests: " + ", ".join(f"{item.name} {stats.merged[item.org]}" for item in UPSTREAMS)
    return document(width, height, summary, "".join(body))


def projects_heading(_: Stats, compact: bool = False) -> str:
    width, margin = _frame(compact)
    size, height = (38, 158) if compact else (58, 200)
    title = [[("Things I made that", False)], [("you can", False), ("open", True)]]
    body = panel(width, height, theme.CREAM) + headline(title, margin, 68 if compact else 88, size, size * 1.08, theme.NIGHT)
    return document(width, height, "Things I made that you can open", body)


def project_card(project: Project) -> str:
    inset, scale = 14, (CARD_W - 28) / ART_W
    art_h = ART_H * scale
    x = 28
    summary = BODY.wrap(project.summary, 17, CARD_W - x * 2)
    y = inset + art_h + 34
    first, second = project.tags
    first_w = label_width(first, 9)
    link_y = CARD_H - 34
    link_w = BODY_BOLD.width("Open it live", 16.5)
    body = (
        panel(CARD_W, CARD_H, theme.NIGHT)
        + f'<clipPath id="art">{rect(inset, inset, CARD_W - 28, art_h, "#000", 18)}</clipPath>'
        + f'<g clip-path="url(#art)"><g transform="translate({inset} {inset}) scale({scale:.4f})">{ART[project.slug]()}</g></g>'
        + label(first, x, y, theme.WHITE, 9)
        + f'<circle cx="{x + first_w + 12:.1f}" cy="{y - 3.2:.1f}" r="3" fill="{theme.PAPAYA}"/>'
        + label(second, x + first_w + 24, y, theme.MUTED_ON_NIGHT, 9)
        + text(HEADLINE, project.name, x, y + 42, 33, theme.WHITE, tracking=-0.8)
        + paragraph(summary, x, y + 74, 17, 24, theme.MUTED_ON_NIGHT)
        + text(BODY_BOLD, "Open it live", x, link_y, 16.5, theme.WHITE)
        + arrow(x + link_w + 12, link_y - 5, theme.WHITE)
        + line(x, link_y + 10, x + link_w + 26, link_y + 10, theme.WHITE)
    )
    return document(CARD_W, CARD_H, f"{project.name}: {project.summary}", body)


def stack(_: Stats, compact: bool = False) -> str:
    width, margin = _frame(compact)
    size = 38 if compact else 58
    top, item_size, leading = (72, 21, 31) if compact else (96, 22, 34)
    items_x = margin if compact else 264
    y = top + (36 if compact else 48)
    body = [headline([[("Tools I", False), ("reach", True), ("for", False)]], margin, top, size, size, theme.NIGHT)]
    for index, (group, items) in enumerate(STACK):
        rows = _slash_rows(items, item_size, width - margin - items_x)
        lead = 34 if compact else 0
        row_h = lead + len(rows) * leading + 34
        body.append(line(margin, y, width - margin, y, theme.CREAM_LINE))
        centre = y + 29 if compact else y + row_h / 2
        body.append(icon(index, margin + 11, centre, 11))
        body.append(label(group, margin + 36, centre + 4, theme.NIGHT, 10.5))
        for row_index, row in enumerate(rows):
            x, base = items_x, y + lead + 17 + row_index * leading + item_size * 0.98
            for item_index, item in enumerate(row):
                body.append(text(BODY, item, x, base, item_size, theme.NIGHT))
                x += BODY.width(item, item_size)
                if not (row_index == len(rows) - 1 and item_index == len(row) - 1):
                    body.append(text(BODY, "/", x + item_size * 0.36, base, item_size, theme.PAPAYA))
                x += item_size * 1.1
        y += row_h
    height = y + (14 if compact else 26)
    summary = "Tools: " + "; ".join(f"{group}: {', '.join(items)}" for group, items in STACK)
    return document(width, height, summary, panel(width, height, theme.CREAM) + "".join(body))


def _slash_rows(items: tuple[str, ...], size: float, max_width: float) -> list[list[str]]:
    rows: list[list[str]] = [[]]
    used = 0.0
    for item in items:
        item_width = BODY.width(item, size) + size * 1.1
        if rows[-1] and used + item_width > max_width:
            rows, used = [*rows, []], 0.0
        rows = [*rows[:-1], [*rows[-1], item]]
        used += item_width
    return rows


def axis_ceiling(peak: int) -> int:
    """Smallest round axis maximum that is at least `peak` and splits evenly in two."""
    magnitude = 1
    while True:
        for step in (2, 4, 6, 8, 10):
            if step * magnitude >= peak:
                return step * magnitude
        magnitude *= 10


def month_starts(week_starts: list[str]) -> list[tuple[int, str]]:
    """Index and name of the first full week of each month; a cut-off first month is skipped."""
    months = [date.fromisoformat(start).strftime("%b") for start in week_starts]
    return [(i, month) for i, month in enumerate(months) if i > 0 and month != months[i - 1]]


def activity(stats: Stats, compact: bool = False) -> str:
    width, margin = _frame(compact)
    size = 38 if compact else 58
    top = 72 if compact else 96
    weeks = stats.weeks[-26:] if compact else stats.weeks
    period = "last 6 months" if compact else "last 12 months"
    note = f"Contributions per week, {period}"
    detail = f"Active on {stats.active_days} of the last {stats.total_days} days"
    plot_top, plot_h = (194, 170) if compact else (208, 190)
    base = plot_top + plot_h
    height = base + (66 if compact else 74)
    left, right = margin, width - margin - 40
    ceiling = axis_ceiling(max(week.count for week in weeks))
    slot = (right - left) / len(weeks)
    bar = min(slot * 0.72, 24)
    body = [
        panel(width, height, theme.NIGHT),
        headline([[("A year of", False), ("showing up", True)]], margin, top, size, size, theme.WHITE),
        text(BODY, note, margin, top + 38, 17, theme.MUTED_ON_NIGHT),
    ]
    if compact:
        body.append(text(BODY, detail, margin, top + 62, 17, theme.MUTED_ON_NIGHT))
    else:
        body.append(text(BODY, detail, width - margin, top + 38, 17, theme.MUTED_ON_NIGHT, "end"))
    for tick in (0, ceiling // 2, ceiling):
        y = base - plot_h * tick / ceiling
        body.append(line(left, y, right, y, theme.LINE_ON_NIGHT))
        body.append(text(BODY, f"{tick:,}", width - margin, y + 5, 14, theme.MUTED_ON_NIGHT, "end"))
    peak = max(range(len(weeks)), key=lambda i: weeks[i].count)
    for index, week in enumerate(weeks):
        x = left + index * slot + (slot - bar) / 2
        bar_h = plot_h * week.count / ceiling
        if bar_h > 0:
            r = min(4, bar / 2, bar_h)
            body.append(
                f'<path class="grow" style="animation-delay:{index * 0.015:.2f}s" fill="{theme.PAPAYA}" '
                f'd="M{x:.1f} {base:.1f}V{base - bar_h + r:.1f}q0 -{r:.1f} {r:.1f} -{r:.1f}h{bar - 2 * r:.1f}'
                f'q{r:.1f} 0 {r:.1f} {r:.1f}V{base:.1f}Z"/>'
            )
        if index == peak:
            centre = min(max(x + bar / 2, left + 16), right - 16)
            half = BODY_BOLD.width(str(week.count), 16) / 2 + 6
            body.append(rect(centre - half, base - bar_h - 26, half * 2, 23, theme.NIGHT))
            body.append(text(BODY_BOLD, str(week.count), centre, base - bar_h - 9, 16, theme.WHITE, "middle"))
    body.extend(
        text(BODY, month, left + index * slot, base + 26, 14, theme.MUTED_ON_NIGHT)
        for index, month in month_starts([week.start for week in weeks])
        if left + index * slot < right - 24
    )
    summary = f"{stats.contributions:,} contributions in the last year. {detail}. Best week shown: {weeks[peak].count}."
    return document(width, height, summary, "".join(body))


def contact(_: Stats, compact: bool = False) -> str:
    width, margin = _frame(compact)
    size, height, top = (44, 240, 84) if compact else (76, 306, 112)
    title = [[("Got an idea?", False)], [("Let's", False), ("talk", True)]]
    rule = height - (44 if compact else 58)
    middle, spread = width / 2, 38
    body = [panel(width, height, theme.NIGHT), headline(title, margin, top, size, size * 1.05, theme.WHITE)]
    body.append(line(margin, rule, middle - spread * 2.1, rule, theme.LINE_ON_NIGHT))
    body.append(line(middle + spread * 2.1, rule, width - margin, rule, theme.LINE_ON_NIGHT))
    body.extend(icon(i, middle + (i - 1.5) * spread, rule, 13) for i in range(4))
    return document(width, height, "Got an idea? Let's talk", "".join(body))


def button(caption: str, primary: bool) -> str:
    height, size = 52, 17
    text_w = BODY_BOLD.width(caption, size)
    width = round(24 + text_w + 16 + 40 + 6)
    fill, ink, disc, mark = (
        (theme.PAPAYA, theme.NIGHT, theme.NIGHT, theme.WHITE) if primary else (theme.INK, theme.WHITE, theme.WHITE, theme.NIGHT)
    )
    centre = width - 26
    body = (
        rect(0, 0, width, height, fill, 26)
        + text(BODY_BOLD, caption, 24, 32, size, ink)
        + f'<circle cx="{centre}" cy="26" r="20" fill="{disc}"/>'
        + arrow(centre - 6.5, 26, mark, 13)
    )
    return document(width, height, caption, body)


PANELS = {
    "hero": hero, "about": about, "open-source": open_source, "projects": projects_heading,
    "stack": stack, "activity": activity, "contact": contact,
}
