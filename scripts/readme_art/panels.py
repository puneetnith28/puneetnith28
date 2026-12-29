"""Each function returns one finished SVG panel. `compact` selects the phone layout."""

from datetime import date

from . import theme
from .content import (ABOUT_BODY, ABOUT_LEAD, BADGES, HERO_FACTS, HERO_LEAD, HERO_ROLES, HERO_STICKER, PROJECTS, STACK,
                      UPSTREAMS, Project, Upstream)
from .images import logo, picture
from .lettering import BODY, BODY_BOLD, GROOVY, HEADLINE, HEAVY, THIN
from .stats import Stats
from .svg import (arrow, document, flower, groovy_word, headline, icon, label, label_width, line, panel, paragraph,
                  rect, rising_letters, star, text)

WIDE, NARROW = 880, 440


def _frame(compact: bool) -> tuple[int, int]:
    return (NARROW, 28) if compact else (WIDE, 48)


def clipped(name: str, x: float, y: float, width: float, height: float, radius: float, body: str) -> str:
    return f'<clipPath id="{name}">{rect(x, y, width, height, "#000", radius)}</clipPath><g clip-path="url(#{name})">{body}</g>'


def _tag(value: str, x: float, y: float, size: float, fill: str, ink: str) -> tuple[str, float]:
    """A pill-shaped label. Returns the markup and its width."""
    height, pad = size * 3, size * 1.4
    width = label_width(value, size) + pad * 2
    return rect(x, y, width, height, fill, height / 2) + label(value, x + pad, y + height / 2 + size * 0.36, ink, size), width


def hero(_: Stats, compact: bool = False) -> str:
    """Poster banner: bright shapes behind the name, with the year of study as a sticker."""
    width, margin = _frame(compact)
    height = 590 if compact else 540
    size, groovy_size = (100, 108) if compact else (150, 160)
    row1, row2 = (210, 312) if compact else (238, 376)
    sticker_x, sticker_y, sticker_r = (342, 492, 82) if compact else (752, 122, 112)
    shapes = (
        star(sticker_x, sticker_y, sticker_r, sticker_r * 0.8, 12, theme.LIME, "spin"),
        flower(20, height + 4, 76, 6, theme.SALMON) if compact else flower(64, height - 24, 118, 6, theme.SALMON),
        flower(width + 6, 60, 70, 4, theme.LAVENDER) if compact else flower(width - 26, height - 26, 100, 4, theme.LAVENDER),
        star(width - 60, 172, 20, 9, 8, theme.CREAM, "spin") if compact else star(576, 128, 32, 14, 8, theme.CREAM, "spin"),
    )
    body = [clipped("poster", 0, 0, width, height, 28, rect(0, 0, width, height, theme.PAPAYA) + "".join(shapes))]
    tag_x, tag_y, tag_size = margin, 32 if compact else 40, 10 if compact else 11
    for value, fill, ink in zip(HERO_ROLES, (theme.NIGHT, theme.CREAM), (theme.WHITE, theme.NIGHT)):
        markup, tag_w = _tag(value, tag_x, tag_y, tag_size, fill, ink)
        body.append(markup)
        tag_x, tag_y = (tag_x, tag_y + tag_size * 3 + 8) if compact else (tag_x + tag_w + 10, tag_y)
    last_w = GROOVY.width("Yadav", groovy_size)
    lead_size = 19 if compact else 24
    lead_x = margin if compact else 212
    lead = BODY.wrap(HERO_LEAD, lead_size, width - margin * 2 if compact else 540)
    body += [
        rising_letters(HEAVY, "Puneet", margin - size * 0.04, row1, size, theme.NIGHT, -size * 0.035),
        groovy_word("Yadav", width - margin - last_w, row2, groovy_size, theme.WHITE, delay=0.25),
        paragraph(lead, lead_x, row2 + (46 if compact else 56), lead_size, lead_size * 1.35, theme.NIGHT),
        text(HEAVY, HERO_STICKER[0], sticker_x, sticker_y - sticker_r * 0.1, sticker_r * 0.34, theme.NIGHT, "middle", -0.8),
        text(GROOVY, HERO_STICKER[1], sticker_x, sticker_y + sticker_r * 0.24, sticker_r * 0.38, theme.NIGHT, "middle"),
        label(HERO_STICKER[2], sticker_x, sticker_y + sticker_r * 0.47, theme.NIGHT, sticker_r * 0.08, "middle"),
    ]
    if compact:
        body += [label(fact, margin, height - 158 + i * 24, theme.NIGHT, 9.5) for i, fact in enumerate(HERO_FACTS)]
    else:
        body.append(label("  /  ".join(HERO_FACTS), lead_x, height - 36, theme.NIGHT, 10.5))
    summary = f"Puneet Yadav, {' and '.join(role.lower() for role in HERO_ROLES)}. {HERO_LEAD} {' '.join(HERO_STICKER)}."
    return document(width, height, summary, "".join(body))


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
        (f"{stats.merged_total:,}", "Merged pull requests"),
        (f"{stats.issues_opened:,}", "Issues opened"),
        (f"{stats.commits:,}", "Commits / year"),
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


