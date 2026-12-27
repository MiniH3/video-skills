# Five seconds, three price lists

[中文](price-check.zh-CN.md) · [Pick a clip](../examples/make.md) · [Get a key](../START.md#account) · [First call](../START.md#first-ask) · [Check the bill](cost.md) · [Updates](updates.md) · [19 requests](#volume)

**[Compare two budgets with the same input](../examples/budgets/README.md)** · [See what $0.018 changed](../examples/budgets/README.md#jacket) · [One insert or a full scene?](../examples/budgets/README.md#booth)

**MiniH3 Plus receipts**　[Pastry](../examples/first-takes/README.md#pour) at 480p **$0.060** and [shoe](../examples/first-takes/README.md#detail) at 768p **$0.075**. Both matched the quotes.

International API prices in USD on Dec 26, 2026. One photo, landscape near 16∶9, five seconds, no video or audio input. MiniMax and Seedance prices come from published rates. Models, dimensions and results vary.

## One 480p take

| Model | 5s | Savings |
| --- | ---: | ---: |
| [MiniH3 Plus](https://minih3.dev/api/pricing) | **$0.060** | Base |
| [MiniMax H3 NC](https://platform.minimax.io/docs/pricing/overview) | $0.110 | 45% |
| [MiniMax H3 Lite](https://platform.minimax.io/docs/pricing/overview) | $0.125 | 52% |
| [MiniMax H3 Highspeed](https://platform.minimax.io/docs/pricing/overview) | $0.200 | 70% |
| [MiniMax H3 (RH)](https://platform.minimax.io/docs/pricing/overview) | $0.190 | 68% |
| [Seedance 2.0 Mini](https://ai.byteplus.com/ark/region%3Aap-southeast-1/docs/model-pricing) | ≈ $0.18 | 67% |
| [Seedance 2.0 Fast](https://ai.byteplus.com/ark/region%3Aap-southeast-1/docs/model-pricing) | ≈ $0.28 | 79% |
| [Seedance 2.0](https://ai.byteplus.com/ark/region%3Aap-southeast-1/docs/model-pricing) | ≈ $0.35 | 83% |
| [Seedance 2.5 Flash](https://ai.byteplus.com/ark/region%3Aap-southeast-1/docs/model-pricing) | ≈ $0.340 | 82% |
| [Seedance 2.5](https://ai.byteplus.com/ark/region%3Aap-southeast-1/docs/model-pricing) | ≈ $0.514 | 88% |
| [Seedance 2.6 Flash](https://ai.byteplus.com/ark/region%3Aap-southeast-1/docs/model-pricing) | ≈ $0.250 | 76% |
| [2.6 Flash offer](https://ai.byteplus.com/ark/region%3Aap-southeast-1/docs/model-pricing) | ≈ $0.200 | 70% |

Tap a model for its source. Savings are the difference from that row divided by that row’s price, rounded. [MiniH3 Plus](https://minih3.dev/api/pricing) is $0.012/s here. MiniMax NC is an extended model. A 480p H3 request [routes to RunningHub](https://platform.minimax.io/docs/api-reference/video-generation-v2-create) at the [RH rate of $0.038/s](https://platform.minimax.io/docs/pricing/overview).

The 2.6 Flash estimate applies a 20% discount to the list example. The offer starts at 21:00 on 22 December 2026 and ends on 14 January 2027 for individuals or 31 January for enterprises, UTC+8. Check eligibility. Standard 2.6 has no 480p tier. BytePlus bills actual token usage. Its rounded examples are unsuitable for extrapolating to video inputs.

**First-frame option.** [BytePlus](https://ai.byteplus.com/ark/region%3Aap-southeast-1/docs/model-pricing) estimates $0.12 for Seedance 1.0 Pro and $0.05 for Pro Fast at the same 5s, 16∶9 and 480p. Pro Fast is about $0.01 less than this MiniH3 take. These older models [use an image as the first frame](https://docs.byteplus.com/en/docs/modelark/video-generation-tutorial?redirect=1). The recipe here uses a reference image.

## At 768p

Against the $0.400 MiniMax H3 standard price, this MiniH3 shot cost $0.325 less, about 81%.

With the same input and duration, [MiniH3 Plus](https://minih3.dev/api/pricing) is **$0.075**. [MiniMax H3 Lite, Highspeed and standard](https://platform.minimax.io/docs/pricing/overview) come to $0.200, $0.300 and $0.400. The nearest [Seedance 2.0](https://ai.byteplus.com/ark/region%3Aap-southeast-1/docs/model-pricing) tier is **720p**. The Mini, Fast and standard examples are approximately $0.38, $0.60 and $0.76 respectively. Keep these resolutions separate.

<a name="volume"></a>

## What would the 19 requests cost?

These photo-based requests use 1–2 images each and run 4–12 seconds. We requested 32s at 480p and 91s at 768p. [MiniH3 charged](../examples/first-takes/receipts.csv) **32 × $0.012 + 91 × $0.015 = $1.749**. The other totals apply [MiniMax published rates](https://platform.minimax.io/docs/pricing/overview) without sending our files to MiniMax.

| Service | 123s | MiniH3 savings |
| --- | ---: | ---: |
| MiniH3 Plus | $1.749 | — |
| MiniMax H3 NC | $3.434 | 49% |
| MiniMax H3 Lite | $4.440 | 61% |
| MiniMax H3 Highspeed | $6.740 | 74% |
| MiniMax H3 | $8.496 | 79% |

[Per-case calculations](../examples/first-takes/compare-usd.csv). NC is an extended model. Standard H3 uses [RunningHub at 480p](https://platform.minimax.io/docs/api-reference/video-generation-v2-create) and standard pricing at 768p. Seedance offers 720p at the neighboring tier and bills by tokens. We do not extrapolate its 5s examples to this batch. These are request costs. We did not compare output quality across providers.

<a name="cny"></a>

## Mainland China, CNY

For 480p at five seconds, [MiniMax China](https://platform.minimax.cn/docs/pricing/overview) lists H3 Lite at ¥0.80 and Highspeed at ¥1.30. [Volcengine](https://console.volcengine.com/ark/region%3Acn-beijing/docs/model-pricing) estimates Seedance 2.0 Mini, Fast and standard at ¥1.16, ¥1.86 and ¥2.31. [Full CNY table](price-check.zh-CN.md#cny). MiniH3 bills in USD. No exchange rate is assumed.

[Four attempts with one roller](../examples/showcase/README.md#shop) cost $0.240 even if only one is kept. Per-take prices exclude retries, input creation, extras, taxes, bundles and credits.

## What changes with your material?

- **Replace an opening.** Keep your existing ad. [One new four-second take](../examples/comparisons/opening.md) at 768p is $0.060. Keeping three seconds still costs four. We spent $0.210 to create two openings and a shared body for the comparison.
- **Two products.** [One six-second take per shoe](../examples/comparisons/product.md) costs 2 × $0.090 = $0.180. The edit is local. Replacing an object in existing footage uses a separate workflow.
- **Video or multiple images.** The first five images per MiniMax flagship request are free. Video input adds a duration charge. [BytePlus](https://ai.byteplus.com/ark/region%3Aap-southeast-1/docs/model-pricing) switches rate tables and may apply token minimums. In our opening and retake recipes, the original video stays on your computer. Only approved images and directions go to MiniH3.

## Give this to your agent

```text
Use the pour recipe at https://github.com/MiniH3/video-skills/tree/main/skills/minih3-case to film my dessert for five seconds in landscape, quote MiniH3 and list uploads first, wait for approval, then deliver the video and check the charge.
```

[See the pastry](../examples/make.md#pour) · [Check access](../START.md#check-plus) · [Recover an order](../START.md#recover)

The case skill sends generation requests only to MiniH3. For a free estimate, run `python3 -ISB scripts/case.py cost pour` from the [skill directory](../skills/minih3-case/SKILL.md). The other platforms' figures above are dated snapshots. This client rechecks public MiniH3 rates before submission and stops if they change. Check account pricing, the receipt and refunds. Set a limited key for a hard spending limit.
