# 运行结果

候选基线三层已通过，当前冻结重建尚未通过，尚未独立验收。当前冻结候选：L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。执行原因：1 个用例超时：cheroot/test/test_ssl.py::test_tls_client_auth[0-True-not_localhost-pyopenssl]。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

- 状态：`export_repair_pending`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=25, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=186, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=186, passed=182, failed=0, errors=0, skipped=0, xfailed=3, xpassed=0 |

## 候选基线验证

以下是冻结前保存的候选基线结果；当前冻结重建与独立验收仍以各自实际执行结果为准。

计划 SHA256：`0086d668966da64de547893fd29ad11c423ebd94fb3756d40808e2a4b62ee5da`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | passed | scanned_files=25, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | passed | collected=186, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | passed | collected=186, passed=183, failed=0, errors=0, skipped=0, xfailed=3, xpassed=0 |

## 分层原因

L3 测试执行：

```text
TestTimeout: exceeded 300.0 seconds
heroot/test/test_ssl.py::test_https_over_http_error[::] 
[gw3] [ 92%] PASSED cheroot/test/test_ssl.py::test_ssl_env[2-True-pyopenssl] 
cheroot/test/test_ssl.py::test_http_over_https_error[0.0.0.0-builtin] 
[gw1] [ 93%] PASSED cheroot/test/test_ssl.py::test_https_over_http_error[0.0.0.0] 
cheroot/test/test_ssl.py::test_http_over_https_error[0.0.0.0-pyopenssl] 
[gw8] [ 93%] PASSED cheroot/test/test_ssl.py::test_https_over_http_error[::] 
cheroot/test/test_ssl.py::test_http_over_https_error[::-builtin] 
cheroot/test/test_ssl.py::test_http_over_https_error[::-pyopenssl] 
cheroot/test/test_wsgi.py::test_connection_keepalive 
cheroot/test/test_wsgi.py::test_gateway_start_response_called_twice 
[gw6] [ 94%] PASSED cheroot/test/test_wsgi.py::test_gateway_start_response_called_twice 
cheroot/test/test_conn.py::test_100_Continue 
cheroot/test/test_wsgi.py::test_gateway_write_needs_start_response_called_before 
[gw2] [ 94%] PASSED cheroot/test/test_conn.py::test_100_Continue 
[gw9] [ 95%] PASSED cheroot/test/test_wsgi.py::test_gateway_write_needs_start_response_called_before 
cheroot/test/webtest.py::cheroot.test.webtest.WebCase.getPage 
[gw3] [ 95%] PASSED cheroot/test/webtest.py::cheroot.test.webtest.WebCase.getPage 
cheroot/test/webtest.py::cheroot.test.webtest.strip_netloc 
[gw1] [ 96%] PASSED cheroot/test/webtest.py::cheroot.test.webtest.strip_netloc 
[gw0] [ 96%] PASSED cheroot/test/test_ssl.py::test_http_over_https_error[0.0.0.0-pyopenssl] 
[gw4] [ 97%] PASSED cheroot/test/test_ssl.py::test_http_over_https_error[0.0.0.0-builtin] 
[gw10] [ 97%] PASSED cheroot/test/test_ssl.py::test_http_over_https_error[::-builtin] 
[gw7] [ 98%] PASSED cheroot/test/test_ssl.py::test_http_over_https_error[::-pyopenssl] 
[gw5] [ 98%] PASSED cheroot/test/test_wsgi.py::test_connection_keepalive 
```


评测阶段：`candidate`

- Failures require further diagnosis; they do not establish that the environment is ready.
- Clean frozen replay of the immutable L3 baseline is still pending; independent acceptance has not run.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 10 次回复未通过检查。本次构建执行了 0 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

All 10 repair replies have been used. Inspect the final frozen verification in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
