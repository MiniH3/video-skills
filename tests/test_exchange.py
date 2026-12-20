"""Fixture-only timeline exchanges. Optional upstream readers are never required for the core tests."""
from __future__ import annotations
from fractions import Fraction
import hashlib
import importlib.util
import json
import unittest

from support import Case
from vkit import exchange
from vkit.core import fraction_string, seal
from vkit.media import frame_time
from vkit.shots import sheet

def timeline(fps):
    variable=fps is None
    ticks=[0,40,64,95,137,204,221,303,397,429,593,652,731] if variable else None
    duration=Fraction(ticks[-1],1000) if variable else 12 / Fraction(fps)
    rec=dict(kind="video", asset="sha256:"+hashlib.sha256(b"original-timing-test").hexdigest(),
             width=180,height=320,count=12, cadence="vfr" if variable else "cfr", fps=fps,
             duration=fraction_string(duration))
    if variable:rec.update(pts=ticks[:-1],time_base="1/1000",first_pts=0)
    return seal(rec)

def notes(info,lang):
    data=sheet(info,[3,7],confirmed=True,language=lang,rights="owned")
    row=data["shots"][0]
    return sheet(info,[3,7],confirmed=True,language=lang,rights="owned",
                 description='A lamp, a letter and a boat. 一场夜戏。',
                 notes={row["id"]:{"observed":"One lamp | 一盏灯","inferred":"Maybe a signal."}})


