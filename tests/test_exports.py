"""Verify runnable standalone skill exports without modifying an agent's configuration."""
import ast
import subprocess
import sys
from support import Case, ROOT
from export_skills import export, COMMON, MODULES, SKILLS


class Exports(Case):
    def test_all_local_entry_points(self):
        target = self.folder / "chosen"
        export(target, list(SKILLS))
        for name in SKILLS:
            skill = target / name
            self.assertTrue((skill / "LICENSE").is_file())
            self.assertTrue((skill / "references/guide.zh.md").is_file())
            self.assertNotIn("h3_job.py", [p.name for p in skill.rglob("*.py")])
            # Installers copy the skill directory alone. Compare it with the canonical export.
            checked_in = ROOT / "skills" / name
            for file in skill.rglob("*"):
                if file.is_file():
                    path = checked_in / file.relative_to(skill)
                    self.assertFalse(path.is_symlink(), str(file.relative_to(skill)))
                    self.assertEqual(path.read_bytes(), file.read_bytes(), str(file.relative_to(skill)))
            expected = {p.relative_to(skill) for p in (skill / "scripts/runtime").rglob("*.py")}
            actual = {p.relative_to(checked_in) for p in (checked_in / "scripts/runtime").rglob("*.py")}
            self.assertEqual(actual, expected)
            result = subprocess.run([sys.executable, "-ISB", "scripts/run.py", "--help"],
                                    cwd=skill, timeout=12, capture_output=True)
            self.assertEqual(result.returncode, 0)
            self.assertIn(b"--out", result.stdout)
        self.reject(export, target, list(SKILLS))

    def test_each_entry_has_its_imports(self):
        # The dispatcher imports other skills only for their own commands.
        entries = {
            "video-breakdown": "shots media handoff neighbors",
            "video-remake": "remake rhythm_io edit",
            "video-adaptation": "adapt",
            "video-storyboard": "board one_panel",
            "product-shot": "product edit",
            "shot-retake": "scenes edit",
            "ad-hook-swap": "hooks scenes edit",
        }
        self.assertEqual(set(entries), set(SKILLS))
        self.assertEqual(set(MODULES), set(SKILLS))
        for name, starts in entries.items():
            selected = set(COMMON + MODULES[name])
            needed = {"__init__", "cli", "doctor", "core", *starts.split()}
            todo = list(needed)
            while todo:
                mod = todo.pop()
                if mod == "cli":
                    continue
                path = ROOT / "tools" / "vkit" / (mod + ".py")
                for node in ast.walk(ast.parse(path.read_bytes())):
                    if isinstance(node, ast.ImportFrom) and node.level == 1:
                        deps = [node.module] if node.module else [a.name for a in node.names]
                        for dep in deps:
                            if dep not in needed:
                                needed.add(dep)
                                todo.append(dep)
            self.assertEqual(selected, needed, name)

    def test_paths_are_not_selections(self):
        target = self.folder / "rejected"
        for bad in ([], [".."], ["video-remake"] * 2, ["product-shot", "remote-job"]):
            self.reject(export, target, bad)
            self.assertFalse(target.exists())