def _heading(title: list[list[tuple[str, bool]]], fill: str, compact: bool) -> str:
    width, margin = _frame(compact)
    size, height = (38, 158) if compact else (58, 200)
    ink = theme.WHITE if fill == theme.NIGHT else theme.NIGHT
    body = panel(width, height, fill) + headline(title, margin, 68 if compact else 88, size, size * 1.08, ink)
    return document(width, height, " ".join(value for runs in title for value, _ in runs), body)


def open_source_heading(_: Stats, compact: bool = False) -> str:
    return _heading([[("Merged into projects", False)], [("people", False), ("rely on", True)]], theme.NIGHT, compact)


def upstream_row(item: Upstream, index: int, count: int, compact: bool = False) -> str:
    """One clickable project, drawn as its own image so it can carry its own link."""
    width, margin = _frame(compact)
    height = 88 if compact else 76
    middle, disc = height / 2, 17 if compact else 19
    disc_x = width - margin * 0.5 - disc
    name_x = margin * 0.6 + (36 if compact else 44)
    body = [panel(width, height, theme.NIGHT, 24), icon(index, margin * 0.6 + 12, middle, 12)]
    if compact:
        body.append(text(BODY, item.name, name_x, middle - 3, 22, theme.WHITE))
        body.append(text(BODY, item.summary, name_x, middle + 21, 15, theme.MUTED_ON_NIGHT))
    else:
        body.append(text(HEADLINE, item.name, name_x, middle + 9, 27, theme.WHITE, tracking=-0.6))
        body.append(text(BODY, item.summary, 352, middle + 7, 17, theme.MUTED_ON_NIGHT))
    body.append(text(THIN, str(count), disc_x - disc - 14, middle + 13, 36, theme.WHITE, "end", -1))
    body.append(f'<circle cx="{disc_x:.1f}" cy="{middle:.1f}" r="{disc}" fill="{theme.PAPAYA}"/>')
    body.append(f'<g transform="rotate(-45 {disc_x:.1f} {middle:.1f})">{arrow(disc_x - 6.5, middle, theme.NIGHT, 13, 2)}</g>')
    plural = "" if count == 1 else "s"
    return document(width, height, f"{item.name}: {count} merged pull request{plural}. {item.summary}", "".join(body))


def projects_heading(_: Stats, compact: bool = False) -> str:
    return _heading([[("Things I made that", False)], [("you can", False), ("open", True)]], theme.CREAM, compact)


def project_card(project: Project, index: int, compact: bool = False) -> str:
    """Screenshot beside the description, switching sides from one project to the next."""
    width, _ = _frame(compact)
    inset = 14
    shot_w = width - inset * 2 if compact else 470
    shot_h = shot_w / 1.6
    summary_w = width - 56 if compact else 306
    summary = BODY.wrap(project.summary, 18, summary_w)
    height = inset + shot_h + 118 + len(summary) * 26 if compact else shot_h + inset * 2
    flipped = not compact and index % 2 == 1
    shot_x = width - inset - shot_w if flipped else inset
    x = 28 if compact else (40 if flipped else shot_x + shot_w + 34)
    y = inset + shot_h + 36 if compact else height / 2 - 62
    first, second = project.tags
    first_w = label_width(first, 9.5)
    body = (
        panel(width, height, theme.NIGHT)
        + clipped("shot", shot_x, inset, shot_w, shot_h, 18, picture(f"{project.slug}.jpg", shot_x, inset, shot_w, shot_h))
        + label(first, x, y, theme.WHITE, 9.5)
        + f'<circle cx="{x + first_w + 12:.1f}" cy="{y - 3.4:.1f}" r="3" fill="{theme.PAPAYA}"/>'
        + label(second, x + first_w + 24, y, theme.MUTED_ON_NIGHT, 9.5)
        + text(HEADLINE, project.name, x - 2, y + 50, 42, theme.WHITE, tracking=-1.2)
        + paragraph(summary, x, y + 86, 18, 26, theme.MUTED_ON_NIGHT)
    )
    return document(width, height, f"{project.name}: {project.summary}", body)


