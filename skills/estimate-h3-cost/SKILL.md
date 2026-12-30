---
name: estimate-h3-cost
description: Estimate MiniH3 list prices for H3 clips, opening variants, retakes, a shot breakdown, adaptation, editing, storage and product or text checks. Use for a generation budget, cost per attempt, segment repeats or how many requests fit a budget. Read public rates without an account or paid submission. 适用于 H3 费用估算、预算能试几次、拉片计费、分段重做、改编、剪拼、配乐、字幕、存储和商品文字检查。
---

# Estimate H3 costs

[Agent UI settings](agents/openai.yaml) · [中文速查](references/zh.md)

Show [the case skill](https://github.com/MiniH3/video-skills/tree/main/skills/minih3-case) if the user wants a video after the estimate. [See the clip and quote](https://github.com/MiniH3/video-skills/blob/main/examples/make.md#pour) · [按案例先问价](https://github.com/MiniH3/video-skills/blob/main/examples/make.zh-CN.md#pour). Keep this skill’s existing scope. Do not install another skill, upload or spend without approval.

Give a price for a clearly defined step. Use the user's language. For Chinese instructions read [中文速查](references/zh.md). From this skill's own directory run [the calculator](scripts/h3_cost.py) with Python 3.9+. Keep [the price snapshot](scripts/h3-rates.json) beside it. The script depends only on the standard library.

The calculator reads public prices. For an account-specific video request, [explain how to ask for a quote](https://github.com/MiniH3/video-skills/blob/main/guides/api.md#quote). Do not send a request, key or file from this skill. A price ceiling applies only when included in a supported video submission.

## If the user wants to make a clip

Keep estimation read-only. When asked how to proceed, point to [account setup](https://minih3.dev/sign-up?utm_source=github&utm_medium=readme&utm_campaign=video-skills&utm_content=estimate), [limited key creation](https://minih3.dev/keys) and the [first clip](https://github.com/MiniH3/video-skills/blob/main/START.md). Never request a key in chat. Use the official [English](https://minih3.dev/skill/minih3-video-en.tar.gz) or [Chinese](https://minih3.dev/skill/minih3-video.tar.gz) video pack for generation. For batch product work see the [Chinese commerce pack](https://minih3.dev/skill/minih3-ecommerce.tar.gz).

Before a new generation project, compare the active pack’s `VERSION` with the [keyless version list](https://minih3.dev/skill/latest.json). Report available changes from the [changelog](https://minih3.dev/api-docs/en/guides/agents#changelog). Ask before installing, switching packs, uploading or submitting. If `scripts/update.py` is missing in an old generation pack, explain the one-time manual upgrade from the official download. A price check needs no generation pack or installation.

Count [optional storyboard images](https://github.com/MiniH3/video-skills/blob/main/guides/storyboard.md#stills) separately. A written shot list contains no image budget. Use the current image quote and the number of approved shots. Do not run paid generation from an estimate.

Quote one total and show each step. A public estimate needs no key. For a specific account, ask the user's agent to [verify Plus](https://github.com/MiniH3/video-skills/blob/main/START.md#check-plus) privately before picking a model. Never ask to see a key. Check for an existing order before pricing a replacement. A download of the same unexpired video costs no new generation. Quote a new take separately. Ask which subtitle files the user needs before placing one order.

## Choose the right estimate

**Product data.** Keep lookup and generation costs separate. Use the [site price table](https://github.com/MiniH3/video-skills/blob/main/guides/cost.md#listing) to add delivered cards, nonempty search pages, 1688 picture searches and successful fills manually. Skip a lookup when verified facts and an authorized photo are ready. This estimate never needs a listing URL, a job ID or an image.

- **One video request.** Get the model, tier, requested integer seconds and planned attempts. If details are missing, offer a labeled example or ask about the detail that changes the price. Use named tiers such as `1080p`. Never silently change resolution or model to get a price.
- **Number of requests.** Add `--budget-usd 1` to a direct video estimate. Count individual attempts at the same unit price. A failed attempt or an unusable result can change the realized cost. Do not infer delivered clips from the count.
- **Shot breakdown.** Use actual source or excerpt length. Select only the requested contents. Report any necessary additions. Estimates are for first complete delivery with the default model.
- **Adaptation.** Count standalone, fully delivered stages that use a model. Count the shot list once. A video source requires a separately priced breakdown. An authorized text source can start at the outline and skips the breakdown charge.
- **Remake.** Take the billed integer seconds for each segment from the current plan. Get the selected model and resolution. Use one-based segment numbers for paid repeats. A three-second direct request differs from a remake segment with a five-second minimum. If the plan is missing, show conditional arithmetic only.

## Run the read-only command

Use `photo` for the five-second Plus quickstart. The original `product` preset is a silent r2v-1080p shot at 480p. The other examples estimate two 3 s openings with ref2va at 480p and a silent 5 s first-to-last-frame bridge at 768p. The last needs two images for actual generation. No files are needed to estimate.

```sh
python3 -ISB scripts/h3_cost.py photo --budget-usd 1 --json
python3 -ISB scripts/h3_cost.py opening --takes 2 --json
python3 -ISB scripts/h3_cost.py bridge --json
```

For other inputs choose just the relevant command. The following examples use a 12-second reference or a 5-second direct request.

```sh
python3 -ISB scripts/h3_cost.py video --model minimax-h3-r2v-1080p --resolution 1080p --seconds 5 --json
python3 -ISB scripts/h3_cost.py breakdown --seconds 12 --contents shot,story,asset --json
python3 -ISB scripts/h3_cost.py adapt --stages outline,script,shots --json
python3 -ISB scripts/h3_cost.py remake --model minimax-h3-ref2va --resolution 480p --segments 5,7 --redo 2 --json
```

The last command already includes the first pass. Supported remake estimates use ref2va or ref2va-plus at 480p or 768p. Check [the service plan](https://minih3.dev/api-docs/en/tool_remake_v1) for other models and account restrictions.

## Price an edit or a check

Ask which [finishing steps](https://minih3.dev/api-docs/en/guides/product-line) are actually needed. Use the measured duration for each step, including fractions. For a trim or join, use the output length. Commands below are independent. Use separate commands when lengths differ.

```sh
python3 -ISB scripts/h3_cost.py finish --steps join,music,subtitles,qc-basic --seconds 10 --json
python3 -ISB scripts/h3_cost.py finish --steps qc-basic,product-check,text-check --seconds 15 --json
python3 -ISB scripts/h3_cost.py finish --steps store-7d --seconds 22.5 --json
python3 -ISB scripts/h3_cost.py finish --frames 2 --kuaishou 1 --json
```

- `trim`, `join` and `voice` are independently priced actions. Voice mixes an existing recording. Each step rounds up its own billable seconds. The finishing estimate excludes video generation.
- For [QC](https://minih3.dev/api-docs/en/tool_qc_v1#product-check), use either `qc-basic` or `qc-full`. Lines, a source comparison or reference checks trigger the full tier. Each optional product or text check adds to that tier and requires a video of at most 120 seconds. Disclose that frames and product images go to a model service.
- For storage, choose one of `store-7d`, `store-30d` and `store-90d`. Count frames per image and Kuaishou retrievals per successful video. The estimator does not fetch any video.

## Return a useful number

1. Start with the estimated USD amount and covered work. Include the inputs, rate, number of attempts, [price source](https://minih3.dev/api/pricing), observation time and any extra assumptions.
2. Distinguish the cost of one request from total billed attempts and the cost of accepted results. When actual charges are available, use settled spend net of refunds divided by the accepted count. For zero accepted results, report spend and the unresolved issue.
3. Call out exclusions that matter, such as any unselected retrieval, recording, images, editing, series pricing, reuse or account adjustments. The calculator does not check eligibility or a private balance.
4. If the public catalog cannot be read, the tool stops. Use `--snapshot` only for an explicitly dated, offline estimate. Treat price rules the calculator does not recognize as unknown. Check the [model guide](https://minih3.dev/api-docs/en/guides/models) before changing any inputs.
5. Leave the original request untouched. No credentials, footage, prompts, payment, submission or changes to an account are needed.
