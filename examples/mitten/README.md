# The missing star · 星星到哪儿去了

[中文操作](#中文) · [Home](../../README.md) · [中文首页](../../README.zh-CN.md) · [Shot table / 镜表](shots.csv)

The four timings below are our original exercise. We later filmed a [five-shot version](../showcase/README.md#drama) with MiniH3. [Compare the plan and the actual cuts](../showcase/cuts.md).

下面四镜是最初的原创练习，时间由我们编排。后来用 MiniH3 拍了[五镜版](../showcase/README.zh-CN.md#drama)，可以[把计划和成片剪点对起来](../showcase/cuts.zh-CN.md)。

| Source | English | 中文 |
| --- | --- | --- |
| S1 | The dryer stops. Nell lifts a single red mitten from the laundry basket. | 烘干机停了。小宁从衣篮里拎出一只红手套。 |
| S2 | Ivo calls from behind the curtain, “Found it?” | 帘子后面，阿禾问，「找到了吗？」 |
| S3 | Nell turns the mitten inside out. A paper star falls onto the counter. | 小宁把手套翻过来。一颗纸星星掉在柜台上。 |

## Four shots, one reveal · 四镜交代一次发现

| Shot | Seconds | Frames at 24 fps | What to check · 验收 |
| --- | ---: | --- | --- |
| A | 0–2 | [0, 48) | The dryer stops. No star yet. 烘干机停下，星星还没出现。 |
| B | 2–5 | [48, 120) | Nell lifts one mitten. Ivo speaks offscreen. 小宁拿起一只手套，阿禾在画外说话。 |
| C | 5–8 | [120, 192) | The same hand turns the mitten inside out. 同一只手翻出手套内里。 |
| D | 8–12 | [192, 288) | The star lands. Hold long enough to recognize it. 星星落下，留出看清它的时间。 |

Frame numbers start at zero. The end of each range is the first excluded frame. The cut from B to C falls between frames 119 and 120. Only Ivo speaks. A person heard in the scene can be absent from the picture.

帧号从 0 起，区间左含右不含。B 到 C 的切点在第 119 帧和第 120 帧之间。说话的只有阿禾，画面里可以没有他。

## Change one decision · 只改一个决定

- **Cut.** Move the boundary between B and C by two frames. Keep A and D intact. Review the new B and C, then reconfirm the seam and any timing that depends on it.
- **Dialogue.** Try “Did you find my little paper star?” Check whether saying the name early spoils the reveal. Read the line aloud before fixing its length.
- **Restaging.** Keep only the order “search, turn, reveal”. In a new scene, a florist opens a folded leaf and a drop of rain rolls onto a receipt. Record the new action and assets separately.

改切点时把 B 和 C 的交界后移两帧。A、D 的边界不变，复核 B、C 的动作和依赖它们的时序。把台词换成「找到我的纸星星了吗」再读一遍，听听谜底是否说早了。若只借动作节奏，另写一场花店戏，翻开卷叶，一滴雨水落在收据上。新动作和素材另列。

[Breakdown / 拉片](../../guides/breakdown.md) · [Adaptation / 改编](../../guides/adapt.md) · [Storyboard / 分镜](../../guides/storyboard.md) · [Restaging / 复刻](../../guides/remake.md)

## Build the working files

From the repository root use Python 3.10+ and a new output folder. No model or account is needed.

```sh
python3 -ISB examples/mitten/build.py --out work/star
```

- Compare the three source paragraphs in `scene.txt` with `02-script/mapping.csv`. Check that the question is still there and the star has not been named early.
- Open `03-board/index.html`. The shot list, asset requirements and joins are in the same folder. Read `line-spans.csv`. Ivo’s offscreen line is planned for frames [60,96). Nell is visible and silent. This 36-frame reading is a draft.
- For a second pass, copy [shots.csv](shots.csv) to `work/moved.csv`. Move B’s `end_exclusive` and C’s `start_frame` from 120 to 122 together. Keep D at 192. Run `python3 -ISB examples/mitten/build.py --sheet work/moved.csv --out work/star-v2`. Check both joins and the shortened C shot.

[Edit this action plan](../../workflows/05-adapt.md) · [Check every panel](../../workflows/06-storyboard.md) · [What we learned in longer projects](../../research/drama.md) · [Start a MiniH3 outline](../../guides/workflow.md#text)

## 中文

仓库根目录，Python 3.10 以上版本，用新的输出目录。无需模型与账号。

```sh
python3 -ISB examples/mitten/build.py --language zh --out work/star-zh
```

- 对照 `scene.txt` 三段原文和 `02-script/mapping.csv`。问句要留下，纸星星不能提前说破。
- 打开 `03-board/index.html`，同目录有镜表、素材清单和接点。查 `line-spans.csv`，阿禾画外台词是 [60,96)，小宁出镜但不开口。这 36 帧是编排意图，实读还要另测。
- 复制 [shots.csv](shots.csv) 为 `work/moved.csv`。把 B 的 `end_exclusive` 和 C 的 `start_frame` 从 120 一起改到 122，D 仍从 192 开始。运行 `python3 -ISB examples/mitten/build.py --language zh --sheet work/moved.csv --out work/star-v2-zh`。看两个接点，核缩短的 C 镜。

[调整动作](../../workflows/05-adapt.md#中文) · [逐格核验](../../workflows/06-storyboard.md#中文) · [整集遇到的问题](../../research/drama.md#中文) · [用 MiniH3 试大纲](../../guides/workflow.md#text)
