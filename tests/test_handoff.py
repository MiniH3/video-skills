"""Check which parts of an annotated local sheet reach a minimal exchange directory."""
from __future__ import annotations

from copy import deepcopy
import importlib.util
import json
import os
from pathlib import Path
import unittest

from support import Case, rewritten
from test_exchange import timeline
from vkit.core import read_doc, file_id, verify
from vkit.exchange import import_timeline
from vkit.handoff import checked_rows, documents, prepare, selection_form, verify_folder
from vkit.shots import sheet


def example(rate="24/1", lang="en"):
    media = timeline(rate)
    plain = sheet(media, [3, 7], confirmed=True, rights="owned", language=lang)
    text = {"observed": "local observation", "framing": "local angle",
            "inferred": "tentative cause", "role": "local interpretation", "sound": "local lyrics"}
    return media, sheet(media, [3, 7], confirmed=True, rights="owned", language=lang,
                        notes={plain["shots"][1]["id"]: text}, description="private project")


class Timeline(Case):
    def setUp(self):
        super().setUp()
        self.media, self.data = example()
        self.form = selection_form(self.data)
        self.form["reviewed"] = True

    def test_no_selection_is_checked_automatically(self):
        form = selection_form(self.data)
        self.assertFalse(form["reviewed"] or form["include_fingerprint"])
        self.reject(documents, self.data, form)
        for row in form["shots"]:
            self.assertTrue(all(row[k] == "" for k in ("seen", "story", "camera")))

    def test_only_time_is_included_when_notes_are_empty(self):
        pair = documents(self.data, self.form)
        self.assertEqual(set(pair), {"VIDEO.md", "video/timeline.md",
                                     "video/shots/01.md","video/shots/02.md","video/shots/03.md"})
        content = "".join(pair.values())
        self.assertNotIn("sha256", content)
        self.assertNotIn(self.media["asset"].split(":")[1][:12], content)
        self.assertIn("video/shots/*.md", content)
        self.assertNotIn(" | ", pair["video/timeline.md"])
        self.assertNotIn(self.data["description"], content)
        for row in self.data["shots"]:
            self.assertNotIn(row["id"], content)
            for key in ("observed", "inferred", "role", "sound", "framing"):
                if row[key]:
                    self.assertNotIn(row[key], content)

    def test_timings_and_explicit_marks(self):
        for i, rate in enumerate(("24/1", "30000/1001", None)):
            for lang in ("zh", "en"):
                media, table = example(rate, lang)
                form = selection_form(table)
                form.update(reviewed=True, include_fingerprint=lang == "zh")
                form["shots"][1].update(seen="An apple", story="打开礼盒", camera="Pan left")
                out = self.output(f"mark{i}-{lang}")
                rec = prepare(out, table, form)
                self.assertEqual(verify(rec, "vs/timeline-receipt-1")["shots"], 3)
                self.assertEqual(rec["fields"], {"story": 1, "seen": 1, "camera": 1})
                contents = out / "exchange"
                note = (contents / "video/timeline.md").read_text()
                self.assertIn(" | story 打开礼盒 | seen An apple | camera Pan left", note)
                self.assertNotIn("local angle", note)
                self.assertEqual({p.relative_to(contents).as_posix():file_id(p)
                                  for p in contents.rglob("*") if p.is_file()}, rec["files"])
                check = import_timeline(contents, media)
                self.assertEqual(check["cuts"], [3, 7])
                self.assertFalse(check["text_imported"])
                self.assertEqual(check["fingerprint"], "matches" if lang=="zh" else "unverified")

    def test_decline_draft_and_unknown_rights(self):
        self.reject(selection_form, rewritten(self.data, confirmed_cuts=False))
        self.reject(selection_form, rewritten(self.data, rights="unknown"))

    def test_recut_or_changed_notes_require_new_selection(self):
        for key in ("description", "language"):
            self.reject(checked_rows, rewritten(self.data, **{key:"zh"}), self.form)
        new = sheet(self.media, [3, 6], previous=self.data, confirmed=True, rights="owned")
        self.reject(documents, new, self.form)
        other = deepcopy(self.data)
        other["shots"][0]["role"] = "different"
        self.reject(documents, other, self.form)

    def test_reordered_unknown_and_omitted_fields(self):
        for k in ("shots", "schema", "basis", "include_fingerprint", "reviewed"):
            form = deepcopy(self.form)
            del form[k]
            self.reject(documents, self.data, form)
        rows = self.form["shots"]
        for selected in (rows[:2],rows[::-1],rows*2,[rows[0]]*3,{},[{},*rows[1:]]):
            self.reject(documents, self.data, dict(self.form, shots=selected))
        for change in ({"source":True},{"include_fingerprint":1},{"reviewed":"true"},{"schema":"x"}):
            self.reject(documents, self.data, {**self.form,**change})
        for key in ("inferred","role","sound","file"):
            x = deepcopy(self.form)
            x["shots"][0][key] = "omit"
            self.reject(documents, self.data, x)

    def test_reject_unsafe_or_unrepresentable_values(self):
        for value in ("two | fields", " leading", "line\nbreak", "<tag>", "x\u2028y", "a\u200eb",
                      "\x60", "u"*38, "word "*59+"!", "/media/file", "local"+"://"+"clip",
                      "a"+"@"+"b", "x\tz", "x\\y", True, None, 42):
            form = deepcopy(self.form)
            form["shots"][0]["story"] = value
            self.reject(documents, self.data, form)

    def test_readback_rejects_extra_and_changed_files(self):
        root = self.output()
        prepare(root, self.data, self.form)
        exchange = root / "exchange"
        files = documents(self.data, self.form)
        verify_folder(exchange, files)
        for stray in ("more", ".history", "video/working.md", "video/shots/04.md"):
            tmp = exchange / stray
            tmp.write_text("unrelated")
            self.reject(verify_folder, exchange, files)
            tmp.unlink()
        entry = exchange / "VIDEO.md"
        entry.write_text("x"+entry.read_text()[1:])
        self.reject(verify_folder, exchange, files)
        entry.unlink()
        self.reject(verify_folder, exchange, files)

    @unittest.skipIf(os.name == "nt", "Local links may require account rights")
    def test_link_in_place_of_expected_note_or_folder(self):
        root = self.output()
        prepare(root, self.data, self.form)
        exchange = root / "exchange"
        files = documents(self.data, self.form)
        for name in ("video/timeline.md", "video/shots/01.md", "video/shots", "video", "VIDEO.md"):
            original = exchange / name
            temp = root / original.name
            original.rename(temp)
            original.symlink_to(temp)
            self.reject(verify_folder, exchange, files)
            original.unlink()
            temp.rename(original)

    def test_cli_export_and_recheck(self):
        args = ("handoff", "--sheet", self.doc("shots.json",self.data))
        self.cli("video-breakdown", *args, output="pick")
        local = self.folder / "pick"
        self.assertEqual(read_doc(local/"selection.json"), selection_form(self.data))
        self.assertIn("local angle", (local/"index.html").read_text())
        selected = self.doc("selected.json", self.form)
        self.cli("video-breakdown", *args, "--selection", selected, output="sent")
        copy = self.folder / "sent/exchange"
        self.cli("video-breakdown", *args, "--selection", selected, "--verify", copy, output="check")
        self.assertEqual(read_doc(self.folder/"check/receipt.json")["mode"],"verified-copy")
        self.assertFalse((self.folder/"check/exchange").exists())
        self.cli("video-breakdown", *args, "--verify", copy, output="missing", deny="same selection")
        self.cli("video-breakdown", *args, "--selection", selected, "--verify", copy,
                 output="sent/exchange/sub/result", deny="outside the copy")
        self.assertFalse((copy/"sub").exists())

    @unittest.skipUnless(importlib.util.find_spec("videomd"), "Optional VIDEO.md reader")
    def test_optional_reader_sees_only_supplied_values(self):
        import videomd
        for count, marked in enumerate((False,True)):
            out = self.output("out"+str(count))
            form = deepcopy(self.form)
            form["include_fingerprint"] = marked
            if marked:
                form["shots"][1].update(seen="An apple", story="Reveal", camera="Pan left")
            prepare(out,self.data,form)
            pack = out / "exchange"
            self.assertEqual(videomd.check(pack), [])
            items = videomd.read(pack)["timeline"]
            self.assertEqual(len(items), 3)
            self.assertEqual(items[1].get("camera"), "Pan left" if marked else None)
            self.assertEqual(items[1].get("story"), "Reveal" if marked else None)
            self.assertEqual(items[1].get("seen"), "An apple" if marked else None)
