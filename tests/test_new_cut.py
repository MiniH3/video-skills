"""Rebuild a sequence from new pictures only. No foreign pixels or sound required."""
from __future__ import annotations
from copy import deepcopy
import shutil
import wave

from support import MediaCase, read_doc
from vkit.landmarks import fit
from vkit.core import digest, file_id, verify
from vkit.edit import frame_hashes, sound_check
from vkit.media import inspect_media
from vkit.remake import remake, template, rhythm_source
from vkit.shots import sheet


class FreshCut(MediaCase):
    def setUp(self):
        super().setUp()
        self.takes=self.folder/"full length.mkv"
        shutil.copyfile(self.source,self.takes)
        self.rhythm=self.doc("beats.json",{"schema":"vs/rhythm-1","fps":"24","rights":"reference-only",
                       "shots":[{"id":"A","frames":24,"role":"Small leap"}]})
        self.source_key=rhythm_source(self.rhythm)
        self.draft=template(self.source_key)
        self.draft.update(title="New place",new_goal="Another character lands on a box.",locks=["Same landing"])
        self.draft["shots"][0].update(action="replace",file=self.takes.name,
                          rights="owned",change="Use my robot",**{"in":5})
        self.labels={"schema":"vs/landmarks-1","basis":self.source_key["digest"],
                     "takes":[{"shot":"A","asset":file_id(self.takes),"points":[
                     {"label":"touch down","expected":13,"take_frame":18,"tolerance":0}]}]}

    def match(self,draft=None,*,labels=None,build=True,folder="answer",**kw):
        return remake(self.output(folder),rhythm=self.rhythm,new_cut=build,
                      brief=self.doc(folder+".json",draft or self.draft),landmarks=labels,**kw)

    def wav(self,frames=48000,rate=48000,channels=2,name="voice.wav"):
        p=self.folder/name
        with wave.open(str(p),"wb") as w:
            w.setnchannels(channels)
            w.setsampwidth(2)
            w.setframerate(rate)
            w.writeframes(b"\xf1\x01"*(frames*channels))
        return p

    def test_no_input_video_required_and_take_sound_excluded(self):
        info=self.match()
        r=self.folder/"answer/review"
        m=inspect_media(r/"master.mkv")
        self.assertEqual(m["count"],24)
        self.assertEqual(m["audio"],[])
        self.assertEqual(inspect_media(r/"view.mp4")["audio"],[])
        self.assertEqual(frame_hashes(r/"master.mkv",m),frame_hashes(self.takes,self.original)[5:29])
        fresh=verify(read_doc(r/"fresh-cut.json"),"vs/fresh-cut-1")
        self.assertEqual(info["fresh_cut"],fresh["digest"])
        self.assertEqual(info["assembly"],None)
        self.assertFalse(fresh["reference_media_read"])
        self.assertEqual(fresh["visual_review"],"pending")
        self.assertEqual(fresh["mark_check"],None)
        self.assertIn("No action labels",(r/"index.html").read_text(encoding="utf-8"))

    def test_set_two_intervals_and_reuse_the_same_owned_take(self):
        doc=read_doc(self.rhythm)
        doc["shots"]=[{"id":v,"frames":12,"role":"Turn"} for v in ("X","Y")]
        self.rhythm=self.doc("other.json",doc)
        draft=deepcopy(self.draft)
        draft.update(basis=digest(doc),shots=[{**self.draft["shots"][0],"id":name,"in":f}
                                    for name,f in (("X",32),("Y",0))])
        self.match(draft)
        r=self.folder/"answer/review/master.mkv"
        expected=frame_hashes(self.takes,self.original)
        self.assertEqual(frame_hashes(r,inspect_media(r)),expected[32:44]+expected[:12])

    def test_separate_pcm_file_keeps_exact_samples(self):
        p=self.wav(rate=44100,frames=44100,channels=1)
        self.match(labels=self.labels,soundtrack=p,soundtrack_rights="licensed-for-edit")
        r=self.folder/"answer/review"
        fresh=read_doc(r/"fresh-cut.json")
        mark=read_doc(r.parent/"timing.json")
        self.assertEqual(fresh["mark_check"],mark["digest"])
        self.assertEqual(fresh["soundtrack"],file_id(p))
        self.assertFalse(fresh["take_audio_included"])
        source=sound_check(p,inspect_media(p))
        target=sound_check(r/"master.mkv",inspect_media(r/"master.mkv"))
        self.assertEqual(source["sha256_pcm_s32le"],target["sha256_pcm_s32le"])
        self.assertEqual(target["samples_per_channel"],44100)
        self.assertEqual(target["rate"],44100)

    def test_reject_one_sample_short_or_long(self):
        for i in (47999,48001):
            self.reject(self.match,folder="bad"+str(i),soundtrack=self.wav(frames=i,name=str(i)+".wav"),
                        soundtrack_rights="owned")

    def test_only_explicit_audio_options(self):
        p=self.wav()
        for j,options in enumerate((dict(soundtrack=p),dict(soundtrack=p,soundtrack_rights="reference-only"),
                 dict(soundtrack_rights="owned"),dict(soundtrack=self.takes,soundtrack_rights="owned"),
                 dict(soundtrack=p,soundtrack_rights="owned",build=False))):
            self.reject(self.match,folder="bad"+str(j),**options)

    def test_source_file_is_not_an_input_to_a_new_cut(self):
        self.reject(self.match,source=self.source)
        self.reject(self.match,assemble=True,folder="wrong")
        row=sheet(self.original,[],rights="owned",confirmed=True)
        draft=template(row)
        draft.update(title="New",new_goal="Use another camera",locks=["No faces"])
        draft["shots"][0].update(action="replace",file=self.takes.name,rights="owned",change="Swap image")
        self.reject(remake,self.output("same"),table=row,brief=self.doc("same.json",draft),new_cut=True)

    def test_cannot_use_unfilled_or_unlicensed_takes(self):
        self.draft["shots"][0]["rights"]="reference-only"
        self.reject(self.match)
        for state in ("missing","reshoot","generate","keep"):
            self.draft["shots"][0]=dict(id="A",action=state,change="Still open",keep=[])
            self.reject(self.match,folder=state)

    def test_template_marks_and_exact_neighbors(self):
        result=self.match(labels=self.labels)
        out=self.folder/"answer"
        blank=read_doc(out/"landmarks.template.json")
        self.assertEqual(blank["takes"][0]["asset"],file_id(self.takes))
        self.assertIsNone(blank["takes"][0]["points"][0]["expected"])
        timing=verify(read_doc(out/"timing.json"),"vs/mark-check-1")
        self.assertTrue(timing["ok"])
        self.assertEqual(timing["points"][0]["projected"],13)
        self.assertEqual(timing["digest"],result["mark_check"])
        self.assertEqual([v["frame"] for v in read_doc(out/"review/frames/frames.json")["items"]],[12,13,14])
        self.reject(self.match,folder="unset",labels=blank)

    def test_one_frame_late_stops_a_render_but_survives_a_plan(self):
        self.draft["shots"][0]["in"]=4
        self.match(build=False,labels=self.labels)
        out=self.folder/"answer"
        timing=read_doc(out/"timing.json")
        self.assertEqual(timing["points"][0]["delta"],1)
        self.assertEqual(timing["points"][0]["status"],"shifted")
        self.assertEqual(timing["trims"][0]["suggested_in"],5)
        self.assertEqual(timing["trims"][0]["feasible_inclusive"],[5,5])
        self.assertFalse(timing["ok"])
        self.assertEqual(timing["mismatches"],1)
        self.reject(self.match,folder="late",labels=self.labels)
        self.assertFalse((self.folder/"late/review").exists())
        self.draft["shots"][0]["in"]=5
        self.match(folder="fixed",labels=self.labels)
        self.assertTrue(read_doc(self.folder/"fixed/timing.json")["ok"])

    def test_one_shift_cannot_fix_the_wrong_internal_rhythm(self):
        self.labels["takes"][0]["points"].append(
            {"label":"reach","expected":16,"take_frame":23,"tolerance":1})
        self.match(build=False,labels=self.labels)
        row=read_doc(self.folder/"answer/timing.json")["trims"][0]
        self.assertIsNone(row["suggested_in"])
        self.assertIsNone(row["feasible_inclusive"])

    def test_exact_trim_solver_matches_exhaustive_small_timelines(self):
        for length in range(1,8):
            for full in range(length,length+5):
                for event in range(length):
                    for observed in range(full):
                        for margin in range(length):
                            for entry in range(full-length+1):
                                slot={"id":"B","start":17,"end":17+length,"in":entry}
                                marks=[{"expected":17+event,"take_frame":observed,"tolerance":margin}]
                                got=fit(slot,full,marks)
                                fits=[pos for pos in range(full-length+1)
                                      if pos<=observed<pos+length and abs(pos+event-observed)<=margin]
                                self.assertEqual(got["feasible_inclusive"],
                                                 [min(fits),max(fits)] if fits else None)
                                self.assertEqual(got["suggested_in"],
                                                 min(fits,key=lambda v:abs(entry-v)) if fits else None)

    def test_tolerance_is_explicit_and_never_covers_trimmed_out_action(self):
        mark=self.labels["takes"][0]["points"][0]
        mark.update(expected=0,take_frame=6,tolerance=1)
        self.match(build=False,labels=self.labels,folder="allow")
        self.assertTrue(read_doc(self.folder/"allow/timing.json")["ok"])
        mark.update(take_frame=4,tolerance=23)
        self.match(build=False,labels=self.labels,folder="trim")
        self.assertEqual(read_doc(self.folder/"trim/timing.json")["points"][0]["status"],"trimmed-out")

    def test_stale_mark_sheet_is_refused(self):
        for k in ("basis","asset","shot","extra","empty","repeated"):
            row=deepcopy(self.labels)
            take=row["takes"][0]
            if k=="basis":row[k]="changed"
            elif k=="empty":take["points"]=[]
            elif k=="repeated":take["points"]*=2
            else:take[k]="next"
            self.reject(self.match,labels=row,folder="test"+k)

    def test_out_of_bounds_and_boolean_marker_values(self):
        for i,(k,v) in enumerate((("expected",-1),("expected",24),("tolerance",24),
                   ("take_frame",72),("expected",True),("take_frame",False),("label",""))):
            row=deepcopy(self.labels)
            row["takes"][0]["points"][0][k]=v
            self.reject(self.match,labels=row,folder="stop"+str(i))

    def test_cli_rejects_supplied_null_instead_of_skipping_a_check(self):
        args=("--rhythm",self.rhythm,"--brief",self.doc("brief.json",self.draft),"--new-cut")
        self.cli("video-remake",*args,"--landmarks",self.doc("null.json",None),deny=True)

    def test_cli_build_with_labelled_wav(self):
        self.cli("video-remake","--language","zh","--rhythm",self.rhythm,"--brief",self.doc("brief.json",self.draft),
                 "--new-cut","--landmarks",self.doc("marks.json",self.labels),
                 "--soundtrack",self.wav(),"--soundtrack-rights","owned")
        self.assertTrue((self.folder/"result/review/master.mkv").is_file())
        self.assertIn("新配 WAV 一致",(self.folder/"result/review/index.html").read_text(encoding="utf-8"))
