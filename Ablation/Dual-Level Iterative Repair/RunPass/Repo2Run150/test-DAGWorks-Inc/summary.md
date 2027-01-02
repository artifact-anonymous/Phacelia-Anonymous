# 运行结果

独立环境验收通过。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：通过。全部作业已在 deliveries/attempt-1 的同一张镜像上通过。

- 状态：`verified`
- 环境：`ready`
- 测试：`passed`
- 独立验收通过：`true`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | — |
| L2 测试收集 | 通过 (passed) | — |
| L3 测试执行 | 通过 (passed) | — |

## 共享镜像复验

- 排除 `jobs/job-1`，job-2 Shared image lacks the required CI generated-file ledger
- 排除 `jobs/job-3`，job-2 Shared image lacks the required CI generated-file ledger
- `deliveries/attempt-1` 复用候选镜像，入口 `job-2`，状态 `passed`
  - 全量验证 `deliveries/attempt-1/candidate-1` job-1 `passed`，job-2 `passed`，job-3 `passed`
  - 冻结复测 `deliveries/attempt-1/frozen-1` job-1 `passed`，job-2 `passed`，job-3 `passed`

## 分层原因


评测阶段：`independent_replay`


双层修复消融已开启。每个 CI 作业最多使用 10 次普通提示词回复。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 evaluation/jobs/job-N/logs/validation.json。
