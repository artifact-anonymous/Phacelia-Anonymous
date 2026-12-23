# 运行结果

独立环境验收通过。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：通过。

- 状态：`verified`
- 环境：`ready`
- 测试：`passed`
- 独立验收通过：`true`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=23, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=16, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 通过 (passed) | collected=16, passed=15, failed=0, errors=0, skipped=1, xfailed=0, xpassed=0 |

## 分层原因


评测阶段：`independent_replay`

- Inventory, import screening, collection and executed tests passed.

资源清理警告：
- checkpoint-cleanup-checkpoint-0de1fb29a277: Error response from daemon: No such image: repo-env-agent:checkpoint-0de1fb29a277

- checkpoint-cleanup-checkpoint-67a2a7e34c1d: Error response from daemon: No such image: repo-env-agent:checkpoint-67a2a7e34c1d

- checkpoint-cleanup-checkpoint-80b9b82a9897: Error response from daemon: No such image: repo-env-agent:checkpoint-80b9b82a9897

- checkpoint-cleanup-checkpoint-d7abb70ef328: Error response from daemon: No such image: repo-env-agent:checkpoint-d7abb70ef328

- checkpoint-cleanup-checkpoint-3e3197a0ace8: Error response from daemon: No such image: repo-env-agent:checkpoint-3e3197a0ace8

- checkpoint-cleanup-checkpoint-6719e50c2c27: Error response from daemon: No such image: repo-env-agent:checkpoint-6719e50c2c27

- checkpoint-cleanup-checkpoint-b278170c01cf: Error response from daemon: No such image: repo-env-agent:checkpoint-b278170c01cf

- checkpoint-cleanup-checkpoint-d0ef3c9ce6dd: Error response from daemon: No such image: repo-env-agent:checkpoint-d0ef3c9ce6dd

- checkpoint-cleanup-checkpoint-d6d7a9dd762f: Error response from daemon: No such image: repo-env-agent:checkpoint-d6d7a9dd762f

- image-cleanup-candidate-b3b0e7edd7ee: Error response from daemon: No such image: repo-env-agent:candidate-b3b0e7edd7ee


LLM 修复活动：局部提案请求 6 次，契约拒绝 6 次，实际执行修复 1 轮，外层重规划请求 1 次、选中新策略 1 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：2/5；实际候选执行：3 次，其中修复后执行 1 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 evaluation/logs/validation.json。
