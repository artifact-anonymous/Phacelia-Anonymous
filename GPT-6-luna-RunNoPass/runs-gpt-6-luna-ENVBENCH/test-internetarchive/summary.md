# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：未执行；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：initial_validation。执行原因：PlannerRequestError: Initial review exhausted its 6 HTTP requests (including evidence queries, truncation regeneration and transport retries). No incomplete initial plan was executed. Last rejection: changes[1].evidence: must cite an exact supplied evidence fragment。未进入第二阶段：初始必要缺口尚未补全；已停止请求，未执行不完整的方案。

- 状态：`initial_review_failed`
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
PlannerRequestError: Initial review exhausted its 6 HTTP requests (including evidence queries, truncation regeneration and transport retries). No incomplete initial plan was executed. Last rejection: changes[1].evidence: must cite an exact supplied evidence fragment
```

L2 测试收集：

```text
PlannerRequestError: Initial review exhausted its 6 HTTP requests (including evidence queries, truncation regeneration and transport retries). No incomplete initial plan was executed. Last rejection: changes[1].evidence: must cite an exact supplied evidence fragment
```

L3 测试执行：

```text
PlannerRequestError: Initial review exhausted its 6 HTTP requests (including evidence queries, truncation regeneration and transport retries). No incomplete initial plan was executed. Last rejection: changes[1].evidence: must cite an exact supplied evidence fragment
```


评测阶段：`candidate`

- PlannerRequestError: Initial review exhausted its 6 HTTP requests (including evidence queries, truncation regeneration and transport retries). No incomplete initial plan was executed. Last rejection: changes[1].evidence: must cite an exact supplied evidence fragment

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`travis`；.travis.yml:tests-3 runtime architecture=x64

错误：

```text
PlannerRequestError: Initial review exhausted its 6 HTTP requests (including evidence queries, truncation regeneration and transport retries). No incomplete initial plan was executed. Last rejection: changes[1].evidence: must cite an exact supplied evidence fragment
```

停止原因：初始必要缺口尚未补全；已停止请求，未执行不完整的方案。

LLM 修复活动：局部提案请求 0 次，契约拒绝 2 次，实际执行修复 0 轮，外层重规划请求 0 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

初始审查请求预算已耗尽；检查 initial_plan_review 和审查拒绝原因。需要更多证据读取时可调整 --initial-review-max-calls；环境搜索不会重置该预算。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
