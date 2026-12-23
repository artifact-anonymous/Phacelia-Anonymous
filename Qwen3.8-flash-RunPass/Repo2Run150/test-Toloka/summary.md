# 运行结果

独立环境验收通过。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：通过。

- 状态：`verified`
- 环境：`ready`
- 测试：`passed`
- 独立验收通过：`true`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=47, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=39, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 通过 (passed) | collected=39, passed=39, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因


评测阶段：`independent_replay`

- Inventory, import screening, collection and executed tests passed.

资源清理警告：
- checkpoint-cleanup-checkpoint-0adc4a628880: Error response from daemon: No such image: repo-env-agent:checkpoint-0adc4a628880

- checkpoint-cleanup-checkpoint-2c0677f6ecb3: Error response from daemon: No such image: repo-env-agent:checkpoint-2c0677f6ecb3

- checkpoint-cleanup-checkpoint-38f0d03ec86c: Error response from daemon: No such image: repo-env-agent:checkpoint-38f0d03ec86c

- checkpoint-cleanup-checkpoint-8c9996a7b5e9: Error response from daemon: No such image: repo-env-agent:checkpoint-8c9996a7b5e9

- checkpoint-cleanup-checkpoint-a98ba498c8f5: Error response from daemon: No such image: repo-env-agent:checkpoint-a98ba498c8f5

- checkpoint-cleanup-checkpoint-bbe60c06ae12: Error response from daemon: No such image: repo-env-agent:checkpoint-bbe60c06ae12

- checkpoint-cleanup-checkpoint-c5d183a3c09f: Error response from daemon: No such image: repo-env-agent:checkpoint-c5d183a3c09f

- checkpoint-cleanup-checkpoint-da508791603e: Error response from daemon: No such image: repo-env-agent:checkpoint-da508791603e

- checkpoint-cleanup-checkpoint-dcbafda3221e: Error response from daemon: No such image: repo-env-agent:checkpoint-dcbafda3221e

- checkpoint-cleanup-checkpoint-f32bf793d99e: Error response from daemon: No such image: repo-env-agent:checkpoint-f32bf793d99e

- checkpoint-cleanup-checkpoint-f58af809cd51: Error response from daemon: No such image: repo-env-agent:checkpoint-f58af809cd51

- checkpoint-cleanup-checkpoint-f63e5d184d05: Error response from daemon: No such image: repo-env-agent:checkpoint-f63e5d184d05


LLM 修复活动：局部提案请求 9 次，契约拒绝 7 次，实际执行修复 1 轮，外层重规划请求 2 次、选中新策略 2 次，重复或不可执行提案 1 次，前置步骤解析 0 次，制品搜索 0 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：3/5；实际候选执行：4 次，其中修复后执行 1 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 evaluation/logs/validation.json。
