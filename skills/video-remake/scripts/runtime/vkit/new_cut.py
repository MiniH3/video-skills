"""Assemble only newly supplied pictures, optionally with a separately authorized WAV."""
from __future__ import annotations

from fractions import Fraction

from .core import digest, ensure, file_id, ratio, seal, write_doc
from .edit import _color_args, _same_pcm, audio_options, frame_hashes, playback, sound_check
from .media import extract_frames, ffmpeg, inspect_media
from .plan import ensure_match
from .review import dual as t, h, heading, pg, pill
from .shots import CAN_EDIT


def separate_sound(path, rights, length, source):
    if path is None:
        ensure(rights is None, "No new soundtrack was supplied")
        return None, None
    ensure(rights in CAN_EDIT, "Confirm rights to the new soundtrack")
    snd = inspect_media(path)
    ensure(snd["kind"] == "audio" and snd["container"] == "wav" and len(snd["audio"]) == 1
           and not snd["cover_art"] and not snd["other_tracks"], "Use a single PCM WAV with no artwork")
    ensure(snd["asset"] != source.get("asset"), "Do not use a reference as the new soundtrack")
    tr = snd["audio"][0]
    ensure(tr["start"] in (None,"0/1") and tr["sample_rate"] in (44100,48000)
           and tr["channels"] in (1,2) and tr["codec"] in ("pcm_s16le","pcm_s24le","pcm_s32le"),
           "Provide 44.1 or 48 kHz mono or stereo PCM WAV, 16, 24 or 32-bit integer, starting at zero")
    proof = sound_check(path, snd)
    ensure(Fraction(proof["samples_per_channel"], proof["rate"]) == length,
           "The new WAV must exactly fill the cut. No automatic time stretch, trim or padding")
    return snd, proof


def build(out, basis, rows, inputs, title, goal, language, context, marks, soundtrack, rights):
    ensure(rows and all(row["action"] == "replace" for row in rows),
           "A fresh cut needs a new permitted take for every slot")
    source = basis["source"]
    n = source["count"]
    rate = ratio(source["fps"])
    ensure(1 <= rate <= 240, "Use a frame rate from 1 to 240")
    audio, original_pcm = separate_sound(soundtrack, rights, n/rate, source)
    first = inputs[rows[0]["id"]][1]
    files, parts, labels, expected, timeline = [], [], [], [], []
    seen = {}
    for j, row in enumerate(rows):
        path, take = inputs[row["id"]]
        ensure_match(first, take)
        ensure(take["asset"] != source.get("asset"), "A fresh cut may not use the original source file")
        if take["asset"] not in seen:
            seen[take["asset"]] = frame_hashes(path, take)
        a, b, low = row["start"], row["end"], row["in"]
        high = low + b-a
        take_frames = seen[take["asset"]][low:high]
        ensure(len(expected) == a and len(take_frames) == b-a, "Incomplete take or timeline")
        expected.extend(take_frames)
        files.append(path)
        tag = f"[p{j}]"
        parts.append(f"[{j}:v:0]trim=start_frame={low}:end_frame={high},setpts=PTS-STARTPTS{tag}")
        labels.append(tag)
        timeline.append({"shot": row["id"],"range":[a,b],"take":take["asset"],"take_range":[low,high],
                         "rights":row["candidate_rights"],"frame_list":digest(take_frames)})
    ensure(len(expected) == n, "The assigned frames do not cover the timeline")
    prefix = "".join(labels)
    if len(labels)>1:
        prefix += f"concat=n={len(labels)}:v=1:a=0,"
    parts.append(prefix+f"settb={rate.denominator}/{rate.numerator},setpts=N[data]")
    if audio:
        sound = ["-map",f"{len(files)}:a:0","-c:a","pcm_s32le",*audio_options(soundtrack,audio)]
        files.append(soundtrack)
    else:
        sound = ["-an"]
    out.mkdir()
    path = out/"master.mkv"
    ffmpeg(files, ["-filter_complex",";".join(parts),"-map","[data]",*sound,
                   "-map_metadata","-1","-map_chapters","-1","-c:v","ffv1","-level","3",
                   "-pix_fmt",first["pixel_format"],"-threads","2","-r",source["fps"],
                   "-fps_mode","cfr","-fflags","+bitexact",*_color_args(first),path])
    actual = inspect_media(path)
    ensure_match(first, actual)
    checked_pcm = sound_check(path, actual)
    ensure(actual["count"] == n and frame_hashes(path,actual) == expected,
           "Master does not contain the exact assigned frames")
    ensure(_same_pcm(original_pcm,checked_pcm), "Unexpected audio. Verify the supplied WAV")
    if audio:
        ensure(audio["asset"] == file_id(soundtrack), "Soundtrack changed during assembly")
    for file, m in inputs.values():
        ensure(file_id(file) == m["asset"], "Take changed during assembly")
    proxy = playback(path,out/"view.mp4",actual)
    centers = sorted(set(p["expected"] for p in marks["points"])) if marks else []
    if not centers:
        centers = sorted(set(row["start"] for row in rows))
    indices = sorted({j for x in centers for j in range(x-1,x+2) if 0<=j<n})
    pictures = extract_frames(path,actual,indices,out/"frames",width=480)
    record = seal({"schema":"vs/fresh-cut-1","basis":basis["digest"],"context":context,
                   "timeline":timeline,"master":actual["asset"],"frame_list":digest(expected),
                   "count":n,"fps":source["fps"],"playback":proxy,"stills":pictures["digest"],
                   "mark_check":marks["digest"] if marks else None,
                   "soundtrack":audio["asset"] if audio else None,"soundtrack_rights":rights,
                   "provided_audio":original_pcm,"decoded_audio":checked_pcm,
                   "take_audio_included":False,"reference_media_read":False,
                   "visual_review":"pending","technical":"pass"})
    write_doc(out/"fresh-cut.json",record)
    page(out,title,goal,record,marks,centers,language)
    return record


