"""One alternate opening is different from one full ad, a viewing copy and a billing event."""
from __future__ import annotations
import csv
import shutil

from support import MediaCase
from vkit.core import file_id, read_doc, verify
from vkit.media import inspect_media
from vkit.edit import frame_hashes
from vkit.shots import sheet

class HookPackage(MediaCase):
    def setUp(self):
        super().setUp()
        shutil.copyfile(self.take,self.folder/"blue.mkv")
        shutil.copyfile(self.source,self.folder/"wide.mkv")
        self.flags=["--end","24","--rights","owned","--change","Start with a detail",
                    "--lock","Keep the proof, sound and call to action"]
        self.variants=[dict(id="Blue",file="blue.mkv",rights="owned",change="Begin on blue"),
                       {"id":"detail","file":"wide.mkv","rights":"owned",
                        "change":"Use the bright view","in":24}]

    def batch(self,mode="edits",count=False,items=None,extra=(),name="run",deny=False,flags=None):
        doc=dict(schema="vs/hooks-1",delivery=mode,include_original=count,
                 items=items if items is not None else self.variants)
        f=self.doc(name+"-manifest.json",doc)
        self.cli("ad-hook-swap",self.source,*(self.flags if flags is None else flags),
                 "--variants",f,*extra,output=name,deny=deny)
        if deny:return
        folder=self.folder/name
        record=verify(read_doc(folder/"series.json"),"vs/hook-series-1")
        with (folder/"delivery.csv").open(encoding="utf-8-sig",newline="") as src:
            rows=list(csv.DictReader(src))
        self.assertEqual(len(rows),record["counts"]["video_files"])
        self.assertEqual(len({r["file"] for r in rows}),len(rows))
        self.assertEqual([r["file"] for r in record["delivery_files"]],[r["file"] for r in rows])
        for row in rows:
            self.assertEqual(file_id(folder/row["file"]),row["asset"])
        self.assertEqual(record["counts"]["service_jobs"],0)
        self.assertNotIn(str(self.folder),str(record))
        return record

    def test_just_openers_exclude_entire_body_and_sound(self):
        r=self.batch("openings")
        self.assertEqual(r["counts"]["standalone_silent_openings"],2)
        self.assertEqual(r["counts"]["full_videos"],0)
        self.assertIsNone(r["control"])
        self.assertFalse((self.folder/"run/control").exists())
        self.assertEqual(r["versions"][1]["candidate_interval"],[24,48])
        for row in r["delivery_files"]:
            p=self.folder/"run"/row["file"]
            m=inspect_media(p)
            self.assertEqual(m["audio"],[])
            self.assertEqual(m["count"],24)
        self.assertFalse(list((self.folder/"run").rglob("master.mkv")))

    def test_full_edits_without_counting_control(self):
        r=self.batch(extra=["--cta-start","48"])
        self.assertEqual(r["counts"]["new_full_edits"],2)
        self.assertEqual(r["counts"]["full_videos"],2)
        self.assertEqual(r["counts"]["included_control"],0)
        self.assertFalse(r["control"]["delivered"])
        self.assertEqual(r["cta_start"],48)
        for v in r["versions"]:
            self.assertNotIn("opening",v)
            self.assertEqual(v["protected_equal"],48)
            self.assertTrue(v["same_audio"])
            self.assertTrue((self.folder/"run"/v["review"]).is_file())

    def test_main_plus_variants_and_split_openers(self):
        f=self.folder/"ad.srt"
        f.write_bytes(b"1\r\n00:00:01,250 --> 00:00:02,500\r\nSee it.\r\n")
        r=self.batch("both",True,extra=["--captions",f])
        self.assertEqual(r["counts"],dict(new_openings=2,standalone_silent_openings=2,new_full_edits=2,
                         included_control=1,full_videos=3,video_files=5,unchanged_caption_files=1,service_jobs=0))
        control=self.folder/"run/control/master.mkv"
        self.assertEqual(frame_hashes(control,inspect_media(control)),frame_hashes(self.source,self.original))
        self.assertEqual(f.read_bytes(),(self.folder/"run/source.srt").read_bytes())
        self.assertEqual(len(list((self.folder/"run").rglob("*.srt"))),1)
        root=self.folder/"run"
        sub=root/"v01"
        flags=("--review",sub/"comparison.json","--decision",sub/"decision.json")
        self.cli("compare",*flags,deny=True,output="missing-srt")
        self.cli("compare",*flags,"--captions",root/"source.srt",output="verified")
        self.assertTrue(read_doc(self.folder/"verified/receipt.json")["captions_verified"])
        f.write_bytes(f.read_bytes().replace(b"See",b"Try"))
        self.cli("compare",*flags,"--captions",f,deny=True,output="wrong-srt")

    def test_ambiguous_counts_and_options_denied(self):
        self.batch("openings",True,name="count",deny=True)
        self.batch(count="no",name="wrong",deny=True)
        self.batch(mode="raw",name="raw",deny=True)
        self.batch(items=[],name="empty",deny=True)
        self.batch(extra=["--cta-start","23"],name="proof",deny=True)
        self.batch(extra=["--candidate",self.take],name="mixed",deny=True)
        self.batch(mode="openings",extra=["--captions","caption.srt"],name="caption",deny=True)

    def test_existing_openers_are_not_new(self):
        self.batch(items=[dict(self.variants[1],**{"in":0})],name="same-as-control",deny=True)
        self.batch(items=[self.variants[0],dict(self.variants[0],id="another")],name="same",deny=True)

    def test_disallow_empty_rights_unsafe_paths_and_duplicated_names(self):
        for i,changes in enumerate((dict(id="blue"),dict(id="original"),dict(id="v/3"),
                                    dict(file="../not-this-folder"),dict(rights="unknown"),
                                    dict(rights="reference-only"),dict(change=""))):
            items=[self.variants[0],{**self.variants[1],**changes}]
            self.batch(items=items,name="invalid-"+str(i),deny=True)

    def test_explicit_trim_for_longer_source(self):
        long=dict(self.variants[1])
        del long["in"]
        self.batch(items=[long],deny=True)

    def test_batch_by_confirmed_shot(self):
        table=sheet(self.original,[24,48],rights="owned",confirmed=True)
        f=self.doc("confirmed.json",table)
        options=["--sheet",f,"--shot",table["shots"][0]["id"],"--change","Study one detail",
                 "--lock","Keep everything after the first second"]
        result=self.batch(mode="openings",items=self.variants[:1],flags=options)
        self.assertEqual(result["counts"]["video_files"],1)
        options[3]=table["shots"][1]["id"]
        self.batch(mode="openings",items=self.variants[:1],name="interior",flags=options,deny=True)
