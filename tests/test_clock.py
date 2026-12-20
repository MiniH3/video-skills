"""Frame boundary behavior at integral, fractional, missing and variable timestamps."""
from fractions import Fraction

from support import Case
from vkit import media


def series(stamps, timebase="1/1000", fps="24/1", tail=None, duration=None):
    hdr = {"time_base": timebase, "avg_frame_rate": fps, "duration_ts": duration}
    frames = [{"best_effort_timestamp": t} for t in stamps]
    if tail is not None:
        frames[-1]["duration"] = tail
    return {"kind": "video", **media._frame_clock(hdr, frames)}


class FrameClock(Case):
    def verify_inverse(self, data):
        for i in range(data["count"]):
            t = media.frame_time(data, i)
            b = media.frame_time(data, i + 1)
            self.assertLess(t, b)
            self.assertEqual(media.frame_at(data, t), i)
            self.assertEqual(media.frame_at(data, b - Fraction(1, 1000000)), i)
        self.reject(media.frame_at, data, data["duration"])
        self.reject(media.frame_time, data, data["count"]+1)
        self.reject(media.frame_entry, data, -1)

    def test_rounded_millisecond_clock(self):
        info = series([round(Fraction(i*1000,24)) for i in range(96)], tail=42)
        self.assertEqual((info["cadence"],info["fps"],info["duration"]), ("cfr","24/1","4/1"))
        self.verify_inverse(info)

    def test_ntsc_full_30_seconds(self):
        info = series([i*1001 for i in range(900)], "1/30000", "30000/1001", 1001)
        self.assertEqual(info["duration"], "3003/100")
        self.verify_inverse(info)

    def test_actual_gap_keeps_vfr_with_duration(self):
        info = series([0,42,83,166,208,250],tail=42)
        self.assertEqual((info["cadence"],info["duration_basis"]),("vfr","last_packet"))
        self.assertEqual(media.frame_time(info,3),Fraction(166,1000))
        self.assertEqual(media.frame_at(info,"0.165999"),2)
        self.verify_inverse(info)

    def test_repeated_out_of_order_missing(self):
        for pts in ([],[0,0,2],[0,3,2],[0,None,2],[0,0.5,1],[True]):
            self.reject(series,pts)

    def test_final_duration_from_track(self):
        info = series([0,40,80],fps="25/1",duration=151)
        self.assertEqual((info["cadence"],info["duration"]),("vfr","151/1000"))
        self.verify_inverse(info)

    def test_unknown_duration_is_marked(self):
        info = series([0,38,98],fps="0/0")
        self.assertEqual((info["cadence"],info["duration_basis"]),("vfr","last_interval_estimate"))
        self.assertEqual(media.frame_time(info,3),Fraction(158,1000))
        self.reject(series,[0],fps="0/0")

    def test_source_timestamps_and_editorial_zero(self):
        info = series([50,51,52],timebase="1/25",fps="25/1")
        self.assertEqual(info["start"],"2/1")
        self.assertEqual(media.frame_entry(info,1)["source_pts"],51)
        self.assertEqual(media.frame_time(info,1),Fraction(1,25))
        self.verify_inverse(info)

    def test_no_ambiguous_or_empty_range(self):
        info=series([0,42,83,125])
        self.assertEqual(media.exact_range(info,0,4),(0,4))
        for left,right in ((True,3),(0,False),(None,1),(0,0),(2,1),(3,3),(2,5),(-1,1)):
            self.reject(media.exact_range,info,left,right)
