# 运行结果

独立环境验收通过。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：通过。

- 状态：`verified`
- 环境：`ready`
- 测试：`passed`
- 独立验收通过：`true`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=5, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=2, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 通过 (passed) | collected=2, passed=2, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因


评测阶段：`independent_replay`

- Inventory, import screening, collection and executed tests passed.

资源清理警告：
- checkpoint-cleanup-checkpoint-033384f90dd6: Error response from daemon: No such image: repo-env-agent:checkpoint-033384f90dd6

- checkpoint-cleanup-checkpoint-9bade9f6c579: Error response from daemon: No such image: repo-env-agent:checkpoint-9bade9f6c579

- checkpoint-cleanup-checkpoint-9bd3b47043e8: Error response from daemon: No such image: repo-env-agent:checkpoint-9bd3b47043e8

- checkpoint-cleanup-checkpoint-ee22bcbbf2e7: Error response from daemon: No such image: repo-env-agent:checkpoint-ee22bcbbf2e7

- checkpoint-cleanup-checkpoint-06cafdf4967c: Error response from daemon: No such image: repo-env-agent:checkpoint-06cafdf4967c

- checkpoint-cleanup-checkpoint-20249976e6e1: Error response from daemon: No such image: repo-env-agent:checkpoint-20249976e6e1

- checkpoint-cleanup-checkpoint-3fa51868170f: Error response from daemon: No such image: repo-env-agent:checkpoint-3fa51868170f

- checkpoint-cleanup-checkpoint-6ed4a5d7df1d: Error response from daemon: No such image: repo-env-agent:checkpoint-6ed4a5d7df1d

- checkpoint-cleanup-checkpoint-71570ffe893c: Error response from daemon: No such image: repo-env-agent:checkpoint-71570ffe893c

- checkpoint-cleanup-checkpoint-784604196f16: Error response from daemon: No such image: repo-env-agent:checkpoint-784604196f16

- checkpoint-cleanup-checkpoint-f2dae3da8402: Error response from daemon: No such image: repo-env-agent:checkpoint-f2dae3da8402


双层修复消融已开启。已用 0/10 轮，其中 0 次回复未通过检查。本次构建执行了 0 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 evaluation/logs/validation.json。
