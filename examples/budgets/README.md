# Same input, two budgets

[中文](README.zh-CN.md) · [Get a key](../../START.md#account) · [Use an existing key](../../START.md#first-ask) · [Quote first](#run) · [Recover a job](../../skills/minih3-case/references/recipes.md#recover) · [Updates](../../guides/updates.md)

**Two photos. One jacket.** At 2.75 s the $0.072 take is zipped up. The $0.090 take still shows the white T-shirt. [Compare the actual frames](#jacket).

Play either muted clip below and copy one request. A quote reads public prices. Uploads and payment require approval. To play the two videos together, open `examples/budgets/index.html` in a complete local copy of this folder tree.

| Source | A | B | Both |
| --- | --- | --- | ---: |
| [Jacket](#jacket) | [Instant change $0.072](outfit.mp4) | [Hands on the jacket $0.090](jacket-768.mp4) | $0.162 |
| [Pastry](#pastry) | [Follow the glaze $0.060](jam-close.mp4) | [Pull the pastry apart $0.090](pastry-pull.mp4) | $0.150 |
| [Roller](#roller) | [Roll on a board $0.060](../first-takes/paint.mp4) | [Flood a square $0.120](../first-takes/ocean.mp4) | $0.180 |
| [Shoe](#shoe) | [White background $0.075](shoe-white.mp4) | [Splash landing $0.090](shoe-drop.mp4) | $0.165 |
| [Firefly](#firefly) | [Full silhouette $0.105](../showcase/glow.mp4) | [Nose close-up $0.120](../first-takes/glow.mp4) | $0.225 |
| [Rover](#rover) | [One climb $0.072](../first-takes/race.mp4) | [Two-shot reveal $0.210](../first-takes/trailer.mp4) | $0.282 |
| [Cinema](#booth) | [Butterfly insert $0.075](reel-insert.mp4) | [Full scene $0.180](reel-scene.mp4) | $0.255 |

Actual MiniH3 Plus generation charges in USD, 22–26 Dec 2026. [15 charges](receipts.csv) total **$1.419**. Sum `charged_usd` once per take. Some footage also appears in the [first collection](../first-takes/README.md). Do not add these to its total. Excludes source images, editing, other tools and retries.

We matched the original image files within each pair. Only the jacket pair isolates one setting. The other pairs compare different production choices. Each option has one example. The public recipes for the earlier December 22–23 takes use new example directions. They target the same type of shot and price tier. Exact results will differ.

<a name="jacket"></a>

## 1 · When does the jacket close?

Adult model + jacket, in that order · B costs $0.018 more · Both $0.162

| A · Instant change | B · Hands on the jacket |
| --- | --- |
| <a href="outfit.mp4"><img src="jacket-a.jpg" width="184" alt="A · Instant change · $0.072"></a> | <a href="jacket-768.mp4"><img src="jacket-b.jpg" width="184" alt="B · Hands on the jacket · $0.090"></a> |
| [$0.072 · 6 s · 480p](outfit.mp4) | [$0.090 · 6 s · 768p](jacket-768.mp4) |

At 2.75 s the jacket is closed in A. In B the white T-shirt still shows between the model’s hands. A has a lavender background, B has a black one. Look below the yellow sleeves in A. The extra forearms visible at 2.75 s are gone by 3.25 s. Try cutting in there. B shows the adjustment by hand.

Same two files in the same order, same prompt, seed, duration and orientation. Only the resolution tier changed. A single pair cannot predict the next result.

**A · Ask your agent · `outfit --first`**

> I have adult model + jacket, in that order. Use MiniH3/video-skills, minih3-case outfit --first only. Check list first and stop if missing. Quote 1 paid request at current rates. Show inputs, changes and total. Wait for my approval before uploading or spending.

**B · Ask your agent · `jacket-768`**

> I have adult model + jacket, in that order. Use MiniH3/video-skills, minih3-case jacket-768 only. Check list first and stop if missing. Quote 1 paid request at current rates. Show inputs, changes and total. Wait for my approval before uploading or spending.

<details><summary>Quote either option in a terminal</summary>

Set the paths in [Run a case](#run). Choose only A or B. Each quote needs a fresh run path.

```sh
# A
python3 -ISB scripts/case.py quote outfit --first --image "$PHOTO" --image "$SECOND" --run "$RUN"
# B
python3 -ISB scripts/case.py quote jacket-768 --image "$PHOTO" --image "$SECOND" --run "$RUN"
```

</details>

[Run a case](#run) · [Back to the 7 pairs](README.md)

<a name="pastry"></a>

## 2 · Do you need to see inside?

One pastry photo · B costs $0.030 more · Both $0.150

| A · Follow the glaze | B · Pull the pastry apart |
| --- | --- |
| <a href="jam-close.mp4"><img src="pastry-a.jpg" width="184" alt="A · Follow the glaze · $0.060"></a> | <a href="pastry-pull.mp4"><img src="pastry-b.jpg" width="184" alt="B · Pull the pastry apart · $0.090"></a> |
| [$0.060 · 4 s · 768p](jam-close.mp4) | [$0.090 · 6 s · 768p](pastry-pull.mp4) |

At 3.75 s a glossy red drip is moving down the crust in A. B reveals a pink center that the input photo never showed. If the filling is unknown, stick to the glaze. For an opening shot, supply an approved cross-section and verify the color and texture.

Same reference and 768p tier. The action, camera distance and requested duration changed. The filling is fictional.

**A · Ask your agent · `jam-close`**

> I have one pastry photo. Use MiniH3/video-skills, minih3-case jam-close only. Check list first and stop if missing. Quote 1 paid request at current rates. Show inputs, changes and total. Wait for my approval before uploading or spending.

**B · Ask your agent · `pastry-pull`**

> I have one pastry photo. Use MiniH3/video-skills, minih3-case pastry-pull only. Check list first and stop if missing. Quote 1 paid request at current rates. Show inputs, changes and total. Wait for my approval before uploading or spending. Confirm the filling for a real product first.

<details><summary>Quote either option in a terminal</summary>

Set the paths in [Run a case](#run). Choose only A or B. Each quote needs a fresh run path.

```sh
# A
python3 -ISB scripts/case.py quote jam-close --image "$PHOTO" --run "$RUN"
# B
python3 -ISB scripts/case.py quote pastry-pull --image "$PHOTO" --run "$RUN"
```

</details>

[Run a case](#run) · [Back to the 7 pairs](README.md)

<a name="roller"></a>

## 3 · Product demo or visual trick?

One paint roller photo · B costs $0.060 more · Both $0.180

| A · Roll on a board | B · Flood a square |
| --- | --- |
| <a href="../first-takes/paint.mp4"><img src="roller-a.jpg" width="184" alt="A · Roll on a board · $0.060"></a> | <a href="../first-takes/ocean.mp4"><img src="roller-b.jpg" width="184" alt="B · Flood a square · $0.120"></a> |
| [$0.060 · 5 s · 480p](../first-takes/paint.mp4) | [$0.120 · 8 s · 768p](../first-takes/ocean.mp4) |

At 4.50 s a hand holds the orange handle above the board in A. In B blue spreads across the tiles. The metal bracket is still there. You can see the tile grid under the blue. Pick A for the grip. Check the uneven board coverage. B makes an opening effect. Look for the tiles beneath the water.

Same roller photo. Setting, shot direction, tier and requested duration changed together. Neither clip demonstrates actual paint performance.

**A · Ask your agent · `paint`**

> I have one paint roller photo. Use MiniH3/video-skills, minih3-case paint only. Check list first and stop if missing. Quote 1 paid request at current rates. Show inputs, changes and total. Wait for my approval before uploading or spending.

**B · Ask your agent · `ocean`**

> I have one paint roller photo. Use MiniH3/video-skills, minih3-case ocean only. Check list first and stop if missing. Quote 1 paid request at current rates. Show inputs, changes and total. Wait for my approval before uploading or spending.

<details><summary>Quote either option in a terminal</summary>

Set the paths in [Run a case](#run). Choose only A or B. Each quote needs a fresh run path.

```sh
# A
python3 -ISB scripts/case.py quote paint --image "$PHOTO" --run "$RUN"
# B
python3 -ISB scripts/case.py quote ocean --image "$PHOTO" --run "$RUN"
```

</details>

[Run a case](#run) · [Back to the 7 pairs](README.md)

<a name="shoe"></a>

## 4 · What survives the splash?

One side view of a shoe · B costs $0.015 more · Both $0.165

| A · White background | B · Splash landing |
| --- | --- |
| <a href="shoe-white.mp4"><img src="shoe-a.jpg" width="184" alt="A · White background · $0.075"></a> | <a href="shoe-drop.mp4"><img src="shoe-b.jpg" width="184" alt="B · Splash landing · $0.090"></a> |
| [$0.075 · 5 s · 768p](shoe-white.mp4) | [$0.090 · 6 s · 768p](shoe-drop.mp4) |

At 2.67 s both heels still show three dark slots. A’s green pull loop looks thin and upright. In B the loop curls near the collar as the water rises. Use A to compare the silhouette. Use B for impact if the pull tab, heel slots and sole survive a frame check. Water in the shot says nothing about waterproofing.

Same shoe reference and tier. The background, movement and requested duration differ. The water is generated.

**A · Ask your agent · `shoe-white`**

> I have one side view of a shoe. Use MiniH3/video-skills, minih3-case shoe-white only. Check list first and stop if missing. Quote 1 paid request at current rates. Show inputs, changes and total. Wait for my approval before uploading or spending.

**B · Ask your agent · `shoe-drop`**

> I have one side view of a shoe. Use MiniH3/video-skills, minih3-case shoe-drop only. Check list first and stop if missing. Quote 1 paid request at current rates. Show inputs, changes and total. Wait for my approval before uploading or spending.

<details><summary>Quote either option in a terminal</summary>

Set the paths in [Run a case](#run). Choose only A or B. Each quote needs a fresh run path.

```sh
# A
python3 -ISB scripts/case.py quote shoe-white --image "$PHOTO" --run "$RUN"
# B
python3 -ISB scripts/case.py quote shoe-drop --image "$PHOTO" --run "$RUN"
```

</details>

[Run a case](#run) · [Back to the 7 pairs](README.md)

<a name="firefly"></a>

## 5 · Where should the light start?

One hedgehog reference · B costs $0.015 more · Both $0.225

| A · Full silhouette | B · Nose close-up |
| --- | --- |
| <a href="../showcase/glow.mp4"><img src="firefly-a.jpg" width="340" alt="A · Full silhouette · $0.105"></a> | <a href="../first-takes/glow.mp4"><img src="firefly-b.jpg" width="340" alt="B · Nose close-up · $0.120"></a> |
| [$0.105 · 7 s · 768p](../showcase/glow.mp4) | [$0.120 · 8 s · 768p](../first-takes/glow.mp4) |

At 4.75 s A keeps the full figure in frame, with blue spines behind the gold ones. B fills the frame with the nose and the firefly. A shows how the glow travels. B makes nose contact easier to see. Use the contact as an editing cue, then check the start of the glow.

Same source image and 768p tier. The direction, framing and duration changed. These are silent viewing copies, so judge the picture only.

**A · Ask your agent · `glow-touch`**

> I have one hedgehog reference. Use MiniH3/video-skills, minih3-case glow-touch only. Check list first and stop if missing. Quote 1 paid request at current rates. Show inputs, changes and total. Wait for my approval before uploading or spending.

**B · Ask your agent · `glow`**

> I have one hedgehog reference. Use MiniH3/video-skills, minih3-case glow only. Check list first and stop if missing. Quote 1 paid request at current rates. Show inputs, changes and total. Wait for my approval before uploading or spending.

<details><summary>Quote either option in a terminal</summary>

Set the paths in [Run a case](#run). Choose only A or B. Each quote needs a fresh run path.

```sh
# A
python3 -ISB scripts/case.py quote glow-touch --image "$PHOTO" --run "$RUN"
# B
python3 -ISB scripts/case.py quote glow --image "$PHOTO" --run "$RUN"
```

</details>

[Run a case](#run) · [Back to the 7 pairs](README.md)

<a name="rover"></a>

## 6 · Is the second shot worth it?

One toy rover photo · B costs $0.138 more · Both $0.282

| A · One climb | B · Two-shot reveal |
| --- | --- |
| <a href="../first-takes/race.mp4"><img src="rover-a.jpg" width="184" alt="A · One climb · $0.072"></a> | <a href="../first-takes/trailer.mp4"><img src="rover-b.jpg" width="340" alt="B · Two-shot reveal · $0.210"></a> |
| [$0.072 · 6 s · 480p](../first-takes/race.mp4) | [$0.210 · 2 × 7 s · 768p](../first-takes/trailer.mp4) |

At 2.50 s in A the rover climbs the slope. At 8.79 s in the edited B, a blue pencil reveals a miniature set. Look at the change in tires across B’s cut. A is enough for a climb. B needs both takes for the tabletop reveal. To test just the first wide shot, quote trailer --first for $0.105 at the recorded rate.

Same photo, different framing, tier, actions and shot count. B uses two 7 s jobs at $0.105 each. The local 10 s cut uses frames [12,168) and [66,150) at 24 fps.

**A · Ask your agent · `race`**

> I have one toy rover photo. Use MiniH3/video-skills, minih3-case race only. Check list first and stop if missing. Quote 1 paid request at current rates. Show inputs, changes and total. Wait for my approval before uploading or spending.

**B · Ask your agent · `trailer`**

> I have one toy rover photo. Use MiniH3/video-skills, minih3-case trailer only. Check list first and stop if missing. Quote 2 paid requests at current rates. Show inputs, changes and total. Wait for my approval before uploading or spending.

<details><summary>Quote either option in a terminal</summary>

Set the paths in [Run a case](#run). Choose only A or B. Each quote needs a fresh run path.

```sh
# A
python3 -ISB scripts/case.py quote race --image "$PHOTO" --run "$RUN"
# B
python3 -ISB scripts/case.py quote trailer --image "$PHOTO" --run "$RUN"
```

</details>

[Run a case](#run) · [Back to the 7 pairs](README.md)

<a name="booth"></a>

## 7 · Just the butterfly or the reaction too?

One projection booth still · B costs $0.105 more · Both $0.255

| A · Butterfly insert | B · Full scene |
| --- | --- |
| <a href="reel-insert.mp4"><img src="booth-a.jpg" width="340" alt="A · Butterfly insert · $0.075"></a> | <a href="reel-scene.mp4"><img src="booth-b.jpg" width="340" alt="B · Full scene · $0.180"></a> |
| [$0.075 · 5 s · 768p](reel-insert.mp4) | [$0.180 · 12 s · 768p](reel-scene.mp4) |

At 4.00 s in A the paper butterfly crosses the projector beam. At 10.96 s in B the red shape is reflected in both lenses. Choose A if you have the shots before and after. Check the exit direction before splicing. Choose B to include the reaction.

Same image and tier. A is a new insert, not a 12 s edit. B is one separate full-scene request. No breakdown, stitching, retries or sound included.

**A · Ask your agent · `reel-insert`**

> I have one projection booth still. Use MiniH3/video-skills, minih3-case reel-insert only. Check list first and stop if missing. Quote 1 paid request at current rates. Show inputs, changes and total. Wait for my approval before uploading or spending. Only the insert. Leave my edit untouched.

**B · Ask your agent · `reel-scene`**

> I have one projection booth still. Use MiniH3/video-skills, minih3-case reel-scene only. Check list first and stop if missing. Quote 1 paid request at current rates. Show inputs, changes and total. Wait for my approval before uploading or spending.

<details><summary>Quote either option in a terminal</summary>

Set the paths in [Run a case](#run). Choose only A or B. Each quote needs a fresh run path.

```sh
# A
python3 -ISB scripts/case.py quote reel-insert --image "$PHOTO" --run "$RUN"
# B
python3 -ISB scripts/case.py quote reel-scene --image "$PHOTO" --run "$RUN"
```

</details>

[Run a case](#run) · [Back to the 7 pairs](README.md)

<a name="run"></a>

## From one quote to a checked file

Use a trusted checkout. In [the case skill](../../skills/minih3-case/SKILL.md) use Python 3.10+, FFmpeg and ffprobe. Run `list` in that exact folder. The client version is 0.3.0. This catalog has 50 IDs. Older copies may list only 16 or 24. [Install the case skill on its own](../../skills/README.md#case). If the requested ID is absent, stop and get permission to refresh the complete folder.

```sh
cd skills/minih3-case
python3 -ISB scripts/case.py --version
python3 -ISB scripts/case.py list
python3 -ISB scripts/case.py cost outfit --first
```

Set `PHOTO` to your own authorized photo and `SECOND` to the jacket when needed. Set `RUN` to a new path under an existing private directory outside the repository. Use one of the commands in the chosen comparison. Example for the 480p jacket take only.

```sh
python3 -ISB scripts/case.py quote outfit --first --image "$PHOTO" --image "$SECOND" --run "$RUN"
```

The public estimate uses [current prices](https://minih3.dev/api/pricing) and reads photos locally. Review the actual directions, inputs including original image metadata, itemized requests, total and account rate. Use [a limited key with Plus access](../../START.md#account) via the private environment. The quoted total is a client-side check. Set a new quote for any change.

Only after approval, use `plan` as `PLAN` and `estimated_usd` as `TOTAL` from that quote. Submit once. Upload starts at `submit` and accepted generations can incur charges. Keep the same private run folder.

```sh
python3 -ISB scripts/case.py check
python3 -ISB scripts/case.py submit --run "$RUN" --plan "$PLAN" --approve-usd "$TOTAL" --allow-upload
python3 -ISB scripts/case.py status --run "$RUN"
python3 -ISB scripts/case.py resume --run "$RUN" --wait 1800
```

After a timeout or missing response, use [status and recovery](../../skills/minih3-case/references/recipes.md#recover) with the original run folder. Check every `take-*.mp4` and `review/take-*/frames.json`, including the indicated moment. For `trailer` also review both shots and `review/teaser.mp4`. For `outfit` without `--first` review both shots and `review/pair.mp4`. Check the actual bill. Missing usage is unknown. Ask for a new quote before retrying.

AI-generated fictional scenes, muted for exhibition. The two-shot preview is a local edit. [Media rights](../../RIGHTS.md) · [Recipe map](../../skills/minih3-case/references/recipes.md#budget) · [Compare public rates](../../guides/price-check.md)
