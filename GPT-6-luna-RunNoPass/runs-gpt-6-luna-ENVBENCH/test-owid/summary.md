# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：未执行；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：initial_validation。执行原因：PlanValidationError: Duplicate command/cwd/env: steps 'prepare-native-build-prerequisites' and 'prepare-native-build-prerequisites-extra' at cwd='.'; consolidate the complete plan instead of appending history。未进入第二阶段：Builder stopped because an unexpected controller error occurred.

- 状态：`error`
- 环境：`unknown`
- 测试：`not_run`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 未执行 (not_run) | — |
| L2 测试收集 | 未执行 (not_run) | — |
| L3 测试执行 | 未执行 (not_run) | — |

## 分层原因

L1 导入检查：

```text
PlanValidationError: Duplicate command/cwd/env: steps 'prepare-native-build-prerequisites' and 'prepare-native-build-prerequisites-extra' at cwd='.'; consolidate the complete plan instead of appending history
```

L2 测试收集：

```text
PlanValidationError: Duplicate command/cwd/env: steps 'prepare-native-build-prerequisites' and 'prepare-native-build-prerequisites-extra' at cwd='.'; consolidate the complete plan instead of appending history
```

L3 测试执行：

```text
PlanValidationError: Duplicate command/cwd/env: steps 'prepare-native-build-prerequisites' and 'prepare-native-build-prerequisites-extra' at cwd='.'; consolidate the complete plan instead of appending history
```


评测阶段：`candidate`

- PlanValidationError: Duplicate command/cwd/env: steps 'prepare-native-build-prerequisites' and 'prepare-native-build-prerequisites-extra' at cwd='.'; consolidate the complete plan instead of appending history

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

错误：

```text
PlanValidationError: Duplicate command/cwd/env: steps 'prepare-native-build-prerequisites' and 'prepare-native-build-prerequisites-extra' at cwd='.'; consolidate the complete plan instead of appending history
```

停止原因：Builder stopped because an unexpected controller error occurred.

LLM 修复活动：局部提案请求 0 次，契约拒绝 0 次，实际执行修复 0 轮，外层重规划请求 0 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

Review logs/events.jsonl and report.json; this is a controller failure, not repository evidence of a broken environment.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
