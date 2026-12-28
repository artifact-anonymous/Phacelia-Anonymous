# 运行结果

候选基线三层已通过，当前冻结重建尚未通过，尚未独立验收。当前冻结候选：L1 导入检查：未执行；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：frozen_export_verification。执行原因：Insufficient time for a complete validation: 10647.1s remain, 11311.2s estimated including completion reserve。未进入第二阶段：Insufficient time for a complete validation: 10647.1s remain, 11311.2s estimated including completion reserve

- 状态：`validation_budget_insufficient`
- 环境：`insufficient_evidence`
- 测试：`not_run`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 未执行 (not_run) | — |
| L2 测试收集 | 未执行 (not_run) | — |
| L3 测试执行 | 未执行 (not_run) | — |

## 候选基线验证

以下是冻结前保存的候选基线结果；当前冻结重建与独立验收仍以各自实际执行结果为准。

计划 SHA256：`3bd88822c37fe135b3355c5f4bc656e93f764bcf4660200c3a3f83094951a243`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | passed | scanned_files=208, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | passed | collected=123, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | passed | collected=123, passed=123, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因

L1 导入检查：

```text
Insufficient time for a complete validation: 10647.1s remain, 11311.2s estimated including completion reserve
```

L2 测试收集：

```text
Insufficient time for a complete validation: 10647.1s remain, 11311.2s estimated including completion reserve
```

L3 测试执行：

```text
Insufficient time for a complete validation: 10647.1s remain, 11311.2s estimated including completion reserve
```


评测阶段：`candidate`

- Insufficient time for a complete validation: 10647.1s remain, 11311.2s estimated including completion reserve

资源清理警告：
- checkpoint-cleanup-checkpoint-4273ab8c8b3f: Error response from daemon: No such image: repo-env-agent:checkpoint-4273ab8c8b3f

- checkpoint-cleanup-checkpoint-6c4da0184bd4: Error response from daemon: No such image: repo-env-agent:checkpoint-6c4da0184bd4

- checkpoint-cleanup-checkpoint-7da7d3f67e21: Error response from daemon: No such image: repo-env-agent:checkpoint-7da7d3f67e21

- checkpoint-cleanup-checkpoint-7e0557a2695c: Error response from daemon: No such image: repo-env-agent:checkpoint-7e0557a2695c

- checkpoint-cleanup-checkpoint-8ac024e9ac6c: Error response from daemon: No such image: repo-env-agent:checkpoint-8ac024e9ac6c

- checkpoint-cleanup-checkpoint-addf4dd66e53: Error response from daemon: No such image: repo-env-agent:checkpoint-addf4dd66e53

- checkpoint-cleanup-checkpoint-d33837a12b46: Error response from daemon: No such image: repo-env-agent:checkpoint-d33837a12b46

- checkpoint-cleanup-checkpoint-fa4c9d88c470: Error response from daemon: No such image: repo-env-agent:checkpoint-fa4c9d88c470

- image-cleanup-candidate-4decd009c1b9: Error response from daemon: No such image: repo-env-agent:candidate-4decd009c1b9


仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/tests.yml:build runs-on='ubuntu-latest'

错误：

```text
Insufficient time for a complete validation: 10647.1s remain, 11311.2s estimated including completion reserve
```

停止原因：Insufficient time for a complete validation: 10647.1s remain, 11311.2s estimated including completion reserve

双层修复消融已开启。已用 3/10 轮，其中 0 次回复未通过检查。本次构建执行了 3 个修复方案。
每轮只请求一次修复回复。无效和重复方案占用轮数，冻结复验沿用剩余额度。

Resume with --ablate-dual-level-repair --resume-from in a new output directory to keep the remaining repair budget.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
