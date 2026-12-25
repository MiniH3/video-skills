"""Actual FFmpeg file variants, generated locally from original programmatic test clips."""
from __future__ import annotations
from fractions import Fraction
import shutil
import subprocess

import fixtures
from support import MediaCase
from vkit.core import file_id, read_doc, verify
from vkit.edit import sound_check
from vkit.media import (inspect_media, frame_time, frame_entry, frame_at, extract_frames,
                        source_options, summary, display_angle)
from vkit.plan import ensure_edit_source
from vkit.shots import sheet, check_table


class Decode(MediaCase):
    def encode(self, *args):
        # All fixture labels and inputs are chosen by this script.
        subprocess.run(["ffmpeg","-v","error","-nostdin","-n","-threads","2",*map(str,args)],
                       check=True,capture_output=True,timeout=30)

    def test_inspect_reference_clip(self):
        rec=self.original
        verify(rec,"vs/media-1")
        self.assertEqual((rec["start"],rec["fps"],rec["count"],rec["duration"]),("0/1","24/1",72,"3/1"))
        self.assertEqual(rec["audio"][0]["sample_rate"],48000)
        self.assertEqual(rec["audio"][0]["channels"],2)
        self.assertNotIn("pts",summary(rec))
        self.assertNotIn(str(self.source),str(rec))
        self.assertEqual(sound_check(self.source,rec)["samples_per_channel"],144000)

    def test_frame_addressing_from_seconds_and_indices(self):
        args=(self.source,"--indices","0,24,48,24","--seconds","1,2,2.999","--width","160")
        receipt=self.cli("frames",*args)
        other=self.cli("video-breakdown","frames",*args,output="other")
        self.assertEqual(receipt,other)
        self.assertEqual(receipt["files"],["frames/frames.json"])
        report=read_doc(self.folder/"result"/receipt["files"][0])
        self.assertEqual(report,read_doc(self.folder/"other"/other["files"][0]))
        self.assertEqual(report["digest"],receipt["digest"])
        verify(report,"vs/frames-1")
        self.assertEqual([i["frame"] for i in report["items"]],[0,24,48,71])
        for info in report["items"]:
            p=self.folder/"result/frames"/info["path"]
            self.assertEqual(info["asset"],file_id(p))
            self.assertEqual(inspect_media(p)["width"],160)

    def test_width_is_a_maximum_and_frames_are_distinct(self):
        items=extract_frames(self.source,self.original,[0,24,48],self.folder/"stills",width=1200)["items"]
        self.assertEqual(len({i["asset"] for i in items}),3)
        self.assertEqual(inspect_media(self.folder/"stills"/items[0]["path"])["width"],192)

    def test_one_frame_still_detection_and_literal_percent(self):
        p=self.folder/"image %03d.png"
        self.encode("-i",self.source,"-frames:v","1","-update","1",p)
        meta=inspect_media(p)
        self.assertEqual(meta["kind"],"image")
        self.assertEqual(meta["count"],1)
        self.assertIsNone(meta["duration"])
        self.reject(frame_at,meta,"0")
        self.reject(extract_frames,p,meta,[1],self.folder/"outside")

    def test_frame_output_parent_contains_percent_or_format_string(self):
        for key in ("100% done","take-%03d","f%o"):
            out=self.folder/key/"nested"
            r=extract_frames(self.source,self.original,[2,7],out)
            self.assertTrue(all((out/s["path"]).is_file() for s in r["items"]))

    def test_read_variable_timing_and_deny_automatic_edit(self):
        p=self.folder/"variable.mkv"
        fixtures.make(p,fixtures.DIAGNOSTICS["hard"],clock="vfr",audio=False)
        m=inspect_media(p)
        self.assertEqual(m["cadence"],"vfr")
        self.assertIsNone(m["fps"])
        self.assertTrue(m["warnings"])
        self.assertEqual(frame_time(m,24),Fraction(96,100))
        self.assertEqual(frame_time(m,25),Fraction(103,100))
        for idx in (0,1,23,24,25,71):
            self.assertEqual(frame_at(m,frame_time(m,idx)),idx)
        check_table(sheet(m,[24,48]),m)
        self.reject(ensure_edit_source,m)
        self.cli("video-breakdown",p,"--cuts","24,48","--rights","reference-only",output="vfr")
        self.assertEqual(read_doc(self.folder/"vfr/shots.json")["shots"][1]["time_in"], "24/25")

    def test_offset_normalizes_only_the_review_timeline(self):
        p=self.folder/"delayed.mkv"
        fixtures.make(p,fixtures.DIAGNOSTICS["hard"],clock="offset",audio=True)
        m=inspect_media(p)
        self.assertEqual(m["start"],"1/2")
        self.assertEqual(frame_time(m,0),0)
        self.assertEqual(frame_entry(m,0)["source_pts"],m["first_pts"])
        self.reject(ensure_edit_source,m)

    def test_rotation_applied_to_extracted_frame(self):
        p=self.folder/"upright.mp4"
        r=self.folder/"rotate.mp4"
        self.encode("-i",self.source,"-map","0:v:0","-an","-c:v","libx264","-threads","2",p)
        self.encode("-display_rotation:v:0","90","-i",p,"-map","0:v:0","-c:v","copy",r)
        m=inspect_media(r)
        self.assertIn(m["rotation"],(90,270))
        self.assertEqual((m["width"],m["height"]),(108,192))
        self.reject(ensure_edit_source,m)
        meta=extract_frames(r,m,[0],self.folder/"frames")["items"][0]
        still=inspect_media(self.folder/"frames"/meta["path"])
        self.assertEqual((still["width"],still["height"]),(m["width"],m["height"]))

    def test_reversed_or_oblique_camera_metadata_is_not_upright(self):
        p=self.folder/"base.mp4"
        self.encode("-i",self.source,"-map","0:v:0","-an","-c:v","libx264","-threads","2",p)
        for i,flags in enumerate([["-display_vflip:v:0"],["-display_hflip:v:0"],
                                  ["-display_rotation:v:0","45"]]):
            with self.subTest(flags=flags):
                r=self.folder/f"unsupported{i}.mp4"
                self.encode(*flags,"-i",p,"-map","0:v:0","-c:v","copy",r)
                self.reject(inspect_media,r)

    def test_rotated_references_half_and_negative_quarter_turns(self):
        p=self.folder/"base.mp4"
        self.encode("-i",self.source,"-map","0:v:0","-an","-c:v","libx264","-threads","2",p)
        for angle,dims in [(-90,(108,192)),(180,(192,108))]:
            with self.subTest(angle=angle):
                r=self.folder/f"rotated{angle}.mp4"
                self.encode("-display_rotation:v:0",str(angle),"-i",p,"-map","0:v:0","-c:v","copy",r)
                media=inspect_media(r)
                self.assertEqual((media["rotation"],media["width"],media["height"]),(angle%360,*dims))
                self.reject(ensure_edit_source,media)

    def test_display_matrices_cannot_change_or_contradict_reported_angle(self):
        def info(rows,angle=0):
            return dict(side_data_list=[dict(rotation=angle,displaymatrix=rows)])
        zero="0: 65536 0 0\n1: 0 65536 0\n2: 0 0 1073741824"
        left="0: 0 -65536 0\n1: 65536 0 0\n2: 8388608 0 1073741824"
        self.assertEqual(display_angle(info(left,90),[{},info(left,90)]),90)
        self.assertEqual(display_angle({},[info(zero),{},info(zero)]),0)
        self.assertEqual(display_angle({},[{},{}]),0)
        for rows in (None, "bad", "1: 0",left,zero.replace("1: 0","1: 1"),
                     zero.replace("2: 0","2: 8"),zero.replace("1073741824","1")):
            self.reject(display_angle,info(rows),[{}])
        self.reject(display_angle,info(zero),[{},info(left,90)])
        self.reject(display_angle,{},[{},info(left,90)])
        self.reject(display_angle,{},[info(left,90),info(zero)])
        self.reject(display_angle,dict(side_data_list=[{"side_data_type":"Display Matrix"}]),[{}])

    def test_audio_only_reference(self):
        p=self.folder/"score.wav"
        self.encode("-i",self.source,"-map","0:a:0","-c:a","pcm_s16le",p)
        obj=inspect_media(p)
        self.assertEqual(obj["kind"],"audio")
        self.assertEqual(obj["audio"][0]["channels"],2)
        self.reject(extract_frames,p,obj,[0],self.folder/"frames")

    def test_extra_track_choices_are_explicit(self):
        for i,(maps,key) in enumerate(((["0:v:0","0:a:0","0:a:0"],"audio"),
                                      (["0:v:0","0:v:0","0:a:0"],"video_streams"))):
            p=self.folder/f"multiple{i}.mkv"
            self.encode("-i",self.source,*[element for name in maps for element in ("-map",name)],"-c","copy",p)
            obj=inspect_media(p)
            self.assertEqual(len(obj[key]) if key=="audio" else obj[key],2)
            self.assertTrue(obj["warnings"])
            self.reject(ensure_edit_source,obj)

    def test_embedded_subtitle_is_not_silently_removed(self):
        sub=self.folder/"a.srt"
        sub.write_text("1\n00:00:00,000 --> 00:00:00,550\nOne\n\n",encoding="utf-8")
        p=self.folder/"captioned.mkv"
        self.encode("-i",self.source,"-i",sub,"-map","0","-map","1:0","-c","copy",p)
        meta=inspect_media(p)
        self.assertIn("subtitle",meta["other_tracks"])
        self.reject(ensure_edit_source,meta)

    def test_stale_asset_during_read(self):
        other=self.folder/"changed.mkv"
        shutil.copyfile(self.source,other)
        meta=inspect_media(other)
        shutil.copyfile(self.take,other)
        self.reject(extract_frames,other,meta,[3],self.folder/"denied")
        self.assertFalse((self.folder/"denied").exists())

    def test_local_demuxer_and_protocol_constraints(self):
        opts=source_options(self.source)
        self.assertEqual(opts[opts.index("-protocol_whitelist")+1],"file")
        self.assertFalse(set(opts[opts.index("-format_whitelist")+1].split(",")) &
                         {"hls","dash","concat","image2","sdp"})
        self.reject(source_options,"https://example.invalid/video.mp4")
        empty=self.folder/"empty.file"
        empty.touch()
        self.reject(source_options,empty)

    def test_no_media_or_invalid_indices_publish_nothing(self):
        text=self.folder/"not-a-video.mp4"
        text.write_text("invalid clip",encoding="utf-8")
        self.cli("inspect",text,output="wrong",deny=True)
        for i,flags in enumerate((["--indices","72"],["--seconds","-0.1"],["--seconds","3"],
                                  ["--indices","0","--width","1"],[])):
            self.cli("frames",self.source,*flags,deny=True,output=f"fail-{i}")
