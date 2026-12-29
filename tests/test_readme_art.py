import re
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build  # noqa: E402
from readme_art.lettering import BODY  # noqa: E402
from readme_art.panels import axis_ceiling, month_starts  # noqa: E402
from readme_art.stats import UPSTREAM_ORGS, Stats, StatsError, Week, parse  # noqa: E402


def response(weeks, merged=3):
    calendar = {
        "totalContributions": sum(sum(days) for _, days in weeks),
        "weeks": [{"firstDay": start, "contributionDays": [{"contributionCount": n} for n in days]} for start, days in weeks],
    }
    searches = {f"org{i}": {"issueCount": merged} for i in range(len(UPSTREAM_ORGS))}
    totals = {"allMerged": {"issueCount": 202}, "issues": {"issueCount": 89}}
    collection = {"totalCommitContributions": 2696, "contributionCalendar": calendar}
    return {"data": {"user": {"contributionsCollection": collection}, **searches, **totals}}


class StatsTests(unittest.TestCase):
    def test_parse_totals_weeks_and_counts_active_days(self):
        stats = parse(response([("2026-01-04", [1, 0, 4]), ("2026-01-11", [0, 2, 0])]))
        self.assertEqual(stats.contributions, 7)
        self.assertEqual((stats.active_days, stats.total_days), (3, 6))
        self.assertEqual([week.count for week in stats.weeks], [5, 2])
        self.assertEqual(stats.merged["jitsi"], 3)
        self.assertEqual((stats.merged_total, stats.issues_opened, stats.commits), (202, 89, 2696))

    def test_parse_reports_api_errors(self):
        with self.assertRaisesRegex(StatsError, "rate limited"):
            parse({"errors": [{"message": "rate limited"}]})

    def test_parse_rejects_unknown_user_and_empty_calendar(self):
        with self.assertRaises(StatsError):
            parse({"data": {"user": None}})
        with self.assertRaises(StatsError):
            parse(response([]))

    def test_json_round_trip_keeps_every_value(self):
        stats = parse(response([("2026-01-04", [1, 2])]))
        self.assertEqual(Stats.from_json(stats.to_json()), stats)


class LayoutTests(unittest.TestCase):
    def test_axis_ceiling_is_round_and_covers_the_peak(self):
        self.assertEqual([axis_ceiling(n) for n in (0, 2, 7, 10, 11, 554, 601)], [2, 2, 8, 10, 20, 600, 800])

    def test_month_starts_skips_the_cut_off_first_month(self):
        self.assertEqual(month_starts(["2025-12-28", "2026-01-04", "2026-01-11", "2026-02-01"]), [(1, "Jan"), (3, "Feb")])

    def test_wrap_never_exceeds_the_width(self):
        lines = BODY.wrap("a fairly long sentence that needs several lines", 20, 120)
        self.assertGreater(len(lines), 1)
        self.assertTrue(all(BODY.width(line, 20) <= 120 for line in lines))

    def test_missing_glyphs_raise_instead_of_drawing_boxes(self):
        with self.assertRaises(ValueError):
            BODY.shape("\u092a", 20)


class RenderTests(unittest.TestCase):
    def test_every_panel_is_valid_self_contained_svg(self):
        for merged, count in ((3, 5), (0, 0), (1234, 9999)):
            weeks = tuple(Week(f"2026-01-{day:02d}", count) for day in range(1, 29))
            stats = Stats(count * 28, 28, 28, weeks, {org: merged for org in UPSTREAM_ORGS}, merged, merged, count)
            for name, content in build.render(stats).items():
                if name.endswith(".svg"):
                    with self.subTest(name=name, merged=merged):
                        ET.fromstring(content)
                        markup = re.sub(r"data:image/[a-z]+;base64,[A-Za-z0-9+/=]+", "", content)
                        self.assertFalse(re.search(r"\bnan\b", markup), "a coordinate is not a number")
                        outside = re.search(r"https?://|<script", markup.replace("http://www.w3.org/2000/svg", ""))
                        self.assertIsNone(outside, "panels must not load anything")

    def test_readme_only_references_files_that_are_built(self):
        stats = Stats(1, 1, 1, (Week("2026-01-04", 1),), {org: 1 for org in UPSTREAM_ORGS}, 1, 1, 1)
        used = set(re.findall(r"\./assets/([\w.-]+)", (ROOT / "README.md").read_text()))
        built = {name for name in build.render(stats) if name.endswith(".svg")}
        self.assertEqual(used, built)


if __name__ == "__main__":
    unittest.main()
