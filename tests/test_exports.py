"""Verify runnable standalone skill exports without modifying an agent's configuration."""
import subprocess
import sys
from support import Case
from export_skills import export, SKILLS


class Exports(Case):
    def test_all_local_entry_points(self):
        target = self.folder / "chosen"
        export(target, list(SKILLS))
        for name in SKILLS:
            skill = target / name
            self.assertTrue((skill / "LICENSE").is_file())
            self.assertTrue((skill / "references/guide.zh.md").is_file())
            self.assertNotIn("h3_job.py", [p.name for p in skill.rglob("*.py")])
            result = subprocess.run([sys.executable, "-ISB", "scripts/run.py", "--help"],
                                    cwd=skill, timeout=12, capture_output=True)
            self.assertEqual(result.returncode, 0)
            self.assertIn(b"--out", result.stdout)
        self.reject(export, target, list(SKILLS))

    def test_paths_are_not_selections(self):
        target = self.folder / "rejected"
        for bad in ([], [".."], ["video-remake"] * 2, ["product-shot", "remote-job"]):
            self.reject(export, target, bad)
            self.assertFalse(target.exists())
