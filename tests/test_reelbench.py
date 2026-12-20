"""One-way import of a hand-authored timing fixture. No external projects needed."""
from __future__ import annotations
from fractions import Fraction
import json
import hashlib
from unittest.mock import patch
from support import Case
from vkit import rhythm_io as rio
from vkit.core import read_doc
from vkit.remake import rhythm_source


def entry(i,a,b,d):
    return {"id":f"S{i:02d}", "start":a,"end":b,"seconds":d,"visual":"OMIT_NOTES",
            "path":"unavailable/file.jpg","sound":"OMIT_SOUND"}


def ledger():
    return {"meta":{"durationSeconds":0.3,"source":"OMIT_SOURCE"},
            "seedCuts":[0.1],"manualCuts":[0.2],
            "shots":[entry(1,0,0.1,0.1),entry(2,0.1,0.2,0.1),entry(3,0.2,0.3,0.1)]}


class Timings(Case):
    def read(self,d,rate="24",rights="reference-only",lang="en"):
        p=self.folder/"data.json"
        p.write_text(json.dumps(d),encoding="utf-8")
        return rio.read_reelbench(p,rate,rights,lang)

    def test_preserve_absolute_times_without_notes_or_file_access(self):
        d=ledger()
        p=self.doc("foreign.json",d)
        dest=self.output()
        before=hashlib.sha256(p.read_bytes()).hexdigest()
        with patch("vkit.media.inspect_media",side_effect=AssertionError("read a video")):
            output=rio.import_reelbench(p,"24","owned","zh",dest)
        self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),before)
        self.assertEqual({f.name for f in dest.iterdir()},{"timing.json","rhythm.json","index.html"})
        for f in dest.iterdir():
            for token in ("OMIT_","unavailable","file.jpg"):
                self.assertNotIn(token,f.read_text(encoding="utf-8"))
        self.assertEqual(rhythm_source(output)["rights"],"reference-only")
        self.assertEqual(read_doc(output)["shots"][0]["role"],"节奏参考 1")
        self.assertFalse(read_doc(dest/"timing.json")["original_media_checked"])

    def test_avoid_cumulative_rounding(self):
        # Each 0.1-second shot at 24 fps would individually round down to 2 frames.
        rhythm,record=self.read(ledger())
        self.assertEqual([s["frames"] for s in rhythm["shots"]],[2,3,2])
        self.assertEqual(record["target_frames"],7)
        self.assertEqual(record["source"].split(":")[0],"sha256")

    def test_many_shots_at_fractional_rate(self):
        d=ledger()
        d["meta"]["durationSeconds"]=20
        d["shots"]=[entry(k,(k-1)/10,k/10,0.1) for k in range(1,201)]
        data,rec=self.read(d,"30000/1001")
        self.assertEqual(sum(r["frames"] for r in data["shots"]),599)
        for r in rec["boundaries"]:
            self.assertLessEqual(abs(Fraction(r["end_error_seconds"])*Fraction(30000,1001)),Fraction(1,2))

    def test_tie_rounds_to_next_frame(self):
        r,rec=self.read(ledger(),"25")
        self.assertEqual([s["frames"] for s in r["shots"]],[3,2,3])
        self.assertEqual(rec["target_frames"],8)

    def test_collapse_is_not_an_implicit_drop(self):
        self.reject(self.read,ledger(),"3")

    def test_gap_and_overlap(self):
        for start in (0.099,0.101):
            d=ledger()
            d["shots"][1].update(start=start,seconds=round(0.2-start,3))
            self.reject(self.read,d)

    def test_duration_count_number_types(self):
        for field,val in (("id","S2"),("seconds",0.0999),("start",False),("end","0.2"),
                          ("seconds",float("inf")),("seconds",1e-15)):
            d=ledger()
            d["shots"][1][field]=val
            self.reject(self.read,d)
        for k in ("seedCuts","manualCuts","meta"):
            d=ledger()
            del d[k]
            self.reject(self.read,d)
        d=ledger()
        d["meta"]["durationSeconds"]=0.31
        self.reject(self.read,d)

    def test_need_explicit_permission_and_rate(self):
        for rate in (None,"0","241","-1","1.5e-2"):
            self.reject(self.read,ledger(),rate)
        for rights in ("unknown",None,"unsure"):
            self.reject(self.read,ledger(),"24",rights)

    def test_cli_creates_reference_only_and_cannot_assemble(self):
        p=self.doc("export.json",ledger())
        flags=["--reelbench",p,"--target-fps","24","--rights","owned"]
        self.cli("video-remake",*flags,output="timing")
        form=read_doc(self.folder/"timing/brief.json")
        form.update(title="New video",new_goal="New edit",locks=["Keep timing"])
        for row in form["shots"]:row.update(action="keep")
        brief=self.doc("filled.json",form)
        self.cli("video-remake",*flags,"--assemble",output="early",deny=True)
        self.cli("video-remake","--rhythm",self.folder/"timing/rhythm.json",
                 "--brief",brief,output="attempt-keep",deny=True)
        self.cli("video-remake","--rhythm",self.folder/"timing/rhythm.json",
                 "--rights","owned",output="escalated",deny=True)
