# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：证据不足；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：环境与依赖检查。执行原因：已识别 2 条依赖冲突，首条为 wsproto 1.3.2 has requirement h11<1,>=0.16.0, but you have h11 0.14.0.。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

- 状态：`candidate_failed`
- 环境：`broken`
- 测试：`not_run`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 证据不足 (insufficient_evidence) | scanned_files=105, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 未执行 (not_run) | — |
| L3 测试执行 | 未执行 (not_run) | — |

## 分层原因

L1 导入检查：

```text
Test collection did not start; runtime evidence for L1 is unavailable.
```

L2 测试收集：

```text
dependency_conflict: wsproto 1.3.2 has requirement h11<1,>=0.16.0, but you have h11 0.14.0.
httpcore2 2.18.2 has requirement h11>=0.16, but you have h11 0.14.0.


```

L3 测试执行：

```text
dependency_conflict: wsproto 1.3.2 has requirement h11<1,>=0.16.0, but you have h11 0.14.0.
httpcore2 2.18.2 has requirement h11>=0.16, but you have h11 0.14.0.


```


评测阶段：`candidate`

- pip check reported incompatible or missing dependencies in /opt/venv/bin/python.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/python-package.yml:build runs-on='ubuntu-latest'

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 6 次回复未通过检查。本次构建执行了 4 个修复方案。
每轮只请求一次修复回复。无效和重复方案占用轮数，冻结复验沿用剩余额度。

Review the recorded repair/service evidence and rerun the builder in a new output directory.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
