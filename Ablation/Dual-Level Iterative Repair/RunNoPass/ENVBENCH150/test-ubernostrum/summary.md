# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：未执行；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：recipe_resolution。执行原因：LLM recipe translation failed: Unsupported-adapter claim is not confirmed by controller capabilities; submit an executable environment proposal instead of treating missing setup as impossible。未进入第二阶段：LLM recipe translation failed: Unsupported-adapter claim is not confirmed by controller capabilities; submit an executable environment proposal instead of treating missing setup as impossible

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
LLM recipe translation failed: Unsupported-adapter claim is not confirmed by controller capabilities; submit an executable environment proposal instead of treating missing setup as impossible
```

L2 测试收集：

```text
LLM recipe translation failed: Unsupported-adapter claim is not confirmed by controller capabilities; submit an executable environment proposal instead of treating missing setup as impossible
```

L3 测试执行：

```text
LLM recipe translation failed: Unsupported-adapter claim is not confirmed by controller capabilities; submit an executable environment proposal instead of treating missing setup as impossible
```


评测阶段：`candidate`

- LLM recipe translation failed: Unsupported-adapter claim is not confirmed by controller capabilities; submit an executable environment proposal instead of treating missing setup as impossible

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/ci.yml:tests runs-on='ubuntu-latest'

错误：

```text
LLM recipe translation failed: Unsupported-adapter claim is not confirmed by controller capabilities; submit an executable environment proposal instead of treating missing setup as impossible
```

停止原因：LLM recipe translation failed: Unsupported-adapter claim is not confirmed by controller capabilities; submit an executable environment proposal instead of treating missing setup as impossible

双层修复消融已开启。已用 0/10 轮，其中 0 次回复未通过检查。本次构建执行了 0 个修复方案。
每轮只请求一次修复回复。无效和重复方案占用轮数，冻结复验沿用剩余额度。

Review initial_plan_review and llm_plan_rejected events or recipe evidence; no invalid plan was executed.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
