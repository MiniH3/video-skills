"""Source lineage, protected wording, exact dialogue and transparent gaps."""
from __future__ import annotations
from copy import deepcopy
import csv
from fractions import Fraction

from support import Case, MediaCase, rewritten
from vkit.adapt import _source, adaptation, continuity, cues, lines, ratios, starter
from vkit.core import file_id, verify
from vkit.shots import sheet


def text_scene(folder):
    source=folder / "scene.txt"
    source.write_bytes(("A lamp marked TIDE 03 sits near a letter.\r\nIt is dark.\r\n \t\r\n"
                        "The whistle sounds.\r\n\r\nShe whispers, 送到了.\r\n").encode("utf-8-sig"))
    basis,units,rights=_source(source,"owned")
    form=starter(basis,units)
    form.update(title="At the pier",goal="Make the delivery clear",audience="Short film viewers",
                total_frames=96,locked_text=["TIDE 03","送到了"],omitted=[dict(id="T002",reason="Shorten")])
    a,b,c=form["beats"]
    a.update(frames=24,location="Desk",on_screen="Read TIDE 03 on the lamp.",reason="Give context",
             exit={"switch":"off","letter":"desk"},assets=["Lamp","Envelope"])
    b.update(frames=24,location="Desk",on_screen="A hand turns on the lamp.",reason="Bridge",
             entry={"switch":"off","letter":"desk"},exit={"switch":"on"},**{"from":[]})
    c.update(frames=48,location="Door",on_screen="She nods.",reason="Confirm delivery",
             turns=[dict(speaker="A",text="Which one?",start=0,end=23),
                    dict(speaker="B",text="送到了！",start=24,end=48,timing="measured")],
             entry={"switch":"on"})
    return source,form


