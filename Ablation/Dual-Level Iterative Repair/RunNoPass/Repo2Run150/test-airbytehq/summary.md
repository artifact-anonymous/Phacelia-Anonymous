# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。执行原因：Observed exception sites (100/100 failure records): /workspace/tests/integration_tests/test_lowcode_connectors.py:40 × 77, /workspace/airbyte/secrets/util.py:83 × 23。未进入第二阶段：候选验证尚未通过。自动修复受阻：模型接口请求失败，已请求 5 次。

- 状态：`error`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=131, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=735, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=735, passed=320, failed=336, errors=55, skipped=24, xfailed=0, xpassed=0 |

## 分层原因

L3 测试执行：

```text
Observed exception sites (100/100 failure records): /workspace/tests/integration_tests/test_lowcode_connectors.py:40 × 77, /workspace/airbyte/secrets/util.py:83 × 23
PyAirbyteSecretNotFoundError: Secret not found.
tests/integration_tests/conftest.py:26: in ci_secret_manager
    secret = ab.get_secret("GCP_GSM_CREDENTIALS")
airbyte/secrets/util.py:83: in get_secret
    raise exc.PyAirbyteSecretNotFoundError(
E   airbyte.exceptions.PyAirbyteSecretNotFoundError: Secret not found. (PyAirbyteSecretNotFoundError)
E   ------------------------------------------------------------
E   PyAirbyteSecretNotFoundError: Secret not found.
E       Secret Name: 'GCP_GSM_CREDENTIALS'
E       Sources: ['env', 'dotenv']
```


评测阶段：`candidate`

- Failures require further diagnosis; they do not establish that the environment is ready.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

错误：

```text
PlannerRequestError: OSError: Tunnel connection failed: 503 Service Unavailable
```

停止原因：模型修复请求失败；候选尚未完成验收，已保留实际执行结果。

双层修复消融已开启。已用 4/10 轮，其中 0 次回复未通过检查。本次构建执行了 4 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

根据 repair_blocker 检查模型供应商连接或配置；恢复后在新输出目录重试。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
