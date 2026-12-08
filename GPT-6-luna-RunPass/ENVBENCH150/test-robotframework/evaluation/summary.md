# 运行结果

独立环境验收通过。L1 导入检查：有待核实项；L2 测试收集：通过；L3 测试执行：通过。

- 状态：`verified`
- 环境：`ready`
- 测试：`passed`
- 独立验收通过：`true`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 有待核实项 (findings) | scanned_files=322, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=2201, passed=0, failed=0, errors=0, skipped=0 |
| L3 测试执行 | 通过 (passed) | collected=2201, passed=2201, failed=0, errors=0, skipped=0 |

## 分层原因

L1 导入检查：

```text
静态扫描未解析模块：ArgumentsPython, classes, parsing_test_utils, test_jsmodelbuilders, test_resultbuilder, thread_resources；不等同于这些包都必须安装。
```


评测阶段：`independent_replay`

- Inventory, import screening, collection and executed tests passed.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。
