"""Independent fixtures for the supported projection. Full schema checks live in research."""
import json
from unittest.mock import patch

from support import Case
from vkit.board import storyboard
from vkit.core import digest, file_id, read_doc, verify


def local_scene():
    return {"schema": "vs/scene-1", "rights": "owned", "title": "Signal",
            "audience": "Crew", "goal": "Reveal the letter", "fps": "25", "aspect": "9:16",
            "total_frames": 125,
            "beats": [{"id": "cue-a", "frames": 75, "location": "Bow", "on_screen": "Lamp blinks"},
                      {"id": "cue-b", "frames": 50, "location": "Bow", "on_screen": "Paper turns over"}]}


def region(x, y):
    return {"subject_ids": ["lamp-01"], "screen_regions": [
        {"subject_id": "other-02", "anchor": {"x": 0, "y": 0}},
        {"subject_id": "lamp-01", "anchor": {"x": x, "y": y}}]}


def imported():
    # Only the fields read by this adapter. This fixture is not a valid upstream project.
    shots = []
    for i, (beat, duration) in enumerate((("cue-a", 1), ("cue-a", 2), ("cue-b", 2)), 1):
        shots.append({"sequence": i, "shot_id": "ext-" + str(i), "scene_id": "pier",
                      "beat_ids": [beat], "edit_duration_seconds": duration,
                      "capture_or_generation_duration_seconds": duration + 2,
                      "head_handle_seconds": 1, "tail_handle_seconds": 1,
                      "dominant_shot_size": "close_up", "primary_subject_id": "lamp-01",
                      "camera_motion": {"motion_type": "locked", "path": "DISCARD_PATH"},
                      "start_composition": region(0.125, 0.2), "end_composition": region(0.9, 0.8),
                      "visible_action": "DISCARD_ACTION", "stage": "../DISCARD_NOTES",
                      "timing": {"calculation_status": "computed", "critical_path_duration_seconds": 0.96,
                                 "timebase_rate": {"frames_per_second": 25, "drop_frame": False}}})
    return {"schema_version": "1.0.0", "shot_list_id": "layout", "job_id": "lab",
            "scene_ids": ["pier"], "shots": shots, "field_provenance": {"unused": "DISCARD_SOURCE"}}


