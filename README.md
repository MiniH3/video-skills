<a name="video-skills-by-minih3"></a>

# MiniMax H3 Video Skills

**MiniMax H3 is cheap to run. Getting the shot right is hard. Let’s fix that together.**

[中文](README.zh-CN.md) · **[Join MiniH3](https://minih3.dev/sign-up)** → **[API key](https://minih3.dev/keys)** → **[First clip](START.md)**

[Try one photo](guides/product-shot.md) for **about US$0.06**. One 5s Plus 480p shot via the MiniH3 API at the [20 Dec 2026 list price](guides/cost.md).

[Agent](START.md#agent) · [Terminal](START.md#terminal) · [API](guides/api.md) · [Estimate](guides/cost.md) · [US$1 budget](guides/cost.md#one-dollar)

**[Updates](guides/updates.md)** · [Video 30 · Commerce 11](guides/versions.md) · [Hosted remake & transfer](guides/updates.md#hosted) · [Edit](guides/finish.md) · [Upgrade](START.md#refresh) · [Official log](https://minih3.dev/api-docs/en/guides/agents#changelog) · [Repo history](CHANGELOG.md)

[Commerce](catalog/scenes.md#commerce) · [Drama](catalog/scenes.md#drama) · [Ads](catalog/scenes.md#ads) · [Creators](catalog/scenes.md#creators)

<p align="center"><a href="catalog/scenes.md#commerce"><img src="assets/scenes/commerce.webp" width="23%" alt="Commerce · Shopping bag and a green cup"></a> <a href="catalog/scenes.md#drama"><img src="assets/scenes/drama.webp" width="23%" alt="Drama · A woman looks back under a red umbrella"></a> <a href="catalog/scenes.md#ads"><img src="assets/scenes/ads.webp" width="23%" alt="Ads · A sneaker and two detail shots"></a> <a href="catalog/scenes.md#creators"><img src="assets/scenes/creators.webp" width="23%" alt="Creators · A creator recording at a microphone"></a></p>

Choose a scene. AI illustrations [for display only](RIGHTS.md).

[Catalog](https://minih3.dev/catalog?lang=en) · [One photo](https://minih3.dev/catalog/product-photo?lang=en) · [Product swap](https://minih3.dev/catalog/swap-product?lang=en) · [Prices](https://minih3.dev/prices?lang=en)

**[7 skills](skills/README.md) · [9 tools](tools/README.md) · [24 worked edits](workflows/README.md) · [287 projects](catalog/README.md)**

## Six H3 takes. Which would you keep?

[![One input, two attempts. The red lantern on the left was rejected. The second take recovered the orange finish.](examples/field-test/compare.webp)](examples/field-test/README.md)

One lantern, two $0.06 attempts. The label survived both. The first take turned the housing dark red. We changed the lighting brief. The second take came closer to the original orange. Both came back with music we didn’t ask for.

[Watch all six silent clips](examples/field-test/README.md) · [Check the billed amounts](examples/field-test/takes.csv) · [Why the action needed a rewrite](examples/field-test/review.md) · [Verify all 744 frames](examples/field-test/README.md#verify)

[Follow one take into an editable shot list](examples/field-test/README.md#trace) · [Review a clip offline](workflows/review.html) · [Download and run locally](examples/README.md#local) · [More examples](examples/README.md) · **[Fix a bad take](guides/problems.md)**

## What changed between takes?

I wanted to know if a storyboard would help H3 understand where the actors should stand. We tried it, and the actors ended up closer to their marks.

Later, when we tested full episodes, **the storyboard itself made it into the shot.**

I’ve spent a lot of time on problems like this. Another take is cheap. The hard part is knowing what to change before you try again.

Our team archived 189 H3 test videos. We also ran one episode from each of five dramas twice to check whether visual directions could end up in the dialogue. [See what changed in just one episode](research/drama.md) or [try it on an original scene](examples/mitten/README.md).

[Share what worked](CONTRIBUTING.md) or [tell us where you got stuck](https://github.com/MiniH3/video-skills/issues/new?template=shot.md). A few lines are enough. What were you trying to shoot? What went wrong? What did you change? What still needs work? Keep private footage and keys out of public posts.

## Start with your material

[Choose by input](catalog/tasks.md) · [All MiniH3 guides](guides/README.md) · [Run a private API session](examples/minih3/README.md#open) · [Review segment one](guides/first-segment.md)

[![Video Skills by MiniH3. Three shots of a lighthouse, from a wide shot to a close-up.](assets/video-skills.svg)](catalog/README.md)

| I have | I want to |
| --- | --- |
| Drama footage I can adapt | [Remake one episode](guides/remake.md#episode) or [keep a cast consistent across episodes](guides/remake.md#series) |
| One product photo | [Make a product shot and check the label](guides/product-shot.md) |
| An authorized product video | [Swap in my product](guides/product-swap.md) · [Price the first 10 seconds](guides/product-swap.md#budget) · [Plan several versions](catalog/scenes.md#products) |
| A finished ad | [Change only the first three seconds](guides/hook.md) |
| Several finished shots | [Join them, add music and captions, then check the cut](guides/finish.md) |
| Two approved shots | [Replace the shot between them](guides/retake.md) |
| A reference clip | [Make an editable shot list](guides/breakdown.md) or [restage one action](guides/remake.md) |
| A story or a script | [Adapt one scene](guides/adapt.md) or [plan each shot](guides/storyboard.md) |
| A working app | [Demonstrate a new feature](guides/launch.md) |
| Gameplay footage | [Cut a trailer](guides/game.md) |

**Working from a cleared video?** [Break it down](guides/breakdown.md) → [adapt the story](guides/adapt.md) → [plan shots](guides/storyboard.md) → [restage](guides/remake.md). Stop as soon as you have the deliverable you need.

**Looking for a project?** [135 community skill projects](catalog/skills.md) · [22 categories](catalog/README.md) · [Search offline](catalog/explore.html) · [Project CSV](catalog/projects.csv) · [Research](research/README.md) · [Contribute](CONTRIBUTING.md)

**Need an example?** [Four shots, one reveal](examples/mitten/README.md) comes with an editable [shot table](examples/mitten/shots.csv).

## Would you catch a one-frame slip?

We replaced the middle second of a three-second test clip twice. Both edits kept the same length and audio. One changed the first frame of the next shot.

[![The first edit changes frames 24 through 47. The second misses frame 24 and changes frame 48.](examples/one-shot/cuts-en.svg)](examples/one-shot/README.md)

[Run the local check](examples/one-shot/README.md) with Python and FFmpeg. It generates its own test signals and needs no account or generation credits.

## Findings from the index

- **[Which project should I try first?](research/selection.md)** Pick a task to see what to try and what to check. [130 project notes](research/selection.csv) link back to [322 passages](research/sources.csv). Start with [breakdown](research/selection.md#task-02), [restaging](research/selection.md#task-07) or [product swaps](research/selection.md#task-09).

- [What does “product video” mean?](research/product-video.md) In a separate review of 129 promo entries, 62 focused on interface demos and 7 on physical products.
- [Which workflows need new footage?](research/survey.md) Compare editing, planning and generation with the source data and a script to reproduce the counts.

## How to use this collection

The project index is a **15 December 2026 documentation snapshot**. We classified 135 repositories primarily as skills. The rest include applications, plugins, workflows, components and a tutorial. For interactive filtering, download [explore.html](catalog/explore.html) using **Download raw file** and open it locally.

MiniH3 maintains these guides and examples. Project authors maintain the linked software. Inclusion does not imply a tested integration or endorsement. Check each project's license, data handling and service costs before use. [Suggest a correction or a new route](CONTRIBUTING.md).

[Use the code under MIT](LICENSE) · [Reuse original guides and templates under CC BY 4.0](RIGHTS.md) · [File-by-file scope](rights.csv). Case media and third-party work have separate terms.
