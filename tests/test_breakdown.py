"""Corrections keep valid annotations and expose uncertain or retired evidence."""
from __future__ import annotations
from copy import deepcopy
import csv
import importlib.util

import fixtures
from support import MediaCase,read_doc,rewritten
from vkit.core import file_id,verify
from vkit.cuts import canonical_cuts,detect
from vkit.media import inspect_media
from vkit.shots import (breakdown, check_table, edit_template, sheet, validate_edits)


class CutEdits(MediaCase):
    def setUp(self):
        super().setUp()
        self.table=sheet(self.original,[24,48],rights="reference-only",confirmed=False,
                         description="Keep this summary",language="zh")
        self.keys=[r["id"] for r in self.table["shots"]]
        self.populated=sheet(self.original,[24,48],previous=self.table,
            language="zh",rights="reference-only",confirmed=True,description="Keep this summary",
            notes={self.keys[0]:{"observed":"Dark","inferred":"Maybe dusk","role":"Open"},
                   self.keys[1]:{"observed":"Light","sound":"No transcript"},
                   self.keys[2]:{"observed":"Red","sound":"A tone"}})

    def test_stable_ids_on_annotation_only_edit(self):
        form=edit_template(self.populated)
        form["notes"][1]["inferred"]="Perhaps a new day"
        updated=breakdown(self.source,self.output(),previous=self.populated,edits=form)
        self.assertFalse(updated["confirmed_cuts"])
        self.assertEqual(updated["rights"],"reference-only")
        self.assertEqual(updated["language"],"zh")
        self.assertEqual(updated["description"],"Keep this summary")
        self.assertEqual(updated["revision"],3)
        self.assertEqual(updated["previous"],self.populated["digest"])
        self.assertEqual(updated["changes"]["changed_notes"],[self.keys[1]])
        self.assertEqual(updated["changes"]["retired"],[])
        self.assertEqual([r["id"] for r in updated["shots"]],self.keys)

    def test_partial_edit_keeps_unmentioned_fields_until_cleared(self):
        form=edit_template(self.populated)
        form.update(notes=[dict(id=self.keys[0],framing="wide",inferred="")],confirm_cuts=True)
        updated=breakdown(self.source,self.output(),previous=self.populated,edits=form)
        a,b,c=updated["shots"]
        self.assertTrue(updated["confirmed_cuts"])
        self.assertEqual(a["observed"],"Dark")
        self.assertEqual(a["framing"],"wide")
        self.assertEqual(a["inferred"],"")
        self.assertEqual(b["sound"],"No transcript")

    def test_shift_retains_unaffected_rows_and_flags_orphans(self):
        form=edit_template(self.populated)
        form.update(cuts=[22,48],confirm_cuts=True)
        updated=breakdown(self.source,self.output(),previous=self.populated,edits=form)
        info=updated["changes"]
        a,b,c=updated["shots"]
        self.assertEqual(info["retained"],[self.keys[2]])
        self.assertEqual(set(info["retired"]),set(self.keys[:2]))
        self.assertEqual(set(info["retired_with_notes"]),set(self.keys[:2]))
        self.assertEqual(info["overlaps"][self.keys[0]],[a["id"],b["id"]])
        self.assertEqual(info["overlaps"][self.keys[1]],[b["id"]])
        self.assertFalse(a["observed"] or b["sound"])
        self.assertEqual(c["observed"],"Red")
        self.assertEqual(c["id"],self.keys[2])

    def test_invalid_edits_and_conflicting_cut_sources(self):
        form=edit_template(self.populated)
        row=form["notes"][1]
        for i,diff in enumerate((dict(basis=self.table["digest"]),dict(source=self.replacement["asset"]),
                             dict(notes=[row,row]),dict(notes=[dict(id="wrong")]),dict(confirm_cuts=1),
                             dict(notes=[{**row,"rights":"owned"}]),dict(extra=True),dict(rights="owned"))):
            self.reject(validate_edits,{**form,**diff},self.populated)
        self.reject(validate_edits,form,None)
        self.reject(breakdown,self.source,self.output(),previous=self.populated,manual=[22,48],edits=form)
        self.reject(breakdown,self.source,self.output("mixed"),manual=[24],method="ffmpeg")
        self.reject(breakdown,self.take,self.output("other"),previous=self.populated,edits=form)

    def test_reject_structural_damage_even_if_resealed(self):
        doc=self.populated
        for change in (dict(number=True),dict(start=1),dict(time_out="1/2"),
                       dict(frames=[0,11]),dict(id="new"),dict(unknown="extra")):
            rows=deepcopy(doc["shots"])
            rows[0].update(**change)
            with self.subTest(change=change):
                self.reject(check_table,rewritten(doc,shots=rows))
        for change in (dict(revision=1),dict(previous=None),dict(language="fr"),dict(confirmed_cuts="yes"),
                       dict(rights="all"),dict(unknown="extra"),dict(description=32)):
            with self.subTest(change=change):
                self.reject(check_table,rewritten(doc,**change))

    def test_cut_index_excludes_outer_bounds_but_accepts_one_frame(self):
        for row in ([0],[72],[-1],[True],[24,24],[24,12],[3.5],"4",None):
            self.reject(canonical_cuts,row,72)
        doc=sheet(self.original,[1,2,71])
        a,b,c,d=doc["shots"]
        self.assertEqual([r["frames"] for r in (a,b,d)],[[0],[1],[71]])
        self.assertEqual(c["time_in"],"1/12")

    def test_csv_safe_facts_and_no_evaluation_in_html(self):
        draft=edit_template(self.table)
        draft["notes"][0].update(observed='=1+1',sound='@SUM(6)',framing='-1+2',
                                 inferred="</script><script>bad()</script>",role="+2")
        out=self.output()
        doc=breakdown(self.source,out,previous=self.table,edits=draft)
        self.assertEqual(doc["shots"][0]["observed"],"=1+1")
        self.assertNotIn("<script>bad()", (out/"index.html").read_text(encoding="utf-8"))
        with (out/"shots.csv").open(encoding="utf-8-sig",newline="") as stream:
            row=next(csv.DictReader(stream))
        self.assertTrue(all(row[k].startswith("'") for k in ("observed","sound","framing","role")))

    def test_no_implicit_confirmation_after_detection(self):
        data=breakdown(self.source,self.output(),rights="owned")
        self.assertFalse(data["confirmed_cuts"])
        self.assertEqual([r["start"] for r in data["shots"]],[0,24,48])
        self.reject(breakdown,self.source,self.output("unseen"),method="review",confirmed=True)

    def test_frame_evidence_digest_and_endpoints(self):
        self.cli("video-breakdown",self.source,"--cuts","24,48","--rights","owned","--confirm-cuts",
                 output="generated")
        dest=self.folder/"generated"
        doc=read_doc(dest/"shots.json")
        self.assertTrue(doc["confirmed_cuts"])
        index=verify(read_doc(dest/"frames/frames.json"),"vs/frames-1")
        self.assertEqual(index["source"],doc["source"]["asset"])
        pictures={item["frame"] for item in index["items"]}
        self.assertTrue({0,23,24,47,48,71}<=pictures)
        for item in index["items"]:
            self.assertEqual(file_id(dest/"frames"/item["path"]),item["asset"])
        self.assertNotIn(str(self.folder),str(doc))