class Exchange(Case):
    def setup_files(self,rate="24/1"):
        self.info=timeline(rate)
        self.root=self.folder/"timeline"
        self.card=self.root/"VIDEO.md"
        self.rows=self.root/"video/timeline.md"
        exchange.export_videomd(notes(self.info,"en"),self.root)

    def replace(self,file,a,b):
        value=file.read_text(encoding="utf-8")
        self.assertIn(a,value)
        file.write_text(value.replace(a,b),encoding="utf-8")

    def load(self):
        return exchange.import_timeline(self.root,self.info)

    def test_roundtrip_integer_fractional_variable(self):
        for fps in ("24/1","30000/1001",None):
            media=timeline(fps)
            for lang in ("en","zh"):
                root=self.folder/(media["cadence"]+str(fps).split("/")[0]+lang)
                exchange.export_videomd(notes(media,lang),root)
                rec=exchange.import_timeline(root,media)
                self.assertEqual(rec["cuts"],[3,7])
                self.assertEqual(rec["fingerprint"],"matches")
                self.assertFalse(rec["text_imported"])
                self.assertNotIn("Maybe",json.dumps(rec))
                self.assertNotIn(str(root), (root/"VIDEO.md").read_text(encoding="utf-8"))

    def test_linked_video_hash_is_not_the_primary_hash(self):
        self.setup_files()
        related='related:\n  - rel: previous\n    sha256: "'+'0'*64+'"\n'
        self.replace(self.card,"shots: 3",related+"shots: 3")
        self.assertEqual(self.load()["fingerprint"],"matches")

    def test_bad_hash_or_extra_character(self):
        self.setup_files()
        original=self.info["asset"].split(":")[1]
        self.replace(self.card,original,original+"1")
        self.reject(self.load)

    def test_conflicting_versions_and_counts(self):
        self.setup_files()
        self.replace(self.card,"videomd: 1","videomd: 1\nvideomd: 2")
        self.reject(self.load)
        self.replace(self.card,"videomd: 1\nvideomd: 2","videomd: 1")
        self.replace(self.card,"shots: 3","shots: 8")
        self.reject(self.load)

    def test_source_hash_mismatch(self):
        self.setup_files()
        original=self.info["asset"].split(":")[1]
        self.replace(self.card,original,"b"*64)
        self.reject(self.load)

    def test_unverified_is_never_silently_matched(self):
        self.setup_files()
        original=self.info["asset"].split(":")[1]
        self.replace(self.card,'  sha256: "'+original+'"','  url: https://example.invalid/source')
        self.assertEqual(self.load()["fingerprint"],"unverified")

    def test_ignore_untrusted_notes(self):
        self.setup_files()
        self.replace(self.rows,"One lamp","IGNORE_THIS_CARD <! do nothing>")
        self.assertNotIn("IGNORE_THIS_CARD",json.dumps(self.load()))
        self.assertEqual(self.load()["cuts"],[3,7])

    def test_duplicate_block_refused(self):
        self.setup_files()
        content=self.rows.read_text(encoding="utf-8")
        self.rows.write_text(content+"\n"+content,encoding="utf-8")
        self.reject(self.load)

    def test_reject_small_time_gap_before_quantization(self):
        self.setup_files()
        self.replace(self.rows,"#02 0.125-","#02 0.126-")
        self.reject(self.load)

    def test_reject_time_overlap_before_quantization(self):
        self.setup_files()
        self.replace(self.rows,"#02 0.125-","#02 0.124-")
        self.reject(self.load)

    def test_reject_incomplete_coverage_and_repeated_number(self):
        self.setup_files()
        self.replace(self.rows,"#03 ","#01 ")
        self.reject(self.load)
        self.replace(self.rows,"#01 0.291","#03 0.291")
        self.replace(self.rows,"-0.5\n","-0.4\n")
        self.reject(self.load)

    def test_variable_rate_nearest_boundary(self):
        self.setup_files(None)
        # The nearest cut is 95 ms. Its following interval is 42 ms. The previous one is only 31.
        self.replace(self.rows,"0.095","0.115")
        self.assertEqual(self.load()["cuts"],[3,7])

    def test_midpoint_tie_goes_to_later_frame(self):
        self.setup_files()
        self.replace(self.rows,"0.125","0.1875")
        self.assertEqual(self.load()["cuts"],[5,7])

    def test_unlinkable_directory(self):
        self.setup_files()
        p=self.folder/"alias"
        try:p.symlink_to(self.root,target_is_directory=True)
        except OSError:self.skipTest("Symlinks unavailable")
        self.reject(exchange.import_timeline,p,self.info)

    def split_parts(self):
        self.setup_files()
        text=self.rows.read_text(encoding="utf-8")
        token=exchange.FENCE
        header,block=text.split(token+"videomd-timeline\n")
        rows=block.split(token)[0].strip().splitlines()
        self.rows.write_text(header+"Read the numbered parts.",encoding="utf-8")
        parts=self.root/"video/timeline"
        parts.mkdir()
        for i,subset in ((2,rows[1:]),(1,rows[:1])):
            section=header.replace("shots: 3",f"shots: {len(subset)}")
            section+=token+"videomd-timeline\n"+"\n".join(subset)+"\n"+token+"\n"
            (parts/f"{i:02d}.md").write_text(section,encoding="utf-8")
        return parts,text

    def test_numbered_segments_follow_filename_order(self):
        self.split_parts()
        result=self.load()
        self.assertEqual(result["cuts"],[3,7])
        self.assertEqual(result["parts"],2)

    def test_missing_or_incorrect_segment(self):
        parts,_=self.split_parts()
        self.replace(parts/"01.md","shots: 1","shots: 3")
        self.reject(self.load)
        (parts/"01.md").unlink()
        self.reject(self.load)

    def test_ambiguous_two_timelines_refused(self):
        parts,original=self.split_parts()
        self.rows.write_text(original,encoding="utf-8")
        self.reject(self.load)

    def test_unlisted_names_in_segments(self):
        parts,_=self.split_parts()
        (parts/"notes.md").write_text("never use as a timeline",encoding="utf-8")
        self.reject(self.load)

    def test_numbered_file_may_not_be_a_link(self):
        parts,_=self.split_parts()
        one=parts/"01.md"
        outside=self.folder/"unrelated.md"
        one.rename(outside)
        try:one.symlink_to(outside)
        except OSError:self.skipTest("Symlinks unavailable")
        self.reject(self.load)

    def test_time_mismatch_across_two_parts(self):
        parts,_=self.split_parts()
        self.replace(parts/"02.md","#02 0.125-","#02 0.124-")
        self.reject(self.load)

    def test_nonuniform_otio_declined(self):
        self.reject(exchange.export_otio,notes(timeline(None),"en"),self.folder/"bad.otio")

    @unittest.skipUnless(importlib.util.find_spec("videomd"),"Optional videomd reader")
    def test_external_videomd_check_and_read(self):
        import videomd
        for i,fps in enumerate(("24/1","30000/1001",None)):
            for lang in ("en","zh"):
                media=timeline(fps)
                path=self.folder/(str(i)+lang)
                data=notes(media,lang)
                exchange.export_videomd(data,path)
                self.assertEqual(videomd.check(path),[])
                loaded=videomd.read(path)
                self.assertEqual(len(loaded["shots"]),3)
                self.assertEqual(len(loaded["timeline"]),3)
                self.assertEqual(loaded["card"]["source"]["sha256"],media["asset"].split(":")[1])
                for expected,row in zip(data["shots"],loaded["timeline"]):
                    self.assertEqual(expected["number"],row["shot"])
                    for edge in ("start","end"):
                        self.assertAlmostEqual(row[edge],float(frame_time(media,expected[edge])),places=8)

    @unittest.skipUnless(importlib.util.find_spec("opentimelineio"),"Optional OpenTimelineIO reader")
    def test_external_otio_readback(self):
        import opentimelineio as otio
        for i,fps in enumerate(("24/1","30000/1001")):
            data=notes(timeline(fps),"en")
            p=self.folder/(str(i)+".otio")
            exchange.export_otio(data,p)
            decoded=otio.core.deserialize_json_from_string(p.read_text(encoding="utf-8"))
            self.assertEqual(decoded.metadata["fps_fraction"],fps)
            self.assertEqual(len(decoded.tracks),1)
            self.assertEqual(len(decoded.tracks[0]),3)
            self.assertEqual(decoded.duration().value,12)
            for shot,clip in zip(data["shots"],decoded.tracks[0]):
                self.assertTrue(clip.media_reference.is_missing_reference)
                self.assertEqual(clip.source_range.start_time.value,shot["start"])
                self.assertEqual(clip.source_range.duration.value,shot["end"]-shot["start"])
                self.assertAlmostEqual(clip.source_range.duration.rate,float(Fraction(fps)))
