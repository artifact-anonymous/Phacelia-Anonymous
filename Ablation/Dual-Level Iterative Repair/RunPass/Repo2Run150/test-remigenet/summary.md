# 运行结果

独立环境验收通过。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：通过。

- 状态：`verified`
- 环境：`ready`
- 测试：`passed`
- 独立验收通过：`true`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=1, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | CI 步骤（非测试用例）：collected=1, passed=0, failed=0, errors=0, skipped=0 |
| L3 测试执行 | 通过 (passed) | CI 步骤（非测试用例）：collected=1, passed=1, failed=0, errors=0, skipped=0 |

## 分层原因

L2 测试收集：

```text
Source-authored CI step validation; counts describe CI steps, not test cases.
```

L3 测试执行：

```text
Source-authored CI step validation; counts describe CI steps, not test cases.
```


评测阶段：`independent_replay`

- Inventory, script import screening, source-declared scope and all CI steps passed; counts describe CI steps, not native test cases.

资源清理警告：
- checkpoint-cleanup-checkpoint-7057f7bdd318: Error response from daemon: No such image: repo-env-agent:checkpoint-7057f7bdd318

- checkpoint-cleanup-checkpoint-9d0807f16b2c: Error response from daemon: No such image: repo-env-agent:checkpoint-9d0807f16b2c

- checkpoint-cleanup-checkpoint-063fd1766a8c: Error response from daemon: No such image: repo-env-agent:checkpoint-063fd1766a8c

- checkpoint-cleanup-checkpoint-7a1b0c28a9b4: Error response from daemon: No such image: repo-env-agent:checkpoint-7a1b0c28a9b4

- checkpoint-cleanup-checkpoint-88a54ab2ac52: Error response from daemon: No such image: repo-env-agent:checkpoint-88a54ab2ac52

- checkpoint-cleanup-checkpoint-8a1b1ed98ffc: Error response from daemon: No such image: repo-env-agent:checkpoint-8a1b1ed98ffc

- checkpoint-cleanup-checkpoint-c8ba3ea9331d: Error response from daemon: No such image: repo-env-agent:checkpoint-c8ba3ea9331d


双层修复消融已开启。已用 0/10 轮，其中 0 次回复未通过检查。本次构建执行了 0 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 evaluation/logs/validation.json。
