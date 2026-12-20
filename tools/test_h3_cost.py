"""Offline checks. Run 'python3 -ISB tools/test_h3_cost.py' from the project root."""
import contextlib
import io
import json
import runpy
import socket
import unittest
from decimal import Decimal
from pathlib import Path
from unittest.mock import patch

module = runpy.run_path(str(Path(__file__).resolve().parents[1] / "skills/estimate-h3-cost/scripts/h3_cost.py"))
main = module["main"]
book = json.loads(module["BOOK"].read_bytes())


class Estimates(unittest.TestCase):
    def invoke(self, words, expect=0, snapshot=True):
        out, err = io.StringIO(), io.StringIO()
        args = words.split() + ["--json"]
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            status = main(args + (["--snapshot"] if snapshot else []))
        self.assertEqual(status, expect, (words, err.getvalue()))
        if expect:
            self.assertFalse(out.getvalue())
            self.assertTrue(err.getvalue())
            return err.getvalue()
        result = json.loads(out.getvalue())
        self.assertEqual(result["jobs_submitted"], 0)
        self.assertEqual(result["currency"], "USD")
        self.assertEqual(result["basis"], "snapshot" if snapshot else "live")
        self.assertEqual(Decimal(result["estimate_usd"]), sum(Decimal(q["usd"]) for q in result["lines"]))
        return result

    def test_presets(self):
        for cmd, target in [("product", "0.060"), ("opening", "0.036"), ("opening --takes 3", "0.108"),
                            ("bridge", "0.075"), ("product --takes 2", "0.120")]:
            self.assertEqual(self.invoke(cmd)["estimate_usd"], target)

    def test_quickstart_and_legacy_product(self):
        quick = self.invoke("photo --takes 2 --budget-usd 1")
        self.assertEqual(quick["request"], {"model": "minimax-h3-ref2va-plus", "resolution": "480p",
                                            "seconds": 5, "takes": 2})
        self.assertEqual(quick["estimate_usd"], "0.120")
        self.assertEqual(quick["budget"]["individual_requests"], 16)
        self.assertEqual(self.invoke("product")["request"]["model"], "minimax-h3-r2v-1080p")
        self.assertEqual(self.invoke("opening")["request"]["model"], "minimax-h3-ref2va")

    def test_budget_counts_single_requests(self):
        for label, cap, cost, count in [("product","1","0.06",16), ("product","0.059","0.06",0),
                                        ("opening","0.108","0.036",3), ("opening","0","0.036",0),
                                        ("bridge","1","0.075",13), ("product","0.06","0.06",1)]:
            b = self.invoke(f"{label} --takes 2 --budget-usd {cap}")["budget"]
            self.assertEqual(b["individual_requests"], count)
            self.assertEqual(Decimal(b["leftover_usd"]), Decimal(cap) - Decimal(cost) * count)
            self.assertEqual(b["selected_takes_fit"], count >= 2)
        for cap in ("0.000000001","-1","nan","1e3","-0","4.0.2","USD","1000000"):
            self.invoke("product --budget-usd " + cap, 2, snapshot=False)

    def test_every_tier_and_duration(self):
        self.assertEqual(len(book["models"]), 9)
        combinations = 0
        for model, entry in book["models"].items():
            for res, price in entry["usd_per_second"].items():
                base = f"video --model {model} --resolution {res} --seconds "
                for sec in (1, entry["max_seconds"]):
                    result = self.invoke(base + str(sec))
                    self.assertEqual(Decimal(result["estimate_usd"]), Decimal(price) * sec)
                self.invoke(base + str(entry["max_seconds"] + 1), 2)
                combinations += 1
        self.assertEqual(combinations, 27)

    def test_explicit_tier(self):
        base = "video --model minimax-h3-r2v-1080p --seconds 5 --resolution "
        self.assertIn("1080p", self.invoke(base + "1920x1080", 2))
        self.invoke(base + "1088p", 2)
        self.assertEqual(Decimal(self.invoke(base + "1080p")["estimate_usd"]), Decimal("0.15"))

    def test_breakdown(self):
        def get(sec, parts):
            return self.invoke(f"breakdown --seconds {sec} --contents {parts}")
        self.assertEqual(get(60, "shot")["estimate_usd"], "0.02")
        self.assertEqual(get(60, "script")["request"]["added"], ["story"])
        self.assertEqual(get(60, "asset")["request"]["added"], ["shot", "story"])
        self.assertEqual(get("60.000000001", "asset")["estimate_usd"], "0.50")
        self.assertEqual(get("15.375", "asset,shot")["estimate_usd"], "0.25")
        self.assertEqual(get("15.375", "asset,script")["estimate_usd"], "0.30")
        self.assertEqual(get("60.125", "story,shot,asset,script")["estimate_usd"], "0.60")

    def test_stages(self):
        self.assertEqual(self.invoke("adapt --stages shots")["estimate_usd"], "0.02")
        self.assertEqual(self.invoke("adapt --stages outline,script,shots")["estimate_usd"], "0.06")

    def test_repeats(self):
        cmd = "remake --model minimax-h3-ref2va --resolution 480p --segments 5,7"
        self.assertEqual(self.invoke(cmd)["estimate_usd"], "0.144")
        self.assertEqual(self.invoke(cmd + " --redo 2")["estimate_usd"], "0.228")
        self.assertEqual(self.invoke(cmd + " --redo 2,2")["estimate_usd"], "0.312")
        for part in ["0", "3", "1,", "1.0"]:
            self.invoke(cmd + " --redo " + part, 2)
        for seg in ["4", "15.3", "16", "5,,6"]:
            self.invoke(cmd.replace("5,7", seg), 2)

    def test_finish_lists_every_output_charge(self):
        cmd = "finish --steps join,music,subtitles,qc-basic --seconds "
        result = self.invoke(cmd + "10")
        self.assertEqual(Decimal(result["estimate_usd"]), Decimal("0.024"))
        self.assertEqual([x["item"] for x in result["lines"]], ["join", "music", "subtitles", "qc-basic"])
        for duration in ("10.1", "10.000000001"):
            result = self.invoke(cmd + duration)
            self.assertEqual(Decimal(result["estimate_usd"]), Decimal("0.0264"))
            self.assertEqual(result["request"]["billed_seconds_per_step"], 11)
            self.assertEqual({x["quantity"] for x in result["lines"]}, {11})
        # Equal prices for these three actions still represent three separate charges.
        batch = self.invoke("finish --seconds 20 --steps trim,join,voice")
        self.assertEqual(Decimal(batch["estimate_usd"]), Decimal("0.012"))
        self.assertEqual(len(batch["lines"]), 3)

    def test_qc_and_addons(self):
        for tier, total in [("qc-basic", "0.048"), ("qc-full", "0.060")]:
            r = self.invoke("finish --seconds 15 --steps " + tier + ",product-check,text-check")
            self.assertEqual(Decimal(r["estimate_usd"]), Decimal(total))
            self.assertEqual(len(r["lines"]), 3)
        r = self.invoke("finish --seconds 120 --steps qc-basic,product-check")
        self.assertEqual(Decimal(r["estimate_usd"]), Decimal("0.264"))

    def test_storage_and_counts(self):
        for term, rate in [("7d", "0.00004"), ("30d", "0.0001"), ("90d", "0.00025")]:
            r = self.invoke("finish --seconds 1200 --steps store-" + term)
            self.assertEqual(Decimal(r["estimate_usd"]), Decimal(rate) * 1200)
        r = self.invoke("finish --frames 3 --kuaishou 2")
        self.assertEqual(Decimal(r["estimate_usd"]), Decimal("0.0046"))
        self.assertEqual([x["unit"] for x in r["lines"]], ["image", "video"])
        r = self.invoke("finish --seconds 1 --steps music --frames 2 --kuaishou 1")
        self.assertEqual(Decimal(r["estimate_usd"]), Decimal("0.0029"))
        self.assertEqual(set(book["finish_usd_per_unit"]),
                         {"minih3-tool-" + v for v in [*module["FINISH"].values(), *module["COUNTED"].values()]})

    def test_finish_stops_before_fetch(self):
        for args in ("", "--steps join", "--seconds 10", "--frames 0", "--frames 3.1",
                     "--kuaishou 0", "--seconds 4 --frames 2", "--seconds 01 --steps join",
                     "--seconds 0 --steps trim", "--seconds 0.9 --steps music",
                     "--seconds 1e1 --steps voice", "--seconds 10 --steps join,join",
                     "--seconds 600.01 --steps music,store-7d", "--seconds 1200.1 --steps store-90d",
                     "--seconds 6 --steps store-7d,store-90d", "--seconds 5 --steps music,unknown",
                     "--seconds 5 --steps product-check", "--seconds 4 --steps voice,text-check",
                     "--seconds 120.01 --steps qc-full,product-check", "--seconds 6 --steps qc-full,qc-basic"):
            with self.subTest(args=args):
                self.invoke("finish " + args, 2, snapshot=False)

    def test_finish_missing_or_changed_live_price(self):
        cmd = "finish --seconds 10 --steps join"
        key = "minih3-tool-clip-v1"
        with patch.dict(main.__globals__, public_rows=lambda: {}):
            self.invoke(cmd, 1, snapshot=False)
        for changed in (dict(quota_type=True), dict(billing_expr="changed"), dict(billing_mode="tiered_expr"),
                        dict(model_price="0")):
            row = dict(quota_type=1, model_price="0.0002")
            row.update(changed)
            with patch.dict(main.__globals__, public_rows=lambda: {key: row}):
                self.invoke(cmd, 2, snapshot=False)

    def test_bad_arguments_stop_before_request(self):
        for args in ["opening --takes 0", "opening --takes -2", "bridge --takes 1.1",
                     "breakdown --seconds 0.9 --contents story", "breakdown --seconds NaN --contents shot",
                     "breakdown --seconds 2 --contents asset,asset", "adapt --stages intake",
                     "adapt --stages script,script", "video --model unknown --seconds 4 --resolution 480p",
                     "remake --model minimax-h3-r2v-1080p --resolution 480p --segments 5"]:
            self.invoke(args, 2, snapshot=False)

    def test_changed_rule_is_an_error(self):
        branch = 'u("resolution") == "480p" ? tier("480p", u("seconds") * 0.012) : tier("768p", u("seconds") * 0.015)'
        def parse(expr):
            row = dict(billing_mode="tiered_expr", billing_expr=expr, model_price=0,
                       supported_endpoint_types=["openai-video"])
            return module["rate_table"](row, {"480p": 1, "768p": 1})
        self.assertEqual(parse(branch)["480p"], Decimal("0.012"))
        for expr in ["", None, branch + " * 2", branch + " ", branch.replace("0.012", "0"),
                     branch.replace("seconds", "frames"), branch.replace("resolution", "width"),
                     branch.replace("768p", "480p"), branch.replace("480p", "1080p", 1),
                     branch.replace("768p", "1440p"), branch.replace("0.015", "0.015 + 1")]:
            if expr == branch + " ":
                self.assertEqual(parse(expr), parse(branch))
                continue
            with self.assertRaises(module["PriceError"]):
                parse(expr)

    def test_duplicate_and_invalid_rate(self):
        with self.assertRaises(module["PriceError"]):
            module["parse_bytes"](b'{"a":1,"a":2}')
        for v in [None, False, True, 0, "0.00", "NaN", "-0.1", "1000000000", "0.00000000001"]:
            with self.assertRaises(module["PriceError"]):
                module["amount"](v)

    def test_missing_live_data_never_switches_to_snapshot(self):
        with patch.dict(main.__globals__, public_rows=lambda: {}):
            self.invoke("product", 1, snapshot=False)
            self.invoke("adapt --stages script", 1, snapshot=False)


if __name__ == "__main__":
    with patch.object(socket, "getaddrinfo", side_effect=AssertionError("No network in offline tests")):
        unittest.main()
