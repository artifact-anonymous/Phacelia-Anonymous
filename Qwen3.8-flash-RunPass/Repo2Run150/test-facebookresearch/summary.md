# 运行结果

独立环境验收通过。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：通过。

- 状态：`verified`
- 环境：`ready`
- 测试：`passed`
- 独立验收通过：`true`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=11, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=2, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 通过 (passed) | collected=2, passed=2, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因


评测阶段：`independent_replay`

- Inventory, import screening, collection and executed tests passed.

资源清理警告：
- checkpoint-cleanup-checkpoint-2df5666bc6c1: Error response from daemon: No such image: repo-env-agent:checkpoint-2df5666bc6c1

- checkpoint-cleanup-checkpoint-305c812cf919: Error response from daemon: No such image: repo-env-agent:checkpoint-305c812cf919

- checkpoint-cleanup-checkpoint-4ef87b229532: Error response from daemon: No such image: repo-env-agent:checkpoint-4ef87b229532

- checkpoint-cleanup-checkpoint-8e61c7e8a518: Error response from daemon: No such image: repo-env-agent:checkpoint-8e61c7e8a518

- checkpoint-cleanup-checkpoint-cda8f0e67c51: Error response from daemon: No such image: repo-env-agent:checkpoint-cda8f0e67c51

- checkpoint-cleanup-checkpoint-f9feb7519783: Error response from daemon: No such image: repo-env-agent:checkpoint-f9feb7519783

- checkpoint-cleanup-checkpoint-03e33c42b673: Error response from daemon: No such image: repo-env-agent:checkpoint-03e33c42b673

- checkpoint-cleanup-checkpoint-39b5dff3c2f8: Error response from daemon: No such image: repo-env-agent:checkpoint-39b5dff3c2f8

- checkpoint-cleanup-checkpoint-3faba93e5f4f: Error response from daemon: No such image: repo-env-agent:checkpoint-3faba93e5f4f

- checkpoint-cleanup-checkpoint-442e046acd0a: Error response from daemon: No such image: repo-env-agent:checkpoint-442e046acd0a

- checkpoint-cleanup-checkpoint-54d6059aff82: Error response from daemon: No such image: repo-env-agent:checkpoint-54d6059aff82

- checkpoint-cleanup-checkpoint-7334f9b17896: Error response from daemon: No such image: repo-env-agent:checkpoint-7334f9b17896

- checkpoint-cleanup-checkpoint-84e384736726: Error response from daemon: No such image: repo-env-agent:checkpoint-84e384736726

- checkpoint-cleanup-checkpoint-ae92bed3b3dd: Error response from daemon: No such image: repo-env-agent:checkpoint-ae92bed3b3dd

- image-cleanup-candidate-370f7d0de315: Error response from daemon: No such image: repo-env-agent:candidate-370f7d0de315


LLM 修复活动：局部提案请求 1 次，契约拒绝 0 次，实际执行修复 0 轮，外层重规划请求 1 次、选中新策略 1 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。
自动依赖取证查询 17 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：2/5；实际候选执行：2 次，其中修复后执行 0 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 evaluation/logs/validation.json。
