# 运行结果

独立环境验收通过。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：通过。

- 状态：`verified`
- 环境：`ready`
- 测试：`passed`
- 独立验收通过：`true`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=1, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | CI 步骤（非测试用例）：collected=1, passed=0, failed=0, errors=0, skipped=0 |
| L3 测试执行 | 通过 (passed) | CI 步骤（非测试用例）：collected=1, passed=1, failed=0, errors=0, skipped=0 |

## 分层原因

L2 测试收集：

```text
Source-authored CI step validation; counts describe CI steps, not test cases.
```

L3 测试执行：

```text
Source-authored CI step validation; counts describe CI steps, not test cases.
```


评测阶段：`independent_replay`

- Inventory, script import screening, source-declared scope and all CI steps passed; counts describe CI steps, not native test cases.

资源清理警告：
- checkpoint-cleanup-checkpoint-14632486c695: Error response from daemon: No such image: repo-env-agent:checkpoint-14632486c695

- checkpoint-cleanup-checkpoint-87181e9881f7: Error response from daemon: No such image: repo-env-agent:checkpoint-87181e9881f7

- checkpoint-cleanup-checkpoint-ab832661a739: Error response from daemon: No such image: repo-env-agent:checkpoint-ab832661a739

- checkpoint-cleanup-checkpoint-e9ec21beb98b: Error response from daemon: No such image: repo-env-agent:checkpoint-e9ec21beb98b

- checkpoint-cleanup-checkpoint-ea6890e60c7c: Error response from daemon: No such image: repo-env-agent:checkpoint-ea6890e60c7c


LLM 修复活动：局部提案请求 0 次，契约拒绝 0 次，实际执行修复 0 轮，外层重规划请求 0 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：1/5；实际候选执行：1 次，其中修复后执行 0 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 evaluation/logs/validation.json。
