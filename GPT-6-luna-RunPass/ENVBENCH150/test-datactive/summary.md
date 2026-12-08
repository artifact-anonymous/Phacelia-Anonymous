# 运行结果

独立环境验收通过。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：通过。

- 状态：`verified`
- 环境：`ready`
- 测试：`passed`
- 独立验收通过：`true`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=33, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=60, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 通过 (passed) | collected=60, passed=60, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因


评测阶段：`independent_replay`

- Inventory, import screening, collection and executed tests passed.

资源清理警告：
- checkpoint-cleanup-checkpoint-23f7d573dff2: Error response from daemon: No such image: repo-env-agent:checkpoint-23f7d573dff2

- checkpoint-cleanup-checkpoint-384002db75de: Error response from daemon: No such image: repo-env-agent:checkpoint-384002db75de

- checkpoint-cleanup-checkpoint-46d12b111c7b: Error response from daemon: No such image: repo-env-agent:checkpoint-46d12b111c7b

- checkpoint-cleanup-checkpoint-48e21a3b4a5a: Error response from daemon: No such image: repo-env-agent:checkpoint-48e21a3b4a5a

- checkpoint-cleanup-checkpoint-4e3debf061c6: Error response from daemon: No such image: repo-env-agent:checkpoint-4e3debf061c6

- checkpoint-cleanup-checkpoint-77f1863228ff: Error response from daemon: No such image: repo-env-agent:checkpoint-77f1863228ff

- checkpoint-cleanup-checkpoint-7ae46861886d: Error response from daemon: No such image: repo-env-agent:checkpoint-7ae46861886d

- checkpoint-cleanup-checkpoint-a41d30c0ef9c: Error response from daemon: No such image: repo-env-agent:checkpoint-a41d30c0ef9c

- checkpoint-cleanup-checkpoint-b03495035595: Error response from daemon: No such image: repo-env-agent:checkpoint-b03495035595

- checkpoint-cleanup-checkpoint-ccbb59197fa1: Error response from daemon: No such image: repo-env-agent:checkpoint-ccbb59197fa1

- checkpoint-cleanup-checkpoint-ed65d0628123: Error response from daemon: No such image: repo-env-agent:checkpoint-ed65d0628123

- image-cleanup-candidate-150eb27eda80: Error response from daemon: No such image: repo-env-agent:candidate-150eb27eda80

- image-cleanup-candidate-f3c35c61373a: Error response from daemon: No such image: repo-env-agent:candidate-f3c35c61373a


LLM 修复活动：局部提案请求 1 次，契约拒绝 0 次，实际执行修复 1 轮，外层重规划请求 0 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：1/5；实际候选执行：2 次，其中修复后执行 1 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 evaluation/logs/validation.json。
