"""Keep requested frame evidence when a reviewer wants a neighboring still."""
from __future__ import annotations
from copy import deepcopy
from fractions import Fraction
import shutil

import fixtures
from support import MediaCase,read_doc,rewritten
from vkit.core import file_id
from vkit.media import inspect_media
from vkit.neighbors import nearby,confirm,intervals
from vkit.shots import sheet


class SameShot(MediaCase):
    def setUp(self):
        super().setUp()
        self.table=sheet(self.original,[24,48],confirmed=True,rights="reference-only")

    def draft(self):
        self.study=self.output("study")
        self.rec=nearby(self.source,self.original,self.study,self.table,[23,24],3,width=92)
        self.form=read_doc(self.study/"choices.json")
        self.form["choices"][0].update(selected=20,reason="Sharper edge, same action")
        self.row=self.study/"study.json"

    def test_never_cross_cut_and_merge_duplicates(self):
        requests=[71,47,0,24,47,23]
        group=intervals(self.table,self.original,requests,4)
        self.assertEqual([(r["frames"][0],r["frames"][-1]) for r in group],
                         [(0,4),(19,23),(24,28),(43,47),(67,71)])
        only=sheet(self.original,[28,29],confirmed=True,rights="owned")
        single=intervals(only,self.original,[28],10)
        self.assertEqual(single[0]["frames"],[28])

    def test_confirm_boundaries_first(self):
        for i in (0,-1,13,True,2.4):self.reject(intervals,self.table,self.original,[6],i)
        for positions in ([],[72],[-1],[3,True]):self.reject(intervals,self.table,self.original,positions,2)
        self.reject(intervals,rewritten(self.table,confirmed_cuts=False),self.original,[4],1)

    def test_reextract_from_original_at_full_size(self):
        self.draft()
        result=confirm(self.source,self.original,self.output(),self.table,self.row,self.doc("save.json",self.form))
        self.assertEqual(result["rights"],"reference-only")
        self.assertFalse(result["changed_cuts"])
        self.assertEqual(result["mapping"][0]["offset"],-3)
        self.assertEqual(result["mapping"][0]["requested_time"],"23/24")
        self.assertEqual(result["mapping"][0]["selected_time"],"5/6")
        evidence=read_doc(self.folder/"output/frames/frames.json")
        self.assertEqual([r["frame"] for r in evidence["items"]],[20,23,24])
        self.assertIsNone(evidence["requested_max_width"])
        for r in evidence["items"]:
            self.assertEqual(file_id(self.folder/"output/frames"/r["path"]),r["asset"])

    def test_outside_or_unexplained_pick_never_replaces_a_requested_frame(self):
        self.draft()
        for i,diff in enumerate((dict(requested=22),dict(selected=24),dict(selected=19),dict(selected=False),
                                 dict(reason="  "),dict(file="elsewhere.png"),dict(reason="x"*601))):
            form=deepcopy(self.form)
            form["choices"][0].update(**diff)
            self.reject(confirm,self.source,self.original,self.output(str(i)),self.table,self.row,
                        self.doc(f"{i}.json",form))
        for i,form in enumerate(({**self.form,"choices":[]},
                                 {**self.form,"basis":self.table["digest"]},
                                 {**self.form,"choices":list(reversed(self.form["choices"]))})):
            self.reject(confirm,self.source,self.original,self.output("bad"+str(i)),self.table,self.row,
                        self.doc(f"more{i}.json",form))

    def test_source_sheet_and_pictures_are_bound(self):
        self.draft()
        pick=self.doc("picked.json",self.form)
        for i,source in enumerate((rewritten(self.table,rights="owned"),
                    sheet(self.original,[23,48],rights="reference-only",confirmed=True,previous=self.table))):
            self.reject(confirm,self.source,self.original,self.output(str(i)),source,self.row,pick)
        self.reject(confirm,self.take,self.replacement,self.output("other"),self.table,self.row,pick)
        frame=self.study/"frames/frame-0000020.png"
        shutil.copyfile(self.study/"frames/frame-0000021.png",frame)
        self.reject(confirm,self.source,self.original,self.output("switched"),self.table,self.row,pick)

    def test_vfr_uses_recorded_times(self):
        clip=self.folder/"vfr.mkv"
        fixtures.make(clip,fixtures.DIAGNOSTICS["hard"],audio=False,clock="vfr")
        m=inspect_media(clip)
        table=sheet(m,[24,48],confirmed=True,rights="owned")
        d=self.output("version")
        nearby(clip,m,d,table,[29],2)
        form=read_doc(d/"choices.json")
        form["choices"][0].update(selected=30,reason="Gesture")
        result=confirm(clip,m,self.output(),table,d/"study.json",self.doc("picked.json",form))
        r=result["mapping"][0]
        self.assertEqual(Fraction(r["selected_time"])-Fraction(r["requested_time"]),Fraction(7,100))

    def test_tool_and_skill_produce_the_same_frame_study(self):
        p=self.doc("sheet.json",self.table)
        args=[self.source,"--indices","23,47","--seconds","1","--sheet",p,"--neighbors",2]
        a=self.cli("frames",*args,output="one")
        b=self.cli("video-breakdown","frames",*args,output="two")
        self.assertEqual(a["digest"],b["digest"])
        self.cli("frames",self.source,"--indices","1","--neighbors",1,deny=True,output="no-sheet")
        self.cli("frames",self.source,"--study",self.folder/"one/study.json","--sheet",p,
                 "--choices",self.folder/"one/choices.json","--indices","23",deny=True,output="mixed")
