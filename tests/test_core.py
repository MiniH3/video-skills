"""Local file, JSON, exact timing and delivery guarantees."""
from __future__ import annotations
from fractions import Fraction
import subprocess
from unittest.mock import patch

from support import Case
from vkit import core as c


class Data(Case):
    def test_reject_duplicate_json_nested(self):
        for text in ('{"id":"x","id":"y"}','[{"a":1,"\\u0061":2}]','{"z":2,"nest":{"a":0,"a":0}}'):
            with self.subTest(text=text):
                self.reject(c.loads, text)

    def test_reject_non_finite(self):
        for text in ('NaN','Infinity','-Infinity','1e500','-1e600'):
            with self.subTest(text=text):
                self.reject(c.loads, text)

    def test_integer_frame_is_never_boolean(self):
        for value in (True, False, 2.0, -1, "2", None):
            self.reject(c.whole, value)
        self.assertEqual(c.whole(0), 0)
        self.reject(c.whole, 0, "fps", 1)

    def test_ratio_no_floating_round_trip(self):
        for data in ("0","0/1",0,False,1.1,"1.2e1","1/0","-1","99999999999999999999999999"):
            self.reject(c.ratio, data)
        self.assertEqual(c.ratio("29.97"),Fraction(2997,100))
        self.assertNotEqual(c.ratio("30000/1001"), c.ratio("29.97"))
        self.assertEqual(c.ratio("0",positive=False),0)
        self.assertEqual(c.fraction_string(c.ratio("0.125")),"1/8")
        self.assertEqual(c.seconds(Fraction(1001,30000)),"0.033367")

    def test_hash_stable_for_key_order_sensitive_to_edits(self):
        record={"schema":"demo","what":["今晚","lumière"],"id":1}
        item=c.seal(record)
        self.assertEqual(c.digest(dict(reversed(list(record.items())))),item["digest"])
        self.assertEqual(c.verify(item,"demo"),item)
        self.reject(c.verify,item,"different")
        self.reject(c.seal,item)
        item["what"].reverse()
        self.reject(c.verify,item,"demo")

    def test_trim_and_refuse_controls(self):
        self.assertEqual(c.sentence("  一段台词  "), "一段台词")
        self.assertEqual(c.sentence(" \n ",blank=True), "")
        for x in ("x\x00","x\x7f","\ud800",False," ","aaaab"):
            self.reject(c.sentence,x,"item",4)
        for key in ("._","a:b","../c","x/y","x#","t+q","q"*65,True):
            self.reject(c.ident,key)

    def test_read_bom_and_fail_closed(self):
        doc=self.folder/"场景 1.json"
        doc.write_text('{"x":1}',encoding="utf-8-sig")
        self.assertEqual(c.read_doc(doc),{"x":1})
        with self.assertRaises(FileExistsError):
            c.write_doc(doc,{"x":2})
        self.assertEqual(c.read_doc(doc),{"x":1})


class LocalFiles(Case):
    def test_reference_inside_root(self):
        linkdir=self.output("with space")
        f=linkdir/"一张.png"
        f.write_bytes(b"unit-test")
        self.assertEqual(c.contained(self.folder,"with space/一张.png"),f.resolve())
        for name in ("", ".", "//network", "with space//一张.png", "dir\\file", "../file",
                     "dir/../file", "file:///file", "https://example.invalid", "file\n.png",
                     str(f.resolve()), "missing", None):
            self.reject(c.contained,self.folder,name)

    def test_do_not_follow_symlinks(self):
        d=self.output("here")
        f=d/"data"
        f.write_text("x")
        try:
            (self.folder/"lfile").symlink_to(f)
            (self.folder/"ldir").symlink_to(d,target_is_directory=True)
            (self.folder/"missing").symlink_to(d/"absent")
        except OSError:
            self.skipTest("Symbolic links unavailable")
        for name in ("lfile","ldir/data","missing"):
            self.reject(c.contained,self.folder,name,must_exist=False)
        self.reject(c.local_file,self.folder/"lfile")
        with self.assertRaises(c.Problem), c.package(self.folder/"missing"):
            pass

    def test_failure_leaves_no_publication(self):
        target=self.folder/"result"
        with self.assertRaisesRegex(RuntimeError,"exercise"):
            with c.package(target) as work:
                c.write_text(work/"interrupted","do not publish")
                self.assertFalse(target.exists())
                raise RuntimeError("exercise")
        self.assertEqual(list(self.folder.iterdir()), [])

    def test_output_exists_before_or_during_creation(self):
        old=self.output("existing")
        with self.assertRaises(c.Problem), c.package(old):
            pass
        target=self.folder/"result"
        with self.assertRaises(c.Problem):
            with c.package(target) as work:
                c.write_text(work/"proposed","new")
                target.mkdir()
                c.write_text(target/"keep","other process")
        self.assertEqual((target/"keep").read_text(), "other process\n")
        self.assertFalse((target/"proposed").exists())

    def test_subprocess_inherits_only_basic_env(self):
        result=subprocess.CompletedProcess(["ffmpeg"],0,b"ok",b"")
        with patch.dict(c.os.environ,{"FFREPORT":"report","LOCAL_TEST_VALUE":"test"}), \
             patch("vkit.core.shutil.which",return_value="/tool"), \
             patch("vkit.core.subprocess.run",return_value=result) as call:
            self.assertEqual(c.command(["ffmpeg","-version"]),"ok")
            self.assertEqual(call.call_args.args[0],["/tool","-version"])
            settings=call.call_args.kwargs
            self.assertFalse(settings.get("shell"))
            self.assertTrue(set(settings["env"]) <= {"PATH","SYSTEMROOT","TMPDIR","TEMP"})
            self.reject(c.command,["other"])
            self.assertEqual(call.call_count,1)

    def test_tool_diagnostics_omit_private_paths(self):
        result=subprocess.CompletedProcess(["ffprobe"],1,b"",b"error near PRIVATE_FIELD")
        with patch("vkit.core.shutil.which",return_value="/tool"), \
             patch("vkit.core.subprocess.run",return_value=result):
            with self.assertRaises(c.Problem) as ctx:
                c.command(["ffprobe","-version"])
            self.assertNotIn("PRIVATE_FIELD",str(ctx.exception))
            self.assertNotIn("/tool",str(ctx.exception))
