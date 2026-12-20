"""Frame-exact reads, without user voice recordings. Test WAVs are synthetic pulses."""
from fractions import Fraction
import struct
import wave

from support import Case
from test_adapt import text_scene
from test_board import read_table
from vkit.core import file_id, read_doc, verify
from vkit.rehearsal import prepare, read_measurements, wav_time


def pulse(path, samples=48000, rate=48000, channels=1, width=2, silent=False):
    # One quiet digital pulse followed by silence. Only the full file length is relevant.
    zero = b"\x80" if width == 1 else b"\0"*width
    head = zero if silent else b"\x01"*width
    with wave.open(str(path), "wb") as writer:
        writer.setnchannels(channels)
        writer.setsampwidth(width)
        writer.setframerate(rate)
        writer.writeframes(head * channels + zero * channels * (samples-1))
    return path


class Recording(Case):
    def test_pcm_count_not_energy_range(self):
        for w, samples in ((1, 801), (2, 44099), (3, 48001), (4, 16000)):
            for channels in (1, 2):
                p = pulse(self.folder / "test.wav", samples=samples, width=w, channels=channels)
                time, proof = wav_time(p)
                self.assertEqual((time, proof["sample_frames"], proof["channels"]),
                                 (Fraction(samples, 48000), samples, channels))
                self.assertEqual("sha256:" + proof["sha256"], file_id(p))

    def test_reject_silence_even_for_unsigned_8bit(self):
        for w in (1, 2, 3, 4):
            self.reject(wav_time, pulse(self.folder / "test.wav", samples=201, silent=True, width=w))

    def test_reject_truncated_and_wrong_containers(self):
        file = pulse(self.folder / "test.wav")
        raw = file.read_bytes()
        for data in (b"", raw[:43], raw[:-1], raw+b"\0", b"RF64"+raw[4:],
                     raw[:20]+b"\3\0"+raw[22:], raw[:22]+b"\4\0"+raw[24:],
                     raw[:28]+b"\0"*4+raw[32:], raw[:32]+b"\3\0"+raw[34:],
                     raw.replace(b"data", b"junk", 1), raw[:40]+b"\x01\x00\x00\x00"+raw[44:]):
            file.write_bytes(data)
            self.reject(wav_time, file)
        self.reject(wav_time, pulse(file, rate=4000))

    def test_metadata_and_padding_read_but_not_exported(self):
        file = pulse(self.folder / "test.wav", samples=44101, rate=44100)
        raw = file.read_bytes()
        block = b"LIST"+struct.pack("<I",13)+b"omit personal"+b"\0"
        parts = raw[:36]+block+raw[36:]
        file.write_bytes(parts[:4]+struct.pack("<I", len(parts)-8)+parts[8:])
        time, proof = wav_time(file)
        self.assertEqual(time,Fraction(44101,44100))
        self.assertNotIn("personal", str(proof))
        for block in (raw[12:36], raw[36:], b"LIST" + struct.pack("<I",2**30)):
            bad = raw + block
            file.write_bytes(bad[:4]+struct.pack("<I", len(bad)-8)+bad[8:])
            self.reject(wav_time, file)

    def test_no_bare_assertion_external_path_or_recording_alias(self):
        file = pulse(self.folder / "voice.wav")
        (self.folder / "link.wav").symlink_to(file)
        for i,(name,r) in enumerate((("voice.wav", "unknown"), ("voice.wav","reference-only"),
                                     ("../voice.wav","owned"), (str(file),"owned"),
                                     ("https://example.invalid/read.wav","owned"), ("link.wav","owned"))):
            data = {"schema": "vs/read-through-1", "basis": "A",
                    "lines":[{"id":"x","wav":name,"rights":r}]}
            self.reject(read_measurements, self.doc(f"d{i}.json", data), "A", {"x"})


