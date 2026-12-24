# 运行结果

候选环境检查通过，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：通过。

- 状态：`candidate_ready`
- 环境：`ready`
- 测试：`passed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=3, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | CI 步骤（非测试用例）：collected=1, passed=0, failed=0, errors=0, skipped=0 |
| L3 测试执行 | 通过 (passed) | CI 步骤（非测试用例）：collected=1, passed=1, failed=0, errors=0, skipped=0 |

## 候选基线验证

以下是冻结前保存的候选基线结果；当前冻结重建与独立验收仍以各自实际执行结果为准。

计划 SHA256：`b04c301f5b3566f68fea6e668ca5db98212ac5e09d7318eb2a866b980c9b4210`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | passed | scanned_files=3, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | passed | CI 步骤（非测试用例）：collected=1, passed=0, failed=0, errors=0, skipped=0 |
| L3 测试执行 | passed | CI 步骤（非测试用例）：collected=1, passed=1, failed=0, errors=0, skipped=0 |

## 分层原因

L2 测试收集：

```text
Source-authored CI step validation; counts describe CI steps, not test cases.
```

L3 测试执行：

```text
Source-authored CI step validation; counts describe CI steps, not test cases.
```


评测阶段：`candidate`

- Inventory, script import screening, source-declared scope and all CI steps passed; counts describe CI steps, not native test cases.

停止原因：Candidate checks passed.

LLM 修复活动：局部提案请求 0 次，契约拒绝 0 次，实际执行修复 0 轮，外层重规划请求 0 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：1/5；实际候选执行：1 次，其中修复后执行 0 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

Run `repo-env-agent evaluate <builder-output> --output <evaluation-output>` for independent clean replay.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
