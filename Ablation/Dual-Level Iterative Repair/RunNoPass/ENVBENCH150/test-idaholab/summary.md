# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：受阻。执行原因：django.db.utils.OperationalError: no such table: ci_gitserver。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

- 状态：`candidate_inconclusive`
- 环境：`unknown`
- 测试：`blocked`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=123, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=462, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 受阻 (blocked) | collected=462, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因

L1 导入检查：

```text
Runtime-confirmed import sites: requests.packages.urllib3.exceptions
已实际导入（已观测位置）：requests.packages.urllib3.exceptions
```

L3 测试执行：

```text
django.db.utils.OperationalError: no such table: ci_gitserver
query.py", line 353, in _iterator
    yield from self._iterable_class(self, chunked_fetch=use_chunked_fetch, chunk_size=chunk_size)
  File "/opt/venv/lib/python3.8/site-packages/django/db/models/query.py", line 51, in __iter__
    results = compiler.execute_sql(chunked_fetch=self.chunked_fetch, chunk_size=self.chunk_size)
  File "/opt/venv/lib/python3.8/site-packages/django/db/models/sql/compiler.py", line 1175, in execute_sql
    cursor.execute(sql, params)
  File "/opt/venv/lib/python3.8/site-packages/django/db/backends/utils.py", line 66, in execute
    return self._execute_with_wrappers(sql, params, many=False, executor=self._execute)
  File "/opt/venv/lib/python3.8/site-packages/django/db/backends/utils.py", line 75, in _execute_with_wrappers
    return executor(sql, params, many, context)
  File "/opt/venv/lib/python3.8/site-packages/django/db/backends/utils.py", line 84, in _execute
    return self.cursor.execute(sql, params)
  File "/opt/venv/lib/python3.8/site-packages/django/db/utils.py", line 90, in __exit__
    raise dj_exc_value.with_traceback(traceback) from exc_value
  File "/opt/venv/lib/python3.8/site-packages/django/db/backends/utils.py", line 84, in _execute
    return self.cursor.execute(sql, params)
  File "/opt/venv/lib/python3.8/site-packages/django/db/backends/sqlite3/base.py", line 423, in execute
    return Database.Cursor.execute(self, query, params)
django.db.utils.OperationalError: no such table: ci_gitserver
make: *** [Makefile:20: test] Error 1

```


评测阶段：`candidate`

- Failures require further diagnosis; they do not establish that the environment is ready.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 0 次回复未通过检查。本次构建执行了 10 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
