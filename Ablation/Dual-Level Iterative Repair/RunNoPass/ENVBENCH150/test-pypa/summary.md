# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：有待核实项；L2 测试收集：受阻；L3 测试执行：未执行。执行原因：Native command failed: /workspace/.tox/types/bin/python /workspace/.tox/types/bin/mypy --html-report mypy --txt-report mypy twine; exit 1; Python /workspace/.tox/types/bin/python。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

- 状态：`candidate_inconclusive`
- 环境：`unknown`
- 测试：`blocked`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 有待核实项 (findings) | scanned_files=31, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 受阻 (blocked) | collected=0, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 未执行 (not_run) | — |

## 分层原因

L1 导入检查：

```text
Static unresolved imports (16): build, importlib_metadata, keyring, pkginfo, pretend, readme_renderer.rst, requests, requests_toolbelt, requests_toolbelt.utils, rfc3986, rich, rich.highlighter
静态扫描未解析模块：build, importlib_metadata, keyring, pkginfo, pretend, readme_renderer.rst, requests, requests_toolbelt, requests_toolbelt.utils, rfc3986, rich, rich.highlighter, rich.logging, rich.progress, rich.theme, urllib3；不等同于这些包都必须安装。
```

L2 测试收集：

```text
Native command failed: /workspace/.tox/types/bin/python /workspace/.tox/types/bin/mypy --html-report mypy --txt-report mypy twine; exit 1; Python /workspace/.tox/types/bin/python
```

L3 测试执行：

```text
Collection did not produce a complete nonempty suite.
```


评测阶段：`candidate`

- Failures require further diagnosis; they do not establish that the environment is ready.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/main.yml:test runs-on='ubuntu-latest'

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 3 次回复未通过检查。本次构建执行了 7 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
