# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：未执行；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：entry_review。执行原因：No executable repository test entry: controller_rejection:Recorded controller prerequisite lost its required runtime state: unmodeled_run_step:Setup environment#step-3. Preserve source operations/cwd/env. Controller-bound project pip installs may remove only a redundant --user destination; explicit destinations/activation remain authored. Add an independent installation prerequisite before this co。未进入第二阶段：No executable repository test entry: controller_rejection:Recorded controller prerequisite lost its required runtime state: unmodeled_run_step:Setup environment#step-3. Preserve source operations/cwd/env. Controller-bound project pip installs may remove only a redundant --user destination; explicit destinations/activation remain authored. Add an independent installation prerequisite before this consumer (append_steps for a local repair), rather than replacing the CI script.

- 状态：`capability_blocked`
- 环境：`insufficient_evidence`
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
No executable repository test entry: controller_rejection:Recorded controller prerequisite lost its required runtime state: unmodeled_run_step:Setup environment#step-3. Preserve source operations/cwd/env. Controller-bound project pip installs may remove only a redundant --user destination; explicit destinations/activation remain authored. Add an independent installation prerequisite before this consumer (append_steps for a local repair), rather than replacing the CI script.
```

L2 测试收集：

```text
No executable repository test entry: controller_rejection:Recorded controller prerequisite lost its required runtime state: unmodeled_run_step:Setup environment#step-3. Preserve source operations/cwd/env. Controller-bound project pip installs may remove only a redundant --user destination; explicit destinations/activation remain authored. Add an independent installation prerequisite before this consumer (append_steps for a local repair), rather than replacing the CI script.
```

L3 测试执行：

```text
No executable repository test entry: controller_rejection:Recorded controller prerequisite lost its required runtime state: unmodeled_run_step:Setup environment#step-3. Preserve source operations/cwd/env. Controller-bound project pip installs may remove only a redundant --user destination; explicit destinations/activation remain authored. Add an independent installation prerequisite before this consumer (append_steps for a local repair), rather than replacing the CI script.
```


评测阶段：`candidate`

- No executable repository test entry: controller_rejection:Recorded controller prerequisite lost its required runtime state: unmodeled_run_step:Setup environment#step-3. Preserve source operations/cwd/env. Controller-bound project pip installs may remove only a redundant --user destination; explicit destinations/activation remain authored. Add an independent installation prerequisite before this consumer (append_steps for a local repair), rather than replacing the CI script.

错误：

```text
No executable repository test entry: controller_rejection:Recorded controller prerequisite lost its required runtime state: unmodeled_run_step:Setup environment#step-3. Preserve source operations/cwd/env. Controller-bound project pip installs may remove only a redundant --user destination; explicit destinations/activation remain authored. Add an independent installation prerequisite before this consumer (append_steps for a local repair), rather than replacing the CI script.
```

停止原因：No executable repository test entry: controller_rejection:Recorded controller prerequisite lost its required runtime state: unmodeled_run_step:Setup environment#step-3. Preserve source operations/cwd/env. Controller-bound project pip installs may remove only a redundant --user destination; explicit destinations/activation remain authored. Add an independent installation prerequisite before this consumer (append_steps for a local repair), rather than replacing the CI script.

LLM 修复活动：局部提案请求 0 次，契约拒绝 0 次，实际执行修复 0 轮，外层重规划请求 0 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

Review the recorded test entry candidates and their source prerequisites.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
