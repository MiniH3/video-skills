# 01 · Fix the hand at a cut

[中文](#中文) · [Edit the timing sheet](sheets/01.csv) · [Replay a seam test](../examples/one-shot/README.md) · [Plan a replacement](../guides/retake.md)

**[Related shoot · Replace one shot](../examples/make.md#retake)** · **[实拍参考 · 只补中间一镜](../examples/make.zh-CN.md#retake)** · $0.075 for this optional generation only. 只计链接里的新拍内容，已有片子可直接做下方练习。

**Worked plan · 3 s · 24 fps**

Bring the original cut and an authorized replacement. A hand changes sides for a second, but the look before it and the voice after it are good. Write down the first bad frame and the first good one after it. These two boundaries protect the rest of the film.

| Frame, inclusive | Action | What to check |
| --- | --- | --- |
| A · 0–23 | She sets the sealed letter down | The red seal is up. Her left hand leaves the frame. |
| B · 24–47 | A right hand turns the letter | Cut in on contact. Do not move the cup behind it. |
| C · 48–71 | She reads the address | Return to the original at frame 48 with the same eyeline. |

In this edit the pickup has a 12-frame handle. Use its frames 12–35 in the middle slot. Watch 23→24 for the seal orientation and 47→48 for the eyeline. If the hand still jumps, change the candidate in-point before ordering another take. Keep the original sound on an independent track.

From the [repository root](../examples/README.md#local) with Python 3.10+, FFmpeg and ffprobe. Use new output folders. These commands run locally without an account.

```sh
python3 -ISB workflows/timeline.py --task 01 --out work/review-01
python3 -ISB examples/one-shot/verify.py
```

Open `work/review-01/index.html`. [Change the timing](README.md#edit) or [compare projects](../research/selection.md#task-01).

## 中文

**01 · 只修穿帮的那只手**　剪辑练习 · 3 s · 24 fps

[改时间表](sheets/01.csv) · [复现接缝检查](../examples/one-shot/README.md) · [规划补拍](../guides/retake.md)

拿原剪辑和已授权的替换片。中间一秒手换边了，前面的眼神和后面的声音却都好。先写下第一帧错误和恢复正确的第一帧，用这两个点保护其他部分。

| 帧号，含首尾 | 动作 | 核对 |
| --- | --- | --- |
| A · 0–23 | 她把封好的信放下 | 红色封蜡朝上，左手退出画面。 |
| B · 24–47 | 右手把信转过来 | 接触时切入，信后面的杯子不动。 |
| C · 48–71 | 她看向收件人 | 第 48 帧接回原镜，视线一致。 |

补拍片前面有 12 帧余量，只用第 12 至 35 帧。看 23→24 的封蜡朝向和 47→48 的视线。手还跳就先挪替换片入点。原声独立保留。

在[仓库根目录](../examples/README.md#local-zh)用 Python 3.10 以上版本，备好 FFmpeg 和 ffprobe。输出到新目录，本地运行，无需账号。

```sh
python3 -ISB workflows/timeline.py --task 01 --language zh --out work/zh-review-01
python3 -ISB examples/one-shot/verify.py
```

打开 `work/zh-review-01/index.html`。[改成自己的时间](README.md#edit-zh)或[比较项目](../research/selection.md#task-01)。

---

[All tasks / 全部任务](README.md) · [Brief / 需求](../catalog/tasks.md#task-01) · MiniH3 [Get started](../START.md#account) · [开通](../START.zh-CN.md#account) · [API](../guides/api.md) · [Updates / 更新](../guides/updates.md)
