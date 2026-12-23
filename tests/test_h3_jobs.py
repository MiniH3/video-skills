"""Offline request/response boundaries. Never start a job or present samples as paid results."""
from concurrent.futures import ThreadPoolExecutor
from email import policy
from email.parser import BytesParser
import json
import os
from types import SimpleNamespace
from unittest.mock import patch

from support import Case, ROOT
from vkit.core import Problem
import h3_job as job


class Preflight(Case):
    def setUp(self):
        super().setUp()
        guard = patch("http.client.HTTPSConnection.request", side_effect=AssertionError("No network in tests"))
        self.addCleanup(guard.stop)
        guard.start()
        self.prompt = self.folder / "prompt.txt"
        self.prompt.write_text("Hold <Picture 1> still. 保留形状。", encoding="utf8")
        self.args = SimpleNamespace(image=ROOT / "examples/field-test/hook.jpg", prompt_file=self.prompt,
                                    tier="480p", orientation="1:1", seconds=5, allow_upload=True,
                                    approve_usd="0.060", out=self.folder / "local review")
        self.inputs = job.inspect_inputs(self.args)

    def stored(self):
        plan = job.spec(self.inputs, "480p", "1:1", 5)
        plan["estimate_usd"] = "0.060"
        self.args.out.mkdir()
        job.save_once(self.args.out / "quote.json", plan)
        return plan

    def test_single_image_form_is_complete_and_has_no_locator(self):
        plan = job.spec(self.inputs, "480p", "1:1", 5)
        content_type, data = job.multipart(plan, self.inputs)
        message = BytesParser(policy=policy.default).parsebytes(
            b"Content-Type: " + content_type.encode() + b"\r\n\r\n" + data)
        fields = [(item.get_param("name", header="content-disposition"), item.get_payload(decode=True))
                  for item in message.iter_parts()]
        self.assertEqual(fields, [
            ("model", b"minimax-h3-ref2va-plus"), ("resolution", b"480p"),
            ("orientation", b"1:1"), ("seconds", b"5"), ("prompt", self.prompt.read_bytes()),
            ("input_reference", self.args.image.read_bytes())])
        self.assertNotIn(str(ROOT).encode(), data)
        self.assertNotIn(b"Authorization", data)

    def test_changed_reference_or_prompt_stops_before_quote_or_upload(self):
        self.stored()
        self.args.image = ROOT / "examples/field-test/lantern.png"
        self.reject(job.checked_plan, self.args.out, self.args)
        self.args.image = ROOT / "examples/field-test/hook.jpg"
        self.prompt.write_text("Spin <Picture 1>", encoding="utf8")
        self.reject(job.checked_plan, self.args.out, self.args)
        self.assertFalse((self.args.out / "request.json").exists())

    def test_missing_or_unavailable_slot(self):
        for item in ("", "A photo", "<Picture 2>", "<Picture 1> <Audio 1>", "<Picture 1> <Picture 2>"):
            self.prompt.write_text(item)
            self.reject(job.inspect_inputs, self.args)
        self.args.image = self.prompt
        self.reject(job.inspect_inputs, self.args)

    def test_wrong_price_or_changed_live_price_cannot_advance(self):
        self.stored()
        for cap in ("0", "-1", "Infinity", "0.061", "0.059", "6e-2"):
            self.args.approve_usd = cap
            self.reject(job.checked_plan, self.args.out, self.args)
        self.args.approve_usd = "0.060"
        with patch.object(job, "price", return_value="0.065"):
            self.reject(job.checked_plan, self.args.out, self.args)
        self.assertFalse((self.args.out / "request.json").exists())

    def test_saved_intent_is_exclusive_even_under_concurrency(self):
        fn = self.folder / "intent.json"

        def attempt(n):
            try:
                job.save_once(fn, {"sequence": n})
                return n
            except Problem:
                return None
        with ThreadPoolExecutor(4) as pool:
            successes = [n for n in pool.map(attempt, range(10)) if n is not None]
        self.assertEqual(successes, [json.loads(fn.read_text())["sequence"]])
        if os.name == "posix":
            self.assertEqual(fn.stat().st_mode & 0o077, 0)

    def test_incomplete_local_marker_blocks_all_submissions(self):
        self.stored()
        (self.args.out / "request.json").touch()
        self.reject(job.checked_plan, self.args.out, self.args)
        self.reject(job.lookup, self.args.out)

    def test_existing_receipt_without_request_blocks_resubmission(self):
        self.stored()
        folder = self.args.out
        for name in ("accepted.json", "first-request.json", "first-result.json"):
            for content in (b"", b'{"id":"task_A"}'):
                with self.subTest(name=name, empty=not content):
                    receipt = folder / name
                    receipt.write_bytes(content)
                    with patch.object(job, "price") as quote, patch.object(job, "auth") as auth, \
                            patch.object(job, "request") as send:
                        self.reject(job.submit, folder, self.args)
                        quote.assert_not_called()
                        auth.assert_not_called()
                        send.assert_not_called()
                    self.assertEqual(receipt.read_bytes(), content)
                    self.assertFalse((folder / "request.json").exists())
                    receipt.unlink()

    def test_receipt_restored_during_quote_stops_before_sending(self):
        self.stored()
        folder = self.args.out

        def restore(*args):
            job.save_once(folder / "accepted.json", {"id": "task_A"})
            return "0.060"

        with patch.object(job, "price", side_effect=restore), patch.object(job, "auth", return_value={}), \
                patch.object(job, "request") as send:
            with self.assertRaisesRegex(Problem, "Prior order files"):
                job.submit(folder, self.args)
            send.assert_not_called()
        self.assertTrue((folder / "accepted.json").is_file())
        self.assertFalse((folder / "request.json").exists())

    def test_missing_credential_and_unsafe_path(self):
        with patch.dict(os.environ, {}, clear=True):
            self.reject(job.auth)
        self.reject(job.private_path, ROOT / "work")
        self.reject(job.task_id, {"id": "invalid/id"})
        self.reject(job.lookup_request, "ref?token=bad")

    def test_timeout_then_opt_out_cannot_create_a_second_job(self):
        self.stored()
        folder = self.args.out
        with patch.object(job, "price", return_value="0.060"), \
                patch.dict(os.environ, {"MINIH3_API_KEY": "offline", "MINIH3_NO_SOURCE": ""}), \
                patch("http.client.HTTPSConnection") as connect:
            conn = connect.return_value
            conn.getresponse.side_effect = TimeoutError()
            self.reject(job.submit, folder, self.args)
            os.environ["MINIH3_NO_SOURCE"] = "1"
            self.reject(job.submit, folder, self.args)
            conn.request.assert_called_once()
            sent = conn.request.call_args.kwargs["headers"]
            record = json.loads((folder / "request.json").read_text())
            self.assertEqual(record, {"request": sent["Idempotency-Key"]})
            self.assertEqual(sent["X-MiniH3-Source"], "github-video-skills")
            self.assertEqual(sent["X-MiniH3-Source-Version"], job.VIDEO_SKILLS_VERSION)
            self.assertFalse((folder / "accepted.json").exists())

    def test_existing_download_cannot_be_replaced(self):
        self.stored()
        self.args.key = "fetch"
        self.args.run = self.args.out
        self.args.out = self.folder / "mine.mp4"
        self.args.out.write_bytes(b"keep")
        self.reject(job.dispatch, self.args)
        self.assertEqual(self.args.out.read_bytes(), b"keep")

    def test_decodable_and_truncated_output(self):
        f = ROOT / "examples/field-test/hook-480.mp4"
        self.assertEqual(job.check_mp4(f)["nb_read_frames"], 124)
        bad = self.folder / "stub.mp4"
        bad.write_bytes(f.read_bytes()[:33])
        self.reject(job.check_mp4, bad)

    def test_only_supported_settings(self):
        for tier, orientation, seconds in (("4k", "1:1", 5), ("480p", "16:9", 5),
                                           ("480p", "1:1", 0), ("480p", "1:1", 16)):
            self.reject(job.spec, self.inputs, tier, orientation, seconds)


