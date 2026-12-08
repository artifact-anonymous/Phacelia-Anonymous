# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：受阻。执行原因：ModuleNotFoundError: No module named 'temp_cifar_resnet_for_pytorch_metric_learning_test。未进入第二阶段：PlannerRequestError: Accepted evidence request incomplete at hard budget limit: evidence_characters; 1 queries remain unread. No final repair decision was requested.; exported the best observed candidate with matching validation and pinned base image.

- 状态：`evidence_exhausted`
- 环境：`broken`
- 测试：`blocked`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=194, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=176, passed=0, failed=0, errors=0, skipped=0 |
| L3 测试执行 | 受阻 (blocked) | collected=136, passed=133, failed=0, errors=1, skipped=2 |

## 分层原因

L3 测试执行：

```text
ModuleNotFoundError: No module named 'temp_cifar_resnet_for_pytorch_metric_learning_test
Traceback (most recent call last):
  File "/workspace/tests/trainers/test_metric_loss_only.py", line 88, in test_metric_loss_only
    from temp_cifar_resnet_for_pytorch_metric_learning_test import resnet
ModuleNotFoundError: No module named 'temp_cifar_resnet_for_pytorch_metric_learning_test'

```


评测阶段：`candidate`

- Executed checks identify a dependency, executable, ABI/library or Python-version failure.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/base_test_workflow.yml:call-base-test-workflow/build runs-on='ubuntu-latest'

错误：

```text
PlannerRequestError: Accepted evidence request incomplete at hard budget limit: evidence_characters; 1 queries remain unread. No final repair decision was requested.
```

停止原因：PlannerRequestError: Accepted evidence request incomplete at hard budget limit: evidence_characters; 1 queries remain unread. No final repair decision was requested.; exported the best observed candidate with matching validation and pinned base image.

LLM 修复活动：局部提案请求 6 次，契约拒绝 7 次，实际执行修复 1 轮，外层重规划请求 2 次、选中新策略 1 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：3/5；实际候选执行：3 次，其中修复后执行 1 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

检查 evidence_query_completion、planner_evidence_incomplete 中的未读请求与预算原因，以及 planner_evidence_request 中的新增、缓存、分页证据和 planner_final_decision_required。取证停止不代表环境不可修复，也不是新的环境执行失败。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
