#!/usr/bin/env python3
"""Inspect, edit and compare locally or run a single-photo MiniH3 job."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from vkit.cli import launch

if __name__ == "__main__":
    raise SystemExit(launch())
