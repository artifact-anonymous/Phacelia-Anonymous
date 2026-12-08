# 运行结果

独立环境验收通过。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：通过。

- 状态：`verified`
- 环境：`ready`
- 测试：`passed`
- 独立验收通过：`true`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=21, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=8, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 通过 (passed) | collected=8, passed=8, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因


评测阶段：`independent_replay`

- Inventory, import screening, collection and executed tests passed.

资源清理警告：
- checkpoint-cleanup-checkpoint-13f9055525d3: Error response from daemon: No such image: repo-env-agent:checkpoint-13f9055525d3

- checkpoint-cleanup-checkpoint-29c682f19d13: Error response from daemon: No such image: repo-env-agent:checkpoint-29c682f19d13

- checkpoint-cleanup-checkpoint-2ca898e5349d: Error response from daemon: No such image: repo-env-agent:checkpoint-2ca898e5349d

- checkpoint-cleanup-checkpoint-493a5a35a73b: Error response from daemon: No such image: repo-env-agent:checkpoint-493a5a35a73b

- checkpoint-cleanup-checkpoint-94524357b70d: Error response from daemon: No such image: repo-env-agent:checkpoint-94524357b70d

- checkpoint-cleanup-checkpoint-aff78dd3fc40: Error response from daemon: No such image: repo-env-agent:checkpoint-aff78dd3fc40

- checkpoint-cleanup-checkpoint-c22d63773e90: Error response from daemon: No such image: repo-env-agent:checkpoint-c22d63773e90

- checkpoint-cleanup-checkpoint-cad031534845: Error response from daemon: No such image: repo-env-agent:checkpoint-cad031534845

- checkpoint-cleanup-checkpoint-ed2a4dbdb604: Error response from daemon: No such image: repo-env-agent:checkpoint-ed2a4dbdb604

- checkpoint-cleanup-checkpoint-fbee31821b45: Error response from daemon: No such image: repo-env-agent:checkpoint-fbee31821b45

- checkpoint-cleanup-checkpoint-0986f785e08e: Error response from daemon: No such image: repo-env-agent:checkpoint-0986f785e08e

- checkpoint-cleanup-checkpoint-2e2601d8397c: Error response from daemon: No such image: repo-env-agent:checkpoint-2e2601d8397c

- checkpoint-cleanup-checkpoint-3eefaddee4ce: Error response from daemon: No such image: repo-env-agent:checkpoint-3eefaddee4ce

- checkpoint-cleanup-checkpoint-84b3e255c7eb: Error response from daemon: No such image: repo-env-agent:checkpoint-84b3e255c7eb

- checkpoint-cleanup-checkpoint-9e02f5ccee5f: Error response from daemon: No such image: repo-env-agent:checkpoint-9e02f5ccee5f

- checkpoint-cleanup-checkpoint-b0360f3b34fe: Error response from daemon: No such image: repo-env-agent:checkpoint-b0360f3b34fe

- checkpoint-cleanup-checkpoint-dd4a067515ff: Error response from daemon: No such image: repo-env-agent:checkpoint-dd4a067515ff

- image-cleanup-candidate-c9f68ff6db8a: Error response from daemon: No such image: repo-env-agent:candidate-c9f68ff6db8a


LLM 修复活动：局部提案请求 1 次，契约拒绝 0 次，实际执行修复 1 轮，外层重规划请求 0 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。
自动依赖取证查询 3 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：1/5；实际候选执行：2 次，其中修复后执行 1 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 evaluation/logs/validation.json。
