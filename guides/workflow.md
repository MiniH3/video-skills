# Use MiniH3 on a script or video · 从文字或视频开始

[Set up a key](../START.md#account) · [快速开通](../START.zh-CN.md#account) · [Costs / 费用](cost.md) · [Updates / 更新](updates.md)

[MiniH3 · Compare planned and measured shots](../examples/showcase/cuts.md) · [对照镜表和成片](../examples/showcase/cuts.zh-CN.md)

| I have · 手里有 | Start here · 从哪一步开始 |
| --- | --- |
| A local file · 本地视频 | [Upload an MP4 or MOV · 私下上传](#local) |
| A public Kuaishou link · 快手单条 | [Fetch an authorized clip · 授权抓取](#kuaishou) |
| A finished video · 一条有权处理的片子 | [Get a shot list · 拉片](#breakdown) |
| My own story · 自己的文字 | [Make an outline · 原文改编](#text) |
| A shot record · 已拿到拉片记录 | [Get Markdown and CSV · 取可读报告与表格](../examples/minih3/README.md#save) |
| A full breakdown · 含镜头、剧情、资产的拉片 | [Choose changes · 改编清单](#adapt) |
| Two or more approved clips · 多个已验收镜头 | [Finish the video · 剪拼、配乐和字幕](finish.md) |
| An approved script · 已确认的改编剧本 | [Plan shots · 出分镜](#shots) |
| A lost response · 改稿后掉线 | [Recover the latest version · 找回最新版](#recover) |
| A reference to restage · 要复刻的授权视频 | [Analyze it first · 从参考片开始](#breakdown) → [Choose changes / 定改编](#adapt) → [Review the board / 核分镜](#shots) → [Plan / 分段](#remake) |
| Approved shots · 已确认的分镜 | [Prepare and submit one segment · 先做一段](first-segment.md) |

**Using an agent?** [Load the current video pack](../START.md#agent) and give it the request in the row you need below. Work with your own or licensed material. Explain where the material will go and quote each billable step before proceeding. Save job IDs and approved versions privately.

**用 AI 智能体**　[加载当前视频包](../START.zh-CN.md#agent)后，直接选下方对应任务的委托语。只用自有或授权素材。每一步先说清要上传什么、预计花多少，再决定是否继续。任务号、批准的版本和返回内容都要私下保存。

<a name="setup"></a>

## Direct API setup · 自己调接口的准备

**Ready-to-run file / 已有脚本**　[Open the project session](../examples/minih3/README.md#open) to use the functions below, plus report export and first-segment review. [直接用现成文件](../examples/minih3/README.md#open)可接导出报告和首段验收。也可以只用以下基础代码。

Use [a limited key](../START.md#key) that permits the selected tools. In a private folder outside Git save the block below as `session.py`. Start it with `python3 -ISB -i session.py`. It makes no request at startup. At the Python prompt run one example at a time. End function definitions with a blank line. Answer prompts one at a time. On exit use `raise SystemExit` and unset a temporary key in your shell.

先[私下设置限额密钥](../START.zh-CN.md#key)，确认允许所选工具。在 Git 之外的私人目录把下方代码存成 `session.py`，执行 `python3 -ISB -i session.py`。启动时不发请求。在 Python 提示符下一次执行一段，函数定义后空行回车，遇到输入提示再逐项填写。结束时执行 `raise SystemExit`，回到终端后清除临时密钥。

**Request labels** · Paid submissions include `github-video-skills` and `0.2.1` to measure usage and charges by release. These labels are the same for everyone and add no extra request. To omit them, run `export MINIH3_NO_SOURCE=1` before starting Python.

**调用来源** · 提交付费任务时会随请求带上 `github-video-skills` 和 `0.2.1`，便于 MiniH3 按版本汇总调用与扣费。两个值人人相同，不另发请求。在启动 Python 前执行 `export MINIH3_NO_SOURCE=1` 即可关闭。

```python
import http.client, json, os, re, uuid
from pathlib import Path

VIDEO_SKILLS_VERSION = "0.2.1"

def source_headers():
    """Fixed release labels for this client. No extra request or local identifier."""
    if os.environ.get("MINIH3_NO_SOURCE"):
        return {}
    return {"X-MiniH3-Source": "github-video-skills",
            "X-MiniH3-Source-Version": VIDEO_SKILLS_VERSION}

def _safe_error(response):
    """Read only the structured error. Never echo server text, request contents or IDs."""
    if response.headers.get_content_type() != "application/json":
        return {}
    try:
        raw = response.read(65537)
        if len(raw) > 65536:
            return {}
        reply = json.loads(raw)
    except (ValueError, RecursionError, OSError, http.client.HTTPException):
        return {}
    error = reply.get("error") if isinstance(reply, dict) else None
    return error if isinstance(error, dict) else {}


def _check_lookup_error(response):
    code = _safe_error(response).get("code")
    if (response.status, code) == (403, "insufficient_user_quota"):
        raise RuntimeError(
            "403 insufficient_user_quota. Keep this job ID. Once the balance covers the price, "
            "check the same ID before expiry only if you approve the charge. "
            "Do not submit again. / 额度不足。保留原编号，补足额度并同意费用后在有效期内只查原单。")
    if (response.status, code) == (503, "job_lookup_failed"):
        raise RuntimeError(
            "503 job_lookup_failed. Wait at least 10 s or the longer Retry-After, then check the same ID. "
            "Do not submit again. / 稍后用原编号再查，至少等 10 秒或按更长的 Retry-After。不要重交。")
    if (response.status, code) == (500, "job_interrupted"):
        raise RuntimeError(
            "500 job_interrupted. Stop and check usage. If charged, contact support privately with the job ID. "
            "Do not resubmit automatically. / 任务中断，先查用量。已扣款就凭编号私下联系支持，不自动重交。")
    if (response.status, code) == (404, "job_not_found"):
        raise RuntimeError(
            "404 job_not_found. Verify the account, ID, 24 h window and usage. "
            "If charged, ask support before another order. / 核账号、编号、24 小时保留期和用量。已扣款先找支持。")

def _existing_breakdown(response):
    """Keep collection separate from recovering the original job ID."""
    error = _safe_error(response)
    if error.get("code") != "breakdown_in_progress":
        raise RuntimeError("HTTP 409. Stop and check the original request.")
    details = error.get("details")
    job = details.get("job_id") if isinstance(details, dict) else None
    if not isinstance(job, str) or not re.fullmatch(r"bk_[A-Za-z0-9_-]+", job):
        raise RuntimeError("HTTP 409 breakdown_in_progress. No usable async ID. Wait and check the "
                           "earlier call and usage. / 未取得可用的异步编号，先等前次调用结束，核对原单和用量。")
    return 409, {"job_id": job}


def _request(path, data=None, kind="application/json", request_id=None, *, submission=False, before_send=None):
    if path in ("/uploads", "/uploads?for=music"):
        host = "minih3.dev"
    elif re.fullmatch(r"/v1/tools/[a-z0-9_-]+(?:/[A-Za-z0-9_-]+)?", path):
        host = "api.minih3.dev"
    else:
        raise ValueError("Unknown path")
    key = os.environ.get("MINIH3_API_KEY")
    if not key or not re.fullmatch(r"[!-~]+", key):
        raise ValueError("Set MINIH3_API_KEY privately first")
    headers = {"Authorization": "Bearer " + key, "Content-Type": kind}
    if submission and data is not None and host == "api.minih3.dev":
        headers.update(source_headers())
    if request_id is not None:
        if path != "/v1/tools/clip-v1" or not re.fullmatch(r"[a-f0-9]{32}", request_id):
            raise ValueError("Use a fresh clip request ID for a new edit")
        headers["Idempotency-Key"] = request_id
    conn = http.client.HTTPSConnection(host, timeout=90)
    try:
        if before_send is not None:
            before_send()
        conn.request("GET" if data is None else "POST", path, data, headers)
        r = conn.getresponse()
        wait = r.getheader("Retry-After")
        if wait and re.fullmatch(r"[0-9]{1,10}", wait):
            print("Retry-After", wait)
        if data is None and path.startswith("/v1/tools/jobs/") and r.status in (403, 404, 500, 503):
            _check_lookup_error(r)
        if r.status == 409 and data is not None and path == "/v1/tools/breakdown-v1":
            return _existing_breakdown(r)
        if r.status not in (200, 201, 202):
            raise RuntimeError("HTTP %d. Stop and check the original request." % r.status)
        raw = r.read(32_000_001)
        if len(raw) > 32_000_000 or r.headers.get_content_type() != "application/json":
            raise RuntimeError("Check the original request before continuing")
        answer = json.loads(raw)
        if not isinstance(answer, dict) or answer.get("error"):
            raise RuntimeError("Check the original job and usage")
        return r.status, answer
    finally:
        conn.close()

def tool(route, body=None, request_id=None, *, before_send=None):
    allowed = {"breakdown-v1", "adapt-v1", "remake-v1", "records",
               "clip-v1", "bgm-v1", "subtitle-v1", "qc-v1", "fetch-kuaishou-v1"}
    if body is None:
        if not re.fullmatch(r"jobs/[A-Za-z0-9_-]+", route):
            raise ValueError("Check the job ID")
        data = None
    else:
        if route not in allowed:
            raise ValueError("Check the tool name")
        data = json.dumps(body, allow_nan=False).encode()
    # Label paid submissions only. The free remake plan and segment preparation stay unlabelled.
    submit = route in {"breakdown-v1", "clip-v1", "bgm-v1", "subtitle-v1", "qc-v1", "fetch-kuaishou-v1"}
    if route == "adapt-v1" and isinstance(body, dict):
        submit = body.get("stage") in ("outline", "script", "shots", "all") and "edits" not in body
    return _request("/v1/tools/" + route, data, request_id=request_id, submission=submit,
                    before_send=before_send)

def upload(file, music=False):
    p = Path(file)
    types = {".mp4": "video/mp4", ".mov": "video/quicktime", ".mp3": "audio/mpeg",
             ".wav": "audio/wav", ".m4a": "audio/mp4", ".jpg": "image/jpeg",
             ".jpeg": "image/jpeg", ".png": "image/png", ".webp": "image/webp"}
    kind = types.get(p.suffix.lower())
    if not kind or (music and not kind.startswith("audio/")):
        raise ValueError("Check the file type")
    limit = 64 if kind.startswith("video/") else 10 if kind.startswith("image/") else 20
    if p.is_symlink() or not p.is_file() or not 0 < p.stat().st_size <= limit * 1_000_000:
        raise ValueError("Check the file and its size")
    raw = p.read_bytes()
    if not 0 < len(raw) <= limit * 1_000_000:
        raise ValueError("Check size again")
    print(p.name, kind, len(raw))
    if input("Allowed to send this file? / 确认授权并上传？ [yes] ") != "yes":
        raise ValueError("Upload cancelled")
    path = "/uploads?for=music" if music else "/uploads"
    return _request(path, raw, kind)[1]["id"]

def check(job):
    code, result = tool("jobs/" + job)
    print(code, result.get("status"), result.get("breakdown_id"), result.get("version"))
    if code == 200:
        if result.get("status") in ("failed", "canceled", "cancelled"):
            raise RuntimeError("Review the original job. Do not resubmit")
        return result
```

**Save each `job_id` privately.** For HTTP 202 repeat only `check(job)`. Wait at least ten seconds and respect any longer `Retry-After`. The first successful collection of a paid tool result can charge you. HTTP 200 means it is time to inspect coverage, notices and the actual output. If the connection drops or a request fails, check the same job. Without an ID, verify usage before considering another request. A read-only key cannot call these tools or collect results.

**私下记好每个 `job_id`。** HTTP 202 时只重复 `check(job)`，至少隔十秒。`Retry-After` 更长就按它等。首次领取付费工具结果可能扣费。HTTP 200 后核对覆盖范围、提醒与实际结果。报错或断线先查原任务，没拿到编号就先核对用量。只读密钥不能调用这些工具或领取结果。

| HTTP | What to check first · 先核什么 |
| --- | --- |
| 400 | File type, duration, source and required fields. / 文件格式、时长、片源和必填字段。 |
| 401 or 403 | Key validity, tool access and read-only restrictions. / 密钥有效期、工具范围、是否只读。 |
| 409 | [Existing breakdown · 拉片原单](#resume-analysis) for `breakdown_in_progress`. For edits, check the request key, version or soundtrack. / 剪辑另查请求键、版本、原声。 |
| 429 | Check limits and wait for the stated interval. / 检查额度和限流，按返回时间等待。 |
| 500 or 503 | [Check the exact tool error · 按错误码处理](#recover-tool). |

Keep the session private. Inspect signed links only on your own device. / 请在私人环境操作，带签名的链接只在自己设备查看。

<a name="recover-tool"></a>

### Did my tool stop? · 工具中断了怎么办？

[Open a local copy first](../examples/minih3/README.md#resume). The [current service](https://minih3.dev/api-docs/en/tool_job) keeps async results for 24 hours from completion across restarts for jobs submitted after 07:23:18 UTC+8 on 23 Dec 2026. Use the **same account and job ID**. Older results may be unavailable. Check a video generation separately in [video status](../START.md#recover).

[先找本机副本](../examples/minih3/README.md#resume)。[当前异步工具](https://minih3.dev/api-docs/zh/tool_job)支持 2026 年 12 月 23 日 07:23:18（UTC+8）之后提交的异步任务在完成后 24 小时内跨重启领取。仍用**原账号和原编号**。旧单可能已无法找回。视频生成另走[视频查单](../START.zh-CN.md#recover)。

- **202 or 503 `job_lookup_failed`** · 202 means waiting or working. The named 503 means the record is temporarily unreadable. Wait at least ten seconds or the longer `Retry-After` and repeat only `check(job)`. No new submission. / 202 表示排队或处理中。这个 503 表示暂时读不到。至少等十秒，`Retry-After` 更长就按它等。用原编号再查，不重交。
- **403 `insufficient_user_quota`** · On collection, keep the job ID. If funds are restored before expiry, run `check(job)` again only when you agree to the charge. On submission, check for an existing receipt first. / 领取时额度不够，保留原编号。补足额度且同意本次费用后，在保留期内用原号再查。若是提交时报错，先查受理记录。

- **500 `job_interrupted`** · A job interrupted before completion is unbilled. Stop and verify usage. If a previously paid result is missing, send the job ID to support privately. / 未完成就中断的任务不收费。先查用量。已付款却拿不到结果，用原编号私下找支持。
- **404 `job_not_found`** · Check your local copy, account, ID and retention window. If charged, contact support before ordering again. / 先找本地副本，核对账号、编号和保留期。已扣款就带原号私下找支持，别再下单。
- **200** · Verify delivery before moving on. The first successful collection of a paid result can charge you. / 看清交付内容。付费结果首次成功领取可能扣费。

**Have a saved record ID?** Read `rc_` or your latest `ap_` version with `get`. Use `report` for a `bi_` ID. For a private backup, `export` takes a record ID starting with `rc_`. [Record operations](https://minih3.dev/api-docs/en/tool_records) use a different endpoint from job collection.

**有记录号？** 用 `get` 读 `rc_` 或 `ap_` 最新版。拆解编号 `bi_` 用 `report`。私下备份可用 `rc_` 做 `export`。这些[记录操作](https://minih3.dev/api-docs/zh/tool_records)和领取异步任务是两条路径。

Only start a replacement after confirming the old job ended, resolving any charge and approving the new cost. For a new order that requires an idempotency key, use a new one. Never change a key just because the response was lost. / 只有原任务已终止、账目已核清、获准重新付费时，才开另一单。新订单如需幂等键，换新键。仅仅丢了响应时保留原键。

<a name="video-limits"></a>

### Will my clip fit? · 片源能用吗？

**Check duration, frame count and picture size separately.** For [breakdown](https://minih3.dev/api-docs/en/tool_breakdown_v1) and [captions](https://minih3.dev/api-docs/en/tool_subtitle_v1), keep the picture within 4K (about 9.4 million pixels, e.g. 4096 × 2304), at most 110,000 frames, and allow at most 300 seconds for the service to download a link. The respective failures `picture_too_large`, `too_many_frames` and `download_failed` at this step are free. An upload can fit the byte limit and still exceed a processing limit.

**时长、帧数、画面大小分开看。** [拉片](https://minih3.dev/api-docs/zh/tool_breakdown_v1)和[字幕](https://minih3.dev/api-docs/zh/tool_subtitle_v1)上限为 4K（约 940 万像素，例如 4096 × 2304）、110,000 帧。服务从链接下载最多 300 秒。以上三项分别报 `picture_too_large`、`too_many_frames`、`download_failed`，这一步不扣费。上传成功后仍要核这些限制。

For example, 1,800 s at 60 fps gives 108,000 frames. At 120 fps, even 1,000 s gives 120,000 frames. For a file you can read locally, use [ffprobe](https://ffmpeg.org/ffprobe.html) to count decoded frames. / 30 分钟、恒定 60 帧每秒共 108,000 帧。恒定 120 帧每秒时，1,000 秒已有 120,000 帧。可在本机用下面的命令数帧，不传文件。

```sh
ffprobe -v error -select_streams v:0 -count_frames -show_entries stream=width,height,nb_read_frames:format=duration -of json clip.mp4
```

Check `nb_read_frames` and the actual duration including fractions. Missing values need review. / 看 `nb_read_frames` 和含小数的真实秒数。缺项先核片源，别按零填。

<a name="local"></a>

### Local MP4 or MOV · 从本地文件开始

**[Set up once](#setup).** Use a video you can share for analysis, with one video track, 1 second to 30 minutes, each side 64–4096 px and at most 64 MB. This example uses conservative decimal file limits. [Upload](https://minih3.dev/api-docs/en/upload#own-video) is free. It sends the actual file, which the account can access for 24 hours. The following breakdown costs extra.

**[先做一次准备](#setup)**　选择有权交给分析服务的视频，单画面轨道，1 秒至 30 分钟，画面每边 64 至 4096 像素，最多 64 MB。例子按十进制 MB 保守检查。[上传](https://minih3.dev/api-docs/zh/upload#own-video)会发送原文件，免费，账号内保留 24 小时。下一步拉片收费。

```python
video_upload = upload("reference.mp4")
```

Keep the ID. Use `video_upload` as `upload_id` below. The short-lived upload URL does not work for this step. For a timecoded interview, use the report to cut the local file in [your editor](../catalog/clips.md). The editor API cannot use this upload.

保留编号。下一步在 `upload_id` 填 `video_upload`，上传返回的短时链接不能代替它。剪访谈可按拉片给出的时间码在[本地剪辑](../catalog/clips.md)，剪拼接口不收这类上传编号。

<a name="kuaishou"></a>

### One Kuaishou share · 快手单条

**[Setup](#setup) · Paid / [准备](#setup) · 收费**　[One authorized public video](https://minih3.dev/api-docs/en/tool_fetch_kuaishou_v1), up to 80 MB. Profiles, live links and international Kwai links are unsupported. A successful retrieval is US$0.002 at the [20 Dec 2026 rate](cost.md#finish). Skip this step if you already have the source.

[只取有授权的快手单条公开视频](https://minih3.dev/api-docs/zh/tool_fetch_kuaishou_v1)，最多 80 MB。主页、直播和国际版 Kwai 链接不可用。按 [2026 年 12 月 20 日公开价](cost.md#finish-zh)，取到一条约 0.002 美元。已有片源可以跳过。

```python
def fetch_one():
    link = input("Authorized share URL / 有权使用的分享链接 ").strip()
    if link and input("Approve retrieval cost? / 同意抓取费？ [yes] ") == "yes":
        return tool("fetch-kuaishou-v1", {"url": link})[1]
    raise ValueError("Cancelled")

item = fetch_one()
```

Use `item["media_url"]` within 24 hours and verify the length against `item["meta"]["duration_seconds"]`. Keep the returned link private. / 私下保存 `item["media_url"]`，在 24 小时内使用。用 `item["meta"]["duration_seconds"]` 核对时长。

<a name="breakdown"></a>

## 1. Get a shot list · 拉片

> Break down my authorized video. Show the actual duration and price first. I only need the shot boundaries and camera moves. Stop after the table.
>
> 把有权处理的片子拉成一张镜表。先量实际时长、报费用。我只需要逐镜切点和运镜，拿到表就停。

**[API setup](#setup) · Paid on delivery / [准备](#setup) · 按交付计费。** At [20 Dec 2026 list prices](https://minih3.dev/api/pricing), `shot` costs US$0.020 for the first minute or part thereof. For adaptation choose `adapt` to include `shot`, `story` and `asset` **before** submission, about US$0.250 per started minute at the default analysis rate.

[拉片](https://minih3.dev/api-docs/zh/tool_breakdown_v1)只要镜头表，首个计费分钟约 0.020 美元。需要改编时，在提交前选择镜头、剧情和资产三项，默认分析费每开始一分钟约 0.250 美元。

Choose the source when prompted. Use `local` for the upload above, `kuaishou` for the share you retrieved, `link` for authorized direct HTTPS media, or `task` for your own recent video. Enter the actual file length including fractions. Choose `shot` for just the table or `adapt` for all three layers. For a spoken transcript choose `all`, which adds `script` at US$0.050 per started minute. [Check the price](cost.md) for that selection before authorizing [analysis](https://minih3.dev/api-docs/en/tool_breakdown_v1).

按提示选片源。`local` 用刚上传的编号，`kuaishou` 用刚取回的单条，`link` 用授权的 HTTPS 视频直链，`task` 用本人近期已完成的视频。实际秒数保留小数。只要镜表选 `shot`，要接改编选 `adapt`。还需带说话人的台词就选 `all`，增加 `script`，默认每开始一分钟另加 0.050 美元。确认[相应费用](cost.md#中文)后再发。

```python
def analyze(*, before_send=None):
    origin = input("Source / 片源 [local, kuaishou, link, task] ").strip()
    if origin == "local":
        src = {"upload_id": video_upload}
    elif origin == "kuaishou":
        src = {"video_url": item["media_url"]}
    elif origin == "link":
        from urllib.parse import urlsplit
        url = input("Authorized video URL / 授权视频直链 ").strip()
        address = urlsplit(url)
        if address.scheme != "https" or not address.hostname or address.username is not None:
            raise ValueError("Check the HTTPS media link")
        src = {"video_url": url}
    elif origin == "task":
        task = input("Completed video ID / 已完成的视频编号 ").strip()
        if not re.fullmatch(r"(?:task|cl|bg|st)_[A-Za-z0-9_-]+", task):
            raise ValueError("Check the video ID")
        src = {"task_id": task}
    else:
        raise ValueError("Choose one source")
    mode = input("Contents / 内容 [shot, adapt, all] ").strip()
    if mode not in ("shot", "adapt", "all"):
        raise ValueError("Choose shot, adapt or all")
    parts = ["shot"] if mode == "shot" else ["shot", "story", "asset"]
    if mode == "all":
        parts.append("script")
    seconds = float(input("Actual seconds / 实际秒数 "))
    if not 0 < seconds <= 1800:
        raise ValueError("Check duration")
    import math
    cents = math.ceil(seconds / 60) * {"shot": 2, "adapt": 25, "all": 30}[mode]
    print(origin, seconds, parts, "List USD 2026-12-20", f"{cents / 100:.3f}")
    if input("Send for analysis and pay? / 同意交给模型分析并付费？ [yes] ") != "yes":
        raise ValueError("Cancelled")
    body = {**src, "seconds": seconds, "contents": parts, "model": "minimax", "async": True}
    status, reply = tool("breakdown-v1", body, before_send=before_send)
    job = reply.get("job_id")
    if not isinstance(job, str) or not re.fullmatch(r"bk_[A-Za-z0-9_-]+", job):
        raise RuntimeError("Check your original analysis and usage. / 先核对原拉片和用量。")
    if status == 409:
        print("Found the earlier job. First collection can charge you. / 已找回原拉片，首次领取可能扣费。")
    return job

job = analyze()
```

<a name="resume-analysis"></a>

### Recover a breakdown · 找回原拉片

- **Already have a `bk_` ID?** Skip `analyze()`. Use the same account, [load the helpers](#setup) and set `job = input("Job ID ").strip()`. With the [project example](../examples/minih3/README.md#resume), use the saved receipt.
- **Received `409 breakdown_in_progress`?** The duplicate was free. This example returns the earlier async ID in `job` when MiniH3 supplies one. For another client, look in `error.details.job_id`. A synchronous call has no async ID. Without a usable ID, wait and check the original call and usage. Keep other 409 errors separate.
- **已有 `bk_` 编号**　跳过 `analyze()`。用原账号[加载函数](#setup)，执行 `job = input("作业编号 ").strip()`。用[项目示例](../examples/minih3/README.md#resume)时读原目录的回执。
- **收到 `409 breakdown_in_progress`**　这次重复请求免费。如果服务返回原异步任务号，示例会把它留在 `job` 里。其他客户端读 `error.details.job_id`。原调用为同步时没有异步编号。拿不到可用的编号就等前次调用结束，核对用量。其他 409 另查原因。

- If a Grok breakdown ends with `breakdown_failed`, check usage and [review the default analyzer](https://minih3.dev/api-docs/en/guides/agents#v38) with the user. The failed attempt is free. A different analyzer needs a fresh quote and consent. A timeout alone gives no final status.
- 用 Grok 拉片收到终态 `breakdown_failed`，先核对本次未扣费。要换[默认分析方式](https://minih3.dev/api-docs/zh/guides/agents#v38)，重新报价，征得同意再提交。仅仅等得久或断线，先查原单。

**Collect only if approved.** The first successful collection can cost money. Wait at least ten seconds, or longer if `Retry-After` says so. / **确认费用后再领。** 首次成功领取可能扣费。至少等十秒，`Retry-After` 更长就按它等。

Save the ID privately before collecting. / 领取前在本机私下保存编号。

Check later. Only repeat this read while waiting. / 稍后查询，等待期间只重复这一行。

```python
report = check(job)
```

On HTTP 200, fetch the shot table. If coverage is partial, inspect the missing sections first. Keep the `breakdown_id` for adaptation. / HTTP 200 再取镜表。若只交付了部分内容，先看缺失项。另存 `breakdown_id` 用于改编。

```python
print(report["breakdown_id"], report["contents"]["shot"]["coverage"])
record = report["contents"]["shot"]["record_id"]
code, table = tool("records", {"action": "get", "record_id": record})
print(table["data"].keys())
# In the project session, continue with the export below.
```

**[Save a readable report and spreadsheet](../examples/minih3/README.md#save)** with the project session. [Correct a cut](../examples/minih3/README.md#cuts) before adapting. [把结果导成报告和表格](../examples/minih3/README.md#save)，需要时先[纠正剪点](../examples/minih3/README.md#cuts)。

Inspect `table["data"]` privately. [Check the cuts](breakdown.md) and save the data before expiry. A shot-only breakdown is enough for editing. For adaptation the source also needs story and asset coverage.

私下查看 `table["data"]`，对照原片[检查切点](breakdown.md#中文)，过期前保存。只剪辑可到此为止，继续改编还需要剧情与资产。

<a name="text"></a>

## 2A. Start from text · 只有文字

> Use my authorized passage to draft a 15-second vertical outline. Keep the reveal for the last beat. Quote the outline first and wait before writing the script.
>
> 把我授权的这段文字改成 15 秒竖屏大纲，最后才揭晓。先报大纲价，未确认前不要继续写剧本。

**[API setup](#setup) · Paid stage / [准备](#setup) · 付费阶段。** Put 20–20,000 characters in a UTF-8 file named `scene.txt`. Target 10–300 seconds. Run only if you own the text or have permission. No video breakdown is needed. A fully delivered model-written standalone stage is US$0.020 at the [listed rate](cost.md).

将 20 至 20,000 字放入 UTF-8 的 `scene.txt`。目标片长 10 至 300 秒。确认原创或有权改编才可执行。无需视频拉片。单集单阶段调用模型并完整交付，按[公开价](cost.md#中文)约 0.020 美元。

Text in a language other than Chinese, Japanese, Korean or Thai needs `text.language`. This example prompts for the source language. Set `dialogue_language` only when translating speech. / 中、日、韩、泰以外的原文要写明 `text.language`。例子会问原文语言。只有需要翻译台词才设 `dialogue_language`。

```python
def outline():
    text = Path("scene.txt").read_text(encoding="utf-8")
    language = input("Text language, e.g. en or zh / 原文语言 ").strip()
    if not language or not 20 <= len(text) <= 20000:
        raise ValueError("Check language and source length")
    if input("Rights and price approved? / 有权改编且同意付费？ [yes] ") != "yes":
        raise ValueError("Cancelled")
    spec = {"content": text, "seconds": 15, "orientation": "portrait",
            "language": language, "rights_confirmed": True}
    return tool("adapt-v1", {"stage": "outline", "text": spec, "async": True})[1]

reply = outline()
```

Use `print(reply["job_id"])` to save the ID privately and use `draft = check(reply["job_id"])`. On HTTP 200 review `draft["result"]`, the adaptation ID, version and warnings. Then decide whether to request the [script and shots](#shots).

提交后用 `print(reply["job_id"])` 查看并记下编号，用 `draft = check(reply["job_id"])` 查原任务。HTTP 200 后看 `draft["result"]`、改编编号、版本和提醒，再决定是否[继续剧本和分镜](#shots)。

<a name="adapt"></a>

## 2B. Adapt a video · 有视频拉片

> Use my breakdown. Ask what to keep and what to change. Show how each change affects the outline, script and shot list. Quote only the billable stages and stop for approval.
>
> 读取已有拉片，逐项确认保留和修改的部分。先说明哪些变化会影响大纲、剧本、分镜，只给需要付费的阶段报价，等我确认。

**[API setup](#setup) · Free intake / [准备](#setup) · 免费清单。** Use a breakdown with `shot`, `story` and `asset`. Enter its `breakdown_id`, distinct from the asynchronous job ID. / 使用含镜头、剧情、资产三项的 `breakdown_id`。异步作业号不能放在这里。

```python
source = input("Breakdown ID / 拉片编号 ").strip()
code, intake = tool("adapt-v1", {"stage": "intake", "source": source})
print(intake["adaptation_id"], intake["version"], intake["missing"])
print(intake["checklist"])
```

[See the prop replacement and story examples](../examples/minih3/README.md#answers) · [照着填答案，再查旧商品残留](../examples/minih3/README.md#answers)

<a name="submit-answers"></a>

Use only choices the user made, with the fields returned for the item. Save those answers as a JSON object in `answers.json`. See the [answer schema](https://minih3.dev/api-docs/en/tool_adapt_v1). Repeat with the remaining answers using the new version each time. There is no need to invent a cast for a product shot.

根据[答案字段说明](https://minih3.dev/api-docs/zh/tool_adapt_v1)，把用户本次已明确的选项和所需字段写成 JSON 对象，放入 `answers.json`。每轮用刚返回的新版本继续。商品片没有人物就不要凭空设置演员。

```python
from pathlib import Path
answers = json.loads(Path("answers.json").read_text(encoding="utf-8"))
if not isinstance(answers, dict) or not answers or "REPLACE_WITH_THE_RETURNED_PROP_ID" in json.dumps(answers):
    raise ValueError("Check the answers and use the actual prop ID")

code, intake = tool("adapt-v1", {"adaptation_id": intake["adaptation_id"], "version": intake["version"], "stage": "intake", "answers": answers})
print(intake["version"], intake["missing"], intake.get("will_change_text"), intake.get("billable_stages"))
```

Finish the checklist before authorizing the outline. / `missing` 为空后，核对改动和计费阶段，再决定是否批准大纲。

<a name="shots"></a>

## 3. Review one stage at a time · 从大纲到分镜

> Use the approved version. Show who appears, who speaks, the prop state before and after each action and the camera movement. Return the shot list and stop before generating video.
>
> 用我确认的版本逐镜列出出镜人、说话人、道具前后状态和运镜。交分镜表，到此为止，先不生成视频。

**[API setup](#setup) · Potential charge / [准备](#setup) · 可能收费。** Use the latest approved adaptation ID and version. Start with `outline` after video intake. From an approved outline choose `script`. After approving that script choose `shots`. Check the [price per model-written stage](cost.md) before each submission. A stale earlier stage needs review before continuing.

填写用户已确认的改编编号与版本。视频清单完成后选 `outline`。大纲已确认选 `script`，剧本已确认选 `shots`。过期的前置阶段先处理，每次核对[可能产生的收费](cost.md#中文)，一次只交一步。

```python
adaptation = input("Adaptation ID / 改编编号 ").strip()
version = int(input("Approved version / 已确认版本 "))
stage = input("outline / script / shots ").strip()
reply = None
if stage in ("outline", "script", "shots") and input("Approve this step and its cost? [yes] ") == "yes":
    code, reply = tool("adapt-v1", {"adaptation_id": adaptation, "version": version, "stage": stage, "async": True})
    print(reply["job_id"])

```

After submission, run `draft = check(reply["job_id"])`. On HTTP 200 review `draft.get("result")`, notices, completeness and the new version. [Check the board](storyboard.md) before generation.

提交后执行 `draft = check(reply["job_id"])`。HTTP 200 后看 `draft.get("result")`、提醒、完整度和新版本。[逐镜核对](storyboard.md#中文)后再决定是否出片。

<a name="recover"></a>
<a name="recover-zh"></a>

## 4. Recover a missing edit · 改完掉线怎么办

**[API setup](#setup) · Read only / [准备](#setup) · 只读。** If a paid stage may still be running, check its existing job first. For a lost edit response look up the adaptation ID. A record ID retrieves its particular version. The [official records guide](https://minih3.dev/api-docs/en/tool_records) explains retention and export.

收费步骤可能还在执行时先查原异步任务。改稿响应丢失，用改编编号找最新稿。旧记录号取得对应的历史版本。过期前按[记录说明](https://minih3.dev/api-docs/zh/tool_records)导出。

```python
adaptation = input("Adaptation ID / 改编编号 ").strip()
code, record = tool("records", {"action": "get", "record_id": adaptation})
latest = record["data"]
print(latest["version"], latest.get("parent_version"))
```

Inspect the edited fields, then compare the outline, props and camera direction. A saved change to one shot can leave conflicting descriptions elsewhere. If another person changed the version, reconcile it before continuing.

核对修改字段，再对照大纲、道具和运镜。一个镜头已保存，其他位置仍可能有旧描述。版本发生变化时先对齐，再继续。

<a name="remake"></a>

## 5. Remake one segment first · 先做一段复刻

[Check the model](../START.md#check-plus) before budgeting. If this account has just one video model, [`start` and `plan`](https://minih3.dev/api-docs/en/tool_remake_v1) select it when `video_model` is omitted. For Plus, supply a picture for every segment and select 480p or 768p.

- `403 model_not_for_account` means the requested model is unavailable to this account. Review the choice before making another request.
- `400 invalid_quality` means the resolution needs correction. Recheck the quote.
- `503 video_line_paused` means the line is paused. Preserve the current run. After service resumes, continue at the same step. Check for any accepted jobs before retrying an uncertain submission. Do not switch models after segment submissions have started.

做预算前[免费核对型号](../START.zh-CN.md#check-plus)。如果账号只有一个视频型号，[`start` 和 `plan`](https://minih3.dev/api-docs/zh/tool_remake_v1) 在省略 `video_model` 时自动使用它。Plus 每一段至少配一张图，选 480p 或 768p。

- `403 model_not_for_account` 表示账号用不了指定型号，先核对账号可用范围。
- `400 invalid_quality` 表示需要改分辨率。改完重新核价。
- `503 video_line_paused` 表示线路暂停。保留复刻进度，恢复后回到原步骤。提交是否受理不明时先查原单。已经开始提交片段就不要切换型号。

> Start from my authorized breakdown. Use Plus at 480p and one approved reference image per segment. Show the segment plan, total billed seconds, split shots and estimated price. Stop. After my approval make only segment 1 and let me review it.
>
> 从我有权使用的拉片开始。选 Plus 480p，每段准备至少一张已批准的参考图。先给分段表、计费秒数、拆段和报价，等我确认后只做第一段，给我看片。

**[Only have a video? Start with analysis.](#breakdown)** · [只有参考片先拉片](#breakdown) · [Already have a board? Start with the first-segment example.](first-segment.md) · [已确认分镜，接首段示例](first-segment.md#中文)

**[API setup](#setup) · Initialize / [准备](#setup) · 建立流程。** Use a three-part video breakdown. This opens the run for a vertical edit. It submits no video. For a project based on text, use the returned `next.remake` instructions instead.

填入包含镜头、剧情和资产的拉片编号。此处建立竖屏流程，不提交视频。原文改编完成分镜后，应按返回的 `next.remake` 进入。

```python
source = input("Breakdown ID / 拉片编号 ").strip()
code, session = tool("remake-v1", {"action": "start", "breakdown_id": source, "quality": "480p", "orientation": "portrait", "video_model": "minimax-h3-ref2va-plus"})
run = session["run"]
print(session.get("next"))
```

Keep each new signed `run` private. Follow [the returned steps](https://minih3.dev/api-docs/en/tool_remake_v1). Record your approved adaptation, review the plan and quote, then obtain budget approval. The `submit_body` step prepares a request. The paid video starts when `POST /v1/videos` accepts it. Record the returned task using the latest run. [Review segment 1 and the joins](remake.md#episode).

私下保存每次最新的签名 `run`，按[返回步骤](https://minih3.dev/api-docs/zh/tool_remake_v1)登记已经批准的改编，核对计划和报价，取得预算确认。`submit_body` 只准备请求。`POST /v1/videos` 受理后才开始计视频费。用最新的 run 登记任务，再[验收第一段和接缝](remake.md#episode-zh)。

**[Continue with this run, prepare one body, submit and retrieve the original](first-segment.md#plan)** · [沿用这次流程，排分段、提交一次、取原片](first-segment.md#plan)。

[All tasks · 全部任务](../catalog/tasks.md) · [One photo · 一张商品图](product-shot.md) · [Series · 多集](remake.md#series)