class Retrieval(Case):
    """Local read interruption tests. Never contact a server or upload a file."""

    @classmethod
    def setUpClass(cls):
        cls.stream = (ROOT / "examples/field-test/hook-480.mp4").read_bytes()

    def setUp(self):
        super().setUp()
        from pathlib import Path
        from tempfile import TemporaryDirectory
        # Like a real user, keep downloads outside the checkout even for tests/run.py work/...
        outside = TemporaryDirectory(prefix="private h3 download ")
        self.addCleanup(outside.cleanup)
        self.folder = Path(outside.name)
        self.ident = "task_this-is-a-local-example"
        self.path = self.folder / "clip.mp4"
        self.cache = job.cache_path(self.ident, self.path)
        self.auth = patch.object(job, "auth", return_value={})
        self.auth.start()
        self.addCleanup(self.auth.stop)
        forbid = patch("http.client.HTTPSConnection.request", side_effect=AssertionError("network"))
        self.addCleanup(forbid.stop)
        forbid.start()

    def response(self, content, code=200, declared=None, tag='"sample"', interval=None, mime="video/mp4"):
        from email.message import Message
        from io import BytesIO
        h = Message()
        h["Content-Type"] = mime
        if declared is not False:
            h["Content-Length"] = str(len(content) if declared is None else declared)
        if tag:
            h["ETag"] = tag
        if interval:
            h["Content-Range"] = interval
        b = BytesIO(content)
        return SimpleNamespace(headers=h, getheader=h.get, read=b.read, read1=b.read1, status=code)

    def get(self, response, offset=0, ident=None):
        from contextlib import contextmanager
        order = ident or self.ident
        @contextmanager
        def send(method, endpoint, headers):
            self.assertEqual((method, endpoint), ("GET", job.VIDEOS + "/" + order + "/content"))
            self.assertEqual(headers.get("Range"), f"bytes={offset}-" if offset else None)
            self.assertEqual(headers["Accept-Encoding"], "identity")
            yield response
        with patch.object(job, "request", send):
            return job.fetch_completed(order, self.path)

    def cut(self, n=811):
        with self.assertRaisesRegex(Problem, "Partial file saved"):
            self.get(self.response(self.stream[:n], declared=len(self.stream)))
        self.assertFalse(self.path.exists())
        stored = self.cache.read_bytes()
        self.assertEqual(stored.split(b"\n", 1)[1], self.stream[:n])
        self.assertNotIn(self.ident.encode(), stored)
        self.assertNotIn(b'"sample"', stored)
        self.assertNotIn(self.ident, self.cache.name)
        if os.name == "posix":
            self.assertEqual(self.cache.stat().st_mode & 0o777, 0o600)
        return n

    def range(self, n):
        return f"bytes {n}-{len(self.stream)-1}/{len(self.stream)}"

    def test_three_gets_recover_same_bytes_without_restarting(self):
        n = self.cut()
        second = self.response(self.stream[n:10032], 206, len(self.stream)-n, interval=self.range(n))
        with self.assertRaisesRegex(Problem, "Partial file saved"):
            self.get(second, n)
        n = 10032
        result = self.get(self.response(self.stream[n:], 206, interval=self.range(n)), n)
        self.assertEqual(result["resumed_from"], n)
        self.assertEqual(self.stream, self.path.read_bytes())
        self.assertFalse(self.cache.exists())
        with self.assertRaises(Problem):
            self.get(self.response(b"new"))
        self.assertEqual(self.stream, self.path.read_bytes())

    def test_whole_response_to_range_replaces_only_the_partial(self):
        n = self.cut()
        video = (ROOT / "examples/field-test/hook-768.mp4").read_bytes()
        report = self.get(self.response(video, tag='"other"'), n)
        self.assertEqual(report["resumed_from"], 0)
        self.assertEqual(self.path.read_bytes(), video)
        self.assertFalse(self.cache.exists())

    def test_no_range_without_strong_tag_and_length(self):
        for tag in [None, 'W/"old"', 'unquoted', '""']:
            with self.subTest(tag=tag), self.assertRaises(Problem):
                self.get(self.response(self.stream[:300], declared=len(self.stream), tag=tag))
            self.assertFalse(self.cache.exists())
        response = self.response(b"", declared=False)
        with patch.object(response, "read1", side_effect=ConnectionResetError), self.assertRaises(Problem):
            self.get(response)
        self.assertFalse(self.path.exists())
        self.assertFalse(self.cache.exists())

    def test_wrong_range_never_combines_versions(self):
        n = self.cut()
        saved = self.cache.read_bytes()
        for kw in ({"tag":'"other"'}, {"tag":None}, {"tag":'W/"sample"'}, {"interval":self.range(n-1)},
                   {"interval":"bytes 811-999/1000"}, {"interval":None}, {"mime":"text/html"},
                   {"declared":123}, {"code":200}, {"code":202}, {"declared":job.MAX_FILE+1}):
            cfg = dict(code=206, interval=self.range(n))
            cfg.update(kw)
            with self.subTest(kw=kw), self.assertRaises(Problem):
                self.get(self.response(self.stream[n:], **cfg), n)
            self.assertEqual(self.cache.read_bytes(), saved)
            self.assertFalse(self.path.exists())

    def test_unexpected_partial_without_prior_is_rejected(self):
        with self.assertRaises(Problem):
            self.get(self.response(self.stream, 206, interval=self.range(0)))
        self.assertFalse(self.path.exists())

    def test_other_job_never_uses_stale_partial(self):
        self.cut()
        before = self.cache.read_bytes()
        self.get(self.response(self.stream), ident="task_other")
        self.assertEqual(before, self.cache.read_bytes())
        self.assertEqual(self.path.read_bytes(), self.stream)

    def test_corrupt_partial_rejected_before_http(self):
        self.cut()
        self.cache.write_bytes(self.cache.read_bytes()[:-2]+b"xy")
        with patch.object(job, "request", side_effect=AssertionError("should not request")):
            with self.assertRaises(Problem):
                job.fetch_completed(self.ident, self.path)
        self.assertFalse(self.path.exists())

    def test_dangling_link_is_not_replaced(self):
        try:
            self.cache.symlink_to(self.folder / "other")
        except OSError:
            self.skipTest("no symbolic links")
        with self.assertRaises(Problem):
            self.get(self.response(self.stream))
        self.assertTrue(self.cache.is_symlink())
        self.assertFalse(self.path.exists())

    def test_keyboard_interrupt_preserves_partial(self):
        response = self.response(b"", declared=len(self.stream))
        with patch.object(response, "read1", side_effect=[self.stream[:127], KeyboardInterrupt]):
            with self.assertRaises(KeyboardInterrupt):
                self.get(response)
        self.assertFalse(self.path.exists())
        out = self.get(self.response(self.stream[127:], 206, interval=self.range(127)), 127)
        self.assertEqual(out["resumed_from"],127)
        self.assertEqual(self.path.read_bytes(),self.stream)

    def test_oversize_or_malformed_file_not_published(self):
        for response in [self.response(self.stream, declared=job.MAX_FILE+1), self.response(b"invalid"),
                         self.response(self.stream,declared=2),self.response(self.stream, mime="text/plain")]:
            with self.assertRaises(Problem):
                self.get(response)
            self.assertFalse(self.path.exists())

    def test_cannot_resume_from_cache_for_another_output_name(self):
        self.cut()
        other = self.folder / "other.mp4"
        other_cache = job.cache_path(self.ident, other)
        other_cache.write_bytes(self.cache.read_bytes())
        other_cache.chmod(0o600)
        with self.assertRaises(Problem):
            job.fetch_completed(self.ident, other)
        self.assertFalse(other.exists())
