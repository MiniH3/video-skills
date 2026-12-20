"""Disambiguate human choices, technical protection, media identity and presentation copies."""
from __future__ import annotations
import shutil
import subprocess

from support import MediaCase, read_doc, rewritten
from vkit.edit import check_decision, compare, decision_form, preview, prove_edit
from vkit.media import inspect_media
from vkit.plan import build_plan


class Reviews(MediaCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.plan=build_plan(cls.original,action="replace",purpose="retake",start=24,end=48,
                             candidate=cls.replacement,candidate_rights="owned",rights="owned",
                             change="Use the blue shot", locks=["Opening","Closing","Sound"])
        cls.package=cls.media_dir/"good"
        cls.package.mkdir()
        preview(cls.source,cls.take,cls.plan,cls.package)
        cls.master=cls.package/"master.mkv"
        cls.outmeta=inspect_media(cls.master)
        cls.card=read_doc(cls.package/"comparison.json")
        cls.decision={**decision_form(cls.card["digest"]),"quality":"usable","use":"selected",
                      "reason":"Test decision on an original fixture.",
                      "checklist":{k:"pass" for k in cls.card["checklist"]}}

    def test_master_picture_audio_scope(self):
        p=self.card["proof"]
        self.assertEqual(p["changed_ranges"],[[24,48]])
        self.assertEqual(p["protected_equal"],48)
        self.assertTrue(p["same_audio"])
        self.assertTrue(p["target_matches_candidate"])
        self.assertEqual(p["source_audio"]["samples_per_channel"],144000)
        self.assertTrue((self.package/"index.html").is_file())
        self.assertEqual(read_doc(self.package/"preview.json")["visual_review"],"pending")

    def test_human_quality_is_distinct_from_adoption(self):
        for usage in ("discarded","undecided","selected"):
            d={**self.decision,"use":usage}
            self.assertEqual(check_decision(d,self.card)["use"],usage)
        for changes in ({"reason":" "},{"use":"other"},{"comparison":"x"},
                        {"quality":"pending"},{"quality":"reject"},{"checklist":{}},
                        {"checklist":{**self.decision["checklist"],"dialogue":"fail"}},
                        {"checklist":{**self.decision["checklist"],"unknown":"pass"}}):
            self.reject(check_decision,{**self.decision,**changes},self.card)
        self.assertEqual(check_decision({**self.decision,"quality":"reject","use":"discarded",
                   "reason":"Re-shoot the outgoing action."},self.card)["quality"],"reject")

    def test_outside_edit_is_rejected(self):
        bad=compare(self.source,self.master,self.output(),purpose="retake",start=25,end=47)
        self.assertEqual(bad["technical"],"reject")
        self.assertEqual(bad["proof"]["outside_edits"],[[24,25],[47,48]])
        self.reject(check_decision,{**self.decision,"comparison":bad["digest"]},bad)

    def test_wrong_take_and_unchanged_frames(self):
        same=prove_edit(self.source,self.original,self.source,self.original,24,48,
                        take=(self.take,self.replacement))
        self.assertIn("candidate_mismatch",same["issues"])
        self.assertIn("no_visible_edit",same["issues"])
        self.assertEqual(same["technical"],"reject")

    def test_stripped_sound_is_detected(self):
        silent=self.folder/"silent.mkv"
        subprocess.run(["ffmpeg","-v","error","-n","-i",self.master,"-map","0:v","-c","copy",silent],
                       check=True,capture_output=True,timeout=30)
        proof=prove_edit(self.source,self.original,silent,inspect_media(silent),24,48)
        self.assertEqual(proof["issues"],["audio_changed"])
        self.assertFalse(proof["same_audio"])

    def test_review_with_both_media_and_all_artifacts(self):
        choice=self.doc("approval.json",self.decision)
        self.cli("compare",self.source,self.master,"--review",self.package/"comparison.json",
                 "--decision",choice,output="verified")
        obj=read_doc(self.folder/"verified/receipt.json")
        self.assertTrue(obj["supplied_media_pair_verified"])
        self.assertEqual(obj["picture_files_verified"],len(self.card["original_frames"])*2)
        self.assertFalse(obj["record_only"])
        self.assertFalse(obj["publication_authorized"])
        self.assertEqual(read_doc(self.folder/"verified/reviewed.json"),self.decision)

    def test_proxy_or_incomplete_pair_rejected(self):
        args=["--review",self.package/"comparison.json","--decision",self.doc("choice.json",self.decision)]
        self.cli("compare",self.source,self.package/"after.mp4",*args,output="proxy",deny=True)
        self.cli("compare",self.source,*args,output="absent",deny=True)

    def test_record_only_receipt_never_claims_media_verification(self):
        self.cli("compare","--review",self.doc("pair.json",self.card),
                 "--decision",self.doc("choice.json",self.decision))
        obj=read_doc(self.folder/"result/receipt.json")
        self.assertTrue(obj["record_only"])
        self.assertEqual(obj["picture_files_verified"],0)
        self.assertFalse(obj["supplied_media_pair_verified"])

    def test_replaced_review_board_picture(self):
        folder=self.folder/"card"
        shutil.copytree(self.package,folder)
        next((folder/"candidate").glob("*.png")).write_bytes(b"obsolete")
        self.cli("compare","--review",folder/"comparison.json",
                 "--decision",self.doc("choice.json",self.decision),deny=True)

    def test_conflicting_technical_claim_is_refused(self):
        for diff in ({"technical":"reject"},{"scope":[0,72]},{"checklist":[]},
                     {"proof":None},{"proof":{**self.card["proof"],"outside_edits":[[0,1]]}},
                     {"proof":{**self.card["proof"],"same_audio":False}}):
            other=rewritten(self.card,**diff)
            self.reject(check_decision,{**self.decision,"comparison":other["digest"]},other)

    def test_scope_specific_comparisons_have_real_protected_areas(self):
        for i,(purpose,a,b) in enumerate((("retake",0,24),("retake",24,72),("hook",24,48),
                                          ("hook",0,72),("hook",None,None))):
            self.reject(compare,self.source,self.master,self.output(str(i)),purpose=purpose,start=a,end=b)
