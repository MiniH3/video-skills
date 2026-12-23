# When does the mitten give away the ending?

[中文](cuts.zh-CN.md) · [Four ways to shoot](README.md#drama) · [Get a key](../../START.md#account) · [Turn a story into shots](../../guides/workflow.md#text) · [Analyze your own clip](../minih3/README.md#open)

One red mitten. A voice behind a curtain asks “Found it?” Watch the [first take](https://raw.githubusercontent.com/MiniH3/video-skills/main/examples/showcase/star-first.mp4) and see when you can tell what’s inside.

| 5.96s | 7.79s | 9.46s |
| --- | --- | --- |
| [![Nobody in front of the closed curtain](curtain.jpg)](curtain.jpg) | [![A yellow shape inside the cuff](early.jpg)](early.jpg) | [![A paper star dropping out](star-first.jpg)](star-first.jpg) |
| The question | A glimpse of yellow | The reveal |

We got the empty frame we wanted for the line. But as soon as the fourth shot begins, the cuff points at us. The yellow paper is already visible. For a second take, we asked for a side view with the opening facing the counter. [First brief](star-first.txt) · [Revised brief](star-retry.txt) · [Compare takes](README.md#drama)

### Did the second take keep the secret?

| 7.79s | 9.00s | 9.54s |
| --- | --- | --- |
| [![Cuff facing down](retry-cuff.jpg)](retry-cuff.jpg) | [![A corner of yellow paper](retry-tip.jpg)](retry-tip.jpg) | [![Star dropping out](star-retry.jpg)](star-retry.jpg) |
| No yellow at the same moment | A corner still shows early | The star drops |

In [take 2](https://raw.githubusercontent.com/MiniH3/video-skills/main/examples/showcase/star-retry.mp4), we found cuts at frames 49, 117 and 151. The last shot runs from 6.29s until the end. The star drops and settles in that one shot, losing the separate close-up. We heard the same question and no piano. We changed the camera and audio directions, and generation varies. This comparison helps us choose a take. It cannot isolate the cause.

## How three lines became five shots

We started with a [four-shot exercise](../mitten/README.md). This time we gave MiniH3 [three lines of our own in Chinese](scene.txt). We reviewed the outline, then requested the script and the shot list in turn. The plan gave the off-screen voice a separate shot, with 1.6 seconds on the closed curtain. We wrote a shooting brief from that plan and sent it with [one reference picture](mitten.png).

Each arrow goes from the planned start to the start in take 1.

| Shot and start | Frame check |
| --- | --- |
| Dryer and basket<br>0s → 0s | 0. The mitten is still in the basket. |
| Lift the mitten<br>1.8s → 3.458s | 83. Watch the silhouette as she lifts it. It looks like the mitten has two thumbs. |
| A voice behind the curtain<br>4.0s → 5.083s | 122. Nobody on screen. |
| Tip the mitten<br>5.6s → 7.792s | 187. Yellow paper is already visible. |
| Star close-up<br>8.8s → 10.042s | 241. The star is resting on the counter. |

**Who spoke?** The plan assigns the line to Ivo behind the curtain. On the original soundtrack, we heard one male voice say “找到了吗？” during the curtain shot. We also heard an unrequested piano cue at the end. The public copy is muted and keeps all 294 frames. The request and charge were for 12 seconds. The video runs 12.25 seconds.

## Check the film against the plan

We passed our own completed job to [MiniH3 breakdown](../minih3/README.md#open) before it expired, selecting only `shot`. Coverage was `full`. We read the rows with [records get](https://minih3.dev/api-docs/en/tool_records) and checked the frame on each side of all four cuts. The timestamps matched. Frames start at zero and run at 24 fps. [Download the measured CSV](cuts.csv)

The service also grouped five motion flags into one question covering the first four shots. Review those movements yourself. We spotted the early glimpse of yellow and the odd thumb shape in a separate visual review.

**Cost of this check**　US$0.02 each for the outline, script and shot list. US$0.18 for the first 12-second request and US$0.02 for the shot breakdown. Reading the delivered record was free. That brought us to US$0.26. The second take added US$0.18, for US$0.44 total. [Itemized charges](takes.csv) · [Try your own shot list](README.md#try-drama)
