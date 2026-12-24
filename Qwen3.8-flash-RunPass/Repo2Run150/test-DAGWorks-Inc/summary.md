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


LLM 修复活动：局部提案请求 3 次，契约拒绝 0 次，实际执行修复 3 轮，外层重规划请求 0 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。
自动依赖取证查询 15 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 evaluation/jobs/job-N/logs/validation.json。
