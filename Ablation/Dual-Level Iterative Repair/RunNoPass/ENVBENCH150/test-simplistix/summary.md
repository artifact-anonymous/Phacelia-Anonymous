# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：有待核实项；L2 测试收集：失败；L3 测试执行：未执行。执行原因：_pytest.config.ConftestImportFailure: ModuleNotFoundError: No module named 'sybil.parsers.rest' (from /workspace/conftest.py)。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

- 状态：`candidate_failed`
- 环境：`broken`
- 测试：`blocked`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 有待核实项 (findings) | scanned_files=55, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 失败 (failed) | collected=0, passed=0, failed=0, errors=1, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 未执行 (not_run) | — |

## 分层原因

L1 导入检查：

```text
Static unresolved imports (9): constantly, django.contrib.auth.models, django.core.exceptions, django.db, django.db.models, sybil.parsers.rest.lexers, twisted.logger, twisted.python.failure, twisted.trial.unittest
静态扫描未解析模块：constantly, django.contrib.auth.models, django.core.exceptions, django.db, django.db.models, sybil.parsers.rest.lexers, twisted.logger, twisted.python.failure, twisted.trial.unittest；不等同于这些包都必须安装。
```

L2 测试收集：

```text
_pytest.config.ConftestImportFailure: ModuleNotFoundError: No module named 'sybil.parsers.rest' (from /workspace/conftest.py)
, line 983, in _find_and_load
  File "<frozen importlib._bootstrap>", line 967, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 677, in _load_unlocked
  File "/opt/venv/lib/python3.7/site-packages/_pytest/assertion/rewrite.py", line 186, in exec_module
    exec(co, module.__dict__)
  File "/workspace/conftest.py", line 10, in <module>
    from testfixtures.sybil import FileParser
  File "/workspace/testfixtures/sybil.py", line 7, in <module>
    from sybil.parsers.rest.lexers import DirectiveLexer
ModuleNotFoundError: No module named 'sybil.parsers.rest'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/opt/venv/lib/python3.7/site-packages/pluggy/_callers.py", line 80, in _multicall
    res = hook_impl.function(*args)
  File "/opt/venv/lib/python3.7/site-packages/_pytest/config/__init__.py", line 1159, in pytest_load_initial_conftests
    importmode=early_config.known_args_namespace.importmode,
  File "/opt/venv/lib/python3.7/site-packages/_pytest/config/__init__.py", line 563, in _set_initial_conftests
    self._try_load_conftest(anchor, importmode, rootpath)
  File "/opt/venv/lib/python3.7/site-packages/_pytest/config/__init__.py", line 580, in _try_load_conftest
    self._getconftestmodules(anchor, importmode, rootpath)
  File "/opt/venv/lib/python3.7/site-packages/_pytest/config/__init__.py", line 609, in _getconftestmodules
    mod = self._importconftest(conftestpath, importmode, rootpath)
  File "/opt/venv/lib/python3.7/site-packages/_pytest/config/__init__.py", line 645, in _importconftest
    raise ConftestImportFailure(conftestpath, exc_info) from e
_pytest.config.ConftestImportFailure: ModuleNotFoundError: No module named 'sybil.parsers.rest' (from /workspace/conftest.py)

Observed nested exceptions:
builtins.ModuleNotFoundError: No module named 'sybil.parsers.rest'
```

L3 测试执行：

```text
Collection did not produce a complete nonempty suite.
```


评测阶段：`candidate`

- Executed checks identify a dependency, executable, ABI/library or Python-version failure.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 3 次回复未通过检查。本次构建执行了 7 个修复方案。
每轮只请求一次修复回复。无效和重复方案占用轮数，冻结复验沿用剩余额度。

Review the recorded repair/service evidence and rerun the builder in a new output directory.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
