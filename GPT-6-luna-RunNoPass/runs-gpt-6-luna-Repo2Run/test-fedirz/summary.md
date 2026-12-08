# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。执行原因：tests/model_manager_test.py:85: in test_model_cant_be_unloaded_when_used。未进入第二阶段：外层策略取证或决策额度已用尽，未产生可准入方案；保留实际候选结果与诊断缺口。

- 状态：`evidence_exhausted`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=25, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=56, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=56, passed=55, failed=1, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因

L3 测试执行：

```text
tests/model_manager_test.py:85: in test_model_cant_be_unloaded_when_used
tests/model_manager_test.py:85: in test_model_cant_be_unloaded_when_used
    assert res.status_code == 409
E   assert 404 == 409
E    +  where 404 = <Response [404 Not Found]>.status_code
INFO     httpx:_client.py:1786 HTTP Request: DELETE http://test/api/ps/Systran/faster-whisper-tiny.en "HTTP/1.1 404 Not Found"
```


评测阶段：`candidate`

- Test-body assertions failed; their cause may be code, fixtures or runtime configuration. Readiness is not established.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/test.yaml:pytest runs-on='ubuntu-latest'

错误：

```text
PlannerRequestError: Research limit reached with explicit unresolved diagnostic gaps; existing test failures and candidate evidence are retained.
```

停止原因：外层策略取证或决策额度已用尽，未产生可准入方案；保留实际候选结果与诊断缺口。

LLM 修复活动：局部提案请求 0 次，契约拒绝 1 次，实际执行修复 0 轮，外层重规划请求 1 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：1/5；实际候选执行：1 次，其中修复后执行 0 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

按 diagnostic_gaps 检查缺少的运行时或源码事实；后续观察建议尚未执行，原有测试失败仍然保留。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
