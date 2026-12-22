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


class RequestLabels(Case):
    """Inspect the bytes and headers at the HTTP boundary without making a request."""

    labels = {"X-MiniH3-Source": "github-video-skills",
              "X-MiniH3-Source-Version": "0.2.0"}

    def setUp(self):
        super().setUp()
        env = patch.dict(os.environ, {"MINIH3_API_KEY": "offline", "MINIH3_NO_SOURCE": "",
                                      "MINIH3_SOURCE": "private", "MINIH3_SOURCE_VERSION": "local"})
        env.start()
        self.addCleanup(env.stop)
        guard = patch("http.client.HTTPSConnection", autospec=True)
        self.connect = guard.start()
        self.addCleanup(guard.stop)
        self.requests = []

        def capture(method, url, body=None, headers=None):
            host = self.connect.call_args.args[0]
            self.requests.append((host, method, url, body, headers.copy()))

        conn = self.connect.return_value
        conn.request.side_effect = capture
        response = conn.getresponse.return_value
        response.status = 200
        response.getheader.return_value = None
        response.headers.get_content_type.return_value = "application/json"
        response.read.return_value = b'{"id":"task_offline"}'

    def check(self, marked):
        self.assertEqual(len(self.requests), 1)
        host, method, path, body, headers = self.requests.pop()
        labels = {k: v for k, v in headers.items() if k.lower().startswith("x-")}
        self.assertEqual(labels, self.labels if marked else {})
        if marked:
            self.assertEqual((host, method), ("api.minih3.dev", "POST"))
        return path, body, headers

    def test_only_new_tool_work(self):
        for route in ("breakdown-v1", "fetch-kuaishou-v1", "clip-v1", "qc-v1", "subtitle-v1", "bgm-v1"):
            api.tool(route, {"async": True})
            self.check(True)
        for stage in ("outline", "script", "shots", "all"):
            api.tool("adapt-v1", {"stage": stage})
            self.check(True)

    def test_no_new_attribution_on_recovery_or_upload(self):
        api.tool("jobs/known")
        self.check(False)
        for route, body in [("records", {"action": "get"}), ("records", {"action": "report"}),
                            ("adapt-v1", {"stage": "intake"}),
                            ("adapt-v1", {"stage": "script", "edits": [{}]})]:
            api.tool(route, body)
            self.check(False)
        for action in ("start", "plan", "approve_budget", "submit_body", "resume", "next", "record"):
            api.tool("remake-v1", {"action": action})
            self.check(False)
        for path in ("/uploads", "/uploads?for=music"):
            api._request(path, b"local")
            self.check(False)

    def test_edit_key_and_payload_are_identical_when_disabled(self):
        data = {"action": "join", "seconds": 5}
        rid = "a" * 32
        api.tool("clip-v1", data, rid)
        path, body, headers = self.check(True)
        self.assertEqual(headers["Idempotency-Key"], rid)
        self.assertEqual(json.loads(body), data)
        with patch.dict(os.environ, {"MINIH3_NO_SOURCE": "1"}):
            api.tool("clip-v1", data, rid)
        other, raw, plain = self.check(False)
        self.assertEqual((other, raw, {**plain, **self.labels}), (path, body, headers))

    def test_video_submission_does_not_mutate_headers_or_tag_later_reads(self):
        h3 = api.h3
        headers = {"Content-Type": "application/json", "Idempotency-Key": "offline"}
        for flag in ("", "1"):
            with patch.dict(os.environ, {"MINIH3_NO_SOURCE": flag}):
                with h3.request("POST", h3.VIDEOS, headers, b"{}"):
                    pass
            path, body, sent = self.check(not flag)
            self.assertEqual((path, body, sent["Idempotency-Key"]), (h3.VIDEOS, b"{}", "offline"))
            self.assertEqual(len(headers), 2)
        for url in ("/v1/videos?limit=5", "/v1/videos/task_offline/content"):
            with h3.request("GET", url, headers):
                pass
            self.check(False)

    def test_first_segment_uses_only_the_original_key_and_cannot_be_resent(self):
        packet = {"body": {"model": api.h3.MODEL, "resolution": "480p横", "seconds": 5,
                           "images": ["https://example.invalid/image"]}, "run": {"test": 1},
                  "headers": {"Idempotency-Key": "rm_example-s1-a1", "X-MiniH3-Source": "ignored"}}
        with patch.object(api, "private_dir", return_value=self.folder), \
                patch.object(api, "read_packet", return_value=packet), \
                patch.object(api.h3, "price", return_value="0.060"), \
                patch("builtins.print"), patch("builtins.input", side_effect=["0.060", "yes"]):
            api.send_first()
            path, body, headers = self.check(True)
            self.assertEqual(path, "/v1/videos")
            self.assertEqual(json.loads(body), packet["body"])
            self.assertEqual(headers["Idempotency-Key"], packet["headers"]["Idempotency-Key"])
            with patch.dict(os.environ, {"MINIH3_NO_SOURCE": "1"}), self.assertRaises(ValueError):
                api.send_first()
            self.assertFalse(self.requests)

    def test_labelled_and_unlabelled_calls_use_the_same_failure_path(self):
        self.connect.return_value.getresponse.return_value.status = 400
        for flag in ("", "1"):
            with patch.dict(os.environ, {"MINIH3_NO_SOURCE": flag}):
                with self.assertRaisesRegex(RuntimeError, "Stop"):
                    api.tool("breakdown-v1", {})
            self.check(not flag)

    def test_standalone_guide_matches_the_session(self):
        page = (ROOT / "guides/workflow.md").read_text(encoding="utf-8")
        setup = page.split("```python\n", 1)[1].split("```", 1)[0]
        self.assertNotIn("x-minih3-skill-version", setup.lower())
        # Compare source without executing code from a Markdown file.
        import inspect
        self.assertIn(f'VIDEO_SKILLS_VERSION = "{api.h3.VIDEO_SKILLS_VERSION}"', setup)
        for func in (api.source_headers, api._request, api.tool):
            self.assertIn(inspect.getsource(func).strip(), setup)

    def test_skill_exports_and_examples_use_the_release_they_ship_with(self):
        from vkit import __version__
        from export_skills import SKILLS
        self.assertEqual(api.source_headers()["X-MiniH3-Source-Version"], __version__)
        examples = ["START.md", "START.zh-CN.md", "guides/product-shot.md"]
        for skill in SKILLS:
            examples.extend([f"skills/{skill}/SKILL.md", f"skills/{skill}/references/guide.zh.md"])
        for name in examples:
            doc = (ROOT / name).read_text(encoding="utf-8")
            self.assertIn("MINIH3_SOURCE=github-video-skills", doc, name)
            self.assertIn(f"MINIH3_SOURCE_VERSION={__version__}", doc, name)
        direct = (ROOT / "guides/api.md").read_text(encoding="utf-8")
        self.assertNotIn("x-minih3-skill-version", direct.lower())
        for name, value in api.source_headers().items():
            self.assertEqual(direct.count(f"-H '{name}: {value}'"), 1)

    def test_direct_requests_do_not_claim_an_official_pack_version(self):
        labels = api.source_headers()
        self.assertRegex(labels["X-MiniH3-Source"], r"^[a-z0-9-]{1,40}$")
        self.assertRegex(labels["X-MiniH3-Source-Version"], r"^[a-zA-Z0-9.-]{1,20}$")
        for flag in ("", "1"):
            with patch.dict(os.environ, {"MINIH3_NO_SOURCE": flag}):
                api.tool("remake-v1", {"action": "start"})
                self.check(False)
                api.tool("adapt-v1", {"stage": "outline"})
                self.check(not flag)
                with api.h3.request("POST", api.h3.VIDEOS, api.h3.auth(), b"{}"):
                    pass
                _, _, headers = self.check(not flag)
                self.assertFalse(any(k.lower() == "x-minih3-skill-version" for k in headers))
