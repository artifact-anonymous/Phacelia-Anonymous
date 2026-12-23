# 运行结果

独立环境验收通过。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：通过。

- 状态：`verified`
- 环境：`ready`
- 测试：`passed`
- 独立验收通过：`true`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=10, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=40, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 通过 (passed) | collected=40, passed=40, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因


评测阶段：`independent_replay`

- Inventory, import screening, collection and executed tests passed.

资源清理警告：
- checkpoint-cleanup-checkpoint-31d1c9a7f04a: Error response from daemon: No such image: repo-env-agent:checkpoint-31d1c9a7f04a

- checkpoint-cleanup-checkpoint-403f3e9d41ef: Error response from daemon: No such image: repo-env-agent:checkpoint-403f3e9d41ef

- checkpoint-cleanup-checkpoint-548d5681bfa6: Error response from daemon: No such image: repo-env-agent:checkpoint-548d5681bfa6

- checkpoint-cleanup-checkpoint-60ed217d1171: Error response from daemon: No such image: repo-env-agent:checkpoint-60ed217d1171

- checkpoint-cleanup-checkpoint-7334ba34667d: Error response from daemon: No such image: repo-env-agent:checkpoint-7334ba34667d

- checkpoint-cleanup-checkpoint-e5cfc01074c7: Error response from daemon: No such image: repo-env-agent:checkpoint-e5cfc01074c7

- checkpoint-cleanup-checkpoint-fd41f0e174e4: Error response from daemon: No such image: repo-env-agent:checkpoint-fd41f0e174e4


LLM 修复活动：局部提案请求 2 次，契约拒绝 0 次，实际执行修复 2 轮，外层重规划请求 0 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：1/5；实际候选执行：3 次，其中修复后执行 2 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 evaluation/logs/validation.json。
