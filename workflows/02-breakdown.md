# 02 · Find the end of the push

[中文](#中文) · [Edit the timing sheet](sheets/02.csv) · [Inspect the real source](../examples/field-test/README.md) · [Analyze a local file](../guides/workflow.md#local)

**[Related shoot · Time a wardrobe change](../examples/make.md#outfit)** · **[实拍参考 · 两档换装，找剪点](../examples/make.zh-CN.md#outfit)** · $0.162 for this optional generation only. 只计链接里的新拍内容，已有片子可直接做下方练习。

**Recorded take, human annotations · 124 f · 24 fps**

Use the supplied silent lantern take. The label stops growing around frame 72. That is a change in motion within one shot. The rows below mark phases of the move and the extra tail. The cut list for editorial purposes still contains one shot.

| Frame, inclusive | Action | What to check |
| --- | --- | --- |
| A · 0–71 | The camera pushes in on the label | Compare two landmarks. Is the housing actually changing shape? |
| B · 72–119 | The camera settles | Check frame 71 against 72. Keep this as one shot. |
| C · 120–123 | Four extra frames remain | Preserve the full source before deciding whether to trim. |

Run the trace to separate the measured motion from an interpretation of what the lamp does. Open the checked CSV. Check that the sound field discloses removal. If the source was changed, recheck it and discard annotations tied to the previous file.

From the [repository root](../examples/README.md#local) with Python 3.10+, FFmpeg and ffprobe. Use new output folders. These commands run locally without an account.

```sh
python3 -ISB workflows/timeline.py --task 02 --media examples/field-test/lantern-retry.mp4 --out work/review-02
python3 -ISB examples/field-test/trace.py --out work/lamp-notes
```

Open `work/review-02/index.html`. [Change the timing](README.md#edit) or [compare projects](../research/selection.md#task-02). The second command writes the checked shot list under `02-checked`. Use the one-shot list for restaging.

## 中文

**02 · 推近结束不等于切镜**　实片人工拉片 · 124 f · 24 fps

[改时间表](sheets/02.csv) · [看原始试片](../examples/field-test/README.zh-CN.md) · [上传授权视频拉片](../guides/workflow.md#local)

用随附的去声露营灯试片。铭牌约在第 72 帧停止变大，这是同一镜中的运动变化。下表标出运动阶段和多出的尾部。给剪辑的镜表仍应只有一镜。

| 帧号，含首尾 | 动作 | 核对 |
| --- | --- | --- |
| A · 0–71 | 镜头缓慢推近铭牌 | 对照两个部位，检查灯体是否真在变形。 |
| B · 72–119 | 画面趋稳 | 对照 71 和 72 帧，仍是一镜。 |
| C · 120–123 | 还有四帧尾部 | 先保留完整源片，再决定交片时是否剪掉。 |

运行拉片练习，读已核的 CSV，分开实测运动和对灯具功能的推断。声音一栏应注明去声。若换了原文件，应重看并撤掉绑定旧版本的批注。

在[仓库根目录](../examples/README.md#local-zh)用 Python 3.10 以上版本，备好 FFmpeg 和 ffprobe。输出到新目录，本地运行，无需账号。

```sh
python3 -ISB workflows/timeline.py --task 02 --media examples/field-test/lantern-retry.mp4 --language zh --out work/zh-review-02
python3 -ISB examples/field-test/trace.py --language zh --out work/zh-lamp-notes
```

打开 `work/zh-review-02/index.html`。[改成自己的时间](README.md#edit-zh)或[比较项目](../research/selection.md#task-02)。第二条命令把复核镜表写入 `02-checked`。复刻时使用这份单镜表。

---

[All tasks / 全部任务](README.md) · [Brief / 需求](../catalog/tasks.md#task-02) · MiniH3 [Get started](../START.md#account) · [开通](../START.zh-CN.md#account) · [API](../guides/api.md) · [Updates / 更新](../guides/updates.md)
