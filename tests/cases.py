"""Offline regression checks for the standalone case skill. No account, upload or charge."""
from __future__ import annotations

from contextlib import ExitStack
from decimal import Decimal
from email.message import Message
import json
import os
from pathlib import Path
import shutil
import socket
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/minih3-case"
sys.path.insert(0, str(SKILL / "scripts"))
import case
from case import svc, Problem

BOOK = {"480p": Decimal("0.012"), "768p": Decimal("0.015")}
MODEL = "minimax-h3-ref2va-plus"
PICS = ROOT / "examples/field-test"


STUDIES = {
    "bubble-run": "0.090",
    "case-click": "0.075",
    "coffee-cloud": "0.090",
    "film-secret": "0.135",
    "foam-pass": "0.090",
    "frame-fit": "0.090",
    "garden-gift": "0.120",
    "ink-loop": "0.090",
    "jump-fit": "0.090",
    "lever-pour": "0.090",
    "lip-bloom": "0.105",
    "loft-library": "0.105",
    "mascara-sweep": "0.090",
    "mitten-escape": "0.135",
    "pack-cut": "0.090",
    "pair-glint": "0.090",
    "paper-flight": "0.135",
    "pea-spring": "0.090",
    "rain-share": "0.135",
    "sauce-wave": "0.090",
    "snap-plate": "0.075",
    "stack-bounce": "0.090",
    "tide-port": "0.090",
    "tide-studio": "0.060",
    "wheel-reveal": "0.105",
    "zip-in": "0.105",
}


class Reply:
    def __init__(self, obj, status=200):
        self.body = json.dumps(obj).encode()
        self.status = status
        self.headers = Message()
        self.headers["Content-Type"] = "application/json"

    def read(self, n):
        return self.body[:n]


class Intercept:
    """Record the client contract in memory. A real socket is always an error."""
    def __init__(self):
        self.calls = []
        self.responses = []

    def __call__(self, host, **options):
        parent = self

        class Conn:
            def request(self, method, path, body=None, headers=None):
                parent.calls.append((host, method, path, body, headers))

            def getresponse(self):
                if not parent.responses:
                    raise AssertionError("Unexpected request")
                response = parent.responses.pop(0)
                if isinstance(response, Exception):
                    raise response
                return response

            def close(self):
                pass
        return Conn()


