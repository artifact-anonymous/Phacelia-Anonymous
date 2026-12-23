# 运行结果

独立环境验收通过。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：通过。

- 状态：`verified`
- 环境：`ready`
- 测试：`passed`
- 独立验收通过：`true`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=41, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=6, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 通过 (passed) | collected=6, passed=6, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因


评测阶段：`independent_replay`

- Inventory, import screening, collection and executed tests passed.

资源清理警告：
- checkpoint-cleanup-checkpoint-0e73db07a78d: Error response from daemon: No such image: repo-env-agent:checkpoint-0e73db07a78d

- checkpoint-cleanup-checkpoint-5100c0ea6f4c: Error response from daemon: No such image: repo-env-agent:checkpoint-5100c0ea6f4c

- checkpoint-cleanup-checkpoint-515a339e1305: Error response from daemon: No such image: repo-env-agent:checkpoint-515a339e1305

- checkpoint-cleanup-checkpoint-5ba65dff0c95: Error response from daemon: No such image: repo-env-agent:checkpoint-5ba65dff0c95

- checkpoint-cleanup-checkpoint-5c1ae819fb4a: Error response from daemon: No such image: repo-env-agent:checkpoint-5c1ae819fb4a

- checkpoint-cleanup-checkpoint-60d83c510ed9: Error response from daemon: No such image: repo-env-agent:checkpoint-60d83c510ed9

- checkpoint-cleanup-checkpoint-8296ca8f2cd8: Error response from daemon: No such image: repo-env-agent:checkpoint-8296ca8f2cd8

- checkpoint-cleanup-checkpoint-95e518e2f152: Error response from daemon: No such image: repo-env-agent:checkpoint-95e518e2f152

- checkpoint-cleanup-checkpoint-c8193732490e: Error response from daemon: No such image: repo-env-agent:checkpoint-c8193732490e

- checkpoint-cleanup-checkpoint-c9463af95a19: Error response from daemon: No such image: repo-env-agent:checkpoint-c9463af95a19

- checkpoint-cleanup-checkpoint-d01815474df9: Error response from daemon: No such image: repo-env-agent:checkpoint-d01815474df9

- checkpoint-cleanup-checkpoint-fcfe6e093c9d: Error response from daemon: No such image: repo-env-agent:checkpoint-fcfe6e093c9d


LLM 修复活动：局部提案请求 1 次，契约拒绝 0 次，实际执行修复 1 轮，外层重规划请求 0 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。
自动依赖取证查询 3 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：1/5；实际候选执行：2 次，其中修复后执行 1 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 evaluation/logs/validation.json。
