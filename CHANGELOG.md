# From one product photo to a shot we could keep

[中文](CHANGELOG.zh-CN.md) · [Home](README.md) · [Try a shot](guides/product-shot.md) · [MiniH3 pack versions](guides/versions.md)

## Dec 30 · Make a listing, reuse a brand kit and check costs

[Video 41 and Commerce 20](guides/versions.md#v41) are covered in the [first-shot guide](START.md). Start with [product photos](guides/updates.md#listing), reuse a [brand or character kit](guides/updates.md#brand) or [compare ad results](guides/updates.md#ads-report).

The [API walkthrough](guides/api.md#quote) separates sending a photo for a quote from approving a price limit and submitting a video. Keep the original receipt if the connection drops. The examples retain their original charges.

<a name="studies"></a>

## Dec 27 · Watch the action and quote it with your own photo

[17 teaching films](examples/remixes/lessons/README.md) show the input, the request, the actual take and the charge. English and Chinese appear together. The silent originals remain available for frame checks.

[26 silent takes](examples/remixes/README.md) cover 20 product categories and five story situations. [Video charges](examples/remixes/receipts.csv) totaled $2.550, including misses. Each entry links the reference, labels three frames, suggests a cut and supplies one request for an agent. [Five view comparisons](research/openings.md) explain what the counts cannot establish.

The [case catalog](skills/minih3-case/references/recipes.md#studies) has 50 IDs. The client version remains 0.3.0. Check `list` in the loaded copy for `tide-port`. If missing, ask before updating the full `minih3-case` folder. Keep the original job directory to recover an existing order.

<a name="budget"></a>

## 27 Dec · Pick one shot or compare two budgets

[Seven comparisons](examples/budgets/README.md) show the actual difference between two options. [The case catalog](skills/minih3-case/references/recipes.md#budget) reached 24 entries including eight single-shot choices. Use `list` to check the installed catalog. The 0.3.0 client and original 16 entries are unchanged. Use `jacket-768` for one higher-resolution take. The original `outfit` still requests both.

<a name="cases"></a>

## Dec 26 · Review the full cost of a shot before you make it

[16 cases](examples/make.md) now have a request you can give to an agent. The [GitHub case skill 0.3.0](skills/README.md#case) reads public prices, waits for approval, submits to MiniH3 Plus, retrieves footage and checks charges. See [four new videos and receipts](examples/first-takes/README.md) and [official API price comparisons](guides/price-check.md). The seven local skills and estimator still work independently. Use your original version to recover existing orders. Official packs have [separate version numbers](guides/versions.md).

## Dec 24 · Keep the copy you already have

[Video 40](guides/versions.md#v40) checks a download before saving it. Learn [which file to open](guides/updates.md#single-file), how to resume after a disconnect and how to check a batch before you spend again.

## Dec 24 · Check the shot before rendering and hand off the first cut

[Price two storyboard images](guides/storyboard.md#stills), [cut the eight-second hedgehog example](guides/finish.md#handoff) and [check a saved clip](guides/updates.md#single-file). These are instructions for [Video 39](guides/versions.md#v39). The examples use the official pack, which you install separately.

## Dec 23 · Check a key that only has Plus

[Video 38](guides/versions.md#v38) lists available models, required inputs and the cost of five seconds. [The first product shot](START.md#check-plus) checks Plus directly. See [how to handle a failed breakdown](guides/workflow.md#resume-analysis) and [which videos you can edit](guides/finish.md). Commerce stays at 19 and the repository client at 0.2.1.

## Dec 23 · Check access before submitting and verify files when downloading

[Video 37 and Commerce 19](guides/versions.md#v37) update the first run. [Check whether your key can use Plus](START.md#check-plus). When a batch finds an existing file, [review the alternate path and exit code](guides/updates.md#fetch-batch). Use [private support](https://minih3.dev/support) for account and billing questions. Keep existing job IDs. The GitHub client remains at 0.2.1. Published prices for existing endpoints are unchanged.

## Dec 23 · Resume a download or collect a whole batch

[Video 36 and Commerce 18](guides/versions.md#v36) cover [batch downloads](guides/updates.md#fetch-batch), choices when an item looks wrong and the cost of another take. No change to the published rates for existing endpoints.

**GitHub client 0.2.1** keeps verified partial downloads on interruption. Repeat the original [download command](tools/README.md) in the same directory. We tested two existing orders and recovered both without a new charge. Keep private progress files out of Git. Paid submissions through this client include its version and source by default. [How to turn off source labels](START.md#source)

## Dec 23 · Recover a shot list you haven't collected

[The project session](examples/minih3/README.md#resume) checks its saved receipt first. When `409 breakdown_in_progress` supplies the earlier async ID, the example keeps that ID. You decide when to collect. If only the attempt was saved, check usage first. [See file limits and charges](guides/updates.md#analysis) and [what to do after a restart](guides/updates.md#tool-status).

## Dec 23 · What does the price of one take leave out?

We used the same product picture for a [roller demo](examples/showcase/README.md#shop) and an [ad opening](examples/showcase/README.md#ad). Each demo cost US$0.06. Four attempts cost US$0.24. For our short drama you can [compare the same frame across two takes](examples/showcase/cuts.md). For a narrated clip, see [what the caption step adds](examples/showcase/README.md#creator).

[Nine video requests and five tool charges](examples/showcase/takes.csv) totaled US$1.037, excluding the separately made AI images and human work. The examples use the existing generation commands. The [earlier tests](examples/field-test/README.md) are still available.

### Earlier color check

Our first guide said to check the color and the label against the photo. Then we tried it with an orange camping lantern. We could read the label both times. The first take turned the housing dark red. **The price of one attempt left out what it cost to get a usable picture.**

[Compare both takes](examples/field-test/README.md) · [Check each charge](examples/field-test/takes.csv) · [Browse releases](https://github.com/MiniH3/video-skills/releases)

## Dec 22 · My clip finished. Where is it?

A completed job can still be missing from your computer. [Find the original or a saved copy](guides/updates.md#file) before paying again. If a batch reports inconsistent counts, [check the accepted rows](guides/updates.md#batch). [Video 34 and Commerce 16](guides/versions.md#v34) also help your agent identify the active pack. API endpoints and unit prices stayed the same in this update.

## Dec 22 · How far does a product link get me?

A 1688 link saves a search page. One product card plus one five-second Plus 480p attempt comes to about US$0.066 at list prices. Start with a nonempty keyword page and the estimate rises to US$0.086. Have the facts and your own photo already? Just price the shot. [Pick the exact variant](guides/updates.md#shopping) · [Compare the steps](guides/cost.md#listing)

Our notes for [Commerce 15 and Video 31–33](guides/versions.md) cover country charts, [lost responses](guides/updates.md#retry) and when a product delivery can incur a charge. We checked installation, official documentation and published rates. Paid delivery across all sites remains untested.

## Dec 20 · Should I update the pack I have?

This edition pairs the history of this repository with [changes by MiniH3 pack version](guides/versions.md). The Git tag `notes-2026-12-20.2` marks this collection. To check the pack your agent uses, [read the loaded copy of `VERSION`](START.md#refresh). If you already have a job ID, [recover that job first](START.md#recover).

The public commits below are in reverse order, dated 2026 in UTC+8. The older pages show what changed. To run a command today, start with the [current guides](guides/README.md).

## Dec 20, 20:41 · Which take could we keep?

**Two US$0.06 attempts on one lantern photo cost US$0.12 in generation fees. We kept the picture from take two.** We specified the background and soft front light on the retry. The orange came closer to the photo. We didn't lock the seed, so we can't isolate the effect of the lighting change. Both originals had unwanted music. We removed audio for publication.

The [original field notes](https://github.com/MiniH3/video-skills/blob/e2bf4b0ec53326367b01e80f10e832759a80f768/examples/field-test/README.md) include six clips. Try [exercise 08](workflows/08-product-photo.md) with the second lantern clip. The edit calls for five seconds at 24 fps, or 120 frames. The file has 124. **Drop the whole file into the timeline and the next shot starts four frames late.** Read the report before picking a cut.

We connected [seven production skills](skills/README.md), [nine tools](tools/README.md) and [24 worked edits](workflows/README.md) to specific shots. For existing projects, see [what we'd try and why](research/selection.md). [View commit](https://github.com/MiniH3/video-skills/commit/e2bf4b0ec53326367b01e80f10e832759a80f768)

## Dec 20, 09:42 · Where's the command?

Someone arriving at the product guide from search has already picked a task. We put the [submission command](https://github.com/MiniH3/video-skills/blob/91dedec02cc361a69a7e81a3d89454cee4821584/guides/product-shot.md) right there, alongside setup, spending limits, an estimate, download instructions and a way to find a job after a disconnect. Today you can [ask an agent](START.md#agent), [use a terminal](START.md#terminal) or [call the API directly](guides/api.md).

[View commit](https://github.com/MiniH3/video-skills/commit/91dedec02cc361a69a7e81a3d89454cee4821584) · [Read the release notes from that morning](https://github.com/MiniH3/video-skills/releases/tag/notes-2026-12-20)

## Dec 20, 08:49 · What would a second attempt cost?

[This version of the guide](https://github.com/MiniH3/video-skills/blob/5b0541e8d3eb64ee2fbc48b654580ba9fd3ecda5/guides/product-shot.md) priced one attempt and a retry separately. We added a [read-only estimate](guides/cost.md) so you could budget before submitting. For a story, we worked through [four storyboard shots](examples/mitten/README.md) to decide exactly when to reveal a prop.

[View commit](https://github.com/MiniH3/video-skills/commit/5b0541e8d3eb64ee2fbc48b654580ba9fd3ecda5)

## Dec 18, 21:44 · I have a photo. Where do I start?

The [first product guide](https://github.com/MiniH3/video-skills/blob/f00c69518475121221c52f594c51e7167067ca5e/guides/product-shot.md) covered the handle, color and label. It left out how to make the shot with MiniH3. We started with [287 projects](https://github.com/MiniH3/video-skills/blob/f00c69518475121221c52f594c51e7167067ca5e/catalog/README.md) and six guides. Our [first editing exercise](examples/one-shot/README.md) asked a different question. If both cuts have the same duration, can you spot the one that changed a frame of the next shot?

[View first commit](https://github.com/MiniH3/video-skills/commit/f00c69518475121221c52f594c51e7167067ca5e) · [All commits](https://github.com/MiniH3/video-skills/commits/main/)

## Share a change that helped

[A few lines are enough](CONTRIBUTING.md). What did you want to shoot? What went wrong, what did you change and what still needs work? Count rejected takes when you share a cost. Leave out keys, job IDs, private links and material you don't have permission to share.
