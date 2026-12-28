# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：证据不足；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：环境与依赖检查。执行原因：cantools source metadata declares 39.4.6.dev4+g2c92c60f2 at /workspace/src/cantools.egg-info/PKG-INFO, but /opt/venv/bin/python has 39.4.6.dev4+g2c92c60f at /opt/venv/lib/python3.12/site-packages/cantools-39.4.6.dev4+g2c92c60f.dist-info/METADATA. Source imports and pip check can still pass with this mixed project identity.。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

- 状态：`candidate_failed`
- 环境：`broken`
- 测试：`not_run`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 证据不足 (insufficient_evidence) | scanned_files=70, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 未执行 (not_run) | — |
| L3 测试执行 | 未执行 (not_run) | — |

## 分层原因

L1 导入检查：

```text
Test collection did not start; runtime evidence for L1 is unavailable.
```

L2 测试收集：

```text
project_distribution_mismatch: cantools source metadata declares 39.4.6.dev4+g2c92c60f2 at /workspace/src/cantools.egg-info/PKG-INFO, but /opt/venv/bin/python has 39.4.6.dev4+g2c92c60f at /opt/venv/lib/python3.12/site-packages/cantools-39.4.6.dev4+g2c92c60f.dist-info/METADATA. Source imports and pip check can still pass with this mixed project identity.
```

L3 测试执行：

```text
project_distribution_mismatch: cantools source metadata declares 39.4.6.dev4+g2c92c60f2 at /workspace/src/cantools.egg-info/PKG-INFO, but /opt/venv/bin/python has 39.4.6.dev4+g2c92c60f at /opt/venv/lib/python3.12/site-packages/cantools-39.4.6.dev4+g2c92c60f.dist-info/METADATA. Source imports and pip check can still pass with this mixed project identity.
```


评测阶段：`candidate`

- Executed checks identify a dependency, executable, ABI/library or Python-version failure.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/pythonpackage.yml:test runs-on='ubuntu-latest'

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 5 次回复未通过检查。本次构建执行了 5 个修复方案。
每轮只请求一次修复回复。无效和重复方案占用轮数，冻结复验沿用剩余额度。

Review the recorded repair/service evidence and rerun the builder in a new output directory.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
