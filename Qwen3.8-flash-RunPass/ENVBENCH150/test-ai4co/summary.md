# 运行结果

独立环境验收通过。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：通过。

- 状态：`verified`
- 环境：`ready`
- 测试：`passed`
- 独立验收通过：`true`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=208, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=123, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 通过 (passed) | collected=123, passed=123, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因


评测阶段：`independent_replay`

- Inventory, import screening, collection and executed tests passed.

资源清理警告：
- checkpoint-cleanup-checkpoint-0724fc6411b3: Error response from daemon: No such image: repo-env-agent:checkpoint-0724fc6411b3

- checkpoint-cleanup-checkpoint-5f2ebbd29bed: Error response from daemon: No such image: repo-env-agent:checkpoint-5f2ebbd29bed

- checkpoint-cleanup-checkpoint-61cd212185f0: Error response from daemon: No such image: repo-env-agent:checkpoint-61cd212185f0

- checkpoint-cleanup-checkpoint-61cd99d7c98e: Error response from daemon: No such image: repo-env-agent:checkpoint-61cd99d7c98e

- checkpoint-cleanup-checkpoint-a93a3b790367: Error response from daemon: No such image: repo-env-agent:checkpoint-a93a3b790367

- checkpoint-cleanup-checkpoint-d41d9c3f7328: Error response from daemon: No such image: repo-env-agent:checkpoint-d41d9c3f7328

- checkpoint-cleanup-checkpoint-e95817565b52: Error response from daemon: No such image: repo-env-agent:checkpoint-e95817565b52

- checkpoint-cleanup-checkpoint-31586dabf501: Error response from daemon: No such image: repo-env-agent:checkpoint-31586dabf501

- checkpoint-cleanup-checkpoint-59d7d2d350b9: Error response from daemon: No such image: repo-env-agent:checkpoint-59d7d2d350b9

- checkpoint-cleanup-checkpoint-6f26901d01d8: Error response from daemon: No such image: repo-env-agent:checkpoint-6f26901d01d8

- checkpoint-cleanup-checkpoint-85d34175e336: Error response from daemon: No such image: repo-env-agent:checkpoint-85d34175e336

- checkpoint-cleanup-checkpoint-9e6afbd3aae0: Error response from daemon: No such image: repo-env-agent:checkpoint-9e6afbd3aae0

- checkpoint-cleanup-checkpoint-b470bb8f5134: Error response from daemon: No such image: repo-env-agent:checkpoint-b470bb8f5134

- checkpoint-cleanup-checkpoint-ecbae17232d9: Error response from daemon: No such image: repo-env-agent:checkpoint-ecbae17232d9

- image-cleanup-candidate-bbbabce2b3dc: Error response from daemon: No such image: repo-env-agent:candidate-bbbabce2b3dc


LLM 修复活动：局部提案请求 1 次，契约拒绝 0 次，实际执行修复 1 轮，外层重规划请求 0 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。
自动依赖取证查询 2 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：1/5；实际候选执行：2 次，其中修复后执行 1 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 evaluation/logs/validation.json。
