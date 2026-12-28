# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：未执行；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：recipe_resolution。执行原因：PlannerRequestError: Evidence budget exhausted after the reserved final-decision correction; no executable decision was produced. Existing execution evidence is retained.。未进入第二阶段：取证预算与预留最终决策纠正已用尽；保留实际候选结果，未执行未经验证的修复。

- 状态：`evidence_exhausted`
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
PlannerRequestError: Evidence budget exhausted after the reserved final-decision correction; no executable decision was produced. Existing execution evidence is retained.
```

L2 测试收集：

```text
PlannerRequestError: Evidence budget exhausted after the reserved final-decision correction; no executable decision was produced. Existing execution evidence is retained.
```

L3 测试执行：

```text
PlannerRequestError: Evidence budget exhausted after the reserved final-decision correction; no executable decision was produced. Existing execution evidence is retained.
```


评测阶段：`candidate`

- PlannerRequestError: Evidence budget exhausted after the reserved final-decision correction; no executable decision was produced. Existing execution evidence is retained.

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/common_checks.yaml:test runs-on='ubuntu-latest'

错误：

```text
PlannerRequestError: Evidence budget exhausted after the reserved final-decision correction; no executable decision was produced. Existing execution evidence is retained.
```

停止原因：取证预算与预留最终决策纠正已用尽；保留实际候选结果，未执行未经验证的修复。

双层修复消融已开启。已用 0/10 轮，其中 0 次回复未通过检查。本次构建执行了 0 个修复方案。
每轮只请求一次修复回复。无效和重复方案占用轮数，冻结复验沿用剩余额度。

检查 evidence_query_completion、planner_evidence_incomplete 中的未读请求与预算原因，以及 planner_evidence_request 中的新增、缓存、分页证据和 planner_final_decision_required。取证停止不代表环境不可修复，也不是新的环境执行失败。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