class Projection(Case):
    def setUp(self):
        super().setUp()
        self.scene = self.doc("scene.json", local_scene())
        self.layout = self.doc("list.json", imported())
        self.opts = ["--shot-list", self.layout, "--list-rights", "owned", "--anchor-origin", "top-left"]

    def run_it(self, **kw):
        params = {"shot_list": self.layout, "list_rights": "owned", "anchor_origin": "top-left"}
        return storyboard(self.scene, self.output(kw.pop("name", "board")), **{**params, **kw})

    def bad(self, records):
        for i, (path, new) in enumerate(records):
            obj = imported()
            row = obj
            for step in path[:-1]:
                row = row[step]
            row[path[-1]] = new
            with self.subTest(path=path, new=str(new)[:40]):
                invalid = self.doc(f"invalid-{i}.json", obj)
                self.reject(self.run_it, name="bad" + str(i), shot_list=invalid)

    def test_keep_only_the_edit_and_local_story(self):
        before = file_id(self.layout)
        with patch("vkit.board.inspect_media", side_effect=AssertionError("opened media")):
            rec = self.run_it()
        output = self.folder / "board"
        self.assertEqual(before, file_id(self.layout))
        verify(rec, "vs/board-1")
        self.assertEqual(rec["composition"], "suggested")
        self.assertEqual([p["frames"] for p in rec["panels"]], [25, 50, 50])
        self.assertEqual([p["action"] for p in rec["panels"]],
                         ["Lamp blinks", "Lamp blinks", "Paper turns over"])
        record = read_doc(output / "shot-import.json")
        verify(record, "vs/shot-import-1")
        self.assertFalse(record["full_schema_checked"])
        self.assertEqual(record["source"], before)
        self.assertEqual(record["items"][0]["take_seconds"], "3/1")
        self.assertEqual(record["digest"], rec["layout_proposal"])
        self.assertEqual(record["coverage"], digest(read_doc(output / "coverage.json")))
        for path in output.rglob("*"):
            if path.is_file():
                self.assertNotIn(b"DISCARD", path.read_bytes(), path.name)

    def test_coordinates_are_explicit_and_primary(self):
        a = self.run_it()["panels"][0]
        b = self.run_it(name="invert", anchor_origin="bottom-left")["panels"][0]
        self.assertEqual((a["focus"], a["to"]), ([13, 20], [90, 80]))
        self.assertEqual((b["focus"], b["to"]), ([13, 80], [90, 20]))
        self.assertEqual((a["framing"], a["move"]), ("close", "locked"))

    def test_editable_coverage_second_pass(self):
        self.cli("video-storyboard", self.scene, *self.opts, "--language", "zh")
        output = self.folder / "result"
        page = (output / "index.html").read_text()
        for marker in ("导入草案", "Imported proposal", "shot-import.json", "coverage.json"):
            self.assertIn(marker, page)
        form = read_doc(output / "coverage.json")
        form["shots"][1].update(shape="lamp", action="Tight on the lampshade")
        self.cli("video-storyboard", self.scene, "--coverage", self.doc("edited.json", form),
                 output="own")
        result = read_doc(self.folder / "own/board.json")
        self.assertEqual(result["composition"], "specified")
        self.assertEqual(result["panels"][1]["shape"], "lamp")
        self.assertNotIn("layout_proposal", result)

    def test_no_permission_or_implicit_origin(self):
        for i, args in enumerate(({"list_rights": None}, {"list_rights": "reference-only"},
                                  {"list_rights": "unknown"}, {"anchor_origin": None},
                                  {"shot_list": None}, {"coverage": self.layout})):
            self.reject(self.run_it, name="reject" + str(i), **args)
        self.cli("video-storyboard", self.scene, *self.opts[:-2], deny="anchor-origin")

    def test_no_unapproved_cross_scene_or_clock_changes(self):
        self.bad([(("schema_version",), "1.0.1"), (("scene_ids",), ["pier", "boat"]),
                  (("shots", 0, "scene_id"), "bay"), (("shots", 1, "shot_id"), "ext-1"),
                  (("shots", 1, "sequence"), 3), (("shots", 0, "sequence"), True),
                  (("shots", 1, "beat_ids"), ["cue-a", "cue-b"]),
                  (("shots", 0, "beat_ids"), ["cue-b"]), (("shots",), imported()["shots"][:-1])])

    def test_reject_timing_mismatch_overruns_and_partial_frames(self):
        t = ("shots", 0, "timing")
        self.bad([(t + ("timebase_rate", "drop_frame"), True),
                  (t + ("timebase_rate", "frames_per_second"), 24),
                  (t + ("critical_path_duration_seconds",), 1.1),
                  (t + ("calculation_status",), "pending"),
                  (("shots", 0, "edit_duration_seconds"), 0.99),
                  (("shots", 1, "edit_duration_seconds"), "2"),
                  (("shots", 0, "edit_duration_seconds"), False),
                  (("shots", 2, "tail_handle_seconds"), -1),
                  (("shots", 0, "capture_or_generation_duration_seconds"), 2.99),
                  (("shots", 0, "edit_duration_seconds"), 1e-21),
                  (("shots", 1, "edit_duration_seconds"), 86401)])

    def test_reject_ambiguous_subjects_or_scale(self):
        key = ("shots", 1, "end_composition", "screen_regions")
        self.bad([(key, []), (key, region(0.5, 0.5)["screen_regions"] * 2),
                  (key + (1, "anchor", "x"), 1.1), (key + (1, "anchor", "y"), True),
                  (("shots", 1, "primary_subject_id"), "missing"),
                  (("shots", 1, "dominant_shot_size"), "over_shoulder"),
                  (("shots", 1, "camera_motion", "motion_type"), "extra")])

    def test_duplicate_keys_or_nonfinite_number_leave_no_output(self):
        raw = json.dumps(imported())
        for i, text in enumerate((raw.replace('"shots":', '"shots": [], "shots":'),
                                  raw.replace("0.125", "NaN"))):
            self.layout.write_text(text, encoding="utf-8")
            self.cli("video-storyboard", self.scene, *self.opts, output="deny" + str(i), deny=True)
