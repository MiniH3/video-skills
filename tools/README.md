# Nine video tools · 九个基础工具

[中文](#中文) · [Skills](../skills/README.md) · [Tests](../tests/README.md) · [Sign up and cap a key](../START.md#account) · [Live prices](https://minih3.dev/prices?lang=en) · [Updates](../guides/updates.md)

**[Pick a case](../examples/make.md) · [选例问价](../examples/make.zh-CN.md)**　[Replace one shot $0.075](../examples/make.md#retake) / [只补中间一镜 $0.075](../examples/make.zh-CN.md#retake)

**No account needed to start.** [Get the files](../examples/README.md#local). From the repository root with Python 3.10+, FFmpeg and ffprobe on your path, run `python3 -ISB tools/video.py --check`. Use a fresh output directory each time. All nine operations use the same [entry point](video.py). Run `python3 -ISB tools/video.py NAME --help` for options.

| Local work | MiniH3 API | Local review |
| --- | --- | --- |
| [inspect · read the media](#inspect) | [quote · public list price](#photo) | [preview · put a shot back](#edit) |
| [frames · extract frame numbers](#inspect) | [submit · one paid request](#submit) | [compare · check the boundaries](#edit) |
| [plan-shot · record one change](#edit) | [status · find the original](#status) | |
| | [fetch · save the result](#fetch) | |

<a name="inspect"></a>

## Read a real file

```sh
python3 -ISB tools/video.py inspect examples/field-test/lantern-retry.mp4 --out work/scan
python3 -ISB tools/video.py frames examples/field-test/lantern-retry.mp4 --indices 0,72,96,119,123 --width 320 --out work/frames
```

Open `work/scan/media.json` and `work/frames/frames/`. You should get 480×864, 124 frames at 24 fps, no audio track. Frame 119 ends the requested five seconds. Four more frames follow. [Why we kept this take](../examples/field-test/README.md)

<a name="photo"></a>

## From one photo to a downloaded H3 video

Use this route **or** the [official client](../START.md#terminal) for a given take. You do not need both. The [single-photo client](h3_job.py) targets `minimax-h3-ref2va-plus`, 480p or 768p, 1–15 seconds. It uses the public catalog and the [official multipart API](https://minih3.dev/api-docs/en/create_video). No automatic model switch or repeat submission.

**Quote without a key.** In Bash or Zsh, set the path to a photo you have permission to upload. Use a new private working directory outside Git. The command reads your files locally and retrieves the price list without sending your picture or prompt. It records the settings and hashes in `quote.json`. For a standalone estimate use [the calculator](../guides/cost.md).

```sh
PHOTO="$HOME/product.jpg"
WORK="$HOME/minih3-take-01"
mkdir -m 700 "$WORK" &&
  printf '%s\n' 'Keep the full product in <Picture 1> in frame. Move a little closer and hold. No music.' > "$WORK/prompt.txt" &&
  python3 -ISB tools/video.py quote --image "$PHOTO" --prompt-file "$WORK/prompt.txt" \
    --seconds 5 --tier 480p --orientation 1:1 --out "$WORK/job"
```

<a name="submit"></a>

### Submit only after reviewing both files and the quote

**Request labels** · Paid submissions include `github-video-skills` and `0.2.1` to measure usage and charges by release. These labels are the same for everyone and add no extra request. To omit them, run `export MINIH3_NO_SOURCE=1` before submitting.

[Set the key privately](../START.md#key) and [check Plus access](../START.md#check-plus). The next command uploads the original image, including its metadata, and the prompt. It creates **one real paid request** if accepted. Review the file for private content first. Use the exact quoted amount. The example uses the [20 December 2026 public price](https://minih3.dev/api/pricing). The estimate check is local. Your account rate may differ. For a test, consider setting a spending limit on the key.

```sh
python3 -ISB tools/video.py submit --run "$WORK/job" --image "$PHOTO" \
  --prompt-file "$WORK/prompt.txt" --allow-upload --approve-usd 0.060
```

The client checks the photo, prompt and live catalog again. It saves `request.json` exclusively **before** sending. Another invocation against this directory cannot initiate another paid request while that record remains. Never delete it to resolve a timeout. Treat the working directory as private.

<a name="status"></a>

### Find the task and check billed USD

```sh
python3 -ISB tools/video.py status --run "$WORK/job"
```

After reopening your terminal, restore `WORK` and the key. Use the original account. The [lookup](https://minih3.dev/api-docs/en/list_videos) reads the original request. A missing billing field means unknown. Keep a separate record of `charged_usd`, actual tier and billed seconds.

| Status | Action |
| --- | --- |
| `queued`, `in_progress` | Wait. Run only `status` again. |
| `unresolved` or `not_found` | Keep the directory, verify account and [usage](https://minih3.dev/usage-logs). A lookup may expire. Do not resubmit on this evidence. |
| `failed` | Check the original failure and the separate refund entry. |
| `completed` | Fetch promptly before `expires_at`. |

<a name="fetch"></a>

### Download once and inspect

```sh
python3 -ISB tools/video.py fetch --run "$WORK/job" --out "$WORK/take.mp4" &&
  python3 -ISB tools/video.py inspect "$WORK/take.mp4" --out "$WORK/inspection"
```

**Interrupted?** Keep the private folder and run the same `fetch` command with the same `--out` path. This reads the existing job and never submits another generation. A clean transfer failure or Ctrl+C can leave a hidden `.minih3-*.part` beside your output. It contains private video bytes. Leave it in place. Only a matching file, byte range and total length can resume. A server that returns the whole file starts a fresh download. If the partial file fails validation, choose a different output filename and run `fetch` only. A force quit may lose progress.

A 409 can mean the completed file is still being prepared. Wait and try **fetch only**. Stop on 410 or expiry. The [download endpoint](https://minih3.dev/api-docs/en/get_video_content) retains outputs for 24 hours. The client checks for a readable video stream and never replaces an existing file. It needs a filesystem that supports hard links and accepts up to 256 MiB. Review the actual color, crop, label, final motion and sound with the [product skill](../skills/product-shot/SKILL.md). Unset a temporary key with `unset MINIH3_API_KEY` when finished.

**What ran** · On 20 December we checked both public tiers and used this client's lookup and download functions on two existing, paid MiniH3 jobs. Each download matched the previously retrieved original byte for byte. The [six recorded generations](../examples/field-test/README.md) predate this wrapper. We tested its form and stop conditions locally. We have not placed a new paid order with its submit command.

<a name="edit"></a>

## Keep the cut outside one second intact

For your own editable footage, use a 24 fps constant-rate source named `original.mp4` and a matching replacement `take.mp4` with at least 24 frames. Both need compatible dimensions, cadence, color tags and pixel formats. The original must extend beyond frame 48. These commands replace [24, 48), preserving the original audio. Use `licensed-for-edit` in place of `owned` where applicable.

```sh
python3 -ISB tools/video.py plan-shot original.mp4 --rights owned --start 24 --end 48 \
  --action replace --change "Fix the hand position" --lock "Keep the dialogue and all other frames" \
  --candidate take.mp4 --candidate-in 0 --candidate-rights owned --out work/plan
python3 -ISB tools/video.py preview original.mp4 take.mp4 --plan work/plan/plan.json --out work/edit
python3 -ISB tools/video.py compare original.mp4 work/edit/master.mkv --start 24 --end 48 --out work/review
```

Open `work/review/index.html`. Inspect frames 23/24 and 47/48. Use `comparison.json` to check `proof.protected_equal` against `proof.protected_total` and review `outside_edits`. The master is used for comparisons. Playback copies can be lossy. A clean boundary check still leaves the actual performance to judge. [See an intentional one-frame error](../examples/one-shot/README.md)

## 中文

[开通和限额](../START.zh-CN.md#account) · [九项命令的源码](video.py) · [价格](https://minih3.dev/prices?lang=zh) · [版本](../guides/updates.md#中文) · [七个本地技能](../skills/README.md#中文)

[下载并打开完整仓库](../examples/README.md#local-zh)，准备 Python 3.10+、FFmpeg 和 ffprobe，在仓库根目录先执行 `python3 -ISB tools/video.py --check`。每次输出用新目录。

| 命令 | 做什么 | 结果 |
| --- | --- | --- |
| [inspect](#inspect) | 读规格 | 真实尺寸、时长、时间线、方向和音轨 |
| [frames](#inspect) | 按帧号抽帧 | 图片与索引，从第 0 帧算 |
| [plan-shot](#edit) | 定一镜 | 记录素材、区间、权利、改动和保留项 |
| [quote](#photo-zh) | 查公开价 | 不上传图片，无需密钥 |
| [submit](#submit-zh) | 提交一次 | 上传图片和提示，受理即扣费 |
| [status](#status-zh) | 查原单 | 进度、实扣美元、档位、计费秒数 |
| [fetch](#status-zh) | 下载 | 核验视频流，保存到新文件 |
| [preview](#edit) | 放回原片 | 母版和审片页 |
| [compare](#edit) | 核对两版 | 未改区间、接点、声音和人工选择 |

先运行[前两条命令](#inspect)，打开 `work/scan/media.json` 和 `work/frames/frames/`。示例是 480×864、每秒 24 帧、共 124 帧，后期去声。第 119 帧是请求的第 5 秒结尾，其后还多 4 帧。[看真实试片](../examples/field-test/README.zh-CN.md)

<a name="photo-zh"></a>

### 单图从估价到下载

这组命令和[官方客户端](../START.zh-CN.md#terminal)选一条路径。不要向两边各下一个订单。这里只用 `minimax-h3-ref2va-plus`，支持 480p、768p 和 1 至 15 秒。[直传接口依据](https://minih3.dev/api-docs/zh/create_video)

**先估价。** Bash 或 Zsh 下，把 `PHOTO` 改成你有权上传的文件。`WORK` 用仓库外的新目录。只请求公开价格，图片和提示仅本地读取，在 `quote.json` 保存规格和摘要。

```sh
PHOTO="$HOME/product.jpg"
WORK="$HOME/minih3-take-01"
mkdir -m 700 "$WORK" &&
  printf '%s\n' '保持 <Picture 1> 中商品完整入画。镜头略微靠近后停住。不要配乐。' > "$WORK/prompt.txt" &&
  python3 -ISB tools/video.py quote --image "$PHOTO" --prompt-file "$WORK/prompt.txt" \
    --seconds 5 --tier 480p --orientation 1:1 --out "$WORK/job"
```

<a name="submit-zh"></a>

### 确认后只提交一次

**调用来源** · 提交付费任务时会随请求带上 `github-video-skills` 和 `0.2.1`，便于 MiniH3 按版本汇总调用与扣费。两个值人人相同，不另发请求。在提交前执行 `export MINIH3_NO_SOURCE=1` 即可关闭。

先[私下配置密钥](../START.zh-CN.md#key)，再[确认能用 Plus](../START.zh-CN.md#check-plus)。下面会上传图片原文件和提示词，**真实受理即扣费**。先检查照片元数据和画面有没有隐私。示例按 [2026 年 12 月 20 日公开价](https://minih3.dev/api/pricing)填写，金额须和实时估算一致。本地核价不能约束服务端账号费率，试用时可按预算给密钥设消费上限。

```sh
python3 -ISB tools/video.py submit --run "$WORK/job" --image "$PHOTO" \
  --prompt-file "$WORK/prompt.txt" --allow-upload --approve-usd 0.060
```

程序会重查费率、图片和提示。发送前独占创建 `request.json`，此文件还在时同一目录无法再次发单。不要为解决超时删除它。整个工作目录都不要公开。

<a name="status-zh"></a>

### 查原单、核账、取片

换终端后先恢复 `WORK` 并配置同一账号的密钥。先执行[原单查询](https://minih3.dev/api-docs/zh/list_videos)。

```sh
python3 -ISB tools/video.py status --run "$WORK/job"
```

- `queued` 或 `in_progress` 稍等，只重复查单。实扣看 `charged_usd`，没有计费字段时保留未知。
- `unresolved` 或 `not_found` 先保留原目录，核对账号和[用量](https://minih3.dev/usage-logs)。查询标识可能已过期，不能凭此重发。
- `failed` 查错误和单独的退款记录。`completed` 后在 `expires_at` 前下载。

```sh
python3 -ISB tools/video.py fetch --run "$WORK/job" --out "$WORK/take.mp4" &&
  python3 -ISB tools/video.py inspect "$WORK/take.mp4" --out "$WORK/inspection"
```

**下载断了**，保留原目录和 `--out` 路径，重新运行同一条 `fetch`。它只读取原单。连接中断或按 Ctrl+C 后，输出旁可能留下一份隐藏的 `.minih3-*.part`。里面有部分视频，请留在私人目录。只有同一份文件、正确区间和一致总长才会续取。服务器返回整份文件时就从头下载。临时文件校验失败时，改一个新的输出文件名，只重试 `fetch`。强制结束进程可能丢失进度。

遇到 409 先等一会，**只重试下载**。410 或已过期就停。[成片保留 24 小时](https://minih3.dev/api-docs/zh/get_video_content)。工具要求文件系统支持硬链接，单次下载上限 256 MiB，已有文件不会被覆盖。再用[商品技能](../skills/product-shot/references/guide.zh.md)人工核对颜色、裁切、型号、末秒和声音。临时密钥用完执行 `unset MINIH3_API_KEY`。

**验证范围**　12 月 20 日实查两档公开价，用本工具的查单和下载函数找回两笔已付费原单，文件与原件逐字节一致。[六次实片](../examples/field-test/README.zh-CN.md)早于此工具。新提交命令已在本地检查表单和停止条件，未用它新下付费单。

### 只换中间一秒

按[三步剪辑命令](#edit)，用自己的可剪辑片源，原片超过 48 帧，替换片至少 24 帧。两边须有匹配的恒定帧率、画幅、像素格式和色彩标记。授权剪辑的素材填 `licensed-for-edit`。示例替换第 24 至 47 帧，按原声回填。打开 `work/review/index.html`，逐对看 23/24 帧、47/48 帧。再核 `comparison.json` 的保护帧数和越界清单。母版负责核对，播放副本可能有损。[多改一帧的反例](../examples/one-shot/README.md)
