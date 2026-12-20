"""Verify reference-only rhythm plans, stale mappings, assembly, and shot-specific review."""
from __future__ import annotations
import csv
from fractions import Fraction
from copy import deepcopy
import shutil

from support import MediaCase, read_doc, rewritten
from vkit.core import file_id, verify
from vkit.edit import frame_hashes, record_review, sound_check
from vkit.media import inspect_media
from vkit.remake import remake, template, rhythm_source
from vkit.shots import sheet


class RhythmMapping(MediaCase):
    def setUp(self):
        super().setUp()
        self.sheet=sheet(self.original,[24,48],confirmed=True,rights="owned")
        self.draft=template(self.sheet)
        self.draft.update(title="Change of setting",new_goal="Center the prop",locks=["No dialogue edits"])
        self.full=self.folder/"full reel.mkv"
        self.insert=self.folder/"angle.mkv"
        shutil.copyfile(self.source,self.full)
        shutil.copyfile(self.take,self.insert)
        self.draft["shots"][0].update(action="replace",file=self.insert.name,
                                     rights="owned",change="Cold opening")
        self.draft["shots"][1].update(action="keep",change="Leave speech unchanged")
        self.draft["shots"][2].update(action="replace",file=self.full.name,
                                     rights="licensed-for-edit",change="Recall the intro",**{"in":0})

    def render(self,draft=None,name="test",**kw):
        params={"source":self.source,"table":self.sheet,"assemble":True,**kw}
        return remake(self.output(name),brief=self.doc(name+".json",draft or self.draft),**params)

    def test_assembly_matches_each_parent_and_preserves_sound(self):
        saved=self.render()
        d=self.folder/"test/review"
        doc=verify(read_doc(d/"conform.json"),"vs/conform-1")
        self.assertEqual(saved["assembly"],doc["digest"])
        self.assertTrue(doc["same_audio"])
        self.assertEqual([slot["changed"] for slot in doc["timeline"]],[24,0,24])
        self.assertEqual(saved["action_seconds"]["replace"],"2/1")
        m=inspect_media(d/"master.mkv")
        self.assertEqual(frame_hashes(d/"master.mkv",m),
                         frame_hashes(self.take,self.replacement)+frame_hashes(self.source,self.original)[24:48]
                         +frame_hashes(self.source,self.original)[:24])
        before=sound_check(self.source,self.original)
        after=sound_check(d/"master.mkv",m)
        for key in ("sha256_pcm_s32le","samples_per_channel","channels","rate"):
            self.assertEqual(before[key],after[key])
        for side in (before,after):
            self.assertLessEqual(Fraction(side["largest_timestamp_delta"]),Fraction(1,1000))
        record=read_doc(d/"comparison.json")
        self.assertEqual(record["technical"],"pass")
        self.assertEqual(record["assembly"]["digest"],doc["proof"])
        self.assertIsNone(record["scope"])
        self.assertEqual(record["context"],saved["context"])
        self.assertTrue({23,24,47,48}<=set(record["candidate_frames"]))
        self.assertNotIn(str(self.folder),str(saved))
        self.assertNotIn(self.full.name,str(saved))
        self.assertFalse(saved["submitted"])

    def test_single_change_uses_exact_interval(self):
        self.draft["shots"][2]=dict(id=self.sheet["shots"][2]["id"],action="keep",change="",keep=[])
        doc=self.render()
        self.assertEqual(doc["action_seconds"]["keep"],"2/1")
        proof=read_doc(self.folder/"test/review/comparison.json")["proof"]
        self.assertEqual(proof["protected_equal"],48)
        self.assertEqual(proof["scope"],[0,24])
        self.assertTrue(proof["target_matches_candidate"])

    def test_reuse_one_reel_with_independent_in_points(self):
        for row,pos in zip(self.draft["shots"],[24,48,0]):
            row.update(action="replace",file=self.full.name,change="Move beat",
                       rights="owned",**{"in":pos})
        self.render()
        target=self.folder/"test/review/master.mkv"
        orig=frame_hashes(self.source,self.original)
        self.assertEqual(frame_hashes(target,inspect_media(target)),orig[24:]+orig[:24])

    def test_multi_change_checks_all_unchanged_neighbors(self):
        self.sheet=sheet(self.original,[12,24,36,48,60],confirmed=True,rights="owned")
        rows=template(self.sheet)["shots"]
        self.draft.update(basis=self.sheet["digest"],shots=rows)
        for i,r in enumerate(rows):
            if i in (1,4):
                r.update(action="replace",file=self.insert.name,rights="owned",
                         change="Blue detail",**{"in":0 if i==1 else 12})
            else:r.update(action="keep")
        self.render()
        proof=read_doc(self.folder/"test/review/conform.json")
        self.assertEqual([o["changed"] for o in proof["timeline"]],[0,12,0,0,12,0])

    def test_change_of_goal_reopens_a_multi_cut_review(self):
        self.render(name="a")
        self.draft["new_goal"]="Remove the prop"
        self.render(name="b")
        a,b=[self.folder/n/"review" for n in ("a","b")]
        self.assertEqual(file_id(a/"master.mkv"),file_id(b/"master.mkv"))
        self.reject(record_review,b/"comparison.json",a/"decision.json",self.output("review"))

    def test_reject_noop_replacement_or_untrimmed_candidate(self):
        self.draft["shots"][2]["in"]=48
        self.reject(self.render)
        self.draft["shots"][2].pop("in")
        self.reject(self.render,name="no-in")
        self.draft["shots"][2]["in"]=49
        self.reject(self.render,name="late")

    def test_refresh_even_when_only_rights_change(self):
        for i,table in enumerate((rewritten(self.sheet,rights="reference-only"),
                                  rewritten(self.sheet,confirmed_cuts=False),
                                  sheet(self.original,[24,47],confirmed=True,rights="owned",previous=self.sheet))):
            self.reject(self.render,table=table,name=str(i),assemble=False)
        self.reject(self.render,name="different-media",source=self.take)

    def test_missing_repeated_or_disordered_ids(self):
        a,b,c=self.draft["shots"]
        for i,slots in enumerate(([a,b],[a,b,b],[a,c,b],[],[a,b,c,c])):
            self.reject(self.render,{**self.draft,"shots":slots},str(i),assemble=False)

    def test_no_inherited_rights_for_candidates(self):
        for i,change in enumerate((dict(rights="unknown"),dict(rights="reference-only"),
                                   dict(file="../full.mkv"),dict(file="https://example.invalid/angle"),
                                   dict(file="escape.mkv"),dict(action="generate"),dict(keep=[""]))):
            if i==4:(self.folder/"escape.mkv").symlink_to(self.source)
            d=deepcopy(self.draft)
            d["shots"][0].update(**change)
            self.reject(self.render,d,str(i),assemble=False)

    def test_restrict_reference_only_to_planning(self):
        table=rewritten(self.sheet,rights="reference-only")
        draft=template(table)
        draft.update(title="Another subject",new_goal="A new story",locks=["No source pixels"])
        for s in draft["shots"]:s.update(action="reshoot",change="New angle")
        first=self.render(draft,"plan",table=table,source=None,assemble=False)
        self.assertIsNone(first["assembly"])
        self.assertEqual(first["action_seconds"]["reshoot"],"3/1")
        self.reject(self.render,draft,"export",table=table)
        draft["shots"][0].update(action="keep")
        self.reject(self.render,draft,"reuse",table=table,assemble=False)
        draft["shots"][0].update(action="replace",file=self.full.name,rights="owned",**{"in":24})
        self.reject(self.render,draft,"leak",table=table,assemble=False)

    def test_preserve_unfilled_generation_work_without_submitting(self):
        for row,act in zip(self.draft["shots"],("generate","missing","reshoot")):
            row.update(action=act,change="Resolve action")
            for key in ("file","in","rights"):row.pop(key,None)
        result=self.render(assemble=False)
        self.assertEqual(result["suggested_generation_count"],1)
        self.assertFalse(result["submitted"])
        self.assertIsNone(result["assembly"])
        self.reject(self.render,name="unfinished")

    def test_manual_rhythm_needs_no_pixels(self):
        spec=dict(schema="vs/rhythm-1",fps="24000/1001",rights="reference-only",
                  shots=[dict(id=f"P{i}",frames=n,role="action") for i,n in enumerate([24,48])])
        p=self.doc("notes.json",spec)
        r=rhythm_source(p)
        self.assertEqual(r["source"]["duration"],"3003/1000")
        a=self.output("rhythm")
        remake(a,rhythm=p)
        form=read_doc(a/"brief.json")
        form.update(title="New",locks=["Original visuals"],new_goal="Remake only the pace")
        for s in form["shots"]:s.update(action="reshoot",change="Fresh action")
        output=self.output("plan")
        result=remake(output,rhythm=p,brief=self.doc("proposed.json",form))
        self.assertEqual(result["action_seconds"]["reshoot"],"3003/1000")
        with (output/"assignments.csv").open(encoding="utf-8-sig",newline="") as csv_source:
            self.assertEqual([r["id"] for r in csv.DictReader(csv_source)],["P0","P1"])
        self.reject(remake,self.output("no-source"),rhythm=p,source=self.source)
        self.reject(remake,self.output("no-export"),rhythm=p,brief=self.folder/"proposed.json",assemble=True)
        form["shots"][1].update(action="keep")
        self.reject(remake,self.output("no-keep"),rhythm=p,brief=self.doc("reuse.json",form))

    def test_confirm_boundary_list_and_respect_matching_rights(self):
        self.reject(remake,self.output("unchecked"),source=self.source,cuts=[24,48],rights="owned")
        self.reject(remake,self.output("different"),table=self.sheet,rights="licensed-for-edit")
        self.reject(remake,self.output("mixed"),table=self.sheet,cuts=[24,48],confirmed=True)
        doc=remake(self.output("start"),source=self.source,cuts=[24,48],rights="owned",confirmed=True)
        self.assertEqual(doc["status"],"needs-brief")
        self.assertEqual(len(doc["durations"]),3)
