# Recheck a change · 怎样复验

[Skills / 技能](../skills/README.md) · [Tools / 工具](../tools/README.md) · [Real clips / 实片](../examples/field-test/README.md) · [Contribute / 贡献](../CONTRIBUTING.md)

The [case skill](../skills/minih3-case/SKILL.md) has its own offline checks. `tests/cases.py` blocks the network and tests approvals, rate changes and interrupted receipts. [Live case results](../examples/first-takes/README.md#receipts) are separate.

案例技能的 `tests/cases.py` 断网验证确认金额、变价和原单恢复。[正式 API 实测](../examples/first-takes/README.zh-CN.md#receipts)单独列账。

Run from the [repository root](../examples/README.md#local) with Python 3.10+, FFmpeg and ffprobe on your path. Use a new output directory for each run. No MiniH3 key, upload, generation or third-party service is needed.

从[仓库根目录](../examples/README.md#local-zh)运行。需要 Python 3.10 以上版本，系统路径里有 FFmpeg 和 ffprobe。每次换新输出目录。无需 MiniH3 密钥，不上传，不调用生成或第三方服务。

```sh
python3 -ISB tests/run.py work/checks
python3 -ISB tools/test_h3_cost.py
python3 -ISB tests/cases.py
python3 -ISB examples/field-test/verify.py
python3 -ISB research/choose.py --check
```

Open `work/checks/tests.json` for individual results and environment versions. The isolated command excludes installed Python packages. It skips optional reader checks for `opentimelineio` and `videomd`. If those are already installed in your environment, run `python3 -IB tests/run.py work/with-readers` to include them. A skip is recorded separately. The cost suite here is offline.

在 `work/checks/tests.json` 查看每项结果与版本。隔离运行会跳过依赖 `opentimelineio` 和 `videomd` 的可选读回检查。若当前环境已有这两个包，用 `python3 -IB tests/run.py work/with-readers` 把它们一起跑。跳过的项目单独计数。上面的估价测试离线运行。

| Edit · 改动 | Smallest useful check · 先验哪一组 |
| --- | --- |
| Timing and portable reviewer · 时间表与离线审片 | `python3 -ISB tests/run.py work/timing --group timeline` |
| Local exports and rejection paths · 导出和付费前停止 | `python3 -ISB tests/run.py work/session --group session` |
| One-photo request handling · 单图请求 | `python3 -ISB tests/run.py work/job --group h3_jobs` |
| Output formats · 交接格式 | `python3 -ISB tests/run.py work/files --group exchange` |
| Replacement boundaries · 替换边界 | `python3 -ISB examples/one-shot/verify.py` |

Synthetic clips and deliberate failures are local tests. The [six silent MP4s](../examples/field-test/README.md) are actual generation results with their audio removed. Offline checks can confirm their file properties and arithmetic. They cannot establish current service availability or independently audit the original account.

合成测试片与故意构造的错误只用于本地回归。[六条去声实片](../examples/field-test/README.zh-CN.md)来自实际生成。离线检查能核文件特征和表内算术，无法证明服务当前可用或独立核验原账户。
