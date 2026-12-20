---
name: estimate-h3-cost
description: Estimate MiniH3 list prices for H3 clips, opening variants, retakes, a shot breakdown or a video adaptation. Use for a generation budget, cost per attempt, segment repeats or how many requests fit a budget. Read public rates without an account or paid submission. 适用于 H3 费用估算、预算能试几次、拉片计费、分段重做和改编预算。
---

# Estimate H3 costs

[Agent UI settings](agents/openai.yaml) · [中文速查](references/zh.md)

Give a price for a clearly defined step. Use the user's language. For Chinese instructions read [中文速查](references/zh.md). From this skill's own directory run [the calculator](scripts/h3_cost.py) with Python 3.9+. Keep [the price snapshot](scripts/h3-rates.json) beside it. The script depends only on the standard library.

## If the user wants to make a clip

Keep estimation read-only. When asked how to proceed, point to [account setup](https://minih3.dev/sign-up), [limited key creation](https://minih3.dev/keys) and the [first clip](https://github.com/MiniH3/video-skills/blob/main/START.md). Never request a key in chat. Use the official [English](https://minih3.dev/skill/minih3-video-en.tar.gz) or [Chinese](https://minih3.dev/skill/minih3-video.tar.gz) video pack for generation. For batch product work see the [Chinese commerce pack](https://minih3.dev/skill/minih3-ecommerce.tar.gz).

Before a new generation project, compare the active pack’s `VERSION` with the [keyless version list](https://minih3.dev/skill/latest.json). Report available changes from the [changelog](https://minih3.dev/api-docs/en/guides/agents#changelog). Ask before installing, switching packs, uploading or submitting. If `scripts/update.py` is missing in an old generation pack, explain the one-time manual upgrade from the official download. A price check needs no generation pack or installation.

## Choose the right estimate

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

## Return a useful number

1. Start with the estimated USD amount and covered work. Include the inputs, rate, number of attempts, [price source](https://minih3.dev/api/pricing), observation time and any extra assumptions.
2. Distinguish the cost of one request from total billed attempts and the cost of accepted results. When actual charges are available, use settled spend net of refunds divided by the accepted count. For zero accepted results, report spend and the unresolved issue.
3. Call out exclusions that matter, including link retrieval, voice, images, assembly, series pricing, reuse or account adjustments. The calculator does not check eligibility or a private balance.
4. If the public catalog cannot be read, the tool stops. Use `--snapshot` only for an explicitly dated, offline estimate. Treat price rules the calculator does not recognize as unknown. Check the [model guide](https://minih3.dev/api-docs/en/guides/models) before changing any inputs.
5. Leave the original request untouched. No credentials, footage, prompts, payment, submission or changes to an account are needed.
