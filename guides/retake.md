# Replace one shot · 短剧只换一镜

[Home](../README.md) · [中文首页](../README.zh-CN.md) · [Drama projects](../catalog/drama.md)

A cup is in the actor's left hand, switches hands in the middle shot and returns to the left. You want to preserve the approved cut on either side.

1. Mark the exact in and out points. Record which audio and subtitle tracks stay fixed. Look for a usable alternate take before generating anything.
2. If you are working in [drama-skills](https://github.com/zenstory-ai/drama-skills/blob/main/skills/short-drama-produce/SKILL.md), review the selected shot and references before running it. Confirm the actual duration, service and charge. The requested duration can exceed the time used in the edit.
3. Keep the old version. Play all three shots together and check both joins for hand position, eye line, sound and timing. Then decide whether to use the replacement.

An interrupted job can be different from a failed job. The project's [adapter contract](https://github.com/zenstory-ai/drama-skills/blob/main/skills/short-drama-produce/references/adapter-contract.md) separates retrieving a previous result from making a new request. Check the selected service's recovery behavior before retrying.

## 先看有没有可用备选

人物一直左手拿杯，中景却换到右手。标出中镜入点、出点，保留两侧画面和原声。确需补拍时，先核对素材、请求时长和费用。断线后先查原任务。交付时三镜连放，检查动作、视线、字幕和两处接点。

[Run the one-frame test · 复现一帧越界](../examples/one-shot/README.md) · [Build a shot list](breakdown.md)
