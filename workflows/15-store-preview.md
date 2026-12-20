# 15 · Cut a store preview from device capture

[中文](#中文) · [Edit the timing sheet](sheets/15.csv) · [Audit the actual click](../guides/launch.md) · [Prepare captions](../guides/finish.md#captions)

**Worked plan · 20 s · 24 fps**

Use a real device and fictitious receipts. In the first ten seconds the viewer should see the receipt categorized and saved. Reopen the row at the end so the recorded total can be checked. Export and review a separate version per destination. This example lasts 20 seconds.

| Frame, inclusive | Action | What to check |
| --- | --- | --- |
| A · 0–95 | Choose a demo receipt | Use fictional data and keep all account details off screen. |
| B · 96–239 | Assign a category and confirm | Show the actual button and resulting category in the app. |
| C · 240–383 | Review the monthly total | Recalculate the amount from the sample entries. |
| D · 384–479 | Open the saved item again | Check legibility with sound muted. Verify each store's latest spec. |

[Apple’s app preview guidance](https://developer.apple.com/app-store/app-previews/) calls for device capture, up to 30 seconds. Check it on mute. For [Google Play](https://support.google.com/googleplay/android-developer/answer/9866151?hl=en), prepare a public or unlisted YouTube video without ads or age restrictions. Use its individual URL without a start time. Recheck store rules before uploading.

From the [repository root](../examples/README.md#local) with Python 3.10+. Use new output folders. These commands run locally without an account.

```sh
python3 -ISB workflows/timeline.py --task 15 --out work/review-15
```

Open `work/review-15/index.html`. [Change the timing](README.md#edit) or [compare projects](../research/selection.md#task-15).

## 中文

**15 · 用真机素材剪商店预览**　剪辑练习 · 20 s · 24 fps

[改时间表](sheets/15.csv) · [核真实点击](../guides/launch.md) · [制作字幕](../guides/finish.md#captions)

用真机和虚构票据录制。前十秒看得见选收据、分类并保存。结尾重开记录，用明细复算总额。按商店分别导出检查。这里的样例是 20 秒。

| 帧号，含首尾 | 动作 | 核对 |
| --- | --- | --- |
| A · 0–95 | 选择一张演示收据 | 使用虚构数据，避开账户信息。 |
| B · 96–239 | 选择类别并确认 | 拍清应用内真实按钮和分类结果。 |
| C · 240–383 | 查看当月合计 | 按演示明细重新加总。 |
| D · 384–479 | 重新打开已经保存的项目 | 静音看可读性，分商店核最新规格。 |

[Apple 预览指引](https://developer.apple.com/app-store/app-previews/)要求使用设备录屏，最长 30 秒，先静音看一遍。[Google Play](https://support.google.com/googleplay/android-developer/answer/9866151?hl=en) 需要可公开播放或不公开列出的单条 YouTube 链接，关广告、无年龄限制、去掉起播时间。上传前重核对应商店现行要求。

在[仓库根目录](../examples/README.md#local-zh)用 Python 3.10 以上版本。输出到新目录，本地运行，无需账号。

```sh
python3 -ISB workflows/timeline.py --task 15 --language zh --out work/zh-review-15
```

打开 `work/zh-review-15/index.html`。[改成自己的时间](README.md#edit-zh)或[比较项目](../research/selection.md#task-15)。

---

[All tasks / 全部任务](README.md) · [Brief / 需求](../catalog/tasks.md#task-15) · MiniH3 [Get started](../START.md#account) · [开通](../START.zh-CN.md#account) · [API](../guides/api.md) · [Updates / 更新](../guides/updates.md)
