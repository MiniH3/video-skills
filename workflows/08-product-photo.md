# 08 · Make the label readable

[中文](#中文) · [Edit the timing sheet](sheets/08.csv) · [Compare the two attempts](../examples/field-test/README.md) · [Use your own photo in MiniH3](../guides/product-shot.md)

**[Related shoot · Can you read the label?](../examples/make.md#label)** · **[实拍参考 · 标签还能读吗？](../examples/make.zh-CN.md#label)** · $0.060 for this optional generation only. 只计链接里的新拍内容，已有片子可直接做下方练习。

**Delivery plan for a real take · 5 s · 24 fps**

Decide the rejection criteria while looking at the photo. For our lamp we needed an orange shell, five characters and a slider at the right. Request a small camera move, keep the product still and leave enough room for the handle.

| Frame, inclusive | Action | What to check |
| --- | --- | --- |
| A · 0–71 | Move closer to the front of the lamp | Keep the handle, base and switch in frame throughout. |
| B · 72–95 | Ease into the final view | Track label and switch, not only the center of the picture. |
| C · 96–119 | Hold the product for a second | Inspect letters, shell color and music. Check any frames after 119. |

Compare the two recorded attempts before making your own. The retry fixed enough of the color for us to keep the picture. Both originals had unwanted music. Use the timing check with the supplied retry to see the four extra frames. It should return a mismatch on this 120-frame delivery plan.

From the [repository root](../examples/README.md#local) with Python 3.10+, FFmpeg and ffprobe. Use new output folders. These commands run locally without an account.

```sh
python3 -ISB workflows/timeline.py --task 08 --out work/review-08
python3 -ISB workflows/timeline.py --task 08 --media examples/field-test/lantern-retry.mp4 --out work/compare-08
```

Open `work/review-08/index.html`. [Change the timing](README.md#edit) or [compare projects](../research/selection.md#task-08). The second command reports +4 and exits 1. The report is still saved.

## 中文

**08 · 一张商品图，型号要读得清**　实片交付练习 · 5 s · 24 fps

[改时间表](sheets/08.csv) · [看两次实片](../examples/field-test/README.zh-CN.md) · [用自己的商品图生成一镜](../guides/product-shot.md#中文)

看原图时就定好退回条件。我们要橙色外壳、五个型号字符、滑块靠右。要求相机小幅推近，商品本身静止，提手周围留余量。

| 帧号，含首尾 | 动作 | 核对 |
| --- | --- | --- |
| A · 0–71 | 从灯的正面缓慢推近 | 手柄、底座、开关全程完整。 |
| B · 72–95 | 逐渐停到最终景别 | 同时跟踪型号和开关，不只看画面中心。 |
| C · 96–119 | 商品停稳一秒 | 核字形、外壳颜色和音乐，再查 119 帧之后的尾部。 |

先对照两条真实试片。第二次颜色达到本例要求，画面可留，两次原片却都有多余配乐。拿第二条试片对照这张 120 帧交付表，应报告多出四帧。

在[仓库根目录](../examples/README.md#local-zh)用 Python 3.10 以上版本，备好 FFmpeg 和 ffprobe。输出到新目录，本地运行，无需账号。

```sh
python3 -ISB workflows/timeline.py --task 08 --language zh --out work/zh-review-08
python3 -ISB workflows/timeline.py --task 08 --media examples/field-test/lantern-retry.mp4 --language zh --out work/zh-compare-08
```

打开 `work/zh-review-08/index.html`。[改成自己的时间](README.md#edit-zh)或[比较项目](../research/selection.md#task-08)。第二条命令会报告 +4 并以状态 1 结束，报告会保留。

---

[All tasks / 全部任务](README.md) · [Brief / 需求](../catalog/tasks.md#task-08) · MiniH3 [Get started](../START.md#account) · [开通](../START.zh-CN.md#account) · [API](../guides/api.md) · [Updates / 更新](../guides/updates.md)
