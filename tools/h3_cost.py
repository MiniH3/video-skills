"""Run the standalone H3 estimate skill from a repository checkout."""
from pathlib import Path
from runpy import run_path
import sys

if __name__ == "__main__":
    path = Path(__file__).resolve().parents[1] / "skills" / "estimate-h3-cost" / "scripts" / "h3_cost.py"
    if not path.is_file():
        sys.exit("Keep the complete skills/estimate-h3-cost folder. / 请保留完整的技能目录。")
    raise SystemExit(run_path(str(path))["main"]())
