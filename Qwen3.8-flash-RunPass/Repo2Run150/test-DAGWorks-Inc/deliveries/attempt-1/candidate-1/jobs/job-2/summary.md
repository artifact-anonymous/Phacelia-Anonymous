# 运行结果

候选环境检查通过，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：通过。

- 状态：`passed`
- 环境：`ready`
- 测试：`passed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=64, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=378, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 通过 (passed) | collected=378, passed=378, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因


评测阶段：`candidate`

- Inventory, import screening, collection and executed tests passed.

修复验证：通过，继续三层评测。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
