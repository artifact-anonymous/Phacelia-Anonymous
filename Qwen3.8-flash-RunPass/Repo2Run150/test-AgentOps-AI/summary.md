# 运行结果

独立环境验收通过。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：通过。

- 状态：`verified`
- 环境：`ready`
- 测试：`passed`
- 独立验收通过：`true`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=41, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=222, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 通过 (passed) | collected=222, passed=177, failed=0, errors=0, skipped=45, xfailed=0, xpassed=0 |

## 分层原因


评测阶段：`independent_replay`

- Inventory, import screening, collection and executed tests passed.

资源清理警告：
- checkpoint-cleanup-checkpoint-0134d5eeaefd: Error response from daemon: No such image: repo-env-agent:checkpoint-0134d5eeaefd

- checkpoint-cleanup-checkpoint-145242b78b07: Error response from daemon: No such image: repo-env-agent:checkpoint-145242b78b07

- checkpoint-cleanup-checkpoint-248c95777cb4: Error response from daemon: No such image: repo-env-agent:checkpoint-248c95777cb4

- checkpoint-cleanup-checkpoint-265e0e494727: Error response from daemon: No such image: repo-env-agent:checkpoint-265e0e494727

- checkpoint-cleanup-checkpoint-2f87a6d7a21f: Error response from daemon: No such image: repo-env-agent:checkpoint-2f87a6d7a21f

- checkpoint-cleanup-checkpoint-41ca6b8cf548: Error response from daemon: No such image: repo-env-agent:checkpoint-41ca6b8cf548

- checkpoint-cleanup-checkpoint-7228efde485f: Error response from daemon: No such image: repo-env-agent:checkpoint-7228efde485f

- checkpoint-cleanup-checkpoint-817426bd2034: Error response from daemon: No such image: repo-env-agent:checkpoint-817426bd2034

- checkpoint-cleanup-checkpoint-b0040ed347a0: Error response from daemon: No such image: repo-env-agent:checkpoint-b0040ed347a0

- checkpoint-cleanup-checkpoint-b5180d7bf8aa: Error response from daemon: No such image: repo-env-agent:checkpoint-b5180d7bf8aa

- checkpoint-cleanup-checkpoint-f18d243e3a09: Error response from daemon: No such image: repo-env-agent:checkpoint-f18d243e3a09

- checkpoint-cleanup-checkpoint-f548721090ae: Error response from daemon: No such image: repo-env-agent:checkpoint-f548721090ae


LLM 修复活动：局部提案请求 2 次，契约拒绝 0 次，实际执行修复 2 轮，外层重规划请求 0 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：1/5；实际候选执行：3 次，其中修复后执行 2 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 evaluation/logs/validation.json。
