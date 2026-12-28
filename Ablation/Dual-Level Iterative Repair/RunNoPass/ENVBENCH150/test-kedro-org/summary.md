# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。执行原因：Observed exception sites (88/88 failure records): /workspace/tests/framework/cli/test_starters.py:229 × 74, /workspace/tests/framework/cli/test_starters.py:248 × 13, /workspace/tests/framework/cli/micropkg/test_micropkg_requirements.py:266 × 1。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

- 状态：`candidate_inconclusive`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=120, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=1527, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=1527, passed=1437, failed=88, errors=0, skipped=2, xfailed=0, xpassed=0 |

## 分层原因

L3 测试执行：

```text
Observed exception sites (88/88 failure records): /workspace/tests/framework/cli/test_starters.py:229 × 74, /workspace/tests/framework/cli/test_starters.py:248 × 13, /workspace/tests/framework/cli/micropkg/test_micropkg_requirements.py:266 × 1
Expected error/exit/output differs from observed behavior; prerequisite attribution is unverified.
ency specifier' in "DeprecationWarning: Command 'kedro micropkg package' is deprecated and will not be available from Kedro 0.20.0.\nCrea... specifier) or end\n    http://some.website.com/package.whl\n        ^\nRun with --verbose to see the full exception\n" or 'InvalidRequirement: Expected end or semicolon' in "DeprecationWarning: Command 'kedro micropkg package' is deprecated and will not be available from Kedro 0.20.0.\nCrea... specifier) or end\n    http://some.website.com/package.whl\n        ^\nRun with --verbose to see the full exception\n" or 'InvalidRequirement: Parse error' in "DeprecationWarning: Command 'kedro micropkg package' is deprecated and will not be available from Kedro 0.20.0.\nCrea... specifier) or end\n    http://some.website.com/package.whl\n        ^\nRun with --verbose to see the full exception\n")
E        +  where "DeprecationWarning: Command 'kedro micropkg package' is deprecated and will not be available from Kedro 0.20.0.\nCrea... specifier) or end\n    http://some.website.com/package.whl\n        ^\nRun with --verbose to see the full exception\n" = <Result SystemExit(1)>.output
E        +  and   "DeprecationWarning: Command 'kedro micropkg package' is deprecated and will not be available from Kedro 0.20.0.\nCrea... specifier) or end\n    http://some.website.com/package.whl\n        ^\nRun with --verbose to see the full exception\n" = <Result SystemExit(1)>.output
E        +  and   "DeprecationWarning: Command 'kedro micropkg package' is deprecated and will not be available from Kedro 0.20.0.\nCrea... specifier) or end\n    http://some.website.com/package.whl\n        ^\nRun with --verbose to see the full exception\n" = <Result SystemExit(1)>.output

/workspace/tests/framework/cli/micropkg/test_micropkg_requirements.py:266: AssertionError
```


评测阶段：`candidate`

- Failures require further diagnosis; they do not establish that the environment is ready.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/unit-tests.yml:unit-tests[1]/unit-tests runs-on='ubuntu-latest'

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 2 次回复未通过检查。本次构建执行了 8 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
