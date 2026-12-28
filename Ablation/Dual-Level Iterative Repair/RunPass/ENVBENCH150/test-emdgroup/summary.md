# 运行结果

独立环境验收通过。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：通过。

- 状态：`verified`
- 环境：`ready`
- 测试：`passed`
- 独立验收通过：`true`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=162, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=1346, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 通过 (passed) | collected=1346, passed=1346, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因


评测阶段：`independent_replay`

- Inventory, import screening, collection and executed tests passed.

资源清理警告：
- checkpoint-cleanup-checkpoint-38f7794081f1: Error response from daemon: No such image: repo-env-agent:checkpoint-38f7794081f1

- checkpoint-cleanup-checkpoint-a1780740b767: Error response from daemon: No such image: repo-env-agent:checkpoint-a1780740b767

- checkpoint-cleanup-checkpoint-ae384536c4ba: Error response from daemon: No such image: repo-env-agent:checkpoint-ae384536c4ba

- checkpoint-cleanup-checkpoint-bcd5fd7c1773: Error response from daemon: No such image: repo-env-agent:checkpoint-bcd5fd7c1773

- image-cleanup-candidate-3d3a2e614ef9: Error response from daemon: No such image: repo-env-agent:candidate-3d3a2e614ef9


双层修复消融已开启。已用 1/10 轮，其中 0 次回复未通过检查。本次构建执行了 1 个修复方案。
每轮只请求一次修复回复。无效和重复方案占用轮数，冻结复验沿用剩余额度。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 evaluation/logs/validation.json。
