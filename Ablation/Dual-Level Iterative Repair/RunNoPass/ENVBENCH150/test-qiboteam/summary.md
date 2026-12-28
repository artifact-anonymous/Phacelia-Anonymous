# 运行结果

独立验收未通过。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。执行原因：KeyError: (1, 2)。

- 状态：`completed_with_findings`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=160, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=1135, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=1134, passed=1133, failed=1, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因

L3 测试执行：

```text
KeyError: (1, 2)
tion time (sequence): 0.00223
INFO     qibo.config:platform.py:194 Minimal execution time (sequence): 0.00223
INFO     qibo.config:platform.py:194 Minimal execution time (sequence): 0.00219
INFO     qibo.config:platform.py:194 Minimal execution time (sequence): 0.00223
INFO     qibo.config:platform.py:194 Minimal execution time (sequence): 0.00223
INFO     qibo.config:platform.py:194 Minimal execution time (sequence): 0.00223
INFO     qibo.config:platform.py:194 Minimal execution time (sequence): 0.00219
INFO     qibo.config:platform.py:194 Minimal execution time (sequence): 0.00223
INFO     qibo.config:platform.py:194 Minimal execution time (sequence): 0.00223
INFO     qibo.config:platform.py:194 Minimal execution time (sequence): 0.00223
INFO     qibo.config:platform.py:194 Minimal execution time (sequence): 0.00219
INFO     qibo.config:platform.py:194 Minimal execution time (sequence): 0.00223
INFO     qibo.config:platform.py:194 Minimal execution time (sequence): 0.00223
INFO     qibo.config:platform.py:194 Minimal execution time (sequence): 0.00223
INFO     qibo.config:platform.py:194 Minimal execution time (sequence): 0.00219
INFO     qibo.config:platform.py:194 Minimal execution time (sequence): 0.00223
INFO     qibo.config:platform.py:194 Minimal execution time (sequence): 0.00223
INFO     qibo.config:platform.py:194 Minimal execution time (sequence): 0.00223
INFO     qibo.config:platform.py:194 Minimal execution time (sequence): 0.00219
INFO     qibo.config:platform.py:194 Minimal execution time (sequence): 0.00223
INFO     qibo.config:platform.py:194 Minimal execution time (sequence): 0.00223
INFO     qibo.config:platform.py:194 Minimal execution time (sequence): 0.00223
INFO     qibocal.config:operation.py:48 Finished acquisition_pulses in less than 1 second.
L3 source verification: Document source coverage is incomplete. Unobserved CI stages: step-11-test-1
```


评测阶段：`independent_replay`

- Failures require further diagnosis; they do not establish that the environment is ready.

双层修复消融已开启。已用 1/10 轮，其中 0 次回复未通过检查。本次构建执行了 1 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 evaluation/logs/validation.json。
