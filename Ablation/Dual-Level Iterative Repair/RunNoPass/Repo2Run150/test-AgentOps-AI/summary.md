# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。执行原因：15 failed test(s) launched a child with a terminal prompt and input failure. tests/test_cli_init.py::CLIInitTest::test_init_command — termios.error: (25, 'Inappropriate ioctl for device')。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

- 状态：`candidate_inconclusive`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=41, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=222, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=222, passed=162, failed=15, errors=0, skipped=45, xfailed=0, xpassed=0 |

## 分层原因

L3 测试执行：

```text
Observed exception sites (15/15 failure records): /opt/env-agent-python/cpython-3.10.17-linux-x86_64-gnu/lib/python3.10/unittest/case.py:838 × 4, /usr/local/lib/python3.11/unittest/case.py:866 × 4, /opt/env-agent-python/cpython-3.12.10-linux-x86_64-gnu/lib/python3.12/unittest/case.py:878 × 4, /opt/env-agent-python/cpython-3.10.17-linux-x86_64-gnu/lib/python3.10/unittest/case.py:675 × 1
AssertionError: 1 != 0
ll last):
  File "/opt/env-agent-python/cpython-3.10.17-linux-x86_64-gnu/lib/python3.10/runpy.py", line 196, in _run_module_as_main
    return _run_code(code, main_globals, None,
  File "/opt/env-agent-python/cpython-3.10.17-linux-x86_64-gnu/lib/python3.10/runpy.py", line 86, in _run_code
    exec(code, run_globals)
  File "/workspace/.tox/py310/lib/python3.10/site-packages/agentstack/main.py", line 139, in <module>
    main()
  File "/workspace/.tox/py310/lib/python3.10/site-packages/agentstack/main.py", line 97, in main
    check_for_updates(update_requested=args.command in ('update', 'u'))
  File "/workspace/.tox/py310/lib/python3.10/site-packages/agentstack/update.py", line 122, in check_for_updates
    if inquirer.confirm(
  File "/workspace/.tox/py310/lib/python3.10/site-packages/inquirer/shortcuts.py", line 26, in confirm
    return render.render(question)
  File "/workspace/.tox/py310/lib/python3.10/site-packages/inquirer/render/console/__init__.py", line 38, in render
    return self._event_loop(render)
  File "/workspace/.tox/py310/lib/python3.10/site-packages/inquirer/render/console/__init__.py", line 52, in _event_loop
    self._process_input(render)
  File "/workspace/.tox/py310/lib/python3.10/site-packages/inquirer/render/console/__init__.py", line 107, in _process_input
    ev = self._event_gen.next()
  File "/workspace/.tox/py310/lib/python3.10/site-packages/inquirer/events.py", line 22, in next
    return KeyPressed(self._key_gen())
  File "/workspace/.tox/py310/lib/python3.10/site-packages/readchar/_posix_read.py", line 34, in readkey
    c1 = readchar()
  File "/workspace/.tox/py310/lib/python3.10/site-packages/readchar/_posix_read.py", line 18, in readchar
    old_settings = termios.tcgetattr(fd)
termios.error: (25, 'Inappropriate ioctl for device')

```


评测阶段：`candidate`

- 15 failed test(s) launched a child with a terminal prompt and input failure. tests/test_cli_init.py::CLIInitTest::test_init_command — termios.error: (25, 'Inappropriate ioctl for device')
- Failures require further diagnosis; they do not establish that the environment is ready.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/python-testing.yml:build runs-on='ubuntu-latest'

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 3 次回复未通过检查。本次构建执行了 7 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
