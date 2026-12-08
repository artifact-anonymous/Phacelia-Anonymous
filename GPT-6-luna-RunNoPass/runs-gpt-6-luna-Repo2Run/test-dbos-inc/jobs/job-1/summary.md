# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：未执行；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：recipe_resolution。执行原因：ReplanRequired: The Action requires Python 3.13, but the existing project environment and test interpreter are Python 3.9. Replan the project environment, dependency installation and version verification together so the prepared environment and tests use Python 3.13; adding a separate interpreter would not satisfy the Action.。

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
ReplanRequired: The Action requires Python 3.13, but the existing project environment and test interpreter are Python 3.9. Replan the project environment, dependency installation and version verification together so the prepared environment and tests use Python 3.13; adding a separate interpreter would not satisfy the Action.
```

L2 测试收集：

```text
ReplanRequired: The Action requires Python 3.13, but the existing project environment and test interpreter are Python 3.9. Replan the project environment, dependency installation and version verification together so the prepared environment and tests use Python 3.13; adding a separate interpreter would not satisfy the Action.
```

L3 测试执行：

```text
ReplanRequired: The Action requires Python 3.13, but the existing project environment and test interpreter are Python 3.9. Replan the project environment, dependency installation and version verification together so the prepared environment and tests use Python 3.13; adding a separate interpreter would not satisfy the Action.
```


评测阶段：`candidate`

- ReplanRequired: The Action requires Python 3.13, but the existing project environment and test interpreter are Python 3.9. Replan the project environment, dependency installation and version verification together so the prepared environment and tests use Python 3.13; adding a separate interpreter would not satisfy the Action.

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/chaos-test.yml:integration runs-on='ubuntu-latest'

错误：

```text
ReplanRequired: The Action requires Python 3.13, but the existing project environment and test interpreter are Python 3.9. Replan the project environment, dependency installation and version verification together so the prepared environment and tests use Python 3.13; adding a separate interpreter would not satisfy the Action.
```

停止原因：Builder stopped because an unexpected controller error occurred.

LLM 修复活动：局部提案请求 0 次，契约拒绝 1 次，实际执行修复 0 轮，外层重规划请求 0 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 2 次，制品搜索 0 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：1/5；实际候选执行：0 次，其中修复后执行 0 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

Review logs/events.jsonl and report.json; this is a controller failure, not repository evidence of a broken environment.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
