# 运行结果

独立验收未通过。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：通过。

- 状态：`dependency_replay_drift`
- 环境：`unknown`
- 测试：`passed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=6, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=55, passed=0, failed=0, errors=0, skipped=0 |
| L3 测试执行 | 通过 (passed) | collected=55, passed=54, failed=0, errors=0, skipped=1 |

## 分层原因


评测阶段：`independent_replay`

- Failures require further diagnosis; they do not establish that the environment is ready.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。
