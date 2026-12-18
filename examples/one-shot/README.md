# Can you spot the extra frame? · 多改了一帧

[中文首页](../../README.zh-CN.md) · [English home](../../README.md) · [短剧换镜](../../guides/retake.md)

Replace frames 24–47 of a 72-frame test clip at 24 fps. Compare the decoded video frame by frame and verify the PCM audio. The second edit intentionally starts one frame late. No network, user footage or model calls are needed.

![The expected and shifted cuts](cuts-en.svg)

## Try it locally

From this folder run `python3 verify.py` with Python 3.9+ and FFmpeg with lavfi, FFV1 and framemd5 support. The script creates temporary synthetic media and removes it when it exits.

- **ACCEPT** changes only frames 24–47. All 48 frames outside the interval remain identical.
- **REJECT** intentionally changes frames 25–48, leaving frame 24 untouched and overwriting frame 48. The mono audio still matches in both edits.

The check is specific to these lossless fixtures. Lossy encoding can change pixels outside an edit. It does not test story continuity, model quality or audio synchronization on arbitrary footage. Tested with Python 3.12.16 and FFmpeg 6.0 on 18 December 2026.

![换镜前后对照](cuts-zh.svg)

## 自己试一次

准备 Python 3.9+ 和带 lavfi、FFV1、framemd5 的 FFmpeg。查看 [verify.py](verify.py) 后，在它所在的目录运行下方命令。脚本只处理临时生成的测试图和单声道测试音，退出后清理临时文件。

```sh
python3 verify.py
```

| 零起点帧号 | 正常版 | 故意晚一帧 |
| --- | --- | --- |
| 实际改动 | 24–47 | 25–48 |
| 应改却漏掉 | 无 | 24 |
| 额外改动 | 无 | 48 |
| 区间外画面保留 | 48/48 | 47/48 |
| 144,000 个音频采样 | 相同 | 相同 |
| 结论 | 通过 | 拒绝 |

2026-12-18，Python 3.12.16、FFmpeg 6.0 本地实测。脚本同时检查帧数、解码帧对比和音频内容。负例被识别才算演练通过。

**适用范围**　这里用无损测试图替换整段中间画面。实际有损导出可能改变目标区间外的像素，需另看剪辑来源、时间戳和接点。这个例子没有检验人物动作、字幕、生成效果、模型收费或第三方兼容性。
