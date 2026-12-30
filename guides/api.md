# Send one local photo to MiniH3 · 一张本地图直接调 API

[中文](#中文) · [Create a key](../START.md#account) · [Lower-cost 480p path](../START.md#terminal) · [Official API](https://minih3.dev/api-docs/en/create_video) · [Changes](updates.md)

If the request timed out, [look it up first](#lookup). If you still need help, sign in to [MiniH3 support](https://minih3.dev/support) and return there for replies. Keep your key and raw logs private.

[Check Plus access](../START.md#check-plus) before uploading. Plus needs a picture.

**One vertical clip, five seconds, about US$0.075.** Here `720x1280` is made and billed at **768p**. Check the dimensions of the download before a strict 9∶16 delivery. The [30 Dec 2026 public price](https://minih3.dev/api/pricing) is US$0.015 per requested second. Check your account rate. Pick this route **or** the 480p terminal example for the same shot.

Use Bash or Zsh, Python 3 and curl 7.84+ in a private, empty folder outside Git. Put your own authorized JPEG there as `product.jpg`. [Set the key privately](../START.md#key). Keep the terminal output private as well. This example sends one file, up to 10 MB. For PNG or WebP update all filename occurrences and the MIME type. A reference can guide the shot without matching its first frame exactly.

[Quote first](#quote) · [Submit once](#send) · [Check status and cost](#lookup) · [Download](#download) · [Verify the final charge](#bill)

**Worked edit / 跟做**　[Photo / 单图出片](../workflows/08-product-photo.md) · [Use the CLI / 本仓库命令行](../tools/README.md#photo)

## 中文

[快速开通](../START.zh-CN.md#account) · [480p 低价示例](../START.zh-CN.md#terminal) · [提交文档](https://minih3.dev/api-docs/zh/create_video) · [更新说明](updates.md#中文)

提交超时先[查原单](#lookup)。仍有疑问可登录 [MiniH3 客服](https://minih3.dev/support) 提问，回到同一页看回复。不要发送密钥或原始日志。

上传前先[免费核对 Plus 权限](../START.zh-CN.md#check-plus)。Plus 必须带图。

**一条 5 秒竖片，约 0.075 美元。** 这里的 `720x1280` 按 **768p** 生成和计费。需要严格 9∶16 的交付，下载后先核文件尺寸。[2026 年 12 月 30 日公开价](https://minih3.dev/api/pricing)每请求秒 0.015 美元，账号费率可能不同。同一镜头与 480p 终端示例二选一即可。

在 Git 之外的私人空目录里用 Bash 或 Zsh、Python 3 和 curl 7.84+。放入一张有权上传的 JPEG，命名为 `product.jpg`，先[私下设置密钥](../START.zh-CN.md#key)。不要分享终端原始输出。最多一张图，最大 10 MB。PNG 或 WebP 要同时改代码里的所有文件名和类型。参考图不保证成为首帧。

[先问价](#quote) · [确认后提交](#send) · [查进度](#lookup) · [取片](#download) · [核对实扣](#bill)

只有终端任务号就[直接核对单条实扣](#bill)。

**Check picture numbers.** With one photo, use `<Picture 1>`. A missing picture or a `<Video 1>` reference stops the request before a charge. [See a two-image example](updates.md#picture-number).

**先对图片编号。** 只有一张图时用 `<Picture 1>`。引用不存在的图片或写了 `<Video 1>`，这次请求会在扣费前被拒绝。[看双图例子](updates.md#picture-number-zh)。

<a name="quote"></a>

## 0. Quote this shot · 先问这一镜的价

**This sends the photo.** Get permission to send the original JPEG and its metadata. Use the [key you normally submit videos with](../START.md#key). This step requests a quote for the same five-second vertical video as step 1. It places no order and incurs no charge. To check prices without sending a file, use the [public estimate](cost.md).

**这里会发送照片。** 先确认同意发送原始 JPEG 和其中的元数据。用[平时能提交视频的密钥](../START.zh-CN.md#key)。下面只问第 1 步同一条 5 秒竖片的价格，不建单、不扣费。不想发送文件时先[按公开价估算](cost.md)。

```sh
set +x
umask 077
python3 -c 'import os, pathlib
p = pathlib.Path("product.jpg")
if pathlib.Path(".minih3-request").exists():
    raise SystemExit("Check the existing request first / 先查原单")
if not os.getenv("MINIH3_API_KEY") or not p.is_file() or not 0 < p.stat().st_size <= 10000000:
    raise SystemExit("Check your key and product.jpg (10 MB max)")' &&
  printf 'Authorization: Bearer %s\n' "$MINIH3_API_KEY" |
  curl -q -sS --header @- --write-out '\nHTTP %{http_code}\n' \
    -F 'model=minimax-h3-ref2va-plus' \
    -F 'input_reference=@product.jpg;type=image/jpeg' \
    -F 'seconds=5' -F 'size=720x1280' \
    --form-string 'prompt=Show the object in <Picture 1>. Keep its original silhouette and color. Gently move closer and hold. No music.' \
    https://api.minih3.dev/v1/videos/quote
```

**Stop here.** Check for HTTP 200 and read the top-level string `price_usd`, the total in US dollars. Confirm that amount with the person paying. A quote does not reserve the price. If the request fails or the total is missing, do not submit. A 404 may mean this server cannot enforce a price limit. [Quote API](https://minih3.dev/api-docs/en/quote_video) · [One video or one batch?](updates.md#pricefirst)

**先停在这里。** 核对 HTTP 200，读出顶层字段 `price_usd` 的美元总价，请付款人确认。问价不锁价。报错或没有总价时别提交。遇到 404，当前服务可能无法执行限价。[问价说明](https://minih3.dev/api-docs/zh/quote_video) · [单条和整批的区别](updates.md#pricefirst-zh)

**For a lower quote,** replace `-F 'size=720x1280'` with `-F 'resolution=480p' -F 'orientation=portrait'` in both steps. Ask again before you submit. Each account can request up to 60 quotes per minute. Balance and capacity are checked at submission.

**要降低预算，** 两步都把 `-F 'size=720x1280'` 换成 `-F 'resolution=480p' -F 'orientation=portrait'`，再问一次。每个账号每分钟最多问价 60 次，余额和可用性在提交时检查。

<a name="send"></a>

## 1. Submit once · 只提交一次

**Upgrading from an older curl example?** [Find your first submission](updates.md#retry) before trying again. For the same request within 24 hours preserve the original key, account, image URL and body. Using a new key can start another paid job.

**以前照旧版 curl 交过？** 重试前[先查原单](updates.md#retry-zh)。同一请求在 24 小时内保留原请求键、账号、图片地址和正文。换键可能新开付费单。

The two `X-MiniH3-Source` headers identify this GitHub example and its release for usage and billing reports. To opt out, delete both lines before submitting. Keep `Idempotency-Key`.

两行以 `X-MiniH3-Source` 开头的请求头标记此 GitHub 示例及版本，供汇总调用与扣费。要关闭，提交前删掉这两行即可。保留 `Idempotency-Key`，便于断线后查原单。

**Only after approval.** Enter the agreed USD ceiling as a plain decimal, up to ten decimal places. No currency signs or separators. The price may equal the limit. The command sends the file again. Keep the same image and settings. Confirm both a successful status and a job ID. A successful response should echo `X-MiniH3-Max-Price-Usd`. If the echo is missing, keep the job ID and check the charge before any further order.

**获得同意后再做。** 输入用户同意的美元上限，普通小数最多十位小数，不带货币符号、千分位或正负号。等于上限仍可受理。提交会再次发送文件。保持图片和参数不变。要同时看到成功状态和任务号。成功时核对响应中的 `X-MiniH3-Max-Price-Usd`。没看到回显也要保留任务号，先查账，别重交。

**Uploads and charges on acceptance.** This creates a unique request key in `.minih3-request` before sending. Keep that file. If the file already exists or a connection drops, [look up the job](#lookup) before doing anything else.

**这一步会上传，受理即扣费。** 命令先在本地新建 `.minih3-request` 保存本次请求标识，再提交。请保留文件。同名文件已存在或中途掉线时，直接[查原任务](#lookup)。

```sh
set +x
umask 077
printf 'Approved ceiling in USD / 同意的美元上限 > '
IFS= read -r MAX_USD && export MAX_USD &&
python3 -c 'import os, pathlib, re, uuid
from decimal import Decimal
v = os.environ["MAX_USD"]
if not re.fullmatch(r"[0-9]+(?:\.[0-9]{1,10})?", v) or Decimal(v) <= 0:
    raise SystemExit("Check the approved USD amount / 请核对上限")
p = pathlib.Path("product.jpg")
if not os.getenv("MINIH3_API_KEY") or not p.is_file() or not 0 < p.stat().st_size <= 10000000:
    raise SystemExit("Check your key and product.jpg (10 MB max)")
try:
    with open(".minih3-request", "x") as f:
        f.write(uuid.uuid4().hex)
except FileExistsError:
    raise SystemExit("Request exists. Use step 2. / 已有请求标识，请执行第 2 步。")' &&
  printf 'Authorization: Bearer %s\n' "$MINIH3_API_KEY" |
  curl -q -sS --header @- --write-out '\nHTTP %{http_code}\nApplied USD limit  %header{x-minih3-max-price-usd}\n' \
    -H "X-MiniH3-Max-Price-Usd: $MAX_USD" \
    -H "Idempotency-Key: $(cat .minih3-request)" \
    -H 'X-MiniH3-Source: github-video-skills' \
    -H 'X-MiniH3-Source-Version: 0.2.1' \
    -F 'model=minimax-h3-ref2va-plus' \
    -F 'input_reference=@product.jpg;type=image/jpeg' \
    -F 'seconds=5' -F 'size=720x1280' \
    --form-string 'prompt=Show the object in <Picture 1>. Keep its original silhouette and color. Gently move closer and hold. No music.' \
    https://api.minih3.dev/v1/videos
```

A `400 invalid_max_price` means check the decimal format. Only a `412` with `price_above_limit` is a confirmed price refusal. It creates no job. Check `error.details`, ask for approval again and preserve the original request key. Do not remove `.minih3-request` or repeat this block. For an uncertain response, check the original job below.

`400 invalid_max_price` 时核对上限格式。`412` 且错误码为 `price_above_limit` 才表示明确因限价被拒，未建单。看 `error.details`，重新征求同意并保留原请求标识。不要删除 `.minih3-request` 或重跑本段。结果不明先按下方步骤查原单。

<a name="lookup"></a>

## 2. Check status and actual charge · 查进度和实扣

Run from the same folder. This calls [the read-only list endpoint](https://minih3.dev/api-docs/en/list_videos). It prints lookup status, job ID, job state, billed resolution, billed seconds, USD charged and expiry. A dash marks a missing billing detail. Use the recorded charge even when a tier or duration is missing. If you closed the terminal, set the key again first.

在原目录执行。[只读查询](https://minih3.dev/api-docs/zh/list_videos)依次显示查找结果、任务号、任务状态、计费档位、计费秒数、实扣美元和过期时间。横线表示计费明细缺失，不能据此推算零扣费，按实扣核对。换终端要先重新设置密钥。

```sh
printf 'Authorization: Bearer %s\n' "$MINIH3_API_KEY" |
  curl -q -fsS --header @- -G --data-urlencode 'idempotency_key@.minih3-request' \
    https://api.minih3.dev/v1/videos |
  python3 -c 'import json,sys
r=json.load(sys.stdin)
print(r.get("idempotency_status"))
for job in r.get("data", []):
    meta=job.get("metadata") or {}
    print(job["id"], job["status"], meta.get("billed_resolution") or "—",
          meta.get("billed_seconds", "—"), meta.get("charged_usd"), job.get("expires_at"))'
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

Open `product.mp4` and [check the result](product-shot.md#sound). For a [download still being prepared](https://minih3.dev/api-docs/en/get_video_content) (HTTP 409), retry **only the download** after the documented five seconds if that still leaves time before `expires_at`. Follow any longer `Retry-After`. A 410 or an expired original calls for a [saved copy](updates.md#file). Save the original within its 24-hour window. Check dimensions, duration and sound. A 768p portrait render can differ from the requested pixel size.

打开 `product.mp4` 并[检查成片](product-shot.md#sound-zh)。如果[文件还在准备](https://minih3.dev/api-docs/zh/get_video_content)（HTTP 409），按文档等 5 秒。如果 `Retry-After` 更长，以它为准。确认等完仍早于 `expires_at` 才**重试下载**。遇到 410 或原片到期，改[找已有副本](updates.md#file-zh)。成片保留 24 小时，请及时保存，核对尺寸、实际时长和声音。768p 竖片的实际像素数可能与请求不同。

<a name="bill"></a>

## Have the job ID but no request file? · 只有任务号怎么核账？

**Read only.** With [the key set privately](../START.md#key), run this block in Bash or Zsh. At the prompt enter your video ID. It makes one [list request](https://minih3.dev/api-docs/en/list_videos), looks at up to 20 recent videos in memory and prints only the matching status, billed tier, billed seconds and charged USD. Use a terminal you control. A [read-only key](https://minih3.dev/api-docs/en/guides/start-and-billing#read-only-key) can see other videos on the same account.

**只读。** 在 Bash 或 Zsh 里[私下设好密钥](../START.zh-CN.md#key)再运行，看到提示后输入视频任务号。只请求一次[视频列表](https://minih3.dev/api-docs/zh/list_videos)，在内存中核对最近 20 条，只显示命中那一条的状态、计费档位、计费秒数与实扣美元。请用自己的终端。[只读密钥](https://minih3.dev/api-docs/zh/guides/start-and-billing#read-only-key)也能看到这个账号里的其他视频。

```sh
python3 -ISB -c 'import http.client, json, os, re
from decimal import Decimal
task = input("Video ID / 视频任务号 ").strip()
if not re.fullmatch(r"task_[A-Za-z0-9_-]+", task):
    raise SystemExit("Check the video ID / 请检查视频任务号")
conn = http.client.HTTPSConnection("api.minih3.dev", timeout=30)
try:
    auth = "Bearer " + os.environ["MINIH3_API_KEY"]
    conn.request("GET", "/v1/videos?limit=20", headers={"Authorization": auth})
    res = conn.getresponse()
    if res.status != 200:
        raise SystemExit("HTTP " + str(res.status))
    page = json.load(res, parse_float=Decimal)
finally:
    conn.close()
matches = [row for row in page["data"] if row.get("id") == task]
if len(matches) != 1:
    raise SystemExit("No unique match in this page. Check usage. / 本页无唯一匹配，请核对用量。")
row = matches[0]
meta = row.get("metadata") or {}
for name in ("billed_resolution", "billed_seconds", "charged_usd"):
    value = meta.get(name)
    print(name, value if value is not None else "unknown / 待核")
print("status", row.get("status"))'
```

Missing tier or seconds can occur on older or uncharged jobs. Use `charged_usd` for the amount, including a zero after a refund. A missing field or no match on this page is inconclusive. Check the original account, time range and [usage](https://minih3.dev/usage-logs). Do not resubmit to look for a charge.

较早的任务或没扣费的任务可能没有档位和秒数。金额以 `charged_usd` 为准，退款后可为零。字段缺失或本页没匹配到都不能判断为免费，先核原账号、时间和[用量](https://minih3.dev/usage-logs)，不用重新提交。

### Using another client · 已有第三方客户端

Set the base URL to `https://api.minih3.dev/v1` for clients that append `/videos`. Use the Plus model above and one file. Keep the original `Idempotency-Key` for the same request. [Supported settings and limits](https://minih3.dev/api-docs/en/guides/openai-tools#settings). This example covers the API directly. Each app needs its own end-to-end check.

客户端若自动拼接 `/videos`，基础地址填 `https://api.minih3.dev/v1`。选上面的 Plus 和一张图。同一请求重试保留原 `Idempotency-Key`。参见[适用设置及限制](https://minih3.dev/api-docs/zh/guides/openai-tools#settings)。此例直接调用 API，第三方应用要分别验收。
