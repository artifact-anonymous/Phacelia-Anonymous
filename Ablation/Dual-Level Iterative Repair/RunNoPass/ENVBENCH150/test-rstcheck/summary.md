# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。执行原因：Observed exception sites (100/100 failure records): /workspace/tests/integration_tests/conftest.py:25 × 98, /workspace/tests/integration_tests/cli_test.py:189 × 2。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

- 状态：`candidate_inconclusive`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=8, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=310, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=310, passed=35, failed=5, errors=243, skipped=27, xfailed=0, xpassed=0 |

## 分层原因

L3 测试执行：

```text
Observed exception sites (100/100 failure records): /workspace/tests/integration_tests/conftest.py:25 × 98, /workspace/tests/integration_tests/cli_test.py:189 × 2
TypeError: CliRunner.__init__() got an unexpected keyword argument 'mix_stderr'
@pytest.fixture(name="cli_runner")
    def cli_runner_fixture() -> typer.testing.CliRunner:
        """Create CLI Test Runner."""
>       return typer.testing.CliRunner(mix_stderr=True)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       TypeError: CliRunner.__init__() got an unexpected keyword argument 'mix_stderr'


tests/integration_tests/conftest.py:25: TypeError
```


评测阶段：`candidate`

- Failures require further diagnosis; they do not establish that the environment is ready.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/test.yml:build runs-on='ubuntu-latest'

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 0 次回复未通过检查。本次构建执行了 10 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
