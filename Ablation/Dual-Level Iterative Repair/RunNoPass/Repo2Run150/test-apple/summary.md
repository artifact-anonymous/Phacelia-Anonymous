# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。执行原因：AssertionError: assert 'search_stock' == 'set_wifi_status'。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

- 状态：`candidate_inconclusive`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=63, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=71, passed=0, failed=0, errors=0, skipped=1, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=71, passed=70, failed=1, errors=0, skipped=1, xfailed=0, xpassed=0 |

## 分层原因

L3 测试执行：

```text
AssertionError: assert 'search_stock' == 'set_wifi_status'
tests/roles/execution_environment_test.py:289: in test_invalid_parallel_tool_call
    assert "search_stock" == df[-2]["openai_function_name"][0]
E   AssertionError: assert 'search_stock' == 'set_wifi_status'
E     
E     - set_wifi_status
E     + search_stock
```


评测阶段：`candidate`

- Test-body assertions failed; their cause may be code, fixtures or runtime configuration. Readiness is not established.

资源清理警告：
- checkpoint-cleanup-checkpoint-19e59b044ec1: Error response from daemon: No such image: repo-env-agent:checkpoint-19e59b044ec1

- checkpoint-cleanup-checkpoint-1a113b948565: Error response from daemon: No such image: repo-env-agent:checkpoint-1a113b948565

- checkpoint-cleanup-checkpoint-1a8bc1473d59: Error response from daemon: No such image: repo-env-agent:checkpoint-1a8bc1473d59

- checkpoint-cleanup-checkpoint-1d4ee72e95f9: Error response from daemon: No such image: repo-env-agent:checkpoint-1d4ee72e95f9

- checkpoint-cleanup-checkpoint-37ccf1f83dcb: Error response from daemon: No such image: repo-env-agent:checkpoint-37ccf1f83dcb

- checkpoint-cleanup-checkpoint-467c8db8bb6a: Error response from daemon: No such image: repo-env-agent:checkpoint-467c8db8bb6a

- checkpoint-cleanup-checkpoint-5c67c6e301c0: Error response from daemon: No such image: repo-env-agent:checkpoint-5c67c6e301c0

- checkpoint-cleanup-checkpoint-61e214a304a1: Error response from daemon: No such image: repo-env-agent:checkpoint-61e214a304a1

- checkpoint-cleanup-checkpoint-84f927d393d1: Error response from daemon: No such image: repo-env-agent:checkpoint-84f927d393d1

- checkpoint-cleanup-checkpoint-b941c871d2e2: Error response from daemon: No such image: repo-env-agent:checkpoint-b941c871d2e2

- checkpoint-cleanup-checkpoint-cc9124362e81: Error response from daemon: No such image: repo-env-agent:checkpoint-cc9124362e81

- checkpoint-cleanup-checkpoint-eb77f53aae73: Error response from daemon: No such image: repo-env-agent:checkpoint-eb77f53aae73

- checkpoint-cleanup-checkpoint-edc66b02696d: Error response from daemon: No such image: repo-env-agent:checkpoint-edc66b02696d

- image-cleanup-candidate-cace18906c2d: Error response from daemon: No such image: repo-env-agent:candidate-cace18906c2d

- image-cleanup-candidate-5336f842be6b: Error response from daemon: No such image: repo-env-agent:candidate-5336f842be6b

- image-cleanup-candidate-32174c942ab4: Error response from daemon: No such image: repo-env-agent:candidate-32174c942ab4


仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 7 次回复未通过检查。本次构建执行了 3 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
