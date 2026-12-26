# Would you ship the orange lantern?

[中文](README.zh-CN.md) · [All six takes](takes.csv) · [Try your own photo](../../guides/product-shot.md) · [Create a limited key](../../START.md#account) · [What changed](../../guides/updates.md)

**[Use my material](../../examples/make.md#label)**　Estimated $0.060. Review before upload or payment.

```text
Make a 5s vertical push-in from my
product photo and compare the label
against the original with label, show the
MiniH3 total and uploads first, then wait
for my approval before making the clip
and verifying the bill.
https://github.com/MiniH3/video-skills/tree/main/skills/minih3-case
```

The lettering survived. The color didn't. Both takes used the [same fictional product](lantern.png), one 5-second request and the same 480p tier per take. **We kept the picture on the right. It took $0.120 in generation charges to get there.**

[![On the left the housing turned dark red. On the right the orange is much closer to the input.](compare.webp)](lantern.png)

[First take · MP4](lantern-first.mp4) · [Retry · MP4](lantern-retry.mp4) · [Input · PNG](lantern.png) · [Check the files](#verify)

These are MiniH3 API results using `minimax-h3-ref2va-plus`. The preview runs at 8 fps, scaled and paired for comparison. The six linked MP4s keep **every original video frame**, with the audio removed afterwards. We checked all 744 decoded frames against the originals. No grading or retiming. On GitHub, use **View raw** or the download icon if a video does not play inline.

## What we changed

We kept the same input, camera move and product details. On the second attempt we described a light apricot background and front fill. We picked a color check **before** that retry. We did not lock the random seed. A better second result doesn't tell us how much the wording alone helped.

| Check | First take | Retry |
| --- | --- | --- |
| Text and switch | BAY, 12, switch on the right | Same, all five grooves still visible |
| Largest difference from the input patch, red / green / blue | 105 / 82 / 72 | 10 / 6 / 5 |
| Last requested second | Kept moving | Label and switch nearly still |
| Sound requested without music | Music present | Music present |
| Decision | Reject for color | Keep the picture only |

We tracked the label patch across all 124 frames per take. The input patch had median RGB (232, 109, 77). Our check allowed a difference of 25 per channel. This is a visual check for this prop under this light. It cannot establish physical color accuracy. The silent downloads cannot be used to check the music finding.

### Try this on a product you own

Try the [five-second command](../../START.md#run) after [setup and pricing](../../START.md#terminal). Use your own photo, choose `--orientation portrait` and replace the prompt with the following if the details match your product. This is a reusable rewrite of the brief, not a verbatim request log.

> Keep the orange housing, five printed characters and right-hand slider in <Picture 1>. The product stays still. Use a pale apricot background and soft light from the front. Move the camera slightly closer for three seconds, then settle. Keep the handle in frame. No music.

First check the color, then freeze on the printed characters, then watch the last second. Play the sound separately. With a good image and unwanted music, decide whether to replace the sound before paying for another image. [Audio and assembly](../../guides/finish.md) · [Check actual charges](../../guides/api.md#bill)

<a name="hooks"></a>

## Would more pixels stop a moving camera?

**[Use my material](../../examples/make.md#frame)**　Estimated $0.060. Review before upload or payment.

```text
Make a 5s square clip from my photo and
check the small parts at the edges with
frame, show the MiniH3 total and uploads
first, then wait for my approval before
making the clip and verifying the bill.
https://github.com/MiniH3/video-skills/tree/main/skills/minih3-case
```

[Original hook](hook.jpg) · [480p · $0.060](hook-480.mp4) · [768p · $0.075](hook-768.mp4)

![Left and right show 480p and 768p hook takes at frame 24 and then 119. Both move closer.](hooks.jpg)

Same photo and prompt. Left is 480p, right is 768p. Top row is frame 24, bottom row is 119, counting from zero. Both keep the two white bands separate. For a request to stop moving, compare frames 96 and 119, even if the silhouette looks right.

| Height of the teal shape | Frame 24 | Frame 96 | Frame 119 |
| --- | ---: | ---: | ---: |
| 480p | 380 px | 412 px | 422 px |
| 768p | 614 px | 690 px | 706 px |

Both kept growing in the last requested second. Neither met the hold or music brief. Two samples with different random draws cannot rank the tiers. Reuse a stable end frame in your edit only if that fits the brief. Label any freeze as an edit.

### A successful download can still miss the shot

[Square · $0.060](hook-square.mp4) · [Portrait · $0.075](hook-portrait.mp4) · [Direct API example](../../guides/api.md)

![Square starts nearly edge on. Portrait ends with most of the hook outside the frame. Top shows frame 0, bottom shows 119.](framing.jpg)

The square client run on the left opens almost edge-on. On the right, the direct upload ends on a close-up that cuts off both ends. These two requests used different prompts and framing. They test delivery, not which client is better. Ask for **both ends visible throughout** if you need a full product shot. Retake only after checking your crop.

## What the bill actually covered

On December 19–20, 2026, each take was billed for **5 requested seconds**. Each decoded to **124 frames at 24 fps**, or 5.167 seconds. A 720×1280 request produced 768×1344, which is 4:7. The lanterns are 480×864. Check the delivery frame before exporting 9:16. If the cut must be exactly five seconds at 24 fps, use frames 0 through 119 and note the trim.

| What we ran | Recorded USD |
| --- | ---: |
| Two lantern attempts | 0.120 |
| Two hook tiers | 0.135 |
| Two further hook delivery checks | 0.135 |
| **Six generations** | **0.390** |
| Separate analysis of the retry, shot list + story + assets | 0.020 + 0.150 + 0.080 |
| Separate adaptation, one model-assisted storyboard stage | 0.020 |
| **All these tests** | **0.660** |

We matched the six task charges and separate tool entries to usage. No refunds in this set. The $0.270 after generation was optional research. No labor, prop creation or editing costs are included. Figures reflect our test credit, with no claim of customer spending, repeatability or a market low. [Per-take data](takes.csv) · [Today's public rates](https://minih3.dev/api/pricing) · [Estimate your own plan](../../guides/cost.md)

<a name="trace"></a>

## Follow this clip into a new shot plan

From the [repository root](../README.md#local) with Python 3.10+, FFmpeg and ffprobe, run this offline. Use an unused directory.

```sh
python3 -ISB examples/field-test/trace.py --out work/lamp-to-plan
```

1. Open `01-draft/index.html` in that folder. Look at the first, middle and last frames of the **one** shot. The label and slider grow together.
2. Compare `02-checked/shots.csv` with [the movement phases](../../workflows/02-breakdown.md). They cover the same 124 frames. The camera move ends around frame 72. There is no cut there.
3. Open `04-action/index.html`. We keep the approach and pause, replacing the lamp with an original notebook cover. The result is a retake plan. It contains no newly rendered video.

[trace.py](trace.py) applies **our recorded human notes** only after checking the exact video fingerprint. It does not infer what the product does. For a different input use [the breakdown skill](../../skills/video-breakdown/SKILL.md) or [get a MiniH3 report](../minih3/README.md#analyze). Review your own notes before remaking anything.

<a name="verify"></a>

## Verify without an account

From a [checkout](../README.md#local) with Python 3.10+ and FFmpeg / ffprobe on your path, run the following in the repository root.

```sh
python3 -ISB examples/field-test/verify.py
```

This checks the published file hashes, dimensions, frame count, timestamps, absence of audio and arithmetic from [takes.csv](takes.csv). It cannot independently verify private account entries. No upload or generation.

Optional measurement with NumPy and OpenCV installed in your own environment (tested with Python 3.12, NumPy 2.5.5, OpenCV 5.1 and FFmpeg 6).

```sh
python3 -IB examples/field-test/measure.py
```

The [script](measure.py) locates the printed patch by template matching. For the hook, it measures teal height using a green threshold above 92 and three color cutoffs. The table uses the middle cutoff of 38. Small edge differences across decoders are normal. Check all three columns for the direction of motion.

**Next** · [How the same lamp grew a fictional moving part](review.md) · [Report a failed shot](../../CONTRIBUTING.md) · [Rights for these files](../../RIGHTS.md)

The two input images and all clips and previews on this page are case exhibits. Use your own authorized assets for a new generation.
