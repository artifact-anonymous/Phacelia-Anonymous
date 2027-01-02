# 运行结果

独立环境验收通过。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：通过。

- 状态：`verified`
- 环境：`ready`
- 测试：`passed`
- 独立验收通过：`true`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=35, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=27, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 通过 (passed) | collected=27, passed=27, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因


评测阶段：`independent_replay`

- Inventory, import screening, collection and executed tests passed.

资源清理警告：
- checkpoint-cleanup-checkpoint-3f0f581cbbd5: Error response from daemon: No such image: repo-env-agent:checkpoint-3f0f581cbbd5

- checkpoint-cleanup-checkpoint-442baa91ebfa: Error response from daemon: No such image: repo-env-agent:checkpoint-442baa91ebfa

- checkpoint-cleanup-checkpoint-559a8e2174e2: Error response from daemon: No such image: repo-env-agent:checkpoint-559a8e2174e2

- checkpoint-cleanup-checkpoint-a29354404f26: Error response from daemon: No such image: repo-env-agent:checkpoint-a29354404f26

- checkpoint-cleanup-checkpoint-c3bb16e9d09a: Error response from daemon: No such image: repo-env-agent:checkpoint-c3bb16e9d09a

- checkpoint-cleanup-checkpoint-57d0b7acbfb9: Error response from daemon: No such image: repo-env-agent:checkpoint-57d0b7acbfb9

- checkpoint-cleanup-checkpoint-7e46d5cf4adc: Error response from daemon: No such image: repo-env-agent:checkpoint-7e46d5cf4adc

- checkpoint-cleanup-checkpoint-813abb2b3efa: Error response from daemon: No such image: repo-env-agent:checkpoint-813abb2b3efa

- checkpoint-cleanup-checkpoint-a1375b6c36ca: Error response from daemon: No such image: repo-env-agent:checkpoint-a1375b6c36ca

- checkpoint-cleanup-checkpoint-cab544d3f982: Error response from daemon: No such image: repo-env-agent:checkpoint-cab544d3f982

- checkpoint-cleanup-checkpoint-de5e8a00d1a0: Error response from daemon: No such image: repo-env-agent:checkpoint-de5e8a00d1a0

- checkpoint-cleanup-checkpoint-df8a0fdfbae1: Error response from daemon: No such image: repo-env-agent:checkpoint-df8a0fdfbae1

- image-cleanup-candidate-a178b3eff6a1: Error response from daemon: No such image: repo-env-agent:candidate-a178b3eff6a1

- image-cleanup-candidate-d98dca818e5c: Error response from daemon: No such image: repo-env-agent:candidate-d98dca818e5c

- image-cleanup-candidate-9e32b6f79012: Error response from daemon: No such image: repo-env-agent:candidate-9e32b6f79012


双层修复消融已开启。已用 2/10 轮，其中 0 次回复未通过检查。本次构建执行了 2 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 evaluation/logs/validation.json。
