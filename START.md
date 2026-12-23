# Make your first MiniH3 video from a photo

[中文](START.zh-CN.md) · [Home](README.md) · [Agent](#agent) · [Terminal](#terminal) · [Direct API](guides/api.md) · [Find a result](#recover)

**Start with a product photo you have permission to upload.** Make one square, five-second clip with Plus at 480p. One attempt is about **US$0.06** at [22 Dec 2026 list prices](https://minih3.dev/api/pricing). A second take costs extra. Just curious about the price? [Check it without a key](#terminal).

Want a different task? [MiniH3 catalog](https://minih3.dev/catalog?lang=en) · [One photo](https://minih3.dev/catalog/product-photo?lang=en) · [Swap a product](https://minih3.dev/catalog/swap-product?lang=en) · [Prices](https://minih3.dev/prices?lang=en)

[See four real MiniH3 examples](examples/showcase/README.md) · [Use this repository’s command line](tools/README.md#photo)

<a name="account"></a>

## Open an account

1. [Sign up](https://minih3.dev/sign-up?utm_source=github&utm_medium=readme&utm_campaign=video-skills&utm_content=start) and verify your email, or sign in with Google. The [20 Dec setup guide](https://minih3.dev/api-docs/en/guides/start-and-billing#get-started) lists US$0.50 in starter credit. Skip the top-up if your available balance covers the shot.
2. [Create an API key](https://minih3.dev/keys). Set a spending limit, allow `minimax-h3-ref2va-plus` and check your remaining allowance. Use your runtime’s secret manager to provide `MINIH3_API_KEY`. Keep the key out of chats, screenshots, code and issues.
3. Pick **one** path below. MiniH3 charges on acceptance. Rejected requests cost nothing and jobs that fail during processing are automatically refunded. If a response goes missing, [find the original job](#recover) first.

A [read-only key](https://minih3.dev/api-docs/en/guides/start-and-billing#read-only-key) can see videos and uploads across the account. Keep it private. To make a clip you need a spending limit and permission to generate. [Choose a different starting point](catalog/scenes.md) · [Updates](guides/updates.md)

<a name="agent"></a>

## Ask an agent

Choose the official [English video pack](https://minih3.dev/skill/minih3-video-en.tar.gz) or [Chinese video pack](https://minih3.dev/skill/minih3-video.tar.gz). Follow the enclosed `INSTALL.md` for your trusted local agent’s skills directory, then reload. For a batch of products, see the [commerce pack in Chinese](https://minih3.dev/skill/minih3-ecommerce.tar.gz) and [product replacement guide](guides/product-swap.md). This repository’s [estimate skill](skills/estimate-h3-cost/SKILL.md) only calculates costs.

**Starting with a product link?** Use the Chinese Commerce 18 pack with one Video 36 pack. [Check which copy is active](#refresh). [Price your site](guides/cost.md#listing), then [request one card and choose a variant](guides/updates.md#shopping). Each step has a separate price. If you have the facts and a photo you can use, skip to your first shot below.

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

### Your first request

Put `product.jpg` in the agent’s working folder. Copy both paragraphs, or omit the optional second paragraph to leave out the source labels.

> Check which MiniH3 video pack version you’re using. Plan one five-second square shot of the product in product.jpg with minimax-h3-ref2va-plus at 480p. Push in slightly, preserve shape, color and markings, and hold for the last second. No music. Quote one attempt and wait for my approval before uploading or submitting a single job. Save the job ID, download the clip to output and report the actual charge and file location. If you lose the response, look up the original job.
>
> If supported, explain the labels and set `MINIH3_SOURCE=github-video-skills` and `MINIH3_SOURCE_VERSION=0.2.1` for this submission only. Respect my opt-out.

<a name="source"></a>

### How to omit the source labels

To help measure usage and charges by release, a paid submission can include `X-MiniH3-Source: github-video-skills` and `X-MiniH3-Source-Version: 0.2.1`. Both labels are the same for everyone. They add no separate request.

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

<a name="run"></a>

### Generate and save one clip

Run in the folder containing `product.jpg`. **This uploads the image and incurs a charge when accepted.** Run once if you agree to the cost. The client submits the job, waits, then saves the original in `./output`.

With Video 36 the optional `MINIH3_SOURCE=…` line sends this example’s source and version on the video submission. To opt out, remove that line and run `export MINIH3_NO_SOURCE=1` in this terminal. We tested both settings before sending. Video 34 ignores the labels. Never resubmit to add them.

```sh
H3="$HOME/.local/share/minih3/minih3-video-en/scripts/h3.py"
MINIH3_SOURCE=github-video-skills MINIH3_SOURCE_VERSION=0.2.1 \
python3 "$H3" submit --model minimax-h3-ref2va-plus \
  --image ./product.jpg --seconds 5 --orientation square --resolution 480p \
  --prompt 'Show the object in <Picture 1>. Preserve its shape, color and markings. Push in slightly and hold for the last second. No music.' \
  --wait --out ./output
```

**Five seconds is the requested clip length.** [Queuing and rendering](https://minih3.dev/api-docs/en/get_video#wait-time) can take minutes or longer. Keep the job ID and path. Download within 24 hours of completion, before `expires_at`. File duration can vary slightly. Inspect the shape, color and text at the start, middle and end. Listen through once. A request for no music can still produce music. Use the [product checklist](guides/product-shot.md) before ordering another take.

<a name="recover"></a>

## Check the charge or recover a download

**Which request did you send?** For a submission from Video 33–36, keep `.h3-submits.json` in the original directory and [check the submission](guides/updates.md#retry). Moving folders or adding `--new` can start another paid job. For a `pd_` product job, [retrieve the same result](guides/updates.md#collect). First delivery can incur a charge.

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

If the job is `completed`, still available and missing from your computer, download it again.

```sh
python3 "$H3" fetch "$TASK" --out ./output
```

**Download interrupted?** With Video 36 keep the same task ID, folder and partial files. Repeat only the `fetch` command above. For several clips, [fetch the existing batch into its own folder](guides/updates.md#fetch-batch).

**Completed but no download?** [Check the expiry and look for an existing copy](guides/updates.md#file). If the batch command exits with code 4, [check which rows were accepted](guides/updates.md#batch) before spending again.

After a temporary key entry, run `unset MINIH3_API_KEY` when finished. Next you can [join approved shots](guides/finish.md), [break down a clip](guides/breakdown.md), [change the opening](guides/hook.md) or [pick another task](catalog/tasks.md).
