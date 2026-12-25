"""Report capabilities without opening a project, checking an account or installing anything."""
from __future__ import annotations

from importlib.metadata import PackageNotFoundError,version
import re
import sys

from .core import Problem,command


def _probe(binary,*args):
    try:
        return command([binary,"-hide_banner",*args],timeout=18)
    except (OSError,Problem,UnicodeError):
        return ""


def _version(text):
    m=re.match(r"^ff(?:mpeg|probe) version ([a-zA-Z0-9_.+-]{1,50})(?:\s|$)",text)
    return m.group(1) if m else None


def _optional(names):
    for name in names:
        try:
            raw=version(name)
        except (PackageNotFoundError,ValueError,OSError):
            continue
        return raw if re.fullmatch(r"[0-9]+(?:\.[0-9]+){1,4}(?:[a-z]+[0-9]+)?",raw) else "present"
    return None


def check(skill=None,language="en"):
    english=language=="en"
    py=".".join(map(str,sys.version_info[:3]))
    supported=sys.version_info>=(3,10)
    profiles={None:("inspect","frames","cuts","edit","product"),
              "video-breakdown":("inspect","frames","cuts"),
              "video-remake":("inspect","frames","edit"),
              "video-adaptation":(),
              "video-storyboard":("inspect","frames"),
              "product-shot":("inspect","frames","product"),
              "shot-retake":("inspect","frames","edit"),
              "ad-hook-swap":("inspect","frames","edit")}
    paths=profiles[skill]
    ff=_probe("ffmpeg","-version") if paths else ""
    probe=_probe("ffprobe","-version") if paths else ""
    programs={k:_version(s) for k,s in (("ffmpeg",ff),("ffprobe",probe))} if paths else {}
    filters=set(re.findall(r"^\s*[.A-Z]{3}\s+([a-zA-Z0-9_]+)\s",_probe("ffmpeg","-filters"),re.M)) if ff else set()
    encoders=set(re.findall(r"^\s*[.A-Z]{6}\s+([a-zA-Z0-9_]+)\s",_probe("ffmpeg","-encoders"),re.M)) if ff else set()
    presets={
        "inspect":([],[]),
        "frames":(["select","scale"],["png"]),
        "cuts":(["scdet","metadata","scale","format"],["rawvideo"]),
        "edit":(["concat","split","trim","settb","setpts","atrim","asettb","asetpts"],
                ["ffv1","libx264","aac","pcm_s32le","png","rawvideo"]),
        "product":(["zoompan","scale","format","asettb","asetpts","atrim"],["libx264","png","aac"]),
    }
    needs={}
    for name in paths:
        cols,codes=presets[name]
        missing=["python>=3.10"] if not supported else []
        if not probe:missing.append("ffprobe")
        if name!="inspect":
            if not ff:missing.append("ffmpeg")
            else:
                missing.extend("filter:"+s for s in cols if s not in filters)
                missing.extend("encoder:"+s for s in codes if s not in encoders)
        needs[name]={"detected":not missing,"missing":missing}
    options={}
    if "cuts" in paths:
        for label,names in [("cross_check",["scenedetect-headless","scenedetect"]),
                            ("otio_export",["OpenTimelineIO"]),("videomd_validation",["videomd"])]:
            options[label]=_optional(names)
    if skill in (None,"video-adaptation","video-remake","video-storyboard"):
        needs["paper"]=dict(detected=supported,missing=[] if supported else ["python>=3.10"])
    ok=supported and all(v["detected"] for v in needs.values())
    if ok:
        note=("Requirements detected for the listed paths. Use a sample to check the actual decoder and media."
              if english else "已检测到所列路径的依赖。请用样片核对实际解码与输出。")
    else:
        note=("Check the missing entries. Work on a paper shot list until the required local tools are available."
              if english else "请查看缺失项。环境未备好时，可以先整理镜表和待核内容。")
    return {"schema":"vs/environment-1","entry":skill or "video","python":py,
            "programs":programs,"paths":needs,"complete":ok,"optional_versions":options,
            "nonfree_build_flag":("--enable-nonfree" in ff) if ff else None,
            "status":note,"scope":"presence-only","installs":0,"service_calls":0}
