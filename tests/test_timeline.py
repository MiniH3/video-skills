"""Read all 24 plans. Check exact clocks, malformed sheets, and the published case."""
import csv
from fractions import Fraction
from pathlib import Path
import sys

from support import Case, ROOT
from vkit.core import read_doc

BASE = ROOT / "workflows"
sys.path.insert(0, str(BASE))
import timeline


class Timing(Case):
    def change(self, index=0, **items):
        with (BASE / "sheets/07.csv").open(encoding="utf8") as f:
            rows = list(csv.DictReader(f))
        rows[index].update(items)
        p = self.folder / "edited.csv"
        with p.open("w", encoding="utf8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
        return p

    def test_plans_and_guides_have_matching_ids(self):
        with (ROOT / "catalog/workflows.csv").open(encoding="utf8") as f:
            jobs = list(csv.DictReader(f))
        self.assertEqual(len(jobs), 24)
        self.assertEqual(len(list(BASE.glob("sheets/*.csv"))), len(jobs))
        for job in jobs:
            key = job["id"][-2:]
            path = BASE / "sheets" / (key + ".csv")
            self.assertEqual(path, (ROOT / "catalog" / job["sheet"]).resolve())
            self.assertTrue((ROOT / "catalog" / job["first_step"]).is_file())
            rate, rows = timeline.sheet(path)
            self.assertEqual(rate, 24)
            self.assertGreaterEqual(len(rows), 3)

    def test_library_rebuild_matches_download(self):
        timeline.library(self.folder, "en")
        self.assertEqual((self.folder / "review.html").read_text(encoding="utf8"),
                         (BASE / "review.html").read_text(encoding="utf8"))

    def test_empty_optional_position_is_unknown(self):
        _, rows = timeline.sheet(self.change(source_in="  "))
        self.assertEqual(rows[0]["source_in"], "")

    def test_row_id_and_source_labels(self):
        for arg in (dict(id="B"), dict(source="../clip"), dict(id="=3")):
            self.reject(timeline.sheet, self.change(**arg))

    def test_intervals_do_not_hide_a_gap_or_overlap(self):
        for num in ("23", "25", "-1", "NaN", "24.2"):
            self.reject(timeline.sheet, self.change(1, start=num))
        self.reject(timeline.sheet, self.change(end_exclusive="0"))

    def test_one_clock_per_sheet(self):
        for arg in ("0", "241", "30000/1001", "invalid"):
            self.reject(timeline.sheet, self.change(1, fps=arg))

    def test_short_annotations_without_import_formulas(self):
        for illegal in ("", "@bad", "=bad", "x --> y", "a\nb", "a" * 401):
            self.reject(timeline.sheet, self.change(check_en=illegal))

    def test_annotated_html_escapes_input(self):
        rate, rows = timeline.sheet(self.change(check_zh="核对 </script><b>原字</b>"))
        timeline.publish(self.folder, rate, rows, {}, "zh", "custom")
        page = (self.folder / "index.html").read_text(encoding="utf8")
        self.assertNotIn("</script><b>", page)
        self.assertIn("connect-src 'none'", page)
        self.assertIn("media-src 'self' file: blob:", page)

    def test_fractional_clock_keeps_rational_seconds(self):
        path = self.change()
        path.write_text(path.read_text(encoding="utf8").replace(",24,", ",30000/1001,", 1)
                        .replace("B,24,", "B,30000/1001,").replace("C,24,", "C,30000/1001,"), encoding="utf8")
        rate, rows = timeline.sheet(path)
        timeline.publish(self.folder, rate, rows, {}, "zh", "custom")
        with (self.folder / "cut-list.csv").open(encoding="utf8") as f:
            cuts = list(csv.DictReader(f))
        self.assertEqual(Fraction(cuts[0]["out_seconds"]), Fraction(24 * 1001, 30000))
        self.assertEqual(cuts[0]["out_seconds"], cuts[1]["in_seconds"])
        self.assertEqual(read_doc(self.folder / "rhythm.json")["rights"], "reference-only")

    def test_one_take_meets_one_plan_but_exceeds_the_other(self):
        clip = ROOT / "examples/field-test/lantern-retry.mp4"
        cases = (("02", 124, 0), ("08", 120, 4))
        for code, total, delta in cases:
            fps, rows = timeline.sheet(BASE / "sheets" / (code + ".csv"))
            self.assertEqual(rows[-1]["end_exclusive"], total)
            info = timeline.measure(clip, fps, total)
            self.assertEqual(info["offset_frames"], delta)
            self.assertEqual(info["audio_tracks"], 0)

    def test_frame_delta_requires_a_matching_clock(self):
        media = ROOT / "examples/field-test/hook-480.mp4"
        self.assertIsNone(timeline.measure(media, Fraction(25), 124)["offset_frames"])
