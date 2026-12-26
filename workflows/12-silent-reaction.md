# 12 · Lead into a real click

[中文](#中文) · [Edit the timing sheet](sheets/12.csv) · [Plan the glance](../skills/video-storyboard/SKILL.md) · [Review the screen demo](../guides/launch.md)

**[Related shoot · A tiny animal lights up](../examples/make.md#glow)** · **[实拍参考 · 刺猬的背亮起来](../examples/make.zh-CN.md#glow)** · $0.120 for this optional generation only. 只计链接里的新拍内容，已有片子可直接做下方练习。

**Worked plan · 6 s · 24 fps**

Put an original reaction before a real recording. The glance motivates the cut. It must not impersonate a customer or assert a result the app cannot produce. Use a consenting performer and remove any private account details from the capture.

| Frame, inclusive | Action | What to check |
| --- | --- | --- |
| A · 0–35 | A glance toward the screen | Use a cleared performance. Avoid a testimonial implication. |
| B · 36–59 | A cursor stops on the sort button | Show the control before it is pressed. |
| C · 60–143 | One click sorts the dated list | Preserve the click and at least two readable dates. |

Align the glance with the control. Here the pointer waits for one second before the click. Cut the reaction entirely if it delays seeing the feature. Replay on a phone with audio off and check that two dates visibly change order.

From the [repository root](../examples/README.md#local) with Python 3.10+. Use new output folders. These commands run locally without an account.

```sh
python3 -ISB workflows/timeline.py --task 12 --out work/review-12
```

Open `work/review-12/index.html`. [Change the timing](README.md#edit) or [compare projects](../research/selection.md#task-12).

## 中文

**12 · 无声反应接实录点击**　剪辑练习 · 6 s · 24 fps

[改时间表](sheets/12.csv) · [设计眼神动作](../skills/video-storyboard/references/guide.zh.md) · [核对录屏](../guides/launch.md)

用自制反应镜引出真实录屏。眼神给出切入理由，不冒充买家或代替产品效果证明。取得表演授权，录制时使用不含个人信息的环境。

| 帧号，含首尾 | 动作 | 核对 |
| --- | --- | --- |
| A · 0–35 | 看向画外屏幕 | 核表演授权，不暗示真实用户背书。 |
| B · 36–59 | 光标停在排序按钮上 | 点击之前按钮已经清楚可见。 |
| C · 60–143 | 点一次后列表按日期排序 | 保留真实点击，至少两个日期清晰可读。 |

让视线指向即将出现的控件。本例光标等一秒再点击。反应镜拖慢理解时直接去掉。手机静音看，至少能读清两个日期顺序的变化。

在[仓库根目录](../examples/README.md#local-zh)用 Python 3.10 以上版本。输出到新目录，本地运行，无需账号。

```sh
python3 -ISB workflows/timeline.py --task 12 --language zh --out work/zh-review-12
```

打开 `work/zh-review-12/index.html`。[改成自己的时间](README.md#edit-zh)或[比较项目](../research/selection.md#task-12)。

---

[All tasks / 全部任务](README.md) · [Brief / 需求](../catalog/tasks.md#task-12) · MiniH3 [Get started](../START.md#account) · [开通](../START.zh-CN.md#account) · [API](../guides/api.md) · [Updates / 更新](../guides/updates.md)
