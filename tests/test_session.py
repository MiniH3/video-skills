"""Local checks for the project session. No client is allowed to make a network call."""
import csv
from decimal import Decimal
import importlib.util
import io
import json
import os
from pathlib import Path
from unittest.mock import patch

from support import ROOT, Case

path = ROOT / "examples/minih3/session.py"
spec = importlib.util.spec_from_file_location("workflow_session", path)
api = importlib.util.module_from_spec(spec)
spec.loader.exec_module(api)


class Session(Case):
    def setUp(self):
        super().setUp()
        for guard in (patch("http.client.HTTPSConnection.request", side_effect=AssertionError("Network access")),
                      patch.dict(os.environ, {"MINIH3_API_KEY": ""})):
            guard.start()
            self.addCleanup(guard.stop)

    def test_missing_key(self):
        with self.assertRaisesRegex(ValueError, "MINIH3_API_KEY"):
            api.tool("records", {})

    def test_no_url_or_freeform_path_as_route(self):
        for route in ("https://example.invalid", "jobs/x/y", "jobs/../"):
            with self.assertRaisesRegex(ValueError, "ID"):
                api.tool(route)
        with self.assertRaisesRegex(ValueError, "tool"):
            api.tool("unrecognized", {})

    def test_no_paid_analysis_without_explicit_consent(self):
        for mode in ("shot", "adapt", "all"):
            with patch("builtins.input", side_effect=["link", "https://example.invalid/clip", mode, "61", "no"]):
                with self.assertRaisesRegex(ValueError, "Cancelled"):
                    api.analyze()

    def test_bad_duration_or_missing_layer(self):
        for cases in (["adapt", "1801"], ["adapt", "0"], ["all", "NaN"], ["unknown"]):
            with patch("builtins.input", side_effect=["link", "https://example.invalid/clip", *cases]):
                with self.assertRaises(ValueError):
                    api.analyze()

    def test_groups_require_an_explicit_choice(self):
        rows = [{"shot": 1, "action": "Open, then close"}, {"shot": 2, "review": "读字"}]
        with patch("builtins.print"):
            groups = api.row_sets({"notes": ["decide later"], "scene": {"pictures": rows}, "other": [{"a": 2}]})
        self.assertEqual(len(groups), 2)
        with patch("builtins.input", return_value="0"), self.assertRaises(ValueError):
            api.choose_rows(groups)
        with patch("builtins.input", return_value="1"):
            result = list(csv.DictReader(io.StringIO(api.choose_rows(groups))))
        self.assertEqual(result[0]["action"], rows[0]["action"])
        self.assertEqual(result[1], {"shot": "2", "action": "", "review": "读字"})

    def test_csv_text_is_not_a_formula(self):
        row = {"=col": " +1", "x": "-2", "y": "\t@line", "z": {"camera": "push"}}
        parsed = next(csv.DictReader(io.StringIO(api.as_csv([row]))))
        self.assertEqual(parsed["'=col"], "' +1")
        self.assertEqual(parsed["x"], "'-2")
        self.assertEqual(parsed["y"], "'\t@line")
        self.assertEqual(json.loads(parsed["z"]), row["z"])
        self.assertEqual(row["x"], "-2")

    def test_handling_empty_data(self):
        for data in ({}, [], [None], [{}], [{"a": "nul\0"}]):
            with self.assertRaises(ValueError):
                api.as_csv(data)
        with self.assertRaises(ValueError):
            api.row_sets({"tag": ["no rows"]})

    def test_private_export_is_exclusive(self):
        with patch.object(api, "private_dir", return_value=self.folder), patch("builtins.print"):
            api.save_local("keep.json", {"approved": False})
            with self.assertRaises(FileExistsError):
                api.save_local("keep.json", {"approved": True})
            for name in ("../outside.md", ".secret", "a.bin"):
                with self.assertRaises(ValueError):
                    api.save_local(name, "no")
        p = self.folder / "keep.json"
        if os.name == "posix":
            self.assertEqual(p.stat().st_mode & 0o077, 0)
        self.assertFalse(json.loads(p.read_text())["approved"])

    def test_private_session_stops_under_git(self):
        with patch("pathlib.Path.cwd", return_value=ROOT / "examples"):
            with self.assertRaises(ValueError):
                api.private_dir()

    def test_segment_budget_requires_exact_total(self):
        with patch("builtins.print"), patch("builtins.input", return_value="0.150"):
            with self.assertRaisesRegex(ValueError, "cancelled"):
                api.approve_plan({"quote": {"h3_total": "0.450"}})
        for value in ("NaN", "0.000", "0.01e2", "1.2.3", "-0.45"):
            with self.assertRaises(ValueError):
                api.dollars(value)
        self.assertEqual(api.dollars("0.450"), Decimal("0.45"))

    def test_one_segment_and_model_only(self):
        for step, args in (("submit_body", {"n": 2}), ("submit_body", {"n": True}),
                           ("record", {"event": "segment", "n": 1, "status": "redo"}),
                           ("plan", {"video_model": "unlisted"}), ("assemble", {})):
            with self.assertRaises(ValueError):
                api.next_run({"run": {"test": 1}}, step, **args)

    def test_a_preexisting_receipt_blocks_submission(self):
        with patch.object(api, "private_dir", return_value=self.folder):
            (self.folder / "first-request.json").touch()
            with self.assertRaises(ValueError):
                api.send_first()
            with self.assertRaises(ValueError):
                api.prepare_first({})

    def test_preserve_the_server_tier_without_normalizing_direction(self):
        for spec, price_tier in (("480p竖", "480p"), ("768p横", "768p")):
            data = {"model": api.h3.MODEL, "images": ["https://example.invalid/image"],
                    "resolution": spec, "seconds": 5}
            packet = {"body": data, "run": {"test": 1}, "headers": {"Idempotency-Key": "rm_example-s1-a1"}}
            key, encoded, tier, seconds = api.packet_info(packet)
            self.assertEqual((tier, seconds), (price_tier, 5))
            self.assertEqual(json.loads(encoded), data)
            self.assertEqual(key, packet["headers"]["Idempotency-Key"])
            for value in ("rm_example-s2-a1", "rm_example-s1-a2", "new"):
                packet["headers"]["Idempotency-Key"] = value
                with self.assertRaises(ValueError):
                    api.packet_info(packet)

    def test_missing_idempotency_key_and_unknown_tiers_stop(self):
        body = {"model": api.h3.MODEL, "images": ["https://example.invalid/image"],
                "seconds": 5, "resolution": "480p竖"}
        for change in ({}, {"model": "other"}, {"images": []}, {"resolution": "4k"}, {"seconds": 16}):
            with self.assertRaises(ValueError):
                api.packet_info({"run": {"test": 1}, "body": {**body, **change}, "headers": {}})
