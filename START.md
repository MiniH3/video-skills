# Make your first MiniH3 video from a photo

[中文](START.zh-CN.md) · [Home](README.md) · [Account and key](#account) · [Agent](#agent) · [Terminal](#terminal) · [Direct API](guides/api.md) · [Find a result](#recover) · [Help](#help)

**Dec 30**　[Video 41 and Commerce 20](guides/versions.md#v41) · [Make listing images](guides/updates.md#listing) · [Get a video quote](guides/api.md#quote)

**Ask your agent for a quote**　[The first drop $0.060](examples/make.md#pour) · [Change the first 3s $0.060](examples/make.md#opening) · [Two people from frame one $0.150](examples/make.md#dialogue)

**Make a version**　[From studio to harbor](examples/remixes/README.md#tide-port) · [20 products and 5 stories](examples/remixes/README.md#menu) · [Quote and approval steps](examples/remixes/README.md#run)

**Make a five-second square clip from a product photo you have permission to upload.** Plus at 480p costs [about US$0.06 per take](https://minih3.dev/api/pricing). New accounts get [US$0.50 in credit](https://minih3.dev/api-docs/en/guides/start-and-billing#get-started). Each retake costs another US$0.06 at this rate. [Check the price](#terminal)

<a name="account"></a>

## Open an account

**[Sign up](https://minih3.dev/sign-up?utm_source=github&utm_medium=readme&utm_campaign=video-skills&utm_content=start) → [Create a capped key](https://minih3.dev/keys) → [Try one shot](#first-ask)**

1. Use Google at the top, or sign up with your email, verification code and password. Enter the six-character code within ten minutes. It may include letters and numbers. Check spam before requesting a new code and use only the latest one. Review the terms and complete any human check yourself. Registration takes you to the console.
2. Set a spending cap, allow `minimax-h3-ref2va-plus` and check your remaining allowance. Set `MINIH3_API_KEY` in your runtime’s secret manager. Keep the key out of chats, screenshots, code and issues.
3. Pick an [agent](#agent), [terminal](#terminal) or [API](guides/api.md). Submit once. MiniH3 charges on acceptance. Rejected requests cost nothing and failed jobs are refunded automatically. If the request times out, [find the original job](#recover) first.

**Check your balance before topping up.** [See the catalog](https://minih3.dev/catalog?lang=en) or [estimate how many takes you can afford](guides/cost.md). Payment opens in the same tab. After paying or cancelling, return to your [wallet](https://minih3.dev/wallet) and [check the charge and your balance](guides/updates.md#dec28) before trying again.

Want a different task? [MiniH3 catalog](https://minih3.dev/catalog?lang=en) · [One photo](https://minih3.dev/catalog/product-photo?lang=en) · [Swap a product](https://minih3.dev/catalog/swap-product?lang=en) · [Prices](https://minih3.dev/prices?lang=en)

[Six worked edits](examples/comparisons/README.md) · [Four starter projects](examples/showcase/README.md) · [Use this repository’s command line](tools/README.md#photo)

A [read-only key](https://minih3.dev/api-docs/en/guides/start-and-billing#read-only-key) can see videos and uploads across the account. Keep it private. To make a clip you need available credit and permission to generate. [Choose a different starting point](catalog/scenes.md) · [Updates](guides/updates.md)

<a name="help"></a>

**Stuck before your first video?** Sign in to [MiniH3 support](https://minih3.dev/support) with no API key or account credit. Describe the step and the error, without keys or private links. Return there to read the reply.

<a name="agent"></a>

## Ask an agent

Use an [agent that can run commands and save files on your computer](https://minih3.dev/api-docs/en/guides/agents#need). On a phone? [Review the six examples](examples/comparisons/README.md) first.

Already installed the pack? [Check the loaded version](#refresh), then send the [first shot request](#first-ask).

**Agent cannot find the key?** If you set it in a terminal, quit the app completely and reopen it from that same terminal window. Send only the [shot request](#first-ask) again. If it still fails, [check the setup](https://minih3.dev/api-docs/en/guides/agents#key-not-found). Keep the key out of chat.

[Find the right install folder, including on Windows](https://minih3.dev/api-docs/en/guides/agents#install). Choose the official [English video pack](https://minih3.dev/skill/minih3-video-en.tar.gz) or [Chinese video pack](https://minih3.dev/skill/minih3-video.tar.gz). Follow the enclosed `INSTALL.md` for your trusted local agent’s skills directory, then reload. For a batch of products, see the [commerce pack in Chinese](https://minih3.dev/skill/minih3-ecommerce.tar.gz) and [product replacement guide](guides/product-swap.md). This repository’s [estimate skill](skills/estimate-h3-cost/SKILL.md) only calculates costs.

**Starting with a product link?** Use Commerce 20 in Chinese with either language of Video 41. [Check which copy is active](#refresh). [Price your site](guides/cost.md#listing), then [request one card and choose a variant](guides/updates.md#shopping). Each step has a separate price. If you have the facts and a photo you can use, skip to your first shot below.

**Already installed?** [Check what changed in Video 41](guides/versions.md#v41). If an order is in progress, keep its folder and [look up the original](#recover). Updating the pack never requires another order.

<a name="refresh"></a>

### Keep the pack current

**First, check which copy is active.** Run this check without credentials or a product link.

> Stay on my machine. For each MiniH3 pack you loaded, show the project-relative folder of `SKILL.md` and check its version against the adjacent `VERSION`. Confirm that the video pack contains `scripts/h3.py`. Stop if a copy is missing or ambiguous. No installation, submission or uploads.

If two copies are active or the paths disagree, [check old jobs in their original folder](#recover). Keep the receipts, media and `.h3-submits.json` there. For new work, use a fresh project with one verified video pack and add commerce only if you need it. Changing a key cannot fix a missing script.

**Then check for updates.** Compare video and commerce separately against [the live version list](https://minih3.dev/skill/latest.json), which needs no key. [Recent changes](guides/updates.md) · [Browse by version](guides/versions.md) · [Official changelog](https://minih3.dev/api-docs/en/guides/agents#changelog)

- **Video 27 or earlier, Commerce 8 or earlier.** Upgrade manually once. Try “Download my MiniH3 pack again from minih3.dev. Back up the old pack, update it, reload it and report the active directory and version.” If the old version persists, check for a second installation.
- **From Video 28 and Commerce 9.** The pack tells the agent to check before its first use in a session, tell you the available version, link to the changes and ask before installing. At the start of each new project, ask for the active version. Keep the version stable during a project.
- **Video 30 and Commerce 11.** [Review a hosted offer or transfer one finished video](guides/updates.md#hosted). The video pack adds `references/hosted.md` and `references/export.md`. Ask for a quote before handing over a plan.
- **Video 29 and Commerce 10.** For a project with several shots, ask the agent to open `references/finish.md`. The video pack also covers [local files](guides/workflow.md#local) in `references/sources.md`.
- **Prefer a terminal?** In the pack directory, run `python3 scripts/update.py` for a read-only check. Add `--install` only when you decide to update. It updates eligible MiniH3 packs in the same parent directory and keeps backups in `~/.minih3/old-packs`. Reload `SKILL.md` and verify `VERSION` afterwards.

**Already picked a demo?** Copy its request from [the gallery](examples/make.md). Pricing alone needs no upload. The [GitHub case skill](skills/README.md#case) needs separate installation consent and updates independently of the official pack.

<a name="first-ask"></a>

### Your first request

No video pack yet? [Install and reload it](#agent) or [use the API](guides/api.md).

Put `product.jpg` in the agent’s project folder outside the pack. Copy both paragraphs, or omit the optional second paragraph to leave out the source labels.

> Check which MiniH3 video pack version you’re using. On Video 37 through 41 run `h3.py check --model minimax-h3-ref2va-plus`. With an older pack, use `GET /v1/models`. Both checks are free. Stop if Plus is missing or the check fails. Do not switch models. Plan one five-second square shot of the product in product.jpg with minimax-h3-ref2va-plus at 480p. Push in slightly, preserve shape, color and markings, and hold for the last second. No music. Quote one attempt and wait for my approval before uploading or submitting a single job. Save the job ID, download the clip to output and report the actual charge and file location. If you lose the response, look up the original job.
>
> If supported, explain the labels and set `MINIH3_SOURCE=github-video-skills` and `MINIH3_SOURCE_VERSION=0.2.1` for this submission only. Respect my opt-out.

<a name="source"></a>

### How to omit the source labels

**The case skill has its own version.** [minih3-case](skills/README.md#case) labels video submissions with `github-video-skills` and `0.3.0` unless you set `MINIH3_NO_SOURCE=1` before running it. The `0.2.1` examples below belong to the earlier client and guides. Keep original receipts unchanged.

To help measure usage and charges by release, a paid submission can include `X-MiniH3-Source: github-video-skills` and `X-MiniH3-Source-Version: 0.2.1`. Both labels are the same for everyone. They add no separate request.

We checked the optional labels on single and batch video requests in Video 41 before network transmission. Only tagged submissions appear in source-based counts. Other tools may build requests separately.

- **Agent** — Ask it to leave out the labels.
- **Official command below** — Use `MINIH3_NO_SOURCE=1` before `python3` to turn off labels for that command, even if your shell has set them.
- **Python clients in this repository** — Run `export MINIH3_NO_SOURCE=1` before starting.

Run `python3 -ISB tools/video.py --version` in a checkout to check the GitHub release. The official pack has its own version. Labels do not change billing. Never resubmit to add them.

<a name="terminal"></a>

## Check the price and run from a terminal

Use Bash or Zsh on macOS or Linux with Python 3.9+, curl and tar. No clone required. Run these blocks in the same terminal using the official service defaults. This installs the CLI in your home directory, separately from an agent’s plugins. Run this block for a first install and check the version it prints. [Check and back up an existing installation first](#refresh). Stop if the download fails.

```sh
pack_dir="$HOME/.local/share/minih3"
mkdir -p "$pack_dir" &&
  curl -fsS --proto '=https' https://minih3.dev/skill/minih3-video-en.tar.gz -o "$pack_dir/minih3-video-en.tar.gz" &&
  tar -xzf "$pack_dir/minih3-video-en.tar.gz" -C "$pack_dir" &&
  cat "$pack_dir/minih3-video-en/VERSION"
```

Before your next project, check for updates with `python3 "$HOME/.local/share/minih3/minih3-video-en/scripts/update.py"`.

**Price only.** No key or upload. Check that you see Plus, 5 seconds and 480p. Account rates can differ.

```sh
H3="$HOME/.local/share/minih3/minih3-video-en/scripts/h3.py"
python3 "$H3" estimate --model minimax-h3-ref2va-plus --seconds 5 --resolution 480p
```

<a name="key"></a>

**Set your key.** Skip this step if your environment already supplies it. Otherwise run this line alone in your private terminal. Wait for it to read input, then enter your key and press Return. Your input stays hidden. Keep the value out of the command itself.

```sh
read -rs MINIH3_API_KEY && export MINIH3_API_KEY
```

<a name="check-plus"></a>

### Does your key list Plus?

[Set the key privately](#key) first. Skip this step for a [price check](#terminal). Choose either check below. Both are free and leave your photo on your computer.

With [Video 41](#terminal), `python3 "$H3" check` lists the models your key can use, the inputs they need and the cost of five seconds. A key with only Plus can pass. For this product example, check Plus directly with the command below. It works on Video 37 too.

```sh
H3="$HOME/.local/share/minih3/minih3-video-en/scripts/h3.py"
python3 "$H3" check --model minimax-h3-ref2va-plus
```

Confirm that `minimax-h3-ref2va-plus` passed. Check write access and balance separately. If the named model is unavailable, the check stops with exit code 1. If a submission returns `permission_denied`, review available models, inputs and prices. Get approval before switching.

<details>
<summary>Using an older pack or just the GitHub client? Check via the API</summary>

This free request asks MiniH3 [which models you can use](https://minih3.dev/api-docs/en/guides/start-and-billing#first-call). It sends no image and creates no job.

```sh
python3 -ISB - <<'PY'
import http.client, json, os
key = os.environ.get("MINIH3_API_KEY")
if not key:
    raise SystemExit("Set MINIH3_API_KEY privately first. / 请先在本机配置密钥。")
conn = http.client.HTTPSConnection("api.minih3.dev", timeout=25)
try:
    conn.request("GET", "/v1/models", headers={"Authorization": "Bearer " + key})
    res = conn.getresponse()
    if res.status != 200:
        raise SystemExit("Model check failed / 查询失败 HTTP " + str(res.status))
    reply = json.loads(res.read(2_000_000))
    if reply.get("has_more") or not isinstance(reply.get("data"), list):
        raise ValueError
    if not any(r.get("id") == "minimax-h3-ref2va-plus" for r in reply["data"]):
        raise SystemExit("Plus missing. Stop here. / 未查到 Plus，请先停下。")
    print("minimax-h3-ref2va-plus ✓")
except (OSError, ValueError, AttributeError, http.client.HTTPException):
    raise SystemExit("Check incomplete. Stop here. / 查询未完成，请先停下。") from None
finally:
    conn.close()
PY
```

The API check prints `minimax-h3-ref2va-plus ✓` if listed. You still need write access and enough credit.

</details>

Once Plus is available, supply at least one authorized PNG, JPEG or WebP image. Convert a GIF to PNG first. If Plus is your only video model, choose 480p or 768p. Pause for a model review if you need text-only generation, lip sync or specific first and last frames.

Stop if the check fails. Review the key’s model restrictions, group and account access. On a confirmed [503 `model_not_found`](https://minih3.dev/api-docs/en/guides/troubleshooting#model-503), check the name and account for `unknown_model`, the group for `model_not_in_key_group`, or wait for service to resume for `model_paused`. A new key cannot grant your account a missing model. If acceptance is uncertain, [find the original job](#recover) first.

<a name="run"></a>

### Generate and save one clip

**Need a spending ceiling?** Use the [API example with a price limit](guides/api.md#quote) for a 768p vertical clip. The terminal example below makes a 480p square clip. Choose one. A public estimate sets no limit on an order.

Run from your own project folder containing `product.jpg`. Video 41 blocks submissions inside the pack folder so updates cannot move your work. **This uploads the image and incurs a charge when accepted.** Run once if you agree to the cost. The client submits the job, waits, then saves the original in `./output`.

With Video 41 the optional `MINIH3_SOURCE=…` line sends this example’s source and version on the video submission. To opt out, remove that line and run `export MINIH3_NO_SOURCE=1` in this terminal. We tested both settings before sending. Video 34 ignores the labels. Never resubmit to add them.

```sh
H3="$HOME/.local/share/minih3/minih3-video-en/scripts/h3.py"
MINIH3_SOURCE=github-video-skills MINIH3_SOURCE_VERSION=0.2.1 \
python3 "$H3" submit --model minimax-h3-ref2va-plus \
  --image ./product.jpg --seconds 5 --orientation square --resolution 480p \
  --prompt 'Show the object in <Picture 1>. Preserve its shape, color and markings. Push in slightly and hold for the last second. No music.' \
  --wait --out ./output
```

**Five seconds is the requested clip length.** Video 41 shows the job ID and reports progress about every two minutes during generation. After completion, a slow download shows the bytes received at about 20 seconds and then about once a minute while data flows. [Queuing and rendering](https://minih3.dev/api-docs/en/get_video#wait-time) can take minutes or longer. Keep the job ID and path. Download within 24 hours of completion, before `expires_at`. File duration can vary slightly. Inspect the shape, color and text at the start, middle and end. Listen through once. A request for no music can still produce music. Use the [product checklist](guides/product-shot.md) before ordering another take.

<a name="recover"></a>

## Check the charge or recover a download

**Which request did you send?** For a submission from Video 33–41, keep `.h3-submits.json` in the original directory and [check the submission](guides/updates.md#retry). Moving folders or adding `--new` can start another paid job. For a `pd_` product job, [retrieve the same result](guides/updates.md#collect). First delivery can incur a charge.

List the five most recent jobs with IDs, statuses and charges. Match your job ID to its **individual** charge or check [usage records](https://minih3.dev/usage-logs). After a disconnect, [restore your key](#key) in a new terminal first. If the job is missing, check the time and account before considering another submission.

```sh
H3="$HOME/.local/share/minih3/minih3-video-en/scripts/h3.py"
python3 "$H3" list --limit 5
```

To see billed seconds, resolution and the exact charge for a recent ID, [read the API record](guides/api.md#bill). For status and download, read the job ID into a local variable. Keep it private.

```sh
read -r TASK
```

Enter the ID and press Return. Check status. For `queued` or `in_progress`, check again later. For `failed`, look up the cause and refund.

```sh
python3 "$H3" status "$TASK"
```

Once the job is `completed`, check `expires_at` and look for a local copy. **Back up any existing video, `.part` and `.part.json` before retrying.** For a new download, start in an empty directory. To resume, keep the original folder and filename.

```sh
python3 "$H3" fetch "$TASK" --out ./output
```

Open the exact path that Video 41 prints. If a name was taken, the new file may be beside the earlier one. Treat `.unchecked` as pending review. Play the clip through the end and check the audio. If playback fails, keep the receipt and [recover the same job](guides/updates.md#single-file). [Hand off the video and SRT](guides/finish.md#handoff) once both are ready.

**Download interrupted?** Keep the same job ID, folder and partial files. Repeat only the `fetch` command above. For several clips, [fetch the existing batch into its own folder](guides/updates.md#fetch-batch).

**Completed but no download?** [Check the expiry and look for an existing copy](guides/updates.md#file). If the batch command exits with code 4, [check which rows were accepted](guides/updates.md#batch) before spending again.

After a temporary key entry, run `unset MINIH3_API_KEY` when finished. Next you can [join approved shots](guides/finish.md), [break down a clip](guides/breakdown.md), [change the opening](guides/hook.md) or [pick another task](catalog/tasks.md).
