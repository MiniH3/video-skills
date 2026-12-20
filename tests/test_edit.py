"""Verify pickup briefs, caption identity, replay files and exact handoff boundaries."""
from __future__ import annotations
from fractions import Fraction
import shutil

from support import MediaCase, read_doc
from vkit.core import file_id
from vkit.edit import record_review
from vkit.scenes import copy_srt, swap
from vkit.shots import sheet


CUES = ("1\r\n00:00:00,000 --> 00:00:01,000\r\n前一镜\r\n\r\n"
        "2\r\n00:00:01,000 --> 00:00:02,250\r\nCheck the seal.\r\nA second line.\r\n")


class CutDelivery(MediaCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.srt=cls.media_dir/"ad.srt"
        cls.srt.write_bytes(CUES.encode("utf-8-sig"))
        cls.options=dict(purpose="retake",rights="owned",start=24,end=48,
                         locks=["Keep background and timings"],change="Fix the seal")
        cls.sample=cls.media_dir/"cut"
        cls.sample.mkdir()
        cls.review=swap(cls.source,cls.sample,candidate=cls.take,candidate_rights="owned",
                        captions=cls.srt,**cls.options)

    def test_cues_stay_byte_exact(self):
        c=read_doc(self.sample/"captions.json")
        self.assertEqual(c["cues"],2)
        self.assertEqual(c["asset"],file_id(self.srt))
        self.assertEqual((self.sample/"source.srt").read_bytes(),self.srt.read_bytes())
        self.assertTrue(c["copied_without_retiming"])

    def test_reject_corrupt_or_out_of_bounds_subtitles(self):
        for i,body in enumerate((
            b"", b"\xff", b"binary\x00value",
            CUES.replace("00:00:02,250","00:00:03,001").encode(),
            CUES.replace("00:00:01,000 -->","00:00:00,999 -->").encode(),
            CUES.replace("00:00:02,250","00:00:01,000").encode(),
            CUES.replace("00:00:00,000","00:61:00,000").encode(),
            CUES.replace("\r\n\r\n","\r\n").encode(),
            CUES.replace("前一镜","未\x00读").encode(),
            CUES.replace("前一镜","\t").encode(),
            CUES.replace("2\r\n00:00:01","x\r\n00:00:01").encode(),
        )):
            with self.subTest(i=i):
                p=self.folder/"sample.srt"
                p.write_bytes(body)
                out=self.output(str(i))
                self.reject(copy_srt,p,out,Fraction(3))
                self.assertFalse((out/"source.srt").exists())

    def test_millisecond_limit_considers_rational_end(self):
        p=self.folder/"time.srt"
        p.write_text("1\n00:00:00,000 --> 00:00:01,001\nHello\n",encoding="utf-8")
        c=copy_srt(p,self.output("good"),Fraction(1001,1000))
        self.assertEqual(c["cues"],1)
        self.reject(copy_srt,p,self.output("bad"),Fraction(1))

    def test_pickup_only_has_join_context_and_no_job(self):
        d=self.output()
        note=swap(self.source,d,**self.options)
        self.assertFalse(note["submitted"])
        self.assertEqual(note["frames"],24)
        self.assertEqual(note["plan"],read_doc(d/"plan.json")["digest"])
        self.assertEqual(read_doc(d/"plan.json")["action"],"reshoot")
        self.assertFalse((d/"master.mkv").exists())
        points={x["frame"] for x in read_doc(d/"context/frames.json")["items"]}
        self.assertTrue({23,24,47,48}<=points)

    def test_pickup_still_needs_a_specific_change_and_lock(self):
        for i,bad in enumerate((dict(change="  "),dict(locks=[]),dict(rights="reference-only"),
                                dict(cta_start=50),dict(candidate_in=2),dict(candidate_rights="owned"))):
            self.reject(swap,self.source,self.output(str(i)),**{**self.options,**bad})

    def test_cta_cannot_touch_the_replaced_frames(self):
        o={**self.options,"purpose":"hook","start":None,"end":24}
        note=swap(self.source,self.output("legal"),cta_start=24,**o)
        self.assertIn("cta",note["notes"])
        for i in (0,23,72,74):
            self.reject(swap,self.source,self.output(str(i)),cta_start=i,**o)

    def test_reject_permission_escalation_via_explicit_sheet(self):
        table=sheet(self.original,[24,48],confirmed=True,rights="reference-only")
        self.reject(swap,self.source,self.output(),**{**self.options,"table":table,"start":None,
                    "end":None,"shot":table["shots"][1]["id"]})

    def test_replacement_review_covers_subtitles_and_players(self):
        receipt=record_review(self.sample/"comparison.json",self.sample/"decision.json",self.output())
        self.assertTrue(receipt["captions_verified"])
        self.assertEqual(receipt["playback_files_verified"],2)
        self.assertTrue(receipt["local_master_verified"])
        self.assertEqual(receipt["quality"],"pending")
        self.assertFalse(receipt["publication_authorized"])

    def test_subtitle_or_playback_change_invalidates_review(self):
        for i,name in enumerate(("source.srt","before.mp4","after.mp4","master.mkv")):
            with self.subTest(file=name):
                d=self.folder/f"edit{i}"
                shutil.copytree(self.sample,d)
                (d/name).write_bytes(b"replacement")
                self.reject(record_review,d/"comparison.json",d/"decision.json",self.output(str(i)))

    def test_skill_can_verify_its_own_decision(self):
        self.cli("shot-retake","--review",self.sample/"comparison.json",
                 "--decision",self.sample/"decision.json")
        receipt=read_doc(self.folder/"result/receipt.json")
        self.assertTrue(receipt["local_master_verified"])
        self.assertTrue(receipt["captions_verified"])

    def test_caption_word_change_binds_a_different_decision(self):
        p=self.folder/"revision.srt"
        p.write_bytes(CUES.replace("seal","mark").encode("utf-8-sig"))
        revision=self.output("revision")
        value=swap(self.source,revision,candidate=self.take,candidate_rights="owned",
                   captions=p,**self.options)
        self.assertEqual(value["master"],self.review["master"])
        self.assertNotEqual(value["comparison"],self.review["comparison"])
        self.reject(record_review,revision/"comparison.json",self.sample/"decision.json",self.output())

    def test_unsupported_subtitle_leaves_no_partial_package(self):
        p=self.folder/"captions.srt"
        p.write_bytes(b"\xff")
        self.cli("shot-retake",self.source,"--start",24,"--end",48,"--captions",p,
                 "--change","Fix seal","--lock","Sound","--rights","owned",deny=True)
