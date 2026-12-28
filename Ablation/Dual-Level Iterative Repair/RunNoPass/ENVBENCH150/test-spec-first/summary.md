# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。执行原因：Network interruption before the test session started while fetching the package index for poetry-core. No tests were executed in this phase.。未进入第二阶段：Execution stopped at a controller, integrity or scope boundary.

- 状态：`candidate_failed`
- 环境：`broken`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=89, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=1592, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=0, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因

L3 测试执行：

```text
Native command failed: /opt/venv/bin/tox; exit 1; Python /opt/venv/bin/python
L3 source verification: Execution temporary configuration differs from the verified collection
```


评测阶段：`candidate`

- pip check reported 1 dependency conflict in /workspace/.tox/py38-min/bin/python (test_session, collect.pip_check). cryptography 47.0.0 has requirement typing-extensions>=4.13.2; python_full_version < "3.11", but you have typing-extensions 4.6.1.
- pip check reported 1 dependency conflict in /workspace/.tox/py38-pypi/bin/python (test_session, collect.pip_check). poetry 1.8.5 has requirement virtualenv<21.0.0,>=20.26.6, but you have virtualenv 21.4.3.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/pipeline.yml:test runs-on='ubuntu-latest'

停止原因：Execution stopped at a controller, integrity or scope boundary.

双层修复消融已开启。已用 5/10 轮，其中 0 次回复未通过检查。本次构建执行了 5 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
