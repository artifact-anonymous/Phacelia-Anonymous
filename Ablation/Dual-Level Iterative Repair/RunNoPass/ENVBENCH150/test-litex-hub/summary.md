# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：受阻。执行原因：s": [{"kind": "write_open_request", "at": 6331.977368847, "thread": 140737473230656, "owner": {"parent_nodeid": null, "nodeid": null, "selection_sha256": null, "session": {"cwd": ".", "environment": "3.9.25", "python": "3.9.25", "implementation": "CPython", "name": null}, "python": "/opt/venv/bin/python3"}, "producer": [{"path": "litex_boards/targets/simple.py", "line": 66, "sha256": "1a097785754f。未进入第二阶段：Execution stopped at a controller, integrity or scope boundary.

- 状态：`candidate_inconclusive`
- 环境：`unknown`
- 测试：`blocked`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=3, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=2, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 受阻 (blocked) | — |

## 分层原因

L3 测试执行：

```text
s": [{"kind": "write_open_request", "at": 6331.977368847, "thread": 140737473230656, "owner": {"parent_nodeid": null, "nodeid": null, "selection_sha256": null, "session": {"cwd": ".", "environment": "3.9.25", "python": "3.9.25", "implementation": "CPython", "name": null}, "python": "/opt/venv/bin/python3"}, "producer": [{"path": "litex_boards/targets/simple.py", "line": 66, "sha256": "1a097785754fbf979a6516245de3da3806e746010f0d6f848ed2204af165d1d6", "manifest_match": true}, {"path": "litex_boards/targets/simple.py", "line": 73, "sha256": "1a097785754fbf979a6516245de3da3806e746010f0d6f848ed2204af165d1d6", "manifest_match": true}], "successful_write_verified": false}], "loads": [], "protected_source": false, "final": {"sha256": "d6c8f00cdc03a75f53c7b4882658a1690587a01357dc34f8a7bdf970a1542764", "bytes": 107, "mode": 420}, "path": "build/antmicro_lpddr4_test_board/gateware/build_antmicro_lpddr4_test_board.sh", "process_instance": "runtime-3063-6331275853181", "python": "/opt/venv/bin/python3", "pid": 3063, "manifest_sha256": "197c7c7058195e3f800a5f590440deacd0dd716ed3dfe82a264f638fe2c30196", "inherited_test_owner": {"parent_nodeid": "test.test_targets.TestTargets.test_platforms", "nodeid": "test.test_targets.TestTargets.test_platforms (platform='antmicro_lpddr4_test_board')", "selection_sha256": "302b73f40d91c361e820b010d645a616a756da4f864527abe1cdebe96714d0df", "session": {"cwd": ".", "environment": "3.9.25", "python": "3.9.25", "implementation": "CPython", "name": null}, "python": "/opt/venv/bin/python3"}, "process_complete": true, "phase": "test_execution", "execution_end_state": {"absent": true}, "verification": {"status": "partial", "producer_bound": false, "completed_write_matches_final": false, "loads_match_final": null, "acceptance_waived": false}}], "instruction": "Requests, completed writes, compile inputs and final file identities are distinct observations. Unmatched writers and missing receipts remain unknown; these records do not authorize new source."}}}
```


评测阶段：`candidate`

- Failures require further diagnosis; they do not establish that the environment is ready.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/ci.yml:build runs-on='ubuntu-20.04'

停止原因：Execution stopped at a controller, integrity or scope boundary.

双层修复消融已开启。已用 1/10 轮，其中 0 次回复未通过检查。本次构建执行了 1 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
