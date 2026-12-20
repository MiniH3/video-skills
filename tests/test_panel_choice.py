"""Read a single-panel receipt into the local plan tool. No media uploads."""
from copy import deepcopy
import shutil

from support import MediaCase, ROOT, rewritten
from test_adapt import text_scene
from vkit.adapt import adaptation
from vkit.board import coverage_form, storyboard
from vkit.core import file_id, read_doc, verify
from vkit.one_panel import select_panel
from vkit.plan import check_plan, ref_entries


class Pick(MediaCase):
    def setUp(self):
        super().setUp()
        source, form = text_scene(self.folder)
        rec = adaptation(source, self.output("a"), brief=self.doc("brief.json", form), rights="owned")
        photo = self.folder / "original.png"
        shutil.copyfile(ROOT/"examples/field-test/lantern.png", photo)
        layout = coverage_form(rec["digest"],rec["beats"])
        layout["shots"][1]["reference"]={"file":photo.name,"rights":"licensed-for-edit","use":"Read lamp number"}
        self.board = storyboard(self.folder/"a/beats.json",self.output("b"),coverage=self.doc("layout.json",layout))
        self.picture = self.board["panels"][1]["reference"]
        self.path = self.folder/"b/board.json"
        self.form = {"schema":"vs/panel-choice-1","board":self.board["digest"],"panel":"P02",
                     "thumbnail":self.picture["thumbnail_asset"],"single_image":True,"exclude":"Background"}
        self.photo = photo
        self.thumb = self.path.parent/self.picture["thumbnail"]

    def test_one_thumbnail_reuses_explicit_evidence(self):
        self.cli("video-storyboard",self.path,"--selection",self.doc("choice.json",self.form))
        result=self.folder/"result"
        self.assertEqual({f.name for f in result.iterdir()},
                         {"index.html","panel.png","panel.json","references.json"})
        receipt=verify(read_doc(result/"panel.json"),"vs/selected-panel-1")
        self.assertEqual(receipt["range"],[24,48])
        self.assertFalse(receipt["uploaded"] or receipt["job_submitted"])
        self.assertEqual(receipt["picture"][0],640)
        self.assertEqual(receipt["source_still"],file_id(self.photo))
        self.assertEqual(file_id(result/"panel.png"),file_id(self.thumb))
        self.assertNotEqual(file_id(result/"panel.png"),file_id(self.photo))
        self.assertNotIn("original.png",(result/"references.json").read_text())
        self.cli("plan-shot",self.source,"--rights","owned","--start","24","--end","48",
                 "--change","Replace lamp","--lock","Timing","--references",result/"references.json",
                 "--action","reshoot",output="plan")
        doc=read_doc(self.folder/"plan/plan.json")
        check_plan(doc)
        self.assertEqual(len(doc["references"]),1)
        item=doc["references"][0]
        self.assertEqual((item["id"],item["asset"]),("P02",file_id(self.thumb)))
        self.assertEqual(item["exclude"],["Background"])

    def test_switched_picture_is_rejected_even_before_planning(self):
        choice=self.doc("chosen.json",self.form)
        select_panel(self.path,choice,self.output(),"zh")
        shutil.copyfile(self.photo,self.folder/"output/panel.png")
        self.reject(ref_entries, self.folder/"output/references.json")

    def test_no_default_or_hidden_panels_no_foreign_fields(self):
        for i,updated in enumerate((dict(panel="P01"),dict(panel="P08"),dict(panel="P02,P03"),
                                   dict(file="original.png"),dict(board="unknown"),
                                   dict(exclude=""),dict(exclude=self.picture["use"]),
                                   dict(single_image=1),dict(single_image=False),
                                   dict(thumbnail=self.picture["asset"]))):
            choice=self.doc(f"x{i}.json",{**self.form,**updated})
            self.reject(select_panel,self.path,choice,self.output(f"bad{i}"),"en")

    def test_stale_board_or_changed_receipt_is_refused(self):
        revised=rewritten(self.board,title="Revised")
        choice=self.doc("test.json",self.form)
        self.cli("video-storyboard",self.doc("different.json",revised),"--selection",choice,deny="another board")
        self.cli("video-storyboard",self.path,"--selection",choice,"--read-through",choice,deny="separately")
        self.thumb.write_bytes(self.photo.read_bytes())
        self.cli("video-storyboard",self.path,"--selection",choice,deny="changed after review")

    def test_no_symlinks_or_index_substitution(self):
        pick=self.doc("test.json",self.form)
        self.thumb.rename(self.folder/"moved.png")
        self.thumb.symlink_to(self.folder/"moved.png")
        self.cli("video-storyboard",self.path,"--selection",pick,deny="symbolic link")
        self.thumb.unlink()
        (self.folder/"moved.png").rename(self.thumb)
        index=self.thumb.parent/"frames.json"
        index.write_text('{"schema":"vs/frames-1"}')
        self.cli("video-storyboard",self.path,"--selection",pick,deny="Document changed")

    def test_resealed_wrong_path_and_rights(self):
        for i,change in enumerate(({"rights":"unknown"},{"thumbnail":"../original.png"},
                                  {"rights":"reference-only"})):
            items=deepcopy(self.board["panels"])
            items[1]["reference"].update(**change)
            revised=rewritten(self.board,panels=items)
            p=self.doc(f"b/new{i}.json",revised)
            choice=self.doc(f"new{i}.json",{**self.form,"board":revised["digest"]})
            self.cli("video-storyboard",p,"--selection",choice,deny="reference rights")
