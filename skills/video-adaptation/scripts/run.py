#!/usr/bin/env python3
"""Run in a checkout or a skill directory exported with tools/export_skills.py."""
from pathlib import Path
import sys

directory = Path(__file__).resolve().parent
standalone = directory / "runtime"
source = standalone if standalone.is_dir() else directory.parent.parent.parent / "tools"
marker = source / "vkit" / "__init__.py"
if (directory.parent.name != "video-adaptation" or (source != standalone and directory.parent.parent.name != "skills")
        or source.is_symlink() or marker.parent.is_symlink() or marker.is_symlink()
        or not marker.is_file() or marker.stat().st_size > 2048
        or (source != standalone and not (source / "video.py").is_file()) or not (marker.parent / "cli.py").is_file()
        or b'__package_id__ = "minih3-video-skills"' not in marker.read_bytes()):
    raise SystemExit("Use the full checkout or export a standalone skill with tools/export_skills.py. See https://github.com/MiniH3/video-skills/blob/main/skills/README.md#installed")
sys.path.insert(0, str(source))
from vkit.cli import launch

if __name__ == "__main__":
    raise SystemExit(launch("video-adaptation"))
