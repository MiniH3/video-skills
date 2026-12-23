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
              "X-MiniH3-Source-Version": "0.2.1"}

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

    def conflict(self, job="bk_offline", code="breakdown_in_progress"):
        response = self.connect.return_value.getresponse.return_value
        response.status = 409
        response.read.return_value = json.dumps({
            "error": {"code": code, "message": "private-message", "details": {"job_id": job}},
            "job_id": "bk_ignore"
        }).encode()
        return response

    def test_async_conflict_preserves_the_original_id_and_http_status(self):
        self.conflict()
        for flag in ("", "1"):
            with patch.dict(os.environ, {"MINIH3_NO_SOURCE": flag}):
                code, result = api.tool("breakdown-v1", {"async": True})
            self.assertEqual((code, result), (409, {"job_id": "bk_offline"}))
            path, body, _ = self.check(not flag)
            self.assertEqual((path, json.loads(body)), ("/v1/tools/breakdown-v1", {"async": True}))

    def test_conflict_never_collects_or_prints_the_id(self):
        self.conflict()
        with patch("builtins.print") as shown, patch("builtins.input",
                side_effect=["task", "task_local", "shot", "4", "yes"]):
            job = api.analyze()
        self.assertEqual(job, "bk_offline")
        self.check(True)
        self.assertIn("earlier job", str(shown.call_args_list))
        for private in ("bk_offline", "bk_ignore", "private-message"):
            self.assertNotIn(private, str(shown.call_args_list))

    def test_collection_is_a_separate_unlabelled_request(self):
        response = self.conflict()
        _, record = api.tool("breakdown-v1", {"async": True})
        self.check(True)
        response.status = 202
        response.read.return_value = b'{"status":"processing"}'
        with patch("builtins.print"):
            self.assertIsNone(api.check(record["job_id"]))
        route, body, _ = self.check(False)
        self.assertEqual((route, body), ("/v1/tools/jobs/bk_offline", None))

    def test_other_conflicts_stop_even_with_a_job_id(self):
        for route, code in (("clip-v1", "breakdown_in_progress"), ("breakdown-v1", "fill_limit_reached"),
                            ("breakdown-v1", "other"), ("subtitle-v1", "breakdown_in_progress")):
            self.conflict(code=code)
            with self.assertRaisesRegex(RuntimeError, "Stop"):
                api.tool(route, {"async": True})
            self.check(True)
        self.conflict()
        with self.assertRaisesRegex(RuntimeError, "Stop"):
            api.tool("jobs/bk_offline")
        self.check(False)

    def test_missing_or_incorrect_job_id_never_selects_a_different_operation(self):
        for job in (None, False, 0, {}, [], "bk_", "bk_bad/path", "bk_bad\n", "st_test", "bk_?a", "bk_中文"):
            self.conflict(job)
            with self.assertRaisesRegex(RuntimeError, "No usable async ID"):
                api.tool("breakdown-v1", {"async": True})
            self.check(True)
        r = self.conflict()
        r.read.return_value = b'{"error":{"code":"breakdown_in_progress"},"job_id":"bk_ignore"}'
        with self.assertRaisesRegex(RuntimeError, "No usable async ID"):
            api.tool("breakdown-v1", {"async": True})
        self.check(True)

    def test_non_json_oversized_or_truncated_conflict_stops_privately(self):
        r = self.conflict()
        r.headers.get_content_type.return_value = "text/html"
        with self.assertRaisesRegex(RuntimeError, "Stop"):
            api.tool("breakdown-v1", {})
        self.check(True)
        r.headers.get_content_type.return_value = "application/json"
        for raw in (b"private-message", b'{"broken":', b'{}', b'[]', b'{"error":"wrong"}',
                    b" " * 65537, b"\xff\xff", b'{"error":{"details":{"job_id":"bk_wrong"}}}'):
            r.read.return_value = raw
            with self.assertRaisesRegex(RuntimeError, "Stop") as exc:
                api.tool("breakdown-v1", {"async": True})
            self.assertNotIn("private", str(exc.exception))
            self.check(True)
            r.read.assert_called_with(65537)
        r.read.side_effect = TimeoutError("private-message")
        with self.assertRaisesRegex(RuntimeError, "Stop"):
            api.tool("breakdown-v1", {})
        self.check(True)

    def test_private_project_receipt_avoids_resubmission_after_409(self):
        self.conflict()
        with patch.object(api, "private_dir", return_value=self.folder), patch("builtins.print"), \
                patch("builtins.input", side_effect=["task", "task_local", "shot", "12", "yes", "yes", "no"]):
            self.assertEqual(api.project_analysis(), "bk_offline")
            self.check(True)
            self.assertEqual(api.project_analysis(resume_only=True), "bk_offline")
            with self.assertRaisesRegex(ValueError, "Cancelled"):
                api.project_analysis()
        self.assertEqual(json.loads((self.folder / "analysis-job.json").read_bytes()), {"job": "bk_offline"})
        self.assertFalse(self.requests)

    def test_normal_analysis_is_saved_and_never_collected_automatically(self):
        r = self.conflict()
        r.status = 202
        r.read.return_value = b'{"job_id":"bk_original"}'
        with patch.object(api, "private_dir", return_value=self.folder), patch("builtins.print"), \
                patch("builtins.input", side_effect=["task", "task_local", "all", "61", "yes", "yes"]):
            self.assertEqual(api.project_analysis(), "bk_original")
            self.check(True)
            self.assertEqual(api.project_analysis(), "bk_original")
            self.assertFalse(self.requests)

    def test_reopening_with_no_receipt_stops_without_prompt_or_request(self):
        with patch.object(api, "private_dir", return_value=self.folder), patch("builtins.input") as ask:
            with self.assertRaisesRegex(RuntimeError, "No saved"):
                api.project_analysis(resume_only=True)
            ask.assert_not_called()
        self.assertFalse(self.requests)

    def test_bad_receipt_or_lost_response_stops_before_another_order(self):
        saved = self.folder / "analysis-job.json"
        with patch.object(api, "private_dir", return_value=self.folder), patch("builtins.input") as ask:
            for raw in ("", "[]", '{"job":"st_wrong"}', '{"job":"bk_../"}', " " * 5000):
                saved.write_text(raw)
                with self.assertRaisesRegex(RuntimeError, "analysis-job.json"):
                    api.project_analysis()
            saved.unlink()
            (self.folder / "analysis-attempt.json").write_text("{}")
            with self.assertRaisesRegex(RuntimeError, "No saved"):
                api.project_analysis()
            ask.assert_not_called()
        self.assertFalse(self.requests)

    def test_inconclusive_submission_survives_a_restart(self):
        response = self.conflict()
        response.status = 202
        response.read.return_value = b'{"job_id":null}'
        with patch.object(api, "private_dir", return_value=self.folder), patch("builtins.print"), \
                patch("builtins.input", side_effect=["task", "task_local", "shot", "5", "yes"]):
            with self.assertRaisesRegex(RuntimeError, "Check your original"):
                api.project_analysis()
            self.check(True)
            (self.folder / "analysis-attempt.json").read_text()
            self.assertFalse((self.folder / "analysis-job.json").exists())
            with self.assertRaisesRegex(RuntimeError, "No saved"):
                api.project_analysis()
            self.assertFalse(self.requests)

    def test_declined_price_leaves_no_attempt(self):
        with patch.object(api, "private_dir", return_value=self.folder), patch("builtins.print"), \
                patch("builtins.input", side_effect=["task", "task_local", "shot", "5", "no"]):
            with self.assertRaisesRegex(ValueError, "Cancelled"):
                api.project_analysis()
        self.assertFalse((self.folder / "analysis-attempt.json").exists())
        self.assertFalse(self.requests)

    def test_unavailable_job_preserves_the_id_without_resubmitting(self):
        response = self.conflict(code="job_lookup_failed")
        response.status = 503
        response.getheader.return_value = "31"
        with patch("builtins.print") as shown, self.assertRaisesRegex(RuntimeError, "503 job_lookup_failed") as exc:
            api.check("bk_original")
        shown.assert_called_once_with("Retry-After", "31")
        self.assertNotIn("private-message", str(exc.exception))
        self.assertEqual(self.check(False)[:2], ("/v1/tools/jobs/bk_original", None))
        response.status = 200
        response.read.return_value = b'{"status":"done","contents":{"shot":{}}}'
        response.getheader.return_value = None
        with patch("builtins.print"):
            self.assertEqual(api.check("bk_original")["contents"], {"shot": {}})
        self.assertEqual(self.check(False)[:2], ("/v1/tools/jobs/bk_original", None))

    def test_interrupted_tool_never_promises_a_refund_or_resubmits(self):
        for job in ("bk_sample", "st_sample", "qc_sample", "ad_sample", "pd_sample", "cl_sample", "bg_sample"):
            response = self.conflict(code="job_interrupted")
            response.status = 500
            with self.assertRaisesRegex(RuntimeError, "500 job_interrupted") as exc:
                api.check(job)
            self.assertIn("support", str(exc.exception))
            self.assertNotIn(job, str(exc.exception))
            self.assertNotIn("private-message", str(exc.exception))
            self.assertEqual(self.check(False)[:2], ("/v1/tools/jobs/" + job, None))

    def test_unknown_or_expired_job_never_suggests_a_new_order(self):
        response = self.conflict(code="job_not_found")
        response.status = 404
        with self.assertRaisesRegex(RuntimeError, "404 job_not_found") as exc:
            api.check("pd_original")
        self.assertIn("24 h", str(exc.exception))
        self.assertEqual(self.check(False)[:2], ("/v1/tools/jobs/pd_original", None))

    def test_collection_quota_shortfall_keeps_the_first_job(self):
        for job in ("pd_original", "bk_original", "ad_original"):
            response = self.conflict(code="insufficient_user_quota")
            response.status = 403
            with patch("builtins.print") as shown, self.assertRaisesRegex(RuntimeError, "403 insufficient_user_quota") as exc:
                api.check(job)
            self.assertIn("approve", str(exc.exception))
            self.assertNotIn(job, str(exc.exception))
            self.assertEqual(self.check(False)[:2], ("/v1/tools/jobs/" + job, None))
            shown.assert_not_called()

    def test_unknown_403_never_suggests_funding(self):
        response = self.conflict(code="permission_denied")
        response.status = 403
        with self.assertRaisesRegex(RuntimeError, "Stop") as exc:
            api.check("pd_original")
        self.assertNotIn("balance", str(exc.exception))
        self.check(False)

    def test_quota_failure_on_submit_is_not_a_receipt(self):
        response = self.conflict(code="insufficient_user_quota")
        response.status = 403
        with self.assertRaisesRegex(RuntimeError, "Stop") as exc:
            api.tool("subtitle-v1", {"async": True})
        self.assertNotIn("job ID", str(exc.exception))
        self.check(True)

    def test_job_errors_require_a_matching_status_and_code(self):
        for status, code in ((500, "job_lookup_failed"), (503, "job_interrupted"), (503, "other"),
                             (404, "job_interrupted"), (500, "job_not_found")):
            response = self.conflict(code=code)
            response.status = status
            with self.assertRaisesRegex(RuntimeError, "Stop"):
                api.check("bk_a")
            self.check(False)

    def test_job_lookup_errors_do_not_apply_to_paid_posts(self):
        for status, code in ((503, "job_lookup_failed"), (500, "job_interrupted"), (404, "job_not_found")):
            response = self.conflict(code=code)
            response.status = status
            with self.assertRaisesRegex(RuntimeError, "Stop"):
                api.tool("subtitle-v1", {"async": True})
            self.check(True)

    def test_unexpected_error_response_cannot_print_private_fields(self):
        response = self.conflict(code="job_lookup_failed")
        response.status = 503
        response.getheader.return_value = "private-header-value"
        for malformed in (None, [], "problem", {"code": []}, {"code": None}):
            response.read.return_value = json.dumps({"error": malformed, "job_id": "private"}).encode()
            with patch("builtins.print") as shown, self.assertRaisesRegex(RuntimeError, "Stop") as exc:
                api.check("st_id")
            shown.assert_not_called()
            self.assertNotIn("private", str(exc.exception))
            self.check(False)

    def test_interrupted_receipt_survives_resume_only(self):
        response = self.conflict(code="job_interrupted")
        response.status = 500
        saved = self.folder / "analysis-job.json"
        saved.write_text('{"job":"bk_a"}')
        with patch.object(api, "private_dir", return_value=self.folder), patch("builtins.input", return_value="yes"):
            job = api.project_analysis(resume_only=True)
            with self.assertRaisesRegex(RuntimeError, "job_interrupted"):
                api.check(job)
            self.assertEqual(self.check(False)[:2], ("/v1/tools/jobs/bk_a", None))
            self.assertEqual(api.project_analysis(resume_only=True), "bk_a")
        self.assertFalse(self.requests)
        self.assertEqual(saved.read_text(), '{"job":"bk_a"}')

    def test_missing_key_cannot_create_an_attempt(self):
        with patch.object(api, "private_dir", return_value=self.folder), patch("builtins.print"), \
                patch.dict(os.environ, {"MINIH3_API_KEY": ""}), \
                patch("builtins.input", side_effect=["task", "task_local", "shot", "4", "yes"]):
            with self.assertRaisesRegex(ValueError, "MINIH3_API_KEY"):
                api.project_analysis()
        self.assertFalse((self.folder / "analysis-attempt.json").exists())
        self.assertFalse(self.requests)

    def test_attempt_marker_is_exclusive_at_the_point_of_submission(self):
        marker = self.folder / "analysis-attempt.json"
        answers = iter(["task", "task_local", "shot", "8", "yes"])

        def respond(prompt):
            value = next(answers)
            if value == "yes":
                marker.write_text("other process")
            return value

        with patch.object(api, "private_dir", return_value=self.folder), patch("builtins.print"), \
                patch("builtins.input", side_effect=respond), self.assertRaises(FileExistsError):
            api.project_analysis()
        self.assertEqual(marker.read_text(), "other process")
        self.assertFalse(self.requests)

    def test_attempt_is_durable_when_post_loses_its_response(self):
        self.connect.return_value.getresponse.side_effect = TimeoutError("offline timeout")
        with patch.object(api, "private_dir", return_value=self.folder), patch("builtins.print"), \
                patch("builtins.input", side_effect=["task", "task_local", "shot", "4", "yes"]):
            with self.assertRaises(TimeoutError):
                api.project_analysis()
            self.check(True)
            with self.assertRaisesRegex(RuntimeError, "No saved"):
                api.project_analysis()
            self.assertFalse(self.requests)
        self.assertEqual(json.loads((self.folder / "analysis-attempt.json").read_text()),
                         {"submission_attempted": True})

    def test_saved_report_takes_priority_without_a_key_or_remote_call(self):
        saved = {"breakdown_id": "bi_checked", "run_id": "bk_run",
                 "contents": {"shot": {"record_id": "rc_local", "coverage": "full"}}}
        with patch.object(api, "private_dir", return_value=self.folder), \
                patch.dict(os.environ, {"MINIH3_API_KEY": ""}), patch("builtins.print") as show, \
                patch("builtins.input") as ask:
            (self.folder / "analysis.json").write_text(json.dumps(saved))
            (self.folder / "analysis-job.json").write_text('{"job":"bk_local"}')
            self.assertEqual(api.saved_analysis(), saved)
            for resume in (True, False):
                with self.assertRaisesRegex(RuntimeError, "saved_analysis"):
                    api.project_analysis(resume_only=resume)
            show.assert_not_called()
            ask.assert_not_called()
            self.assertFalse(self.requests)

    def test_broken_local_copy_never_falls_back_to_a_paid_request(self):
        path = self.folder / "analysis.json"
        with patch.object(api, "private_dir", return_value=self.folder), patch("builtins.input") as ask:
            for raw in ("{}", "[]", "not-json", '{"breakdown_id":"st_wrong","contents":{"shot":{}}}',
                        '{"breakdown_id":"bi_local","contents":{"shot":"wrong"}}',
                        '{"error":"private","breakdown_id":"bi_ok","contents":{"shot":{}}}'):
                path.write_text(raw)
                with self.assertRaises(RuntimeError):
                    api.saved_analysis()
                with self.assertRaisesRegex(RuntimeError, "saved_analysis"):
                    api.project_analysis()
                self.assertEqual(path.read_text(), raw)
            ask.assert_not_called()
            self.assertFalse(self.requests)

    def test_saved_report_refuses_missing_or_symlinked_input(self):
        with patch.object(api, "private_dir", return_value=self.folder):
            with self.assertRaises(RuntimeError):
                api.saved_analysis()
            if os.name == "posix":
                f = self.folder / "other.json"
                f.write_text('{"breakdown_id":"bi_valid","contents":{"shot":{}}}')
                (self.folder / "analysis.json").symlink_to(f)
                with self.assertRaises(RuntimeError):
                    api.saved_analysis()
            self.assertFalse(self.requests)

    def test_standalone_guide_matches_the_session(self):
        page = (ROOT / "guides/workflow.md").read_text(encoding="utf-8")
        setup = page.split("```python\n", 1)[1].split("```", 1)[0]
        self.assertNotIn("x-minih3-skill-version", setup.lower())
        # Compare source without executing code from a Markdown file.
        import inspect
        self.assertIn(f'VIDEO_SKILLS_VERSION = "{api.h3.VIDEO_SKILLS_VERSION}"', setup)
        for func in (api.source_headers, api._safe_error, api._check_lookup_error,
                     api._existing_breakdown, api._request, api.tool):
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
