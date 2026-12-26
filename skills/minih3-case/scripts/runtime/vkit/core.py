"""Shared validation, local file access and deterministic document identities."""
from __future__ import annotations

from contextlib import contextmanager
from decimal import Decimal, localcontext
from fractions import Fraction
import hashlib
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile


class Problem(ValueError):
    """A user-correctable issue. Do not auto-retry with changed input."""


def ensure(ok, message):
    if not ok:
        raise Problem(message)


def whole(value, label="value", minimum=0):
    ensure(type(value) is int and value >= minimum, f"{label} must be an integer >= {minimum}")
    return value


def fields(obj, required, optional=(), label="object"):
    ensure(isinstance(obj, dict), f"{label} must be an object")
    missing = set(required) - set(obj)
    extra = set(obj) - set(required) - set(optional)
    ensure(not missing, f"{label} needs {', '.join(sorted(missing))}")
    ensure(not extra, f"Unknown {label} fields {', '.join(sorted(extra))}")
    return obj


def sentence(value, label="text", limit=3000, *, blank=False):
    ensure(isinstance(value, str) and (blank or value.strip()), f"{label} must be text")
    ensure(len(value) <= limit, f"Shorten {label} to {limit} characters")
    ensure(not re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f\ud800-\udfff]", value),
           f"{label} contains control characters")
    return value.strip()


def ident(value, label="id"):
    ensure(isinstance(value, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}", value),
           f"Invalid {label}. Use 1–64 ASCII letters, digits, hyphens or underscores")
    return value


def ratio(value, label="number", *, positive=True):
    """Decimal or rational input. A float is deliberately not an exact timestamp."""
    if isinstance(value, Fraction):
        result = value
    else:
        ensure(type(value) in (str, int) and
               re.fullmatch(r"-?[0-9]{1,22}(?:/[0-9]{1,20}|\.[0-9]{1,15})?", str(value)),
               f"{label} must be an integer or a decimal/rational string")
        try:
            result = Fraction(value)
        except (ValueError, ZeroDivisionError) as exc:
            raise Problem(f"Invalid {label}") from exc
    if positive:
        ensure(result > 0, f"{label} must be positive")
    return result


def fraction_string(n):
    r = Fraction(n)
    return f"{r.numerator}/{r.denominator}"


def seconds(value, places=6):
    """Display only. Keep rational values and integer frame numbers for edit decisions."""
    v = Fraction(value)
    with localcontext() as ctx:
        ctx.prec = 44
        x = format(Decimal(v.numerator) / Decimal(v.denominator), f".{places}f")
    return x.rstrip("0").rstrip(".") or "0"


def _pairs(items):
    data = {}
    for k, v in items:
        ensure(k not in data, "Duplicate JSON key")
        data[k] = v
    return data


def _bad_number(_):
    raise Problem("Non-finite numbers are not valid inputs")


def _finite_float(x):
    try:
        y = float(x)
    except (ValueError, OverflowError):
        return _bad_number(x)
    if not math.isfinite(y):
        return _bad_number(x)
    return y


def loads(text):
    try:
        return json.loads(text, object_pairs_hook=_pairs, parse_constant=_bad_number,
                          parse_float=_finite_float)
    except (json.JSONDecodeError, UnicodeError, RecursionError) as exc:
        raise Problem("Expected valid UTF-8 JSON with unique keys") from exc


def dumps(data, *, compact=False):
    opts = dict(ensure_ascii=False, sort_keys=True, allow_nan=False)
    if compact:
        return json.dumps(data, separators=(",", ":"), **opts)
    return json.dumps(data, indent=2, **opts) + "\n"


def bytes_id(data):
    return "sha256:" + hashlib.sha256(data).hexdigest()


