# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。执行原因：AssertionError: assert [(37414047941...7, 1000000.0)] == [(('biosphere...b'), 1000000)]。未进入第二阶段：PlannerRequestError: Accepted evidence request incomplete at hard budget limit: documentation_urls; 1 queries remain unread. No final repair decision was requested.; exported the best observed candidate with matching validation and pinned base image.

- 状态：`evidence_exhausted`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=110, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=199, passed=0, failed=0, errors=0, skipped=0 |
| L3 测试执行 | 失败 (failed) | collected=199, passed=193, failed=3, errors=0, skipped=3 |

## 分层原因

L3 测试执行：

```text
AssertionError: assert [(37414047941...7, 1000000.0)] == [(('biosphere...b'), 1000000)]
tests/csv/csv_lcia.py:83: in test_csv_lcia_integration
    assert Method(("foo",)).load() == expected
E   AssertionError: assert [(37414047941...7, 1000000.0)] == [(('biosphere...b'), 1000000)]
E     
E     At index 0 diff: (374140479415832576, 42.0) != (('biosphere', 'a'), 42)
E     
E     Full diff: (-: missing in left side, +: extra in left side)
E       [
E           (
E     +         374140479415832576,...
E     
E     ...Full output truncated, use '-vv' to show
10:20:41+0000 [warning  ] Not able to determine geocollections for all datasets. This database is not ready for regionalization.
10:20:41+0000 [info     ] Vacuuming database            
Applying strategy: csv_restore_tuples
Applying strategy: csv_numerize
Applying strategy: csv_drop_unknown
Applying strategy: set_biosphere_type
Applying strategy: drop_unspecified_subcategories
Applying strategy: link_iterable_by_fields
Applying strategy: drop_falsey_uncertainty_fields_but_keep_zeros
Applying strategy: convert_uncertainty_types_to_integers
Applied 8 strategies in 0.00 seconds
Wrote 1 LCIA methods with 2 characterization factors

```


评测阶段：`candidate`

- Test-body assertions failed; their cause may be code, fixtures or runtime configuration. Readiness is not established.

修复验证：通过，继续三层评测。

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/python-test.yml:test runs-on='ubuntu-latest'

错误：

```text
PlannerRequestError: Accepted evidence request incomplete at hard budget limit: documentation_urls; 1 queries remain unread. No final repair decision was requested.
```

停止原因：PlannerRequestError: Accepted evidence request incomplete at hard budget limit: documentation_urls; 1 queries remain unread. No final repair decision was requested.; exported the best observed candidate with matching validation and pinned base image.

测试覆盖配置：`repository`。
- `--runslow`：未启用，相应 marker 的测试按仓库规则跳过；来源 `tests/conftest.py:15`。
如需启用已识别的 pytest 覆盖开关，在新运行中使用 `--test-profile full`；测试范围在首次执行前固定。

导出候选与最后一次执行不同：上面的验收结论属于导出候选 `64d66df2eafb`；最后执行候选为 `85594125f251`。
最后一次执行的失败（不替代导出候选的验收结果）：

```text
ModuleNotFoundError: No module named 'fs
```

LLM 修复活动：局部提案请求 7 次，契约拒绝 0 次，实际执行修复 6 轮，外层重规划请求 0 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：1/5；实际候选执行：7 次，其中修复后执行 6 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

检查 evidence_query_completion、planner_evidence_incomplete 中的未读请求与预算原因，以及 planner_evidence_request 中的新增、缓存、分页证据和 planner_final_decision_required。取证停止不代表环境不可修复，也不是新的环境执行失败。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
