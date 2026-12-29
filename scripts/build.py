"""Regenerate every README panel.

    GITHUB_TOKEN=... python scripts/build.py     fetch fresh numbers, then draw
    python scripts/build.py --offline            redraw from assets/stats.json
"""

import argparse
import sys
from pathlib import Path

from readme_art import panels
from readme_art.content import BUTTONS, PROJECTS, UPSTREAMS
from readme_art.stats import Stats, StatsError, fetch

LOGIN = "puneetnith28"
ASSETS = Path(__file__).resolve().parent.parent / "assets"


def render(stats: Stats) -> dict[str, str]:
    """Return every output file by name, so nothing is written if any panel fails."""
    files = {"stats.json": stats.to_json()}
    for suffix, compact in (("", False), ("-mobile", True)):
        for name, draw in panels.PANELS.items():
            files[f"{name}{suffix}.svg"] = draw(stats, compact)
        for index, project in enumerate(PROJECTS):
            files[f"project-{project.slug}{suffix}.svg"] = panels.project_card(project, index, compact)
        for index, item in enumerate(UPSTREAMS):
            files[f"upstream-{item.org}{suffix}.svg"] = panels.upstream_row(item, index, stats.merged[item.org], compact)
    for slug, caption, primary in BUTTONS:
        files[f"button-{slug}.svg"] = panels.button(caption, primary)
    return files


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--offline", action="store_true", help="reuse assets/stats.json")
    args = parser.parse_args()
    try:
        stats = Stats.from_json((ASSETS / "stats.json").read_text()) if args.offline else fetch(LOGIN)
    except (StatsError, OSError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    files = render(stats)
    ASSETS.mkdir(exist_ok=True)
    for stale in {path.name for path in ASSETS.glob("*.svg")} - files.keys():
        (ASSETS / stale).unlink()
    for name, content in files.items():
        (ASSETS / name).write_text(content, encoding="utf-8")
    print(f"wrote {len(files)} files: {stats.contributions:,} contributions, {stats.merged_total} merged pull requests")
    return 0


if __name__ == "__main__":
    sys.exit(main())
