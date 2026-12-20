"""Exercise both storyboard inputs, split panels, references and explicit continuity checks."""
from __future__ import annotations

from copy import deepcopy
import csv
import shutil
import xml.etree.ElementTree as xml

from support import Case,MediaCase,ROOT,read_doc,rewritten
from test_adapt import text_scene
from vkit.adapt import adaptation
from vkit.board import SHAPES, _diagram, coverage_form, get_beats, storyboard
from vkit.core import file_id,verify


def read_table(file):
    with file.open(encoding="utf-8-sig",newline="") as f:return list(csv.DictReader(f))


class Panels(Case):
    def setUp(self):
        super().setUp()
        src,f=text_scene(self.folder)
        self.beats=adaptation(src,self.output("adapt"),brief=self.doc("form.json",f),rights="owned")
        self.source=self.folder/"adapt/beats.json"
        self.cover=coverage_form(self.beats["digest"],self.beats["beats"])
        self.raw=deepcopy(f)
        for key in ("locked_text","omitted","basis"):self.raw.pop(key)
        self.raw.update(schema="vs/scene-1",rights="owned")
        for row in self.raw["beats"]:
            row.pop("from")
            row.pop("reason")

    def board(self,cover=None,name="review"):
        return storyboard(self.source,self.output(name),coverage=self.doc(name+".json",cover or self.cover))

    def split(self,count=12):
        anchor=self.cover["shots"][-1]
        extra={**anchor,"id":"P04","frames":48-count}
        anchor["frames"]=count
        self.cover["shots"].append(extra)
        return anchor, extra

    def test_suggested_or_specified_with_identical_times(self):
        suggested=storyboard(self.source,self.output("plan"))
        self.assertEqual(suggested["composition"],"suggested")
        self.assertEqual(read_doc(self.folder/"plan/coverage.json"),self.cover)
        specified=self.board()
        self.assertEqual(specified["composition"],"specified")
        self.assertEqual(suggested["panels"],specified["panels"])
        self.assertNotEqual(suggested["digest"],specified["digest"])
        self.assertEqual(specified["basis"],self.beats["digest"])
        self.assertEqual(specified["asset_index"],{"Envelope":["P01"],"Lamp":["P01"]})
        self.assertEqual(len(read_table(self.folder/"review/shot-list.csv")),3)
        self.assertEqual(len(read_table(self.folder/"review/assets.csv")),2)

    def test_own_scene_direct_without_adaptation(self):
        p=self.doc("original.json",self.raw)
        result=storyboard(p,self.output())
        self.assertEqual(len(result["panels"]),3)
        self.assertEqual(result["total_frames"],96)
        self.assertEqual(len(result["voice_track"]),2)
        self.assertEqual(result["locked_text"],[])
        self.raw.update(rights="reference-only")
        self.reject(storyboard,self.doc("blocked.json",self.raw),self.output("denied"))

    def test_dont_duplicate_speech_when_cutting_a_line(self):
        a,b=self.split()
        a["exit"]={"hand":"left"}
        b["entry"]={"hand":"right"}
        result=verify(self.board(),"vs/board-1")
        self.assertEqual(result["panels"][-2]["line_ids"],["B03-01"])
        self.assertEqual(result["panels"][-1]["line_ids"],["B03-01","B03-02"])
        self.assertEqual([t["id"] for t in result["voice_track"]],["B03-01","B03-02"])
        output=self.folder/"review"
        self.assertEqual((output/"dialogue-draft.srt").read_bytes(),
                         (self.folder/"adapt/dialogue-draft.srt").read_bytes())
        joins=read_table(output/"joins.csv")
        self.assertTrue(any(j["status"]=="review" and j["item"]=="hand" and j["frame"]=="60"
                            for j in joins))
        self.assertIn(dict(type="check_continuity",item="hand",before="left",after="right",
                           beat="P04",**{"from":"P03"}),result["warnings"])

    def test_cut_exactly_between_speaking_turns(self):
        self.split(24)
        result=self.board()
        self.assertEqual(result["panels"][-2]["line_ids"],["B03-01"])
        self.assertEqual(result["panels"][-1]["line_ids"],["B03-02"])
        self.assertEqual(read_table(self.folder/"review/joins.csv")[-1]["status"],"missing")

    def test_stale_coverage_input(self):
        self.raw.update(goal="A different audience")
        self.source=self.doc("direct.json",self.raw)
        self.reject(self.board)

    def test_preserve_project_and_beat_clocks(self):
        for i,patch in enumerate((dict(duration="10/1"),dict(warnings=[]),dict(rights="unknown"),
                                  dict(beats=[{**row,"start":1} for row in self.beats["beats"]]),
                                  dict(total_frames=97),dict(omitted={"T001":"Also used"}))):
            doc=rewritten(self.beats,**patch)
            with self.subTest(i=i):self.reject(get_beats,self.doc(f"beat{i}.json",doc))

    def test_order_and_time_budget(self):
        x,y,z=self.cover["shots"]
        for i,items in enumerate(([y,x,z],[x,y],[x,y,z,z],[x,{**y,"frames":25},z],
                                  [x,{**y,"frames":23},z],[x,y,{**z,"frames":49}],
                                  [x,y,{**z,"frames":47}],[])):
            self.reject(self.board,{**self.cover,"shots":items},str(i))

    def test_geometry_and_collisions(self):
        for i,patch in enumerate((dict(focus=[101,50]),dict(to=[5,-1]),dict(focus=[True,0]),dict(to=[1.3,8]),
                                  dict(framing="infinite"),dict(shape="unknown"),dict(id="P01"),
                                  dict(id="../../x"),dict(move=""),dict(entry={"switch":"on"}))):
            cover=deepcopy(self.cover)
            cover["shots"][1].update(**patch)
            self.reject(self.board,cover,str(i))

    def test_parse_drawings_in_declared_frame_shapes(self):
        for shape in SHAPES:
            row={**self.cover["shots"][0],"shape":shape,"to":[65,60]}
            for aspect in ("16:9","9:16","4:3","1:1","1:4","4:1"):
                diagram=xml.fromstring(_diagram(row,aspect))
                w,h=map(int,aspect.split(":"))
                self.assertEqual(h*int(diagram.get("width")),w*int(diagram.get("height")))
                self.assertFalse(any(x.tag.endswith(("image","script","foreignObject")) for x in diagram.iter()))

    def test_warn_when_product_code_grows_one_digit(self):
        self.cover["shots"][0]["action"]="Read TIDE 030 on the lamp."
        d=self.board()
        self.assertIn({"type":"check_screen_wording","beat":"B01","wording":"TIDE 03"},d["warnings"])

    def test_unknown_notes_and_hidden_text_escaped_in_review(self):
        self.cover["shots"][1]["action"]="</script><link rel='alternate'>"
        self.cover["shots"][0]["move"]="=99/0"
        self.board()
        html=(self.folder/"review/index.html").read_text(encoding="utf-8")
        self.assertNotIn("</script><link",html)
        self.assertFalse(read_table(self.folder/"review/shot-list.csv")[0]["move"].startswith("="))


