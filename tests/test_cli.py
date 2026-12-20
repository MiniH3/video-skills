"""Entry discovery, local capability checks and reported failures, including empty PATH."""
from __future__ import annotations
import json
import os
import shutil
import subprocess
import sys
from unittest.mock import patch

from support import Case,ROOT
from vkit import __version__
from vkit.cli import SKILLS,TOOLS
from vkit.doctor import check

class Launch(Case):
    def run_local(self,script,*args,empty=False):
        env=dict(os.environ)
        if empty:env["PATH"]=""
        return subprocess.run([sys.executable,"-I","-B",str(script),*list(map(str,args))],cwd=self.folder,
            env=env,capture_output=True,text=True,stdin=subprocess.DEVNULL,timeout=26)

    def test_entrypoints_respond_to_help(self):
        self.assertEqual(len(SKILLS),7)
        self.assertEqual(len(TOOLS),9)
        for name in SKILLS:
            path=ROOT/"skills"/name/"scripts/run.py"
            helptext=self.run_local(path,"--help",empty=True)
            self.assertEqual(helptext.returncode,0)
            self.assertIn("--check",helptext.stdout)
            self.assertIn("--out",helptext.stdout)
            self.assertEqual(self.run_local(path,"--version",empty=True).stdout.strip(),__version__)
        for key in TOOLS:
            doc=self.run_local(ROOT/"tools/video.py",key,"--help",empty=True)
            self.assertEqual(doc.returncode,0)
            self.assertIn("--run" if key in ("submit", "status", "fetch") else "--out",doc.stdout)
        self.assertEqual(list(self.folder.iterdir()),[])

    def test_capability_report_without_installs_or_paths(self):
        for key in (None,*SKILLS):
            path=(ROOT/"skills"/key/"scripts/run.py" if key else ROOT/"tools/video.py")
            result=self.run_local(path,"--check","--language","zh",empty=True)
            self.assertEqual(result.returncode,0)
            doc=json.loads(result.stdout)
            self.assertEqual(doc["entry"],key or "video")
            self.assertEqual(doc["installs"],0)
            self.assertEqual(doc["service_calls"],0)
            self.assertEqual(doc["scope"],"presence-only")
            self.assertNotIn(str(ROOT),result.stdout)
            self.assertNotIn(str(self.folder),result.stdout)
            if key=="video-adaptation":self.assertTrue(doc["complete"])
            elif key in ("video-storyboard","video-remake"):
                self.assertTrue(doc["paths"]["paper"]["detected"])
                self.assertFalse(doc["paths"]["frames"]["detected"])
            else:self.assertFalse(doc["complete"])
        self.assertEqual(list(self.folder.iterdir()),[])

    def test_unavailable_decoder_explained_and_clean(self):
        raw=self.folder/"unknown.mp4"
        raw.write_bytes(b"fixture")
        out=self.folder/"draft"
        run=self.run_local(ROOT/"tools/video.py","inspect",raw,"--out",out,empty=True)
        self.assertEqual(run.returncode,2)
        self.assertIn("ffprobe",run.stderr)
        self.assertNotIn(str(raw),run.stderr)
        self.assertNotIn("Traceback",run.stderr)
        self.assertFalse(out.exists())
        self.assertEqual(list(self.folder.iterdir()),[raw])

    def test_incomplete_copy_does_not_import_unrelated_tools(self):
        target=self.folder/"skills/video-breakdown/scripts"
        target.mkdir(parents=True)
        shutil.copyfile(ROOT/"skills/video-breakdown/scripts/run.py",target/"run.py")
        wrong=self.folder/"tools/vkit"
        wrong.mkdir(parents=True)
        (wrong.parent/"video.py").write_text("pass\n")
        (wrong/"__init__.py").write_text("raise RuntimeError('unrelated module')\n")
        (wrong/"cli.py").write_text("pass\n")
        broken=self.run_local(target/"run.py","--version")
        self.assertNotEqual(broken.returncode,0)
        self.assertIn("standalone skill",broken.stderr)
        self.assertNotIn("Traceback",broken.stderr)

    def test_unknown_and_abbreviated_options_never_act(self):
        path=ROOT/"tools/video.py"
        for args in (("--check","--out","x"),("status","--run","x","--job","b",
                     "--out","x"),("frames","unknown","--ind","23","--out","x"),("send","--out","x")):
            r=self.run_local(path,*args)
            self.assertEqual(r.returncode,2)
            self.assertNotIn("Traceback",r.stderr)
        self.assertEqual(list(self.folder.iterdir()),[])

    def test_report_exposes_missing_codec_without_raw_build_log(self):
        fake={("-version",):"ffmpeg version 6.0 Copyright\nconfiguration: --enable-nonfree --prefix=PRIVATE_PATH\n",
              ("-filters",):" ... scale image\n ... select pick\n",
              ("-encoders",):" VF...D png encoder\n"}
        with patch("vkit.doctor._probe",side_effect=lambda binary,*args:fake.get(args,"")):
            doc=check("shot-retake")
        self.assertFalse(doc["complete"])
        self.assertTrue(doc["paths"]["frames"]["detected"])
        self.assertIn("encoder:ffv1",doc["paths"]["edit"]["missing"])
        self.assertIn("filter:atrim",doc["paths"]["edit"]["missing"])
        self.assertNotIn("PRIVATE_PATH",str(doc))
        self.assertTrue(doc["nonfree_build_flag"])
