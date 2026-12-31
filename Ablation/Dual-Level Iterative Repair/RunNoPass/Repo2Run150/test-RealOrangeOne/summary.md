# 运行结果

候选基线三层已通过，当前冻结重建尚未通过，尚未独立验收。当前冻结候选：L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：受阻。执行原因：Observed exception sites (2/2 failure records): /usr/local/lib/python3.8/unittest/case.py:905 × 1, /usr/local/lib/python3.8/subprocess.py:1814 × 1。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

- 状态：`export_repair_pending`
- 环境：`unknown`
- 测试：`blocked`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=24, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=154, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 受阻 (blocked) | collected=154, passed=147, failed=0, errors=1, skipped=6, xfailed=0, xpassed=0 |

## 候选基线验证

以下是冻结前保存的候选基线结果；当前冻结重建与独立验收仍以各自实际执行结果为准。

计划 SHA256：`c9e4cd72d9c57cf3e530cd7d531c612f4a24223e1555c5920515b084fec3fb83`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | passed | scanned_files=24, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | passed | collected=154, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | passed | collected=154, passed=148, failed=0, errors=0, skipped=6, xfailed=0, xpassed=0 |

## 分层原因

L3 测试执行：

```text
Observed exception sites (2/2 failure records): /usr/local/lib/python3.8/unittest/case.py:905 × 1, /usr/local/lib/python3.8/subprocess.py:1814 × 1
Traceback (most recent call last):
Traceback (most recent call last):
  File "/workspace/tests/tests/test_database_backend.py", line 1294, in test_interrupt_signals
    process.wait(timeout=2)
  File "/usr/local/lib/python3.8/subprocess.py", line 1083, in wait
    return self._wait(timeout=timeout)
  File "/usr/local/lib/python3.8/subprocess.py", line 1814, in _wait
    raise TimeoutExpired(self.args, timeout)
subprocess.TimeoutExpired: Command '['/opt/venv/bin/python', '-m', 'manage', 'db_worker', '--verbosity', '3', '--no-startup-delay']' timed out after 2 seconds

```


评测阶段：`candidate`

- Failures require further diagnosis; they do not establish that the environment is ready.
- Clean frozen replay of the immutable L3 baseline is still pending; independent acceptance has not run.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 8 次回复未通过检查。本次构建执行了 2 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

All 10 repair replies have been used. Inspect the final frozen verification in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
