# 运行结果

独立环境验收通过。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：通过。

- 状态：`verified`
- 环境：`ready`
- 测试：`passed`
- 独立验收通过：`true`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=61, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=581, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 通过 (passed) | collected=581, passed=581, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因


评测阶段：`independent_replay`

- Inventory, import screening, collection and executed tests passed.

资源清理警告：
- checkpoint-cleanup-checkpoint-2976b76e236c: Error response from daemon: No such image: repo-env-agent:checkpoint-2976b76e236c

- checkpoint-cleanup-checkpoint-2e92f59c54d5: Error response from daemon: No such image: repo-env-agent:checkpoint-2e92f59c54d5

- checkpoint-cleanup-checkpoint-506943e6928c: Error response from daemon: No such image: repo-env-agent:checkpoint-506943e6928c

- checkpoint-cleanup-checkpoint-61ac307accdd: Error response from daemon: No such image: repo-env-agent:checkpoint-61ac307accdd

- checkpoint-cleanup-checkpoint-6f7dfb18ef46: Error response from daemon: No such image: repo-env-agent:checkpoint-6f7dfb18ef46

- checkpoint-cleanup-checkpoint-7b52f4b24e4b: Error response from daemon: No such image: repo-env-agent:checkpoint-7b52f4b24e4b

- checkpoint-cleanup-checkpoint-aea94e85e0a1: Error response from daemon: No such image: repo-env-agent:checkpoint-aea94e85e0a1

- checkpoint-cleanup-checkpoint-d42a313538de: Error response from daemon: No such image: repo-env-agent:checkpoint-d42a313538de

- checkpoint-cleanup-checkpoint-000f8ff4e7ae: Error response from daemon: No such image: repo-env-agent:checkpoint-000f8ff4e7ae

- checkpoint-cleanup-checkpoint-2c740375cdf8: Error response from daemon: No such image: repo-env-agent:checkpoint-2c740375cdf8

- checkpoint-cleanup-checkpoint-2ed5833bf2ef: Error response from daemon: No such image: repo-env-agent:checkpoint-2ed5833bf2ef

- checkpoint-cleanup-checkpoint-42d8a0990278: Error response from daemon: No such image: repo-env-agent:checkpoint-42d8a0990278

- checkpoint-cleanup-checkpoint-5d30f545f564: Error response from daemon: No such image: repo-env-agent:checkpoint-5d30f545f564

- checkpoint-cleanup-checkpoint-5ef3038ca1f6: Error response from daemon: No such image: repo-env-agent:checkpoint-5ef3038ca1f6

- checkpoint-cleanup-checkpoint-72d2ec4c86b7: Error response from daemon: No such image: repo-env-agent:checkpoint-72d2ec4c86b7

- checkpoint-cleanup-checkpoint-7579baa7ff55: Error response from daemon: No such image: repo-env-agent:checkpoint-7579baa7ff55

- checkpoint-cleanup-checkpoint-909b7ff6e1b9: Error response from daemon: No such image: repo-env-agent:checkpoint-909b7ff6e1b9

- checkpoint-cleanup-checkpoint-a2de34a79ed6: Error response from daemon: No such image: repo-env-agent:checkpoint-a2de34a79ed6

- checkpoint-cleanup-checkpoint-a5b45daafbc2: Error response from daemon: No such image: repo-env-agent:checkpoint-a5b45daafbc2

- checkpoint-cleanup-checkpoint-a8d80f8816e7: Error response from daemon: No such image: repo-env-agent:checkpoint-a8d80f8816e7

- checkpoint-cleanup-checkpoint-a90d28f4d5e7: Error response from daemon: No such image: repo-env-agent:checkpoint-a90d28f4d5e7

- checkpoint-cleanup-checkpoint-b79176dcea4e: Error response from daemon: No such image: repo-env-agent:checkpoint-b79176dcea4e

- checkpoint-cleanup-checkpoint-da6f211149d9: Error response from daemon: No such image: repo-env-agent:checkpoint-da6f211149d9

- checkpoint-cleanup-checkpoint-e1ccda756045: Error response from daemon: No such image: repo-env-agent:checkpoint-e1ccda756045

- checkpoint-cleanup-checkpoint-e60b43b35d63: Error response from daemon: No such image: repo-env-agent:checkpoint-e60b43b35d63

- image-cleanup-candidate-3bff6492ffc9: Error response from daemon: No such image: repo-env-agent:candidate-3bff6492ffc9


双层修复消融已开启。已用 0/10 轮，其中 0 次回复未通过检查。本次构建执行了 0 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 evaluation/logs/validation.json。