class Adaptation(Case):
    def setUp(self):
        super().setUp()
        self.source,self.form=text_scene(self.folder)

    def run_form(self,form=None,tag="result",**kw):
        return adaptation(self.source,self.output(tag),brief=self.doc(tag+".json",form or self.form),
                          **{"rights":"owned",**kw})

    def test_source_has_no_implicit_paragraph_split_or_copy(self):
        doc=adaptation(self.source,self.output(),rights="owned")
        self.assertEqual(doc["basis"],file_id(self.source))
        self.assertEqual([u["id"] for u in doc["units"]],["T001","T002","T003"])
        for f in ("brief.json","units.json"):
            self.assertNotIn("lamp",(self.folder/"output"/f).read_text(encoding="utf-8"))

    def test_origin_or_explicit_omission(self):
        result=self.run_form()
        verify(result,"vs/beats-1")
        self.assertEqual(result["duration"],"4/1")
        self.assertEqual(result["omitted"],{"T002":"Shorten"})
        with (self.folder/"result/mapping.csv").open(encoding="utf-8-sig",newline="") as f:
            self.assertEqual([r["source"] for r in csv.DictReader(f)],["T001","(new)","T003","T002"])
        with (self.folder/"result/wording.csv").open(encoding="utf-8-sig",newline="") as f:
            rows=list(csv.DictReader(f))
        self.assertEqual(rows[0]["beat"],"B01")
        self.assertEqual(rows[1]["line_ids"],"B03-02")
        self.assertFalse(any(m["type"].endswith("continuity") for m in result["warnings"]))
        self.assertEqual(result["warnings"],[dict(beat="B03",type="check_voice_length")])

    def test_locked_phrase_requires_same_source_and_literal_token(self):
        for i,code in enumerate(("tide 03","TIDE 3","TIDE 030","STIDE 03","TIDE 03v","TIDE 03_7")):
            f=deepcopy(self.form)
            f["beats"][0].update(on_screen=code)
            f["beats"][1].update(on_screen="TIDE 03")
            with self.subTest(code=code):
                self.reject(self.run_form,f,str(i))
        self.form["beats"][0].update(on_screen="镜头扫过TIDE 03的刻字。")
        self.run_form()
        self.form["locked_text"]=["TIDE 0"]
        self.reject(self.run_form,tag="partial")

    def test_invalid_origins_and_omissions(self):
        for i,(src,omitted) in enumerate((
                (["Z"],["T002"]),(["T001","T001"],["T002"]),(["T001"],[]),
                (["T001"],["T002","T002"]),(["T001"],["T001","T002"]),
                (["T001"],["T002","T005"]),([],["T002"]))):
            f=deepcopy(self.form)
            f["beats"][0]["from"]=src
            f["omitted"]=[dict(id=v,reason="Cut") for v in omitted]
            self.reject(self.run_form,f,str(i))
        self.form["omitted"][0]["reason"]=""
        self.reject(self.run_form)

    def test_changed_source_requires_a_new_mapping(self):
        self.source.write_bytes(self.source.read_bytes()+b"Changed")
        self.reject(self.run_form)

    def test_unlicensed_text_and_binary_content_refused(self):
        for rights in (None,"unknown","reference-only"):
            self.reject(_source,self.source,rights)
        for payload in (b"one\x00two", b"bad\x01", b"\xff",b" \n\n "):
            self.source.write_bytes(payload)
            with self.subTest(payload=payload):
                self.reject(_source,self.source,"owned")

    def test_voice_timing_ranges_and_overlaps(self):
        c=self.form["beats"][2]
        rows=c["turns"]
        for i,mod in enumerate((dict(start=22),dict(end=49),dict(end=True),dict(start=-1),dict(text=""),
                                dict(speaker="First\nSecond"),dict(timing="automatic"),dict(start=48))):
            f=deepcopy(self.form)
            f["beats"][2]["turns"][1].update(**mod)
            self.reject(self.run_form,f,str(i))
        rows[1]["start"]=23
        result=self.run_form()
        line=lines(result["beats"][2])[1]
        self.assertEqual((line["start"],line["end"]),(71,96))
        self.assertEqual(line["timing"],"measured")
        c["dialogue"]="Another line"
        self.reject(self.run_form,tag="ambiguous")

    def test_single_measured_line_cannot_overrun_the_beat(self):
        self.form["beats"][0].update(dialogue="Hi",voice_frames=25)
        self.reject(self.run_form,tag="too-long")
        self.form["beats"][0]["voice_frames"]=24
        result=self.run_form()
        self.assertEqual(lines(result["beats"][0])[0]["timing"],"measured")

    def test_draft_srt_rounds_absolute_time_and_escapes_markup(self):
        self.form["fps"]="30000/1001"
        self.form["beats"][2]["turns"][0]["text"]="<b>Who</b> -->\nnow?"
        result=self.run_form()
        s=(self.folder/"result/dialogue-draft.srt").read_text(encoding="utf-8")
        self.assertIn("00:00:01,602 --> 00:00:02,369",s)
        self.assertIn("00:00:03,203",s)
        self.assertIn("‹b›Who‹/b› → now?",s)
        self.assertEqual(s.count("-->"),2)
        self.assertEqual(s,cues(result["beats"],Fraction(30000,1001))+"\n")
        self.assertIn("<b>Who",result["beats"][2]["turns"][0]["text"])

    def test_beat_identity_total_and_canvas_range(self):
        for i,patch in enumerate((dict(frames=25),dict(frames=False),dict(id="B01"),
                                  dict(assets=["a","a"]),dict(reason="\t"),
                                  dict(exit={"prop":"a","prop ":"b"}))):
            f=deepcopy(self.form)
            f["beats"][1].update(**patch)
            self.reject(self.run_form,f,str(i))
        for aspect in ("0:1","10:1","1:5","2.0:1","16x9","16/9"):
            self.reject(ratios,aspect)
        for aspect in ("1:4","4:1","9:16","16:9","1:1"):ratios(aspect)

    def test_no_false_claim_of_continuity(self):
        prev=dict(id="A",exit={"eye":"left","hat":"black"})
        cur=dict(id="B",entry={"eye":"right","arm":"down"})
        problems=continuity(prev,cur)
        self.assertEqual([v["type"] for v in problems],["check_continuity","partial_continuity","partial_continuity"])
        self.assertEqual(continuity(prev,dict(id="C",entry={}))[0]["type"],"continuity_undocumented")


class PixelSource(MediaCase):
    def test_existing_sheet_permission_and_review_cannot_be_overridden(self):
        doc=sheet(self.original,[24,48],confirmed=True,rights="owned")
        p=self.doc("original.json",doc)
        info=adaptation(p,self.output())
        self.assertEqual(info["basis"],doc["digest"])
        for n,mod in enumerate((dict(rights="reference-only"),dict(confirmed_cuts=False),dict(rights="unknown"))):
            path=self.doc(f"bad{n}.json",rewritten(doc,**mod))
            self.reject(adaptation,path,self.output(str(n)),rights="owned")
            self.reject(adaptation,path,self.output("same"+str(n)))
