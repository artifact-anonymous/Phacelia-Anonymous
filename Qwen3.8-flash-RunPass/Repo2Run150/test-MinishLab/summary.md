# 运行结果

独立环境验收通过。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：通过。

- 状态：`verified`
- 环境：`ready`
- 测试：`passed`
- 独立验收通过：`true`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=15, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=62, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 通过 (passed) | collected=62, passed=62, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因


评测阶段：`independent_replay`

- Inventory, import screening, collection and executed tests passed.

资源清理警告：
- checkpoint-cleanup-checkpoint-1ea9dd645d69: Error response from daemon: No such image: repo-env-agent:checkpoint-1ea9dd645d69

- checkpoint-cleanup-checkpoint-526d5a18c05d: Error response from daemon: No such image: repo-env-agent:checkpoint-526d5a18c05d

- checkpoint-cleanup-checkpoint-6712ff23e097: Error response from daemon: No such image: repo-env-agent:checkpoint-6712ff23e097

- checkpoint-cleanup-checkpoint-76853de12a55: Error response from daemon: No such image: repo-env-agent:checkpoint-76853de12a55

- checkpoint-cleanup-checkpoint-acbe9992fd9b: Error response from daemon: No such image: repo-env-agent:checkpoint-acbe9992fd9b

- checkpoint-cleanup-checkpoint-b361081c2720: Error response from daemon: No such image: repo-env-agent:checkpoint-b361081c2720

- checkpoint-cleanup-checkpoint-bd010d187053: Error response from daemon: No such image: repo-env-agent:checkpoint-bd010d187053

- checkpoint-cleanup-checkpoint-f1a637cfcb7b: Error response from daemon: No such image: repo-env-agent:checkpoint-f1a637cfcb7b

- image-cleanup-candidate-639a64b96f3a: Error response from daemon: No such image: repo-env-agent:candidate-639a64b96f3a

- image-cleanup-candidate-429942b1677e: Error response from daemon: No such image: repo-env-agent:candidate-429942b1677e


LLM 修复活动：局部提案请求 4 次，契约拒绝 0 次，实际执行修复 4 轮，外层重规划请求 0 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。
自动依赖取证查询 10 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：1/5；实际候选执行：5 次，其中修复后执行 4 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 evaluation/logs/validation.json。
