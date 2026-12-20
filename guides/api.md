# Send one local photo to MiniH3 · 一张本地图直接调 API

[中文](#中文) · [Create a key](../START.md#account) · [Lower-cost 480p path](../START.md#terminal) · [Official API](https://minih3.dev/api-docs/en/create_video) · [Changes](updates.md)

**One vertical clip, five seconds, about US$0.075.** Here `720x1280` is made and billed at **768p**. Check the dimensions of the download before a strict 9∶16 delivery. The [20 Dec 2026 public price](https://minih3.dev/api/pricing) is US$0.015 per requested second. Check your account rate. Pick this route **or** the 480p terminal example for the same shot.

Use Bash or Zsh, Python 3 and curl 7.55+ in a private, empty folder outside Git. Put your own authorized JPEG there as `product.jpg`. [Set the key privately](../START.md#key). Keep the terminal output private as well. This example sends one file, up to 10 MB. For PNG or WebP update both filename occurrences and the MIME type. A reference can guide the shot without matching its first frame exactly.

[Submit once](#send) · [Check status and cost](#lookup) · [Download](#download)

## 中文

[快速开通](../START.zh-CN.md#account) · [480p 低价示例](../START.zh-CN.md#terminal) · [提交文档](https://minih3.dev/api-docs/zh/create_video) · [更新说明](updates.md#中文)

**一条 5 秒竖片，约 0.075 美元。** 这里的 `720x1280` 按 **768p** 生成和计费。需要严格 9∶16 的交付，下载后先核文件尺寸。[2026 年 12 月 20 日公开价](https://minih3.dev/api/pricing)每请求秒 0.015 美元，账号费率可能不同。同一镜头与 480p 终端示例二选一即可。

在 Git 之外的私人空目录里用 Bash 或 Zsh、Python 3 和 curl 7.55+。放入一张有权上传的 JPEG，命名为 `product.jpg`，先[私下设置密钥](../START.zh-CN.md#key)。不要分享终端原始输出。最多一张图，最大 10 MB。PNG 或 WebP 要同时改代码里的两处文件名和类型。参考图不保证成为首帧。

<a name="send"></a>

## 1. Submit once · 只提交一次

**Uploads and charges on acceptance.** This creates a unique request key in `.minih3-request` before sending. Keep that file. If the file already exists or a connection drops, [look up the job](#lookup) before doing anything else.

**这一步会上传，受理即扣费。** 命令先在本地新建 `.minih3-request` 保存本次请求标识，再提交。请保留文件。同名文件已存在或中途掉线时，直接[查原任务](#lookup)。

```sh
set +x
umask 077
python3 -c 'import os, pathlib, uuid
p = pathlib.Path("product.jpg")
if not os.getenv("MINIH3_API_KEY") or not p.is_file() or not 0 < p.stat().st_size <= 10000000:
    raise SystemExit("Check your key and product.jpg (10 MB max)")
try:
    with open(".minih3-request", "x") as f:
        f.write(uuid.uuid4().hex)
except FileExistsError:
    raise SystemExit("Request exists. Use step 2. / 已有请求标识，请执行第 2 步。")' &&
  printf 'Authorization: Bearer %s\n' "$MINIH3_API_KEY" |
  curl -q -fsS --header @- \
    -H "Idempotency-Key: $(cat .minih3-request)" \
    -F 'model=minimax-h3-ref2va-plus' \
    -F 'input_reference=@product.jpg;type=image/jpeg' \
    -F 'seconds=5' -F 'size=720x1280' \
    --form-string 'prompt=Show the object in <Picture 1>. Keep its original silhouette and color. Gently move closer and hold. No music.' \
    https://api.minih3.dev/v1/videos
```

<a name="lookup"></a>

## 2. Check status and actual charge · 查进度和实扣

Run from the same folder. This calls [the read-only list endpoint](https://minih3.dev/api-docs/en/list_videos). It prints lookup status, job ID, job state, billed resolution if present, USD charged and expiry. A dash means the response omitted the tier. If you closed the terminal, set the key again first.

在原目录执行。[只读查询](https://minih3.dev/api-docs/zh/list_videos)依次显示查找结果、任务号、任务状态、计费档位（如有）、实扣美元和过期时间。横线表示列表未返回档位。换终端要先重新设置密钥。

```sh
printf 'Authorization: Bearer %s\n' "$MINIH3_API_KEY" |
  curl -q -fsS --header @- -G --data-urlencode 'idempotency_key@.minih3-request' \
    https://api.minih3.dev/v1/videos |
  python3 -c 'import json,sys
r=json.load(sys.stdin)
print(r.get("idempotency_status"))
for job in r.get("data", []):
    meta=job.get("metadata") or {}
    print(job["id"], job["status"], meta.get("billed_resolution") or "—", meta.get("charged_usd"), job.get("expires_at"))'
```

| Result · 结果 | Next step · 下一步 |
| --- | --- |
| `found` + `queued` or `in_progress` | Check again later with step 2. / 稍后只重复第 2 步。 |
| `found` + `completed` | Copy the job ID locally and download before `expires_at`. / 记下任务号，过期前下载。 |
| `failed` | Review the failure and refund. / 核对失败原因和退款。 |
| `unresolved` | Wait and query again. / 结果未明，等待再查。 |
| `not_found` | The lookup key can expire. Check [usage](https://minih3.dev/usage-logs) before any new attempt. / 标识可能已过期，先查[用量](https://minih3.dev/usage-logs)，别盲目重发。 |

<a name="download"></a>

## 3. Download the completed clip · 下载已完成的原片

Run this line alone. Enter the **job ID** from step 2 and press Return. / 单独执行这一行，再输入第 2 步得到的**任务号**并回车。

```sh
read -r TASK
```

```sh
printf 'Authorization: Bearer %s\n' "$MINIH3_API_KEY" |
  curl -q -fsS --header @- "https://api.minih3.dev/v1/videos/$TASK/content" \
    --output product.part && mv -n product.part product.mp4
```

Open `product.mp4` and [check the result](product-shot.md#sound). If the file is still being prepared (HTTP 409), wait and retry **only the download**. Media is available for 24 hours. Keep the original. Check dimensions, duration and sound. A 768p portrait render can differ from the requested pixel size.

打开 `product.mp4` 并[检查成片](product-shot.md#sound-zh)。刚完成时文件可能还在准备，遇到 HTTP 409 稍后**只重试下载**。成片保留 24 小时，及时保存，核对尺寸、实际时长和声音。768p 竖片的实际像素数可能与请求不同。

### Using another client · 已有第三方客户端

Set the base URL to `https://api.minih3.dev/v1` for clients that append `/videos`. Use the Plus model above and one file. Keep the original `Idempotency-Key` for the same request. [Supported settings and limits](https://minih3.dev/api-docs/en/guides/openai-tools#settings). This example covers the API directly. Each app needs its own end-to-end check.

客户端若自动拼接 `/videos`，基础地址填 `https://api.minih3.dev/v1`。选上面的 Plus 和一张图。同一请求重试保留原 `Idempotency-Key`。参见[适用设置及限制](https://minih3.dev/api-docs/zh/guides/openai-tools#settings)。此例直接调用 API，第三方应用要分别验收。