class PanelReference(MediaCase):
    def setUp(self):
        super().setUp()
        src,f=text_scene(self.folder)
        body=adaptation(src,self.output("timing"),brief=self.doc("form.json",f),rights="owned")
        self.path=self.folder/"timing/beats.json"
        self.cover=coverage_form(body["digest"],body["beats"])
        self.img=self.folder/"tide.png"
        shutil.copyfile(ROOT/"examples/field-test/lantern.png",self.img)
        self.ref=dict(file=self.img.name,use="Check lettering",rights="owned")
        self.cover["shots"][0]["reference"]=self.ref

    def test_image_binds_id_and_does_not_replace_diagram(self):
        d=storyboard(self.path,self.output(),coverage=self.doc("angles.json",self.cover))
        panel=d["panels"][0]
        ref=panel["reference"]
        self.assertEqual(ref["asset"],file_id(self.img))
        self.assertTrue((self.folder/"output"/ref["thumbnail"]).is_file())
        self.assertTrue((self.folder/"output"/panel["diagram"]).is_file())
        self.assertNotIn(self.img.name,str(d))
        self.assertNotIn(str(self.folder),str(d))

    def test_no_moving_or_unlicensed_references(self):
        shutil.copyfile(self.take,self.folder/"take.mkv")
        for i,change in enumerate((dict(file="take.mkv"),dict(file="../shot.jpg"),
                                   dict(file="https://example.invalid/image.jpg"),dict(rights="reference-only"),
                                   dict(use=""),dict(rights="unknown"))):
            form=deepcopy(self.cover)
            form["shots"][0]["reference"].update(**change)
            self.reject(storyboard,self.path,self.output(str(i)),coverage=self.doc(f"bad{i}.json",form))
