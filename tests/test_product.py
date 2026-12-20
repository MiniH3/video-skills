"""Product framing invariants, an original non-photographic still, and an existing take."""
from __future__ import annotations

from support import Case, MediaCase
from vkit.core import file_id, read_doc
from vkit.media import extract_frames, inspect_media
from vkit.product import crop_plan, guard_pixels

STILL=dict(width=1296,height=2304,kind="image",rotation=0,sar="1:1",pixel_format="rgb24")
BOUNDS=[224,301,1084,2080]


class Crop(Case):
    def plan(self, **kwargs):
        cfg=dict(still=STILL,width=540,height=None,count=96,fps="24",zoom="1.085",protect=BOUNDS)
        return crop_plan(**{**cfg,**kwargs})

    def test_known_framing_and_timing(self):
        p=self.plan()
        self.assertEqual((p["width"],p["height"],p["duration"],p["zoom"]),(540,960,"4/1","217/200"))
        self.assertEqual(p["protected_bounds"],BOUNDS)
        self.assertEqual(p["rounding_guard_source_px"],2)
        self.assertEqual(self.plan(width=None,height=960),p)
        self.assertEqual(self.plan(fps="30000/1001")["duration"],"2002/625")

    def test_exact_threshold_matches_interactive_page(self):
        self.assertEqual(self.plan(zoom="1.238")["zoom"],"619/500")
        self.reject(self.plan,zoom="1.239")
        self.reject(self.plan,zoom="1.30")

    def test_high_res_to_small_output(self):
        big={**STILL,"width":7680,"height":4320}
        self.assertEqual(guard_pixels(7680,320,180),12)
        self.assertEqual(self.plan(still=big,width=320,protect=[400,300,7270,4040])["rounding_guard_source_px"],12)
        # Two original pixels are insufficient when an intermediate sample is six pixels wide.
        self.reject(self.plan,still=big,width=320,protect=[400,300,7377,4040])

    def test_full_frame_hold(self):
        rec=self.plan(width=None,height=None,zoom="1",protect=None)
        self.assertEqual(rec["path"],"hold")
        self.assertEqual(rec["protected_bounds"],[0,0,1296,2304])
        self.assertEqual(rec["rounding_guard_source_px"],0)

    def test_dimensions_bounds_and_upscaling(self):
        for diff in (dict(width=541),dict(width=540,height=958),dict(width=1296),dict(count=1),
                     dict(protect=None),dict(protect=[50,50,0,0]),dict(protect=[0,0,1297,2304]),
                     dict(protect=[0,1,3,3]),dict(protect=[True,50,900,1800]),dict(zoom="1.000000000001"),
                     dict(zoom="0.75"),dict(zoom="10.02"),dict(fps="0")):
            self.reject(self.plan,**diff)

    def test_require_an_unambiguous_photo(self):
        for bad in ({"kind":"video"},{"rotation":15},{"sar":"4:3"},{"pixel_format":"rgba"},
                    {"pixel_format":"yuv420p10le"}):
            self.reject(self.plan,still={**STILL,**bad})


class Marker(MediaCase):
    def setUp(self):
        super().setUp()
        items=extract_frames(self.source,self.original,[0,24],self.folder/"input")["items"]
        self.image,self.second=[self.folder/"input"/row["path"] for row in items]
        self.flags=["--rights","owned","--lock","Keep geometry"]

    def choose(self):
        self.cli("product-shot",self.image,*self.flags,"--width","96","--frames","12","--fps","24",
                 "--mark",output="mark")
        self.assertFalse((self.folder/"mark/motion.mp4").exists())
        data=read_doc(self.folder/"mark/framing-start.json")
        self.assertFalse(data["submitted"])
        self.assertEqual(data["initial"]["basis"]["size"],[192,108])
        return {**data["initial"],"protect":[28,20,156,88],"zoom":"1.12"}

    def test_selected_box_matches_cli_output(self):
        p=self.doc("choice.json",self.choose())
        self.cli("product-shot",self.image,*self.flags,"--framing",p,output="page")
        self.cli("product-shot",self.image,*self.flags,"--width","96","--frames","12",
                 "--protect","28,20,156,88","--zoom","1.12",output="cmd")
        self.assertEqual(file_id(self.folder/"page/motion.mp4"),file_id(self.folder/"cmd/motion.mp4"))
        self.assertEqual(read_doc(self.folder/"page/product.json"),read_doc(self.folder/"cmd/product.json"))
        self.assertEqual(inspect_media(self.folder/"page/motion.mp4")["count"],12)

    def test_different_image_or_detail_requires_new_choice(self):
        p=self.doc("choice.json",self.choose())
        self.cli("product-shot",self.second,*self.flags,"--framing",p,output="different",deny=True)
        self.cli("product-shot",self.image,*self.flags,"--lock","New rule","--framing",p,output="rule",deny=True)
        self.cli("product-shot",self.image,"--rights","licensed-for-edit","--lock","Keep geometry",
                 "--framing",p,output="license",deny=True)
        self.cli("product-shot",self.image,*self.flags,"--framing",p,"--fps","30",output="conflict",deny=True)

    def test_revalidate_untrusted_file(self):
        saved=self.choose()
        for i,diff in enumerate(({"protect":[0,0,100,50]},{"protect":None},{"zoom":"4"},
                                 {"schema":"other"},{"width":100},{"frames":0},{"unsupported":"field"})):
            p=self.doc(f"invalid-{i}.json",{**saved,**diff})
            self.cli("product-shot",self.image,*self.flags,"--framing",p,output=f"bad-{i}",deny=True)

    def test_review_existing_does_not_claim_a_reconstruction(self):
        other=["--existing",self.take]
        self.cli("product-shot",self.image,*self.flags,*other,output="unverified",deny=True)
        other+=["--existing-rights","owned"]
        self.cli("product-shot",self.image,*self.flags,*other,"--frames","24",output="length",deny=True)
        self.cli("product-shot",self.image,*self.flags,*other,output="accepted")
        obj=read_doc(self.folder/"accepted/product.json")
        self.assertEqual(obj["candidate"],file_id(self.take))
        self.assertEqual(obj["move"]["path"],"existing-take")
        self.assertEqual(obj["visual_review"],"pending")
