# 04 · Cover a gap without losing the explanation

[中文](#中文) · [Edit the timing sheet](sheets/04.csv) · [Protect the voice](../guides/finish.md#voice) · [Check both joins](../tools/README.md#edit)

**Worked plan · 6 s · 24 fps**

The sentence crosses the picture cut. First mark the two moments when the notches enter and leave the conversation. The viewer needs the alignment detail during those two seconds. Keep the host's complete audio.

| Frame, inclusive | Action | What to check |
| --- | --- | --- |
| A · 0–35 | The host says to align the notches | Keep the beginning of the line on camera. |
| B · 36–83 | Show two notches lining up | Use source frames 96–143, mute insert sound and preserve the host track. |
| C · 84–143 | Return for the next instruction | Resume on frame 84 without jumping a word or changing room tone. |

Take only the insert picture. Mute its mic, match the direction of the hands and return to the speaker on the next instruction. A hand that pushes the parts in the opposite direction changes the lesson. Ask for another view if the join hides the actual contact.

From the [repository root](../examples/README.md#local) with Python 3.10+. Use new output folders. These commands run locally without an account.

```sh
python3 -ISB workflows/timeline.py --task 04 --out work/review-04
```

Open `work/review-04/index.html`. [Change the timing](README.md#edit) or [compare projects](../research/selection.md#task-04).

## 中文

**04 · 口播空档补画面，原声不断**　剪辑练习 · 6 s · 24 fps

[改时间表](sheets/04.csv) · [保留原录音](../guides/finish.md#voice) · [检查两处接点](../tools/README.md#edit)

这一句横跨画面剪点。先听口播，从提到缺口到下一句开始标两个点。观众只在中间这两秒需要看清对齐动作。主持人声音完整保留。

| 帧号，含首尾 | 动作 | 核对 |
| --- | --- | --- |
| A · 0–35 | 主持人说要把缺口对齐 | 让句子的开头留在出镜画面。 |
| B · 36–83 | 特写两个缺口对齐 | 取原素材 96 至 143 帧，补画面静音，主持人声保留。 |
| C · 84–143 | 切回下一句操作说明 | 第 84 帧接回，不吞字、不换底噪。 |

补镜只取画面，关掉补镜麦克风，核对手的方向。下一句切回本人。若手向相反方向推，教程就教错了。接点遮住实际接触时应补一个看得见的角度。

在[仓库根目录](../examples/README.md#local-zh)用 Python 3.10 以上版本。输出到新目录，本地运行，无需账号。

```sh
python3 -ISB workflows/timeline.py --task 04 --language zh --out work/zh-review-04
```

打开 `work/zh-review-04/index.html`。[改成自己的时间](README.md#edit-zh)或[比较项目](../research/selection.md#task-04)。

---

[All tasks / 全部任务](README.md) · [Brief / 需求](../catalog/tasks.md#task-04) · MiniH3 [Get started](../START.md#account) · [开通](../START.zh-CN.md#account) · [API](../guides/api.md) · [Updates / 更新](../guides/updates.md)