class Budget(Case):
    def setUp(self):
        super().setUp()
        self.line = {"id":"A-01", "start":30, "end":60, "timing":"draft",
                     "text":"An example line.", "speaker":"Charlie"}
        self.items = [self.line, {**self.line, "start":60, "end":90,"id":"A-02","timing":"measured"}]
        self.rate = "30000/1001"
        self.work("first")
        self.sheet = read_doc(self.folder / "first/read-through.template.json")
        self.basis = self.sheet["basis"]

    def work(self, name, path=None):
        return prepare(self.output(name),"base",self.rate,self.items,"Read","en",path)

    def test_exact_ntsc_edge_one_millisecond_over(self):
        a,b = self.sheet["lines"]
        a["milliseconds"]=1001
        b.update(milliseconds=1002,method="stopwatch")
        self.work("check",self.doc("read.json",self.sheet))
        rec = read_doc(self.folder / "check/read-report.json")
        verify(rec, "vs/read-report-1")
        self.assertFalse(rec["all_fit"] or rec["timing_changed"] or rec["content_checked"])
        self.assertEqual(rec["over"], ["A-02"])
        self.assertEqual([line["read_frames"] for line in rec["lines"]], [30,31])
        self.assertEqual([line["over_frames"] for line in rec["lines"]], [0,1])
        self.assertEqual(rec["lines"][1]["source_timing"], "measured")

    def test_one_pcm_sample_over_at_fractional_clock(self):
        for i, samples in enumerate((48048,48049)):
            p = pulse(self.folder / f"record-{i}.wav", samples=samples, channels=2)
            self.sheet["lines"][i]={"id":self.items[i]["id"], "wav":p.name,"rights":"owned"}
        result = self.work("wav", self.doc("read.json", self.sheet))
        self.assertIn("A-02",result)
        table = read_table(self.folder / "wav/read-report.csv")
        self.assertEqual([(r["status"],r["over_frames"],r["method"]) for r in table],
                         [("fits","0","wav"),("over","1","wav")])
        for f in (self.folder/"wav").iterdir():
            self.assertNotEqual(f.suffix,".wav")
            self.assertNotIn(b"record-0.wav", f.read_bytes())

    def test_partial_or_all_checked(self):
        self.sheet["lines"][1]["milliseconds"]=875
        self.work("one",self.doc("one.json",self.sheet))
        r = read_doc(self.folder/"one/read-report.json")
        self.assertEqual((r["read_count"],r["all_fit"],r["lines"][0]["status"]),(1,False,"unmeasured"))
        self.sheet["lines"][0]["milliseconds"]=875
        self.work("two",self.doc("two.json",self.sheet))
        r = read_doc(self.folder/"two/read-report.json")
        self.assertEqual((r["read_count"],r["all_fit"],r["over"]),(2,True,[]))

    def test_reject_stale_line_read_including_changed_speaker(self):
        self.sheet["lines"][0]["milliseconds"]=600
        sheet = self.doc("read.json", self.sheet)
        for i, change in enumerate(({"text":"Other"}, {"speaker":"Jo"}, {"start":29}, {"id":"B-01"})):
            self.items[0]={**self.line,**change}
            self.reject(self.work,"stale"+str(i),sheet)
        self.items[0]=self.line
        self.rate="30"
        self.reject(self.work,"rate",sheet)
        self.reject(prepare,self.output("silent"),"base",24,[],"Title","en",sheet)

    def test_reject_duplicate_unknown_invalid_and_empty(self):
        row={"id":"A-01", "method":"manual", "milliseconds":200}
        broken=[[],[row,row],[{**row,"id":"missing"}],[{**row,"method":"guess"}],
                [{**row,"extra":42}],[{**row,"wav":"a.wav","rights":"owned"}],
                *[[{**row,"milliseconds":v}] for v in (None,0,-4,1.5,False,300001,"4")]]
        for i,rows in enumerate(broken):
            p=self.doc(f"bad{i}.json",{**self.sheet,"lines":rows})
            self.reject(read_measurements,p,self.basis,{"A-01","A-02"})

    def test_user_prose_stays_out_of_saved_read_record(self):
        self.items[0]={**self.line,"text":"</script><b>Test</b>"}
        self.work("quoted")
        for f in (self.folder/"quoted").iterdir():
            self.assertNotIn("</script><b>",f.read_text())
            if f.suffix==".json":
                self.assertNotIn("Charlie",f.read_text())


class Handoff(Case):
    def test_one_timed_read_valid_in_both_entries_without_retiming(self):
        source, spec = text_scene(self.folder)
        args = [source, "--rights", "owned", "--brief", self.doc("draft.json",spec)]
        self.cli("video-adaptation",*args,output="source")
        beats=self.folder/"source/beats.json"
        form=read_doc(self.folder/"source/read-through.template.json")
        form["lines"][0]["milliseconds"]=1400
        measure=self.doc("trial.json", form)
        self.cli("video-adaptation",*args,"--read-through",measure,output="reread")
        self.cli("video-storyboard",beats,"--read-through",measure,output="board")
        self.assertEqual((self.folder/"reread/read-report.json").read_bytes(),
                         (self.folder/"board/read-report.json").read_bytes())
        for name in ("reread","board"):
            self.assertEqual((self.folder/"source/dialogue-draft.srt").read_bytes(),
                             (self.folder/name/"dialogue-draft.srt").read_bytes())
        self.assertEqual(beats.read_bytes(),(self.folder/"reread/beats.json").read_bytes())
        self.cli("video-adaptation",source,"--rights","owned","--read-through",measure,deny="completed")
        spec["title"]="Different project"
        self.cli("video-adaptation",*args[:-1],self.doc("revision.json",spec),
                 "--read-through",measure,deny="another scene")