def file_id(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for part in iter(lambda: f.read(1024 * 1024), b""):
            h.update(part)
    return "sha256:" + h.hexdigest()


def digest(data):
    return bytes_id(dumps(data, compact=True).encode("utf-8"))


def seal(data):
    ensure("digest" not in data, "Already stamped. Remove the old digest before revising")
    return dict(data, digest=digest(data))


def verify(data, schema):
    ensure(isinstance(data, dict) and data.get("schema") == schema, f"Expected {schema}")
    expected = digest({k: v for k, v in data.items() if k != "digest"})
    ensure(expected == data.get("digest"), "Document changed. Rebuild it and review the new version")
    return data


def local_file(value):
    """Only paths selected by the caller. Never recognize a URL as a media reference."""
    raw = os.fspath(value)
    ensure(raw and not re.search(r"[\x00-\x1f]", raw) and
           not re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", raw) and not raw.startswith(("//", "\\\\")),
           "Use a local file path")
    path = Path(raw)
    ensure(path.is_file() and not path.is_symlink(), "Expected an existing regular file, not a link")
    return path.resolve(strict=True)


def contained(root, name, *, must_exist=True):
    """Resolve a relative name from a data file. Reject links and directory traversal."""
    root = Path(root).resolve(strict=True)
    ensure(isinstance(name, str) and name and "\\" not in name and ":" not in name and
           not re.search(r"[\x00-\x1f]", name) and
           all(part not in ("", ".", "..") for part in name.split("/")), "Use a safe relative path")
    p = root
    for part in name.split("/"):
        p = p / part
        ensure(not p.is_symlink(), "A path inside the package is a symbolic link")
    ensure(p.resolve().is_relative_to(root), "The path leaves the package")
    if must_exist:
        ensure(p.is_file(), "A referenced file is missing")
    return p


def read_doc(path):
    p = local_file(path)
    ensure(p.stat().st_size <= 32 * 1024 * 1024, "Use a JSON document under 32 MiB")
    return loads(p.read_text(encoding="utf-8-sig"))


def write_doc(path, data):
    """Only for a new path in a new package."""
    with Path(path).open("x", encoding="utf-8", newline="\n") as fp:
        fp.write(dumps(data))


def write_text(path, text):
    with Path(path).open("x", encoding="utf-8", newline="\n") as fp:
        fp.write(text.rstrip() + "\n")


@contextmanager
def package(destination):
    """Assemble beside the destination. A failure cannot leave a half-delivered package."""
    target = Path(destination).absolute()
    ensure(target.name not in ("", ".", "..") and not target.is_symlink() and not target.exists(),
           "Choose a new output directory. Existing work is never replaced")
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp(prefix=".review-", dir=target.parent))
    try:
        yield tmp
        ensure(not target.exists() and not target.is_symlink(), "Destination now exists")
        tmp.rename(target)
    finally:
        if tmp.is_dir():
            shutil.rmtree(tmp)


def command(args, *, binary=False, timeout=600, tolerate=False):
    """Call a fixed local executable directly. Never use shell interpolation or user filters."""
    ensure(args[0] in ("ffprobe", "ffmpeg"), "Unsupported executable")
    executable = shutil.which(args[0])
    ensure(executable, f"{args[0]} is required on PATH")
    try:
        run = subprocess.run(
            [executable] + [os.fspath(x) for x in args[1:]], stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False, timeout=timeout,
            env={k: os.environ[k] for k in ("PATH", "SYSTEMROOT", "TMPDIR", "TEMP") if k in os.environ})
    except subprocess.TimeoutExpired as exc:
        raise Problem(f"{args[0]} timed out. Check the input before trying again") from exc
    if run.returncode and not tolerate:
        # Do not print untrusted file metadata or private paths.
        detail = run.stderr.decode(errors="replace").lower()
        if "unknown encoder" in detail or "no such filter" in detail:
            raise Problem("This FFmpeg build lacks a required filter or encoder")
        if "no space left" in detail:
            raise Problem("Output storage is full")
        raise Problem(f"{args[0]} failed ({run.returncode}). Check the local media and FFmpeg build")
    return run.stdout if binary else run.stdout.decode("utf-8", "strict")
