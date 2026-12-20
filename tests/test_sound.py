"""Audio coverage is measured against declared sound, never estimated from video length."""
from support import Case
from vkit.edit import _presentation, _same_pcm, _trim


class Clock(Case):
    def measure(self, lengths, span, duration, *, pos=0, error=0, codec="aac", container="mov,mp4"):
        track={"codec":codec,"duration":duration,"sample_rate":48000,"channels":2}
        rows=[]
        for n in lengths:
            rows.append({"best_effort_timestamp":pos,"nb_samples":n,"duration":n})
            pos+=n
        rows[-1]["best_effort_timestamp"]+=error
        rows[-1]["duration"]=span
        return _presentation(track,container,{"streams":[{"time_base":"1/48000"}],"frames":rows})

    def test_aac_tail_outside_declared_audio(self):
        summary=self.measure([1024]*469,768,"10/1")
        self.assertEqual(summary["decoded_samples_per_channel"],480256)
        self.assertEqual(summary["samples_per_channel"],480000)
        self.assertEqual(summary["excluded_tail_per_channel"],256)
        self.assertEqual(_trim(summary),["-af","atrim=end_sample=480000"])

    def test_complete_aac_packet(self):
        summary=self.measure([1024]*375,1024,"8/1")
        self.assertEqual(summary["samples_per_channel"],384000)
        self.assertEqual(_trim(summary),[])

    def test_already_trimmed_source(self):
        summary=self.measure([1024]*468+[768],768,"10/1")
        self.assertEqual(summary["samples_per_channel"],480000)
        self.assertEqual(_trim(summary),[])

    def test_missing_or_inconsistent_final_packet_is_ambiguous(self):
        for actual in (None,1024,767,0,769,500):
            self.reject(self.measure,[1024]*469,actual,"10/1")

    def test_inconsistent_header_does_not_remove_audio(self):
        for header in ("5","10.5","10.000001","0","-1"):
            self.reject(self.measure,[1024]*469,768,header)

    def test_original_sound_can_extend_past_picture(self):
        summary=self.measure([1024]*475,1024,"486400/48000")
        self.assertEqual(summary["samples_per_channel"],486400)
        self.assertEqual(_trim(summary),[])

    def test_missing_packet_not_a_tail(self):
        for offset in (8,15,16):
            self.reject(self.measure,[1024]*469,768-offset,"10/1",error=offset)
        self.reject(self.measure,[1024]*469,768,"10/1",error=-1024)
        self.reject(self.measure,[1024]*469,768,"10/1",error=1024)
        self.reject(self.measure,[1024]*469,768,"10/1",pos=256)

    def test_do_not_guess_from_non_mp4_metadata(self):
        summary=self.measure([1024]*469,768,"10/1",container="matroska,webm")
        self.assertEqual(summary["samples_per_channel"],480256)
        self.assertEqual(_trim(summary),[])

    def test_compare_only_audible_samples_at_same_rate_layout(self):
        a=dict(self.measure([1024]*469,768,"10/1"),sha256_pcm_s32le="A")
        b=dict(self.measure([1024]*468+[768],768,"10/1",codec="pcm_s32le"),sha256_pcm_s32le="A")
        self.assertTrue(_same_pcm(a,b))
        for field,value in (("channels",1),("rate",44100),("samples_per_channel",479999),
                            ("sha256_pcm_s32le","B")):
            self.assertFalse(_same_pcm(a,{**b,field:value}))
        self.assertTrue(_same_pcm(None,None))
        self.assertFalse(_same_pcm(a,None))
