# 运行结果

独立环境验收通过。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：通过。

- 状态：`verified`
- 环境：`ready`
- 测试：`passed`
- 独立验收通过：`true`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=11, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=55, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 通过 (passed) | collected=55, passed=54, failed=0, errors=0, skipped=1, xfailed=0, xpassed=0 |

## 分层原因

L1 导入检查：

```text
Runtime-confirmed import sites: tests.fsm.test_regex
已实际导入（已观测位置）：tests.fsm.test_regex
```


评测阶段：`independent_replay`

- Inventory, import screening, collection and executed tests passed.

双层修复消融已开启。已用 7/10 轮，其中 4 次回复未通过检查。本次构建执行了 3 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 evaluation/logs/validation.json。
