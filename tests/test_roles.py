"""Keep speaker timelines independent of visibility, especially at hard cuts."""
from copy import deepcopy

from support import Case
from test_adapt import text_scene
from test_board import read_table
from vkit.adapt import adaptation
from vkit.board import storyboard, coverage_form
from vkit.roles import normalize_cast, write_panels


class RoleChecks(Case):
    def setUp(self):
        super().setUp()
        self.source, self.brief = text_scene(self.folder)
        self.beat = self.brief["beats"][-1]
        self.cast = {"visible": ["A"], "offscreen": ["B"], "mentioned": ["C"]}
        self.beat["cast"] = deepcopy(self.cast)

    def scene(self):
        rec = adaptation(self.source, self.output("story"), brief=self.doc("brief.json", self.brief),
                         rights="owned")
        rows = coverage_form(rec["digest"], rec["beats"])
        slot = rows["shots"][-1]
        slot.update(frames=12)
        rows["shots"].append({**slot, "id": "P04", "frames": 36, "visible": []})
        return self.folder / "story/beats.json", rows

    def test_coverage_carries_roles_and_splits_turns_once(self):
        story, rows = self.scene()
        self.assertEqual(rows["shots"][2]["visible"], ["A"])
        board = storyboard(story, self.output(), coverage=self.doc("layout.json", rows))
        self.assertEqual(board["cast_by_beat"], {"B03": self.cast})
        result = self.folder / "output"
        self.assertEqual((result / "cast.csv").read_bytes(), (story.parent / "cast.csv").read_bytes())
        cast = read_table(result / "cast.csv")
        self.assertEqual([(r["role"], r["presence"], r["speaking_frames"]) for r in cast],
                         [("A", "visible", "23"), ("B", "offscreen", "24"), ("C", "mentioned", "0")])
        parts = read_table(result / "line-spans.csv")
        self.assertEqual([(r["line"], r["frames"], r["presence"]) for r in parts],
                         [("B03-01","12","visible"), ("B03-01","11","offscreen"), ("B03-02","24","offscreen")])
        self.assertEqual(parts[0]["carry_out"], "True")
        self.assertEqual(parts[1]["carry_in"], "True")
        self.assertEqual(len(read_table(result / "dialogue.csv")), 2)
        self.assertIn("本镜 11 帧", (result / "index.html").read_text())

    def test_reject_offscreen_name_in_visible_panel(self):
        story, rows = self.scene()
        for i, value in enumerate((["B"], ["C"], ["D"], ["A","A"], "A")):
            rows["shots"][2]["visible"] = value
            self.reject(storyboard, story, self.output("bad"+str(i)),
                        coverage=self.doc(f"bad{i}.json", rows))

    def test_reject_dropped_character_and_unknown_beat_cast(self):
        story, rows = self.scene()
        old=deepcopy(rows)
        rows["shots"][2]["visible"] = []
        self.reject(storyboard, story, self.output("bad"), coverage=self.doc("absent.json", rows))
        old["shots"][0]["visible"] = ["A"]
        self.reject(storyboard, story, self.output("extra"), coverage=self.doc("extra.json",old))

    def test_unknown_visibility_stays_open(self):
        story, rows = self.scene()
        rows["shots"][2].pop("visible")
        storyboard(story, self.output(), coverage=self.doc("layout.json", rows))
        result = self.folder / "output"
        table = read_table(result / "panel-list.csv")
        self.assertEqual([r["cast_status"] for r in table], ["unknown"]*3 + ["declared"])
        self.assertTrue(all(r["reference"]=="diagram-only" for r in table))
        self.assertEqual(read_table(result / "line-spans.csv")[0]["presence"],"unknown")
        self.assertIn("待确认本格出镜人物", (result / "index.html").read_text())

    def test_protect_character_identity(self):
        for broken in ({"visible": ["A", "a"]}, {"visible":["A"], "mentioned":["A"]},
                       {"visible":["A"], "offscreen":["a"]}, {"visible":["e\u0301"], "offscreen":["é"]},
                       {"visible":["A\nC"]}, {"other":[]}, {"visible":[""]}):
            self.reject(normalize_cast, broken, [], "")
        for name in ("a", "C", "D"):
            self.reject(normalize_cast, self.cast, [{"speaker": name}], "")
        self.reject(normalize_cast, self.cast, [], "Unnamed")
        self.assertEqual(normalize_cast({"visible":[]}, [], ""),
                         {"visible": [], "offscreen": [], "mentioned": []})

    def test_unknown_is_not_a_silent_role(self):
        self.beat.pop("cast")
        self.beat["turns"][0]["speaker"]="=B2"
        story, _ = self.scene()
        table = read_table(story.parent / "cast.csv")
        self.assertEqual([r["presence"] for r in table], ["unknown","unknown"])
        self.assertEqual(table[0]["role"], "'=B2")
        self.assertEqual(table[0]["speaking_frames"], "23")

    def test_spans_cannot_drop_a_frame(self):
        speech=[{"id":"x","start":0,"end":12,"speaker":"A","timing":"draft"}]
        rows=[{"id":"A","beat":"B","frames":11,"start":0,"end":11,"line_ids":["x"],"reference":None}]
        self.reject(write_panels,self.output(),rows,speech)
