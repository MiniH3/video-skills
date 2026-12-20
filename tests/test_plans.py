"""Receipt binding, permissions, protected spans and plans with independent local assets."""
from __future__ import annotations
import shutil

from support import MediaCase, rewritten
from vkit.core import read_doc
from vkit.plan import (build_plan, check_plan, check_binding, ref_entries, ensure_match,
                       ensure_edit_source, resolve_range)
from vkit.shots import sheet
from vkit.edit import preview

class Plans(MediaCase):
    def replacement_plan(self, **options):
        params=dict(action="replace",purpose="retake",rights="owned",start=24,end=48,
                    candidate=self.replacement,candidate_rights="licensed-for-edit",
                    locks=["Keep both neighboring shots"],change="Fix seal")
        return build_plan(self.original,**{**params,**options})

    def refs(self):
        shutil.copyfile(self.take,self.folder/"look.mkv")
        return {"schema":"vs/references-1","items":[dict(id="color",file="look.mkv",rights="owned",
                 use=["Hue"],exclude=["Sound"],start=0,end=8)]}

    def test_limits_of_legal_editorial_range(self):
        plan=self.replacement_plan()
        self.assertEqual(plan["protected"],[[0,24],[48,72]])
        self.assertEqual(plan["time_in"],"1/1")
        self.assertEqual(plan["duration"],"1/1")
        self.assertEqual(plan["sound"],"source-only")
        self.assertEqual(plan["candidate"]["end"],24)
        self.assertEqual(self.replacement_plan(start=0,end=24,purpose="hook")["protected"],[[24,72]])
        self.assertEqual(self.replacement_plan(start=48,end=72,purpose="generic")["protected"],[[0,48]])
        for left,right,mode in [(0,24,"retake"),(48,72,"retake"),(24,48,"hook"),(3,1,"generic")]:
            self.reject(self.replacement_plan,start=left,end=right,purpose=mode)

    def test_confirm_duration_and_trimming(self):
        for val in (None,-1,49):
            self.reject(self.replacement_plan,candidate=self.original,candidate_in=val)
        rec=self.replacement_plan(candidate=self.original,candidate_in=0)
        self.assertEqual(rec["candidate"]["start"],0)
        self.reject(self.replacement_plan,candidate_in=1)
        self.reject(self.replacement_plan,end=47)

    def test_require_use_and_protected_details(self):
        for modified in ({"rights":"reference-only"},{"rights":"unknown"},{"candidate_rights":None},
                         {"candidate_rights":"reference-only"},{"change":"\t"},{"locks":[]},
                         {"locks":["Keep"," Keep "]},{"action":"keep"}):
            self.reject(self.replacement_plan,**modified)

    def test_reseal_does_not_authorize_contradictory_fields(self):
        plan=self.replacement_plan()
        for change in ({"duration":"4/3"},{"time_in":"0/1"},{"start":23},{"end":50},
                       {"protected":[[1,24],[48,72]]},{"sound":"take-only"},{"shot":"other"},
                       {"rights":"unknown"},{"action":"missing"},{"extra":"wrong"}):
            self.reject(check_plan,rewritten(plan,**change))
        c={**plan["candidate"],"end":22}
        self.reject(check_plan,rewritten(plan,candidate=c))

    def test_wrong_sheet_or_missing_binding(self):
        table=sheet(self.original,[24,48],confirmed=True,rights="owned")
        row=table["shots"][1]
        plan=self.replacement_plan(table=table,shot=row["id"],start=None,end=None)
        check_binding(plan,self.original,table)
        self.reject(check_binding,plan,self.original,None)
        self.reject(check_binding,plan,self.original,rewritten(table,rights="reference-only"))
        changed=sheet(self.original,[23,48],confirmed=True,rights="owned",previous=table)
        self.reject(check_binding,plan,self.original,changed)
        self.reject(check_binding,plan,self.replacement,table)
        self.reject(check_binding,self.replacement_plan(),self.original,table)
        self.reject(resolve_range,self.original,24,48,table,row["id"])
        self.reject(resolve_range,self.original,None,None,rewritten(table,confirmed_cuts=False),row["id"])

    def test_media_conform_disallowed_states(self):
        invalid=[{"cadence":"vfr"},{"video_streams":2},{"other_tracks":["subtitle"]},{"cover_art":1},
                 {"rotation":90},{"sar":"8:9"},{"field_order":"tt"},{"pixel_format":"yuv420p10le"},
                 {"color":{**self.original["color"],"color_transfer":"smpte2084"}},
                 {"start":"1/48000"},{"height":71},{"width":55},{"audio":self.original["audio"]*2}]
        for diff in invalid:
            self.reject(ensure_edit_source,{**self.original,**diff})
        first=self.original["audio"][0]
        for diff in ({"start":"1/20"},{"channels":6},{"sample_rate":0}):
            self.reject(ensure_edit_source,{**self.original,"audio":[{**first,**diff}]})
        for diff in ({"width":1440},{"fps":"25/1"},{"color":{**self.original["color"],"color_space":"bt2020nc"}}):
            self.reject(ensure_match,self.original,{**self.replacement,**diff})

    def test_probe_reference_intervals_and_do_not_persist_paths(self):
        data=self.refs()
        ref=ref_entries(self.doc("refs.json",data))[0]
        self.assertEqual(ref["duration"],"1/3")
        self.assertEqual((ref["start"],ref["end"]),(0,8))
        self.assertNotIn("file",ref)
        self.assertEqual(self.replacement_plan(refs=[ref])["references"],[ref])

    def test_duplicate_and_conflicting_reference_ids(self):
        data=self.refs()
        first=data["items"][0]
        for i,bad in enumerate((dict(exclude=["Hue"]),dict(use=[]),dict(start=9),dict(end=25),
                                dict(file="../look.mkv"),dict(file="https://example.invalid/ref"))):
            wrong={"schema":data["schema"],"items":[{**first,**bad}]}
            self.reject(ref_entries,self.doc(f"bad{i}.json",wrong))
        data["items"].append({**first,"id":"different"})
        self.reject(ref_entries,self.doc("duplicate.json",data))

    def test_lost_references_stop_preview(self):
        refs=self.doc("ref.json",self.refs())
        plan=self.replacement_plan(refs=ref_entries(refs))
        self.reject(preview,self.source,self.take,plan,self.output())

    def test_cli_recheck_reference_before_preview(self):
        data=self.refs()
        r=self.doc("ref.json",data)
        plan=self.replacement_plan(refs=ref_entries(r))
        p=self.doc("plan.json",plan)
        inputs=(self.source,self.take,"--plan",p,"--references")
        data["items"][0]["use"]=["New angle"]
        self.cli("preview",*inputs,self.doc("other.json",data),deny=True,output="different-use")
        self.cli("preview",*inputs,r,output="ready")
        self.assertEqual(read_doc(self.folder/"ready/preview.json")["plan"],plan["digest"])
        shutil.copyfile(self.source,self.folder/"look.mkv")
        self.cli("preview",*inputs,r,output="changed-bytes",deny=True)
