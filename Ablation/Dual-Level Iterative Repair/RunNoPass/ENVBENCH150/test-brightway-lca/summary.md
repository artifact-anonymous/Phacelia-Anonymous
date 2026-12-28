# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：证据不足；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：环境与依赖检查。执行原因：bw2io source metadata declares 0.9.dev28 at /workspace/bw2io.egg-info/PKG-INFO, but /opt/venv/bin/python has 0.9.17 at /opt/venv/lib/python3.11/site-packages/bw2io-0.9.17.dist-info/METADATA. Source imports and pip check can still pass with this mixed project identity.。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

- 状态：`candidate_failed`
- 环境：`broken`
- 测试：`not_run`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 证据不足 (insufficient_evidence) | scanned_files=110, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 未执行 (not_run) | — |
| L3 测试执行 | 未执行 (not_run) | — |

## 分层原因

L1 导入检查：

```text
Test collection did not start; runtime evidence for L1 is unavailable.
```

L2 测试收集：

```text
project_distribution_mismatch: bw2io source metadata declares 0.9.dev28 at /workspace/bw2io.egg-info/PKG-INFO, but /opt/venv/bin/python has 0.9.17 at /opt/venv/lib/python3.11/site-packages/bw2io-0.9.17.dist-info/METADATA. Source imports and pip check can still pass with this mixed project identity.
```

L3 测试执行：

```text
project_distribution_mismatch: bw2io source metadata declares 0.9.dev28 at /workspace/bw2io.egg-info/PKG-INFO, but /opt/venv/bin/python has 0.9.17 at /opt/venv/lib/python3.11/site-packages/bw2io-0.9.17.dist-info/METADATA. Source imports and pip check can still pass with this mixed project identity.
```


评测阶段：`candidate`

- Executed checks identify a dependency, executable, ABI/library or Python-version failure.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

停止原因：Vanilla repair budget exhausted after 10 replies.

测试覆盖配置：`repository`。
- `--runslow`：未启用，相应 marker 的测试按仓库规则跳过；来源 `tests/conftest.py:15`。
如需启用已识别的 pytest 覆盖开关，在新运行中使用 `--test-profile full`；测试范围在首次执行前固定。

双层修复消融已开启。已用 10/10 轮，其中 6 次回复未通过检查。本次构建执行了 4 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