CSS = """
.watch{display:grid;grid-template-columns:minmax(220px,340px) 1fr;gap:22px;align-items:start}
.watch video{display:block;max-height:63vh;max-width:100%;width:100%;background:#07191d;border-radius:10px}
.choice{display:flex;flex-wrap:wrap;gap:10px}
.choice button[aria-pressed=true]{color:white;background:var(--sea)}
.point{border-top:1px solid var(--line);padding:14px 0}.point p{padding:7px 0}
@media(max-width:740px){.watch{grid-template-columns:1fr}.watch video{max-height:55vh}}
"""

JS = r"""
const movie=$("movie"), buttons=Array.from(document.querySelectorAll("button[data-f]"));
function pick(f){
  buttons.forEach(b=>b.setAttribute("aria-pressed",String(Number(b.dataset.f)===f)));
  movie.pause();
  movie.currentTime=(f+.25)*data.den/data.num;
  $("position").textContent="F"+f;
}
buttons.forEach(b=>b.onclick=()=>pick(Number(b.dataset.f)));
movie.addEventListener("play",()=>{
 buttons.forEach(b=>b.setAttribute("aria-pressed","false"));
 $("position").textContent="";
});
movie.addEventListener("seeking",()=>{
 if(!movie.paused)return;
 const pos=Math.floor(movie.currentTime*data.num/data.den);
 if(!buttons.some(b=>b.getAttribute("aria-pressed")==="true"&&Number(b.dataset.f)===pos)){
  $("position").textContent="";
  buttons.forEach(b=>b.setAttribute("aria-pressed","false"));
 }
});
"""


def page(out,title,goal,record,marks,centers,language):
    count=record["count"]
    rate=ratio(record["fps"])
    body=heading(t("Remake · New footage", "复刻 · 自有素材新剪"),h(title),h(goal))
    body+='<section class="panel watch"><video id="movie" controls playsinline preload="metadata" src="view.mp4"></video>'
    body+='<div class="stack"><div class="group">'+pill(f"{count} verified frames",f"已核对 {count} 帧")
    body+=pill("Visual review open","画面待审",True)+'</div>'
    body+='<p>'+t("Only the assigned takes supplied the picture. Take audio is excluded.",
                 "画面只取自指定候选，未使用候选自带声音。")+'</p>'
    sound=record["decoded_audio"]
    body+='<p>'+ (t(f"New WAV matched · {sound['samples_per_channel']} samples per channel",
                      f"新配 WAV 一致 · 每声道 {sound['samples_per_channel']} 个采样")
                  if sound else t("Silent master","无声母版"))+'</p>'
    body+='<h3>'+t("Inspect the motion","看动作")+' <output id="position"></output></h3><div class="choice">'
    for f in centers:
        body+=f'<button type="button" data-f="{f}" aria-pressed="false">F{f}</button>'
    body+='</div><p class="meta">'+t("Seeking is approximate. For an exact boundary open the numbered stills below.",
                                      "播放定位有误差。精确边界请看下方带帧号的图片。")+'</p>'
    body+='<nav><a href="view.mp4" download>'+t("Viewing copy","观看版")+'</a><a href="master.mkv" download>'+t("Master","母版")+'</a>'
    body+='<a href="fresh-cut.json">JSON</a></nav></div></section>'
    body+='<section class="panel stack"><h2>'+t("Frame check","逐帧查看")+'</h2>'
    body+='<p>'+ (t("User-supplied frame labels. Check the actual action and the fit of the new character and set.",
                     "帧号来自所填动作标记。请另看动作、角色和环境是否成立。") if marks else
                   t("Shot starts only. No action labels were supplied.", "仅展示各镜开头，未提供动作标记。"))+'</p>'
    for f in centers:
        names=[h(p["label"]) for p in marks["points"] if p["expected"]==f] if marks else []
        body+=f'<article class="point"><p>F{f} {h(" · ") if names else ""}{" / ".join(names)}</p><div class="frames">'
        for j in range(max(0,f-1),min(count,f+2)):
            file=f'frames/frame-{j:07d}.png'
            body+=f'<figure><a href="{file}"><img src="{file}" alt="F{j}" loading="lazy"></a><figcaption>F{j}</figcaption></figure>'
        body+='</div></article>'
    body+='</section>'
    pg(out,"New footage","自有素材新剪",language,body,css=CSS,script=JS,
       payload={"num":rate.numerator,"den":rate.denominator})
