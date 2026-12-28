# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：证据不足；L2 测试收集：受阻；L3 测试执行：未执行。执行原因：Command exited with status 1 before a test session.。未进入第二阶段：Execution stopped at a controller, integrity or scope boundary.

- 状态：`candidate_inconclusive`
- 环境：`unknown`
- 测试：`blocked`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 证据不足 (insufficient_evidence) | scanned_files=194, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 受阻 (blocked) | collected=0, passed=0, failed=0, errors=0, skipped=0 |
| L3 测试执行 | 未执行 (not_run) | — |

## 分层原因

L1 导入检查：

```text
Collection did not finish successfully; resolved individual imports do not establish complete L1 coverage.
```

L2 测试收集：

```text
Command exited with status 1 before a test session.
Interpreter: /opt/venv/bin/python
ML:running k-nn with k=29
INFO:PML:embedding dimensionality is 5
INFO:PML:running k-nn with k=29
INFO:PML:embedding dimensionality is 5
...........[W1227 14:55:18.023732326 NNPACK.cpp:61] Could not initialize NNPACK! Reason: Unsupported hardware.
/opt/venv/lib/python3.8/site-packages/torchvision/models/_utils.py:208: UserWarning: The parameter 'pretrained' is deprecated since 0.13 and may be removed in the future, please use 'weights' instead.
  warnings.warn(
/opt/venv/lib/python3.8/site-packages/torchvision/models/_utils.py:223: UserWarning: Arguments other than a weight enum or `None` for 'weights' are deprecated since 0.13 and may be removed in the future. The current behavior is equivalent to passing `weights=ResNet18_Weights.IMAGENET1K_V1`. You can also use `weights=ResNet18_Weights.DEFAULT` to get the most up-to-date weights.
  warnings.warn(msg)
..............
======================================================================
ERROR: test_metric_loss_only (tests.trainers.test_metric_loss_only.TestMetricLossOnly)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/workspace/tests/trainers/test_metric_loss_only.py", line 141, in test_metric_loss_only
    end_of_epoch_hook = hooks.end_of_epoch_hook(
TypeError: end_of_epoch_hook() got an unexpected keyword argument 'test_interval'

----------------------------------------------------------------------
Ran 176 tests in 452.538s

FAILED (errors=1, skipped=2)

```

L3 测试执行：

```text
Collection did not produce a complete nonempty suite.
```


评测阶段：`candidate`

- Failures require further diagnosis; they do not establish that the environment is ready.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

停止原因：Execution stopped at a controller, integrity or scope boundary.

双层修复消融已开启。已用 4/10 轮，其中 2 次回复未通过检查。本次构建执行了 2 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