class Cases(unittest.TestCase):
    def setUp(self):
        guard = ExitStack()
        self.addCleanup(guard.close)
        guard.enter_context(patch.object(socket.socket, "connect", side_effect=AssertionError("No network")))
        guard.enter_context(patch.object(socket, "getaddrinfo", side_effect=AssertionError("No DNS")))
        self.net = Intercept()
        guard.enter_context(patch.object(svc.http.client, "HTTPSConnection", self.net))
        self.rate = guard.enter_context(patch.object(svc, "rates", return_value=BOOK))
        guard.enter_context(patch.dict(os.environ, {"PATH": os.environ["PATH"]}, clear=True))
        self.tmp = Path(guard.enter_context(TemporaryDirectory())).resolve()
        self.folder = self.tmp / "run"
        self.photo = self.tmp / "one.jpg"
        self.second = self.tmp / "two.png"
        shutil.copyfile(PICS / "hook.jpg", self.photo)
        shutil.copyfile(PICS / "lantern.png", self.second)
        self.runarg = ["--run", str(self.folder)]

    def permit(self):
        self.enter = patch.object(svc.jobs, "auth", return_value={})
        self.enter.start()
        self.addCleanup(self.enter.stop)
        self.net.responses.append(Reply({"data": [{"id": MODEL}]}))

    def quote(self, key="pour", pair=False, more=()):
        args = ["quote", key, "--image", str(self.photo)]
        if pair:
            args += ["--image", str(self.second)]
        result = case.main(args + self.runarg + list(more))
        self.assertFalse(self.net.calls)
        self.assertFalse(result["uploaded"])
        self.assertEqual(result["new_submissions"], 0)
        self.assertEqual(result["next"], "review_with_user")
        self.args = ["submit", *self.runarg, "--plan", result["plan"], "--approve-usd",
                     result["estimated_usd"], "--allow-upload"]
        return result

    def test_all_recipes(self):
        self.assertEqual(len(case.main(["list"])), 50)
        total = Decimal(0)
        n = 0
        for key, definition in case.CASES.items():
            cost = case.main(["cost", key])
            self.assertFalse(cost["server_price_cap"])
            self.assertEqual(cost["model"], MODEL)
            self.assertTrue((ROOT / "skills" / cost["skill"] / "SKILL.md").is_file())
            self.assertEqual(cost["paid_requests"], len(definition["takes"]))
            for shot in cost["shots"]:
                unit = BOOK[shot["tier"]]
                self.assertEqual(Decimal(shot["usd_per_second"]), unit)
                self.assertEqual(Decimal(shot["usd"]), shot["seconds"] * unit)
            self.assertEqual(Decimal(cost["estimated_usd"]), sum(Decimal(s["usd"]) for s in cost["shots"]))
            n += cost["paid_requests"]
            total += Decimal(cost["estimated_usd"])
        self.assertEqual((n, total), (53, Decimal("5.064")))
        self.assertFalse(self.net.calls)

    def test_individual_shot_studies(self):
        self.assertEqual(len(STUDIES), 26)
        self.assertEqual(sum(map(Decimal, STUDIES.values())), Decimal("2.550"))
        for key, sample in STUDIES.items():
            with self.subTest(key=key):
                spec = case.CASES[key]
                price = case.main(["cost", key])
                self.assertEqual(price["estimated_usd"], sample)
                self.assertEqual(price["needed_images"], 2 if key in ("jump-fit", "frame-fit") else 1)
                self.assertEqual(price["paid_requests"], 1)
                self.assertEqual(spec["mode"], "single")
                self.assertFalse(price["local_edit"])
                self.assertFalse(price["uploaded"])
                self.assertEqual(price["new_submissions"], 0)
                self.assertEqual(len(spec["takes"]), 1)
                shot = spec["takes"][0]
                self.assertEqual(shot["images"], list(range(1, price["needed_images"] + 1)))
                for number in shot["images"]:
                    self.assertIn(f"<Picture {number}>", shot["brief"])
                for lang in ("zh", "en"):
                    self.assertTrue(spec["inputs_" + lang])
                    self.assertTrue(spec["review_" + lang])
                with self.assertRaises(Problem):
                    case.main(["cost", key, "--first"])
        self.assertFalse(self.net.calls)

    def test_budget_variants_are_separate_choices(self):
        variants = {"jacket-768": "0.090", "jam-close": "0.060", "pastry-pull": "0.090",
                    "shoe-white": "0.075", "shoe-drop": "0.090", "glow-touch": "0.105",
                    "reel-insert": "0.075", "reel-scene": "0.180"}
        legacy = [case.main(["cost", k]) for k in case.CASES if k not in variants and k not in STUDIES]
        self.assertEqual(len(legacy), 16)
        self.assertEqual(sum(x["paid_requests"] for x in legacy), 19)
        self.assertEqual(sum(Decimal(x["estimated_usd"]) for x in legacy), Decimal("1.749"))
        for key, amount in variants.items():
            item = case.main(["cost", key])
            self.assertEqual(item["estimated_usd"], amount)
            self.assertEqual(item["paid_requests"], 1)
            self.assertEqual(item["needed_images"], 2 if key == "jacket-768" else 1)
            self.assertFalse(item["local_edit"])
            with self.assertRaises(Problem):
                case.main(["cost", key, "--first"])
        self.assertEqual(case.CASES["jacket-768"]["takes"], case.CASES["outfit"]["takes"][1:])
        self.assertEqual(case.main(["cost", "outfit"])["estimated_usd"], "0.162")
        self.assertEqual(case.main(["cost", "trailer"])["estimated_usd"], "0.210")
        self.assertEqual(case.main(["cost", "trailer", "--first"])["estimated_usd"], "0.105")
        self.assertFalse(self.net.calls)

    def test_first_shot_is_not_the_whole_pair(self):
        for key, amount, count in [("splash", "0.090", 1), ("outfit", "0.072", 2), ("trailer", "0.105", 1)]:
            item = case.main(["cost", key, "--first"])
            self.assertEqual(item["estimated_usd"], amount)
            self.assertEqual(item["needed_images"], count)
            self.assertEqual(item["paid_requests"], 1)
            self.assertFalse(item["muted_preview"])
            self.assertTrue(item["title"][1].startswith("First take only"))
            if key == "splash":
                self.assertIn("One photo", item["inputs"][1])
        with self.assertRaises(Problem):
            case.main(["cost", "pour", "--first"])

    def test_quote_preserves_order_and_names(self):
        q = self.quote("outfit", True)
        self.assertEqual(q["image_order"], [self.photo.name, self.second.name])
        self.assertEqual([s["images"] for s in q["shots"]], [[1, 2], [1, 2]])
        self.assertEqual(q["estimated_usd"], "0.162")
        self.assertIn("review/pair.mp4", q["outputs"])
        if os.name == "posix":
            self.assertFalse(self.folder.stat().st_mode & 0o077)
            self.assertFalse((self.folder / "plan.json").stat().st_mode & 0o077)

    def test_missing_or_repeated_input(self):
        with self.assertRaises(Problem):
            self.quote("outfit")
        shutil.copyfile(self.photo, self.second)
        with self.assertRaises(Problem):
            self.quote("splash", True)
        with self.assertRaises(Problem):
            self.quote("retake")
        self.assertFalse(self.folder.exists() or self.net.calls)

    def test_changed_brief_requires_correct_slots(self):
        for bad in ["Describe a pastry", "<Picture 2>", "<Picture 1> <Picture 2>", "<Picture 1><bad>"]:
            with self.assertRaises(Problem):
                self.quote(more=["--brief", bad])
        q = self.quote(more=["--brief", "Keep <Picture 1> in view."])
        self.assertEqual(q["briefs"], ["Keep <Picture 1> in view."])

    def test_stop_on_unknown_rate(self):
        self.rate.side_effect = svc.costs.PriceError("no rate")
        with self.assertRaises(svc.costs.PriceError):
            self.quote()
        self.assertFalse(self.folder.exists() or self.net.calls)

    def test_stop_on_rate_change(self):
        self.quote()
        self.rate.return_value = dict(BOOK, **{"480p": Decimal(".013")})
        with self.assertRaises(Problem):
            case.main(self.args)
        self.assertFalse(self.net.calls)

    def test_stop_on_changed_file(self):
        self.quote()
        shutil.copyfile(self.second, self.photo)
        with self.assertRaises(Problem):
            case.main(self.args)
        self.assertFalse(self.net.calls)

    def test_stop_on_plan_mismatch(self):
        self.quote()
        p = self.folder / "plan.json"
        plan = json.loads(p.read_bytes())
        plan["shots"][0]["seconds"] += 1
        p.write_text(json.dumps(plan))
        with self.assertRaises(Problem):
            case.main(self.args)
        self.assertFalse(self.net.calls)

    def test_approval_is_exact(self):
        self.quote()
        with patch.object(sys, "stderr"), self.assertRaises(SystemExit) as failure:
            case.main(self.args[:-1])
        self.assertEqual(failure.exception.code, 2)
        for wrong in (self.args[:4] + ["bad"] + self.args[5:],
                      self.args[:-2] + ["0.061", "--allow-upload"],
                      self.args[:-2] + ["0.059", "--allow-upload"]):
            with self.assertRaises(Problem):
                case.main(wrong)
        self.assertFalse(self.net.calls)

    def test_receipt_alone_prevents_payment(self):
        self.quote()
        for name in ("started.json", "accepted.json", "request.json", "take-1", "take-2", "review"):
            receipt = self.folder / name
            receipt.write_text("{}")
            with self.assertRaises(Problem):
                case.main(self.args)
            receipt.unlink()
        self.assertFalse(self.net.calls)

    def test_limited_key_cannot_see_plus(self):
        self.quote()
        with self.assertRaises(Problem):
            case.main(self.args)
        self.assertFalse(self.net.calls)
        self.permit()
        self.net.responses[:] = [Reply({"data": [{"id": "different"}]})]
        with self.assertRaises(Problem):
            case.main(self.args)
        self.assertEqual([c[1] for c in self.net.calls], ["GET"])

    def test_local_video_not_in_request(self):
        movie = ROOT / "examples/showcase/paint-wide.mp4"
        q = self.quote("opening", more=["--original", str(movie), "--rights", "owned"])
        self.assertEqual(q["local_only"]["end"], 72)
        self.assertNotIn("path", q["local_only"])
        self.permit()
        self.net.responses.append(Reply({"id": "task_cut"}))
        result = case.main(self.args)
        self.assertEqual(result["accepted"], 1)
        host, method, path, body, headers = self.net.calls[-1]
        self.assertEqual((host, method, path), ("api.minih3.dev", "POST", "/v1/videos"))
        self.assertIn(self.photo.read_bytes(), body)
        self.assertNotIn(movie.name.encode(), body)
        self.assertNotIn(movie.read_bytes()[:64], body)
        self.assertNotIn(self.photo.name.encode(), body)
        self.assertNotIn(b"video/mp4", body)
        self.assertEqual(headers["X-MiniH3-Source"], "github-video-skills")
        self.assertEqual(headers["X-MiniH3-Source-Version"], svc.VERSION)
        self.assertNotIn("X-MiniH3-Source", self.net.calls[0][-1])

    def test_unapproved_or_outside_interval_stops(self):
        movie = ROOT / "examples/showcase/star-retry.mp4"
        for a, b, rights in [(0, 13, "owned"), (3, 2100, "owned"), (30, 10, "owned"), (2, 5, None)]:
            args = ["--original", str(movie), "--start", str(a), "--end", str(b)]
            if rights:
                args.extend(["--rights", rights])
            with self.assertRaises(Problem):
                self.quote("retake", more=args)
        self.assertFalse(self.net.calls)

    def test_two_independent_shoes_and_opt_out(self):
        os.environ["MINIH3_NO_SOURCE"] = "1"
        self.quote("splash", True)
        self.permit()
        self.net.responses += [Reply({"id": "task_A"}), Reply({"id": "task_B"})]
        result = case.main(self.args)
        self.assertEqual(result["accepted"], 2)
        a, b = self.net.calls[-2:]
        self.assertNotEqual(a[4]["Idempotency-Key"], b[4]["Idempotency-Key"])
        self.assertNotIn("X-MiniH3-Source", a[4])
        self.assertNotIn("X-MiniH3-Source-Version", b[4])
        self.assertIn(self.photo.read_bytes(), a[3])
        self.assertNotIn(self.second.read_bytes(), a[3])
        self.assertIn(self.second.read_bytes(), b[3])
        self.assertNotIn(self.photo.read_bytes(), b[3])

    def test_pair_stops_on_billing_mismatch(self):
        self.quote("splash", True)
        self.permit()
        self.net.responses.append(Reply({"id": "task_A", "metadata": {"charged_usd": "0.091"}}))
        with self.assertRaises(Problem):
            case.main(self.args)
        self.assertEqual([c[1] for c in self.net.calls], ["GET", "POST"])
        self.assertFalse((self.folder / "take-2").exists())

    def test_second_price_check_blocks_second_generation(self):
        self.quote("splash", True)
        self.permit()
        self.net.responses.append(Reply({"id": "task_A"}))
        self.rate.side_effect = [BOOK, BOOK, {"768p": Decimal("0.016")}]
        with self.assertRaises(Problem):
            case.main(self.args)
        self.assertEqual([c[1] for c in self.net.calls], ["GET", "POST"])
        self.assertFalse((self.folder / "take-2/request.json").exists())

    def test_two_photo_order_and_no_persisted_urls(self):
        self.quote("dialogue", True)
        self.permit()
        refs = []
        for source in (self.photo, self.second):
            info, _ = svc.image_file(source)
            refs.append("https://minih3.dev/temporary/dummy/" + source.stem)
            self.net.responses.append(Reply(dict(info, url=refs[-1])))
        self.net.responses.append(Reply({"id": "task_scene"}))
        case.main(self.args)
        self.assertEqual([c[2] for c in self.net.calls], ["/v1/models", "/uploads", "/uploads", "/v1/videos"])
        for call in self.net.calls[1:3]:
            self.assertNotIn("X-MiniH3-Source", call[4])
        self.assertEqual(json.loads(self.net.calls[-1][3])["images"], refs)
        for path in self.folder.rglob("*.json"):
            self.assertNotIn(b"temporary/dummy", path.read_bytes())

    def test_unexpected_upload_address_has_no_order(self):
        self.quote("dialogue", True)
        self.permit()
        meta, _ = svc.image_file(self.photo)
        self.net.responses.append(Reply(dict(meta, url="https://example.invalid/not-for-use")))
        with self.assertRaises(Problem):
            case.main(self.args)
        self.assertEqual([c[2] for c in self.net.calls], ["/v1/models", "/uploads"])
        with self.assertRaises(Problem):
            case.main(self.args)
        self.assertEqual(len(self.net.calls), 2)

    def test_lost_response_uses_lookup_only(self):
        self.quote("splash", True)
        self.permit()
        self.net.responses.append(TimeoutError())
        with self.assertRaises(Problem):
            case.main(self.args)
        ref = self.net.calls[-1][4]["Idempotency-Key"]
        self.assertEqual(json.loads((self.folder / "take-1/request.json").read_text())["request"], ref)
        with self.assertRaises(Problem):
            case.main(self.args)
        self.net.responses.append(Reply({"idempotency_status": "found",
                                         "data": [{"id": "task_A", "status": "in_progress"}]}))
        status = case.main(["resume", *self.runarg])
        self.assertTrue(status["check_billing"])
        self.assertIsNone(status["reported_usd"])
        self.assertEqual(status["new_submissions"], 0)
        self.assertEqual(status["takes"][1]["status"], "no_request_receipt")
        self.assertEqual(status["next"], svc.STOP)
        self.assertEqual([c[1] for c in self.net.calls], ["GET", "POST", "GET"])
        self.assertIn(ref, self.net.calls[-1][2])

    def test_uncertain_and_failed_are_not_free(self):
        self.quote()
        self.permit()
        self.net.responses.append(Reply({"id": "task_A"}))
        case.main(self.args)
        for data in [{"idempotency_status": "unresolved"},
                     {"idempotency_status": "not_found"},
                     {"idempotency_status": "found", "data": [{"id": "task_A", "status": "failed"}]}]:
            self.net.responses.append(Reply(data))
            info = case.main(["status", *self.runarg])
            self.assertTrue(info["check_billing"])
            self.assertIsNone(info["reported_usd"])
            self.assertFalse(info["files_ready"])
            self.assertEqual(info["next"], svc.STOP)
        self.assertEqual([c[1] for c in self.net.calls].count("POST"), 1)

    def test_bundle_matches_repository(self):
        root = SKILL / "scripts/runtime"
        for path in root.rglob("*"):
            if not path.is_file() or path.suffix not in (".py", ".json"):
                continue
            rel = path.relative_to(root)
            source = ROOT / "tools" / rel
            if path.name in ("h3_cost.py", "h3-rates.json"):
                source = ROOT / "skills/estimate-h3-cost/scripts" / rel
            self.assertEqual(path.read_bytes(), source.read_bytes(), rel.as_posix())


if __name__ == "__main__":
    unittest.main(verbosity=2)
