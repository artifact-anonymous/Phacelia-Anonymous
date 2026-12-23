# 运行结果

独立环境验收通过。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：通过。

- 状态：`verified`
- 环境：`ready`
- 测试：`passed`
- 独立验收通过：`true`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=5, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=2, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 通过 (passed) | collected=2, passed=2, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因


评测阶段：`independent_replay`

- Inventory, import screening, collection and executed tests passed.

资源清理警告：
- checkpoint-cleanup-checkpoint-17a3597413b9: Error response from daemon: No such image: repo-env-agent:checkpoint-17a3597413b9

- checkpoint-cleanup-checkpoint-4a5efaaf20ea: Error response from daemon: No such image: repo-env-agent:checkpoint-4a5efaaf20ea

- checkpoint-cleanup-checkpoint-a46ed96f176f: Error response from daemon: No such image: repo-env-agent:checkpoint-a46ed96f176f

- checkpoint-cleanup-checkpoint-a705375cfab0: Error response from daemon: No such image: repo-env-agent:checkpoint-a705375cfab0

- checkpoint-cleanup-checkpoint-02ef2afda798: Error response from daemon: No such image: repo-env-agent:checkpoint-02ef2afda798

- checkpoint-cleanup-checkpoint-339417038f3a: Error response from daemon: No such image: repo-env-agent:checkpoint-339417038f3a

- checkpoint-cleanup-checkpoint-43395e04919b: Error response from daemon: No such image: repo-env-agent:checkpoint-43395e04919b

- checkpoint-cleanup-checkpoint-47c0d7adcb16: Error response from daemon: No such image: repo-env-agent:checkpoint-47c0d7adcb16

- checkpoint-cleanup-checkpoint-6182ec5df998: Error response from daemon: No such image: repo-env-agent:checkpoint-6182ec5df998

- checkpoint-cleanup-checkpoint-65523dbb7c19: Error response from daemon: No such image: repo-env-agent:checkpoint-65523dbb7c19

- checkpoint-cleanup-checkpoint-aea0746a4f54: Error response from daemon: No such image: repo-env-agent:checkpoint-aea0746a4f54

- checkpoint-cleanup-checkpoint-c0d7ccc11b44: Error response from daemon: No such image: repo-env-agent:checkpoint-c0d7ccc11b44


LLM 修复活动：局部提案请求 0 次，契约拒绝 0 次，实际执行修复 0 轮，外层重规划请求 0 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：1/5；实际候选执行：1 次，其中修复后执行 0 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 evaluation/logs/validation.json。
