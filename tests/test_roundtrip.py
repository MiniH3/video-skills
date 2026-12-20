"""Lossless masters should survive a second revision with an unchanged sound clock."""
from __future__ import annotations

from fractions import Fraction
import subprocess

from support import MediaCase,read_doc
from vkit.core import file_id
from vkit.edit import preview,sound_check
from vkit.media import inspect_media,probe
from vkit.plan import build_plan


class SoundOnRevision(MediaCase):
    def encode(self,name,hz,channels):
        source=self.folder/name
        subprocess.run(["ffmpeg","-v","error","-nostdin","-n","-i",str(self.source),
                        "-c:v","libx264","-preset","fast","-threads","1","-crf","10",
                        "-movflags","write_colr","-color_range","tv",
                        "-c:a","aac","-af","asettb=1/sr,asetpts=N",
                        "-ar",str(hz),"-ac",str(channels),str(source)],check=True)
        return source

    def edit(self,source,candidate,name):
        m=inspect_media(source)
        replacement=inspect_media(candidate)
        plan=build_plan(m,action="replace",purpose="retake",rights="owned",start=24,end=48,
                        candidate=replacement,candidate_rights="owned",
                        candidate_in=24 if replacement["count"]==72 else None,
                        locks=["Keep the sound and neighbors"],change="Revise insert")
        d=self.output(name)
        preview(source,candidate,plan,d)
        self.assertEqual(read_doc(d/"comparison.json")["technical"],"pass")
        return d/"master.mkv"

    def refresh(self,hz,channels):
        source=self.encode("test.mp4",hz,channels)
        original=sound_check(source,inspect_media(source))
        self.assertEqual(original["samples_per_channel"],hz*3)
        first=self.edit(source,self.take,"blue")
        reverse=self.edit(first,source,"recover")
        second=self.edit(reverse,self.take,"blue-again")
        clocks=[]
        for path in (first,reverse,second):
            now=sound_check(path,inspect_media(path))
            self.assertEqual(now["sha256_pcm_s32le"],original["sha256_pcm_s32le"])
            self.assertEqual(now["samples_per_channel"],hz*3)
            self.assertEqual(now["channels"],channels)
            self.assertLessEqual(Fraction(now["largest_timestamp_delta"]),Fraction(1,1000))
            packets=probe(path,"packet=pts,duration",("-select_streams","a:0","-show_packets"))
            clocks.append([(part["pts"],part["duration"]) for part in packets["packets"]])
        self.assertEqual(clocks[0],clocks[1])
        self.assertEqual(clocks[0],clocks[2])
        self.assertEqual(file_id(first),file_id(second))

    def test_stereo_48k_revisions(self):
        self.refresh(48000,2)

    def test_mono_44100_revisions(self):
        self.refresh(44100,1)
