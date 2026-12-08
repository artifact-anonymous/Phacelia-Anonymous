# 运行结果

Linux VM 中的原始 CI 作业结束（test_failed）。本次执行未产生可独立验收的 Dockerfile。阻塞阶段：test。执行原因：CI step 15: test_failed。

- 状态：`test_failed`
- 环境：`insufficient_evidence`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 未执行 (not_run) | — |
| L2 测试收集 | 未执行 (not_run) | — |
| L3 测试执行 | 未执行 (not_run) | — |

## 分层原因

L1 导入检查：

```text
CI step 15: test_failed
```

L2 测试收集：

```text
CI step 15: test_failed
```

L3 测试执行：

```text
CI step 15: test_failed
```


评测阶段：`candidate`

- CI step 15: test_failed

错误：

```text
CI step 15: test_failed
```

LLM 修复活动：局部提案请求 0 次，契约拒绝 0 次，实际执行修复 0 轮，外层重规划请求 0 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
