"""Run the local regression suite in a new folder. Temporary footage is removed on exit."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import platform
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import time
import unittest

TESTS = Path(__file__).resolve().parent
ROOT = TESTS.parent
sys.path.insert(0, str(TESTS))
sys.path.insert(0, str(ROOT / "tools"))


class Checks(unittest.TextTestResult):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.results = []

    def startTest(self, test):
        self.begin = time.monotonic()
        super().startTest(test)

    def record(self, test, status, reason=None):
        data = {"test": test.id(), "status": status,
                "elapsed": round(time.monotonic() - self.begin, 3)}
        if reason:
            data["reason"] = str(reason)[:120]
        self.results.append(data)

    def addSuccess(self, test):
        self.record(test, "pass")
        super().addSuccess(test)

    def addSkip(self, test, reason):
        self.record(test, "skipped", reason)
        super().addSkip(test, reason)

    def addFailure(self, test, err):
        self.record(test, "failed", err[0].__name__)
        super().addFailure(test, err)

    def addError(self, test, err):
        self.record(test, "error", err[0].__name__)
        super().addError(test, err)

    def addSubTest(self, test, subtest, err):
        if err:
            self.record(test, "failed-subtest", err[0].__name__)
        super().addSubTest(test, subtest, err)


def version(binary):
    tool = shutil.which(binary)
    if not tool:
        return "missing"
    text = subprocess.run([tool, "-version"], check=True, capture_output=True, text=True).stdout
    return text.splitlines()[0].split(" Copyright")[0][:75]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("--group", default="all", help="Optional test module, e.g. media")
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()
    if not re.fullmatch("[a-z0-9_]+", args.group):
        parser.error("Choose a test module name")
    dest = args.out.resolve()
    dest.mkdir(parents=True, exist_ok=False)
    env = {"python": platform.python_version(), "ffmpeg": version("ffmpeg"), "ffprobe": version("ffprobe")}
    import support
    with TemporaryDirectory(dir=dest, prefix="test clips ") as tmp:
        support.WORK = Path(tmp)
        pattern = "test_*.py" if args.group == "all" else f"test_{args.group}.py"
        suite = unittest.defaultTestLoader.discover(str(TESTS), pattern)
        if not suite.countTestCases():
            parser.error("No checks matched")
        runner = unittest.TextTestRunner(verbosity=2 if args.verbose else 1, resultclass=Checks)
        begin = time.monotonic()
        results = runner.run(suite)
        summary = {"environment": env, "elapsed": round(time.monotonic()-begin, 3),
                   "executed": results.testsRun, "passed": sum(r["status"]=="pass" for r in results.results),
                   "failures": len(results.failures), "errors": len(results.errors),
                   "skipped": len(results.skipped), "tests": results.results}
        (dest / "tests.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
        return 0 if results.wasSuccessful() else 1


if __name__ == "__main__":
    raise SystemExit(main())