def stack(_: Stats, compact: bool = False) -> str:
    width, margin = _frame(compact)
    size, top = (38, 72) if compact else (58, 96)
    chips_x = margin if compact else 232
    chip_h, gap, chip_size, logo_size = (34, 7, 15, 16) if compact else (38, 8, 16.5, 18)
    y = top + (36 if compact else 46)
    body = [headline([[("Tools I", False), ("reach", True), ("for", False)]], margin, top, size, size, theme.NIGHT)]
    for index, (group, items) in enumerate(STACK):
        body.append(line(margin, y, width - margin, y, theme.CREAM_LINE))
        first = y + (52 if compact else 18)
        label_y = y + 29 if compact else first + chip_h / 2
        body.append(icon(index, margin + 11, label_y, 11))
        body.append(label(group, margin + 34, label_y + 4, theme.NIGHT, 10.5))
        x, row_y = chips_x, first
        for name, logo_name in items:
            chip_w = 13 + logo_size + 8 + BODY.width(name, chip_size) + 15
            if x + chip_w > width - margin:
                x, row_y = chips_x, row_y + chip_h + gap
            body.append(rect(x, row_y, chip_w, chip_h, theme.WHITE, chip_h / 2, f'stroke="{theme.CREAM_LINE}"'))
            body.append(logo(logo_name, x + 13, row_y + (chip_h - logo_size) / 2, logo_size))
            body.append(text(BODY, name, x + 13 + logo_size + 8, row_y + chip_h / 2 + chip_size * 0.34, chip_size, theme.NIGHT))
            x += chip_w + gap
        y = row_y + chip_h + 18
    height = y + (8 if compact else 20)
    summary = "Tools: " + "; ".join(f"{group}: {', '.join(name for name, _ in items)}" for group, items in STACK)
    return document(width, height, summary, panel(width, height, theme.CREAM) + "".join(body))


def badges(_: Stats, compact: bool = False) -> str:
    width, margin = _frame(compact)
    size, top = (38, 72) if compact else (58, 96)
    columns, gap = (4, 10) if compact else (4, 18)
    cell = (width - margin * 2 - gap * (columns - 1)) / columns
    start = top + (34 if compact else 44)
    rows = -(-len(BADGES) // columns)
    height = start + rows * cell + (rows - 1) * gap + (30 if compact else 46)
    body = [panel(width, height, theme.CREAM),
            headline([[("Badges I've", False), ("earned", True)]], margin, top, size, size, theme.NIGHT)]
    body.extend(
        picture(f"badge-{name}.webp", margin + (i % columns) * (cell + gap), start + (i // columns) * (cell + gap), cell, cell)
        for i, name in enumerate(BADGES)
    )
    return document(width, height, "Holopin badges: Hacktoberfest contributor levels 0 to 4, supercontributor, plant a tree, one badge club", "".join(body))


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
    height, size = 46, 16
    text_w = BODY_BOLD.width(caption, size)
    width = round(20 + text_w + 12 + 36 + 5)
    fill, ink, disc, mark = (
        (theme.PAPAYA, theme.NIGHT, theme.NIGHT, theme.WHITE) if primary else (theme.INK, theme.WHITE, theme.WHITE, theme.NIGHT)
    )
    centre = width - 23
    body = (
        rect(0, 0, width, height, fill, 23)
        + text(BODY_BOLD, caption, 20, 28.5, size, ink)
        + f'<circle cx="{centre}" cy="23" r="18" fill="{disc}"/>'
        + arrow(centre - 6, 23, mark, 12)
    )
    return document(width, height, caption, body)


PANELS = {
    "hero": hero, "about": about, "open-source": open_source_heading, "projects": projects_heading,
    "stack": stack, "activity": activity, "badges": badges, "contact": contact,
}
