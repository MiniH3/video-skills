"""Shared fixture setup, with no network, provider, or real wallet."""
from __future__ import annotations
from copy import deepcopy
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

import fixtures
from vkit.core import Problem, read_doc, seal, write_doc
from vkit.media import inspect_media

ROOT = Path(__file__).resolve().parents[1]
WORK = None


def rewritten(data, **changes):
    item = deepcopy(data)
    item.pop("digest")
    return seal({**item, **changes})


class Case(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(dir=WORK, prefix="tiny case ")
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)

    def doc(self, name, obj):
        p = self.folder / name
        write_doc(p, obj)
        return p

    def output(self, name="output"):
        path = self.folder / name
        path.mkdir()
        return path

    def reject(self, fn, *args, **kwargs):
        with self.assertRaises(Problem):
            fn(*args, **kwargs)

    def cli(self, key, *args, output="result", deny=False, bundles=None):
        if key in ("inspect","frames","plan-shot","quote","submit","status","fetch","compare","preview"):
            command = [ROOT / "tools/video.py", key]
        else:
            command = [(Path(bundles) if bundles else ROOT/"skills") / key / "scripts/run.py"]
        out = self.folder / output
        prior = out.exists()
        cmd = [sys.executable, "-I", "-B", *command, *args, "--out", out]
        p = subprocess.run(list(map(str, cmd)), cwd=self.folder, stdin=subprocess.DEVNULL,
                           text=True, capture_output=True, timeout=90)
        if deny:
            self.assertNotEqual(p.returncode, 0)
            self.assertNotIn("Traceback", p.stderr)
            self.assertIn("Check input" if deny is True else deny, p.stderr)
            if not prior:
                self.assertFalse(out.exists())
            return p.stderr
        self.assertEqual(p.returncode, 0, p.stderr[-250:])
        self.assertTrue(out.is_dir())
        return json.loads(p.stdout)


class MediaCase(Case):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        if not all(shutil.which(c) for c in ("ffmpeg","ffprobe")):
            raise unittest.SkipTest("Requires FFmpeg and ffprobe")
        cls.workspace = tempfile.TemporaryDirectory(dir=WORK, prefix="source ")
        cls.addClassCleanup(cls.workspace.cleanup)
        cls.media_dir = Path(cls.workspace.name)
        cls.source = cls.media_dir / "tiny.mkv"
        cls.take = cls.media_dir / "take.mkv"
        fixtures.make(cls.source, fixtures.DIAGNOSTICS["hard"])
        fixtures.make(cls.take, {"blocks": [["blue", 24]]}, audio=False)
        cls.original = inspect_media(cls.source)
        cls.replacement = inspect_media(cls.take)
