# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：证据不足；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：环境与依赖检查。执行原因：已识别 4 条依赖冲突，首条为 virtualenv 20.39.1 has requirement typing-extensions>=4.13.2; python_version < "3.11", but you have typing-extensions 4.9.0.。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

- 状态：`candidate_failed`
- 环境：`broken`
- 测试：`not_run`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 证据不足 (insufficient_evidence) | scanned_files=5, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 未执行 (not_run) | — |
| L3 测试执行 | 未执行 (not_run) | — |

## 分层原因

L1 导入检查：

```text
Test collection did not start; runtime evidence for L1 is unavailable.
```

L2 测试收集：

```text
dependency_conflict: virtualenv 20.39.1 has requirement typing-extensions>=4.13.2; python_version < "3.11", but you have typing-extensions 4.9.0.
poetry 1.7.1 has requirement platformdirs<4.0.0,>=3.0.0, but you have platformdirs 4.1.0.
cryptography 51.0.1 has requirement typing-extensions>=4.13.2; python_full_version < "3.11", but you have typing-extensions 4.9.0.
build 1.6.1 has requirement packaging>=24.0, but you have packaging 23.2.


```

L3 测试执行：

```text
dependency_conflict: virtualenv 20.39.1 has requirement typing-extensions>=4.13.2; python_version < "3.11", but you have typing-extensions 4.9.0.
poetry 1.7.1 has requirement platformdirs<4.0.0,>=3.0.0, but you have platformdirs 4.1.0.
cryptography 51.0.1 has requirement typing-extensions>=4.13.2; python_full_version < "3.11", but you have typing-extensions 4.9.0.
build 1.6.1 has requirement packaging>=24.0, but you have packaging 23.2.


```


评测阶段：`candidate`

- pip check reported incompatible or missing dependencies in /opt/venv/bin/python.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/python-package.yml:ci runs-on='ubuntu-22.04'

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 6 次回复未通过检查。本次构建执行了 4 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
