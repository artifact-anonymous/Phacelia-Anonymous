# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：未执行；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：recipe_resolution。执行原因：LLM recipe translation failed: The preparation does not establish the verified Action effect. Installing its interpreter alone cannot implement the Action. Supply source-bound executable preparation for the actual behavior or identify the missing runtime input.。未进入第二阶段：LLM recipe translation failed: The preparation does not establish the verified Action effect. Installing its interpreter alone cannot implement the Action. Supply source-bound executable preparation for the actual behavior or identify the missing runtime input.

- 状态：`planning_failed`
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
LLM recipe translation failed: The preparation does not establish the verified Action effect. Installing its interpreter alone cannot implement the Action. Supply source-bound executable preparation for the actual behavior or identify the missing runtime input.
```

L2 测试收集：

```text
LLM recipe translation failed: The preparation does not establish the verified Action effect. Installing its interpreter alone cannot implement the Action. Supply source-bound executable preparation for the actual behavior or identify the missing runtime input.
```

L3 测试执行：

```text
LLM recipe translation failed: The preparation does not establish the verified Action effect. Installing its interpreter alone cannot implement the Action. Supply source-bound executable preparation for the actual behavior or identify the missing runtime input.
```


评测阶段：`candidate`

- LLM recipe translation failed: The preparation does not establish the verified Action effect. Installing its interpreter alone cannot implement the Action. Supply source-bound executable preparation for the actual behavior or identify the missing runtime input.

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/test.yml:all-test runs-on='ubuntu-latest'

错误：

```text
LLM recipe translation failed: The preparation does not establish the verified Action effect. Installing its interpreter alone cannot implement the Action. Supply source-bound executable preparation for the actual behavior or identify the missing runtime input.
```

停止原因：LLM recipe translation failed: The preparation does not establish the verified Action effect. Installing its interpreter alone cannot implement the Action. Supply source-bound executable preparation for the actual behavior or identify the missing runtime input.

LLM 修复活动：局部提案请求 0 次，契约拒绝 3 次，实际执行修复 0 轮，外层重规划请求 0 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 3 次，制品搜索 0 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：1/5；实际候选执行：0 次，其中修复后执行 0 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

Review initial_plan_review and llm_plan_rejected events or recipe evidence; no invalid plan was executed.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
