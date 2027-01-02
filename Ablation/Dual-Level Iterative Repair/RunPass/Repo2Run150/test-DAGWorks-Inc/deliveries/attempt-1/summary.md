# 运行结果

候选环境检查通过，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：通过。

- 状态：`candidate_ready`
- 环境：`ready`
- 测试：`passed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=64, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=378, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 通过 (passed) | collected=378, passed=378, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 候选基线验证

以下是冻结前保存的候选基线结果；当前冻结重建与独立验收仍以各自实际执行结果为准。

计划 SHA256：`613f6a812204051c509012af82141ca9c524b1a059d019630b96e0d95f2a9934`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | passed | scanned_files=64, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | passed | collected=378, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | passed | collected=378, passed=378, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因


评测阶段：`candidate`

- Inventory, import screening, collection and executed tests passed.

停止原因：Candidate checks passed.

双层修复消融已开启。已用 1/10 轮，其中 0 次回复未通过检查。本次构建执行了 0 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Run `repo-env-agent evaluate <builder-output> --output <evaluation-output>` for independent clean replay.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
