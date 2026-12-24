# 运行结果

候选环境检查通过，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：通过。

- 状态：`ci_job_validated`
- 环境：`ready`
- 测试：`passed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=31, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=14, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 通过 (passed) | collected=14, passed=14, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因


评测阶段：`candidate`

- Inventory, import screening, collection and executed tests passed.

修复验证：通过，继续三层评测。

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/python-package.yml:test-persister-dbs runs-on='ubuntu-latest'

LLM 修复活动：局部提案请求 1 次，契约拒绝 0 次，实际执行修复 1 轮，外层重规划请求 0 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。
自动依赖取证查询 5 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：1/5；实际候选执行：2 次，其中修复后执行 1 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
