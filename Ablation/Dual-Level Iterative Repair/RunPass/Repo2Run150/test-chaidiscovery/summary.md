# 运行结果

独立环境验收通过。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：通过。

- 状态：`verified`
- 环境：`ready`
- 测试：`passed`
- 独立验收通过：`true`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=100, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=20, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 通过 (passed) | collected=20, passed=20, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因


评测阶段：`independent_replay`

- Inventory, import screening, collection and executed tests passed.

资源清理警告：
- checkpoint-cleanup-checkpoint-6a816c68b146: Error response from daemon: No such image: repo-env-agent:checkpoint-6a816c68b146

- checkpoint-cleanup-checkpoint-89a774dc9225: Error response from daemon: No such image: repo-env-agent:checkpoint-89a774dc9225

- checkpoint-cleanup-checkpoint-a9d7d50a1216: Error response from daemon: No such image: repo-env-agent:checkpoint-a9d7d50a1216

- checkpoint-cleanup-checkpoint-b17f708f5824: Error response from daemon: No such image: repo-env-agent:checkpoint-b17f708f5824


双层修复消融已开启。已用 0/10 轮，其中 0 次回复未通过检查。本次构建执行了 0 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 evaluation/logs/validation.json。