class LocalHeuristic(MediaCase):
    def detect_case(self,key):
        clip=self.folder/f"{key}.mkv"
        fixture=fixtures.DIAGNOSTICS[key]
        fixtures.make(clip,fixture,audio=False)
        return detect(clip,inspect_media(clip),"review")

    def test_candidates_retained_for_flash(self):
        doc=self.detect_case("flash")
        self.assertEqual(doc["cuts"],[])
        rejected=[s["frame"] for s in doc["candidates"]
                  if not s["in_draft"] and "possible_flash" in s["review"]]
        self.assertEqual(rejected,[32,33])

    def test_brief_return_stays_in_review(self):
        doc=self.detect_case("brief")
        self.assertEqual(doc["cuts"],[32,36])
        self.assertTrue(all(r["in_draft"] for r in doc["candidates"]))

    def test_one_frame_insert_is_distinct_from_a_white_flash(self):
        clip=self.folder/"insert.mkv"
        fixtures.make(clip,fixtures.HELD_OUT["insert"],audio=False)
        doc=detect(clip,inspect_media(clip),"review")
        self.assertEqual(doc["cuts"],[39,40])
        self.assertTrue(all("brief_return" in r["review"] for r in doc["candidates"]))

    def test_dissolve_is_an_interval(self):
        doc=self.detect_case("dissolve")
        self.assertEqual(doc["cuts"],[])
        self.assertTrue(any(t["start"]<42 and t["end"]>30 for t in doc["transitions"]))

    def test_manual_positions_skip_detection(self):
        self.assertEqual(detect(self.source,self.original,"manual",manual=[])["cuts"],[])
        self.reject(detect,self.source,self.original,"manual")
        self.reject(detect,self.source,self.original,"review",minimum=4)
        self.reject(detect,self.take,self.original,"review")
        self.reject(detect,self.source,self.original,"wrong")

    def test_cross_check_keeps_distinct_votes_and_records_version(self):
        if importlib.util.find_spec("scenedetect") is None:
            self.reject(detect,self.source,self.original,"cross-check")
            return
        reference=detect(self.source,self.original,"review")
        data=detect(self.source,self.original,"cross-check",minimum=5)
        self.assertEqual(data["cuts"],reference["cuts"])
        self.assertEqual(set(data["cross_check"]["cuts"]),{"adaptive","content","review"})
        self.assertTrue(data["cross_check"]["version"])
        self.assertEqual(data["cross_check"]["min_frames"],5)
        for cand in data["candidates"]:
            v=[name for name,seen in data["cross_check"]["cuts"].items() if cand["frame"] in seen]
            self.assertEqual(cand["suggested_by"],v)
            self.assertEqual("detectors_disagree" in cand["review"],len(v)!=3)
