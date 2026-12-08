# 运行结果

独立环境验收通过。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：通过。

- 状态：`verified`
- 环境：`ready`
- 测试：`passed`
- 独立验收通过：`true`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=89, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=1592, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 通过 (passed) | collected=1592, passed=1592, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因


评测阶段：`independent_replay`

- Inventory, import screening, collection and executed tests passed.

资源清理警告：
- checkpoint-cleanup-checkpoint-55baf0f46f20: Error response from daemon: No such image: repo-env-agent:checkpoint-55baf0f46f20

- checkpoint-cleanup-checkpoint-7298f71211c3: Error response from daemon: No such image: repo-env-agent:checkpoint-7298f71211c3

- checkpoint-cleanup-checkpoint-87b09600808e: Error response from daemon: No such image: repo-env-agent:checkpoint-87b09600808e

- checkpoint-cleanup-checkpoint-a0ba635acb8f: Error response from daemon: No such image: repo-env-agent:checkpoint-a0ba635acb8f

- checkpoint-cleanup-checkpoint-b24f677ef6b4: Error response from daemon: No such image: repo-env-agent:checkpoint-b24f677ef6b4

- checkpoint-cleanup-checkpoint-bd39b9bd2d32: Error response from daemon: No such image: repo-env-agent:checkpoint-bd39b9bd2d32

- checkpoint-cleanup-checkpoint-d657030cc32b: Error response from daemon: No such image: repo-env-agent:checkpoint-d657030cc32b

- checkpoint-cleanup-checkpoint-5bc084d3a938: Error response from daemon: No such image: repo-env-agent:checkpoint-5bc084d3a938

- checkpoint-cleanup-checkpoint-5dfc9752be85: Error response from daemon: No such image: repo-env-agent:checkpoint-5dfc9752be85

- checkpoint-cleanup-checkpoint-62cd1eeec431: Error response from daemon: No such image: repo-env-agent:checkpoint-62cd1eeec431

- checkpoint-cleanup-checkpoint-662ecc864704: Error response from daemon: No such image: repo-env-agent:checkpoint-662ecc864704

- checkpoint-cleanup-checkpoint-88c5e857765f: Error response from daemon: No such image: repo-env-agent:checkpoint-88c5e857765f

- checkpoint-cleanup-checkpoint-988e1b4e8ad6: Error response from daemon: No such image: repo-env-agent:checkpoint-988e1b4e8ad6

- checkpoint-cleanup-checkpoint-b575a0c33e4c: Error response from daemon: No such image: repo-env-agent:checkpoint-b575a0c33e4c

- checkpoint-cleanup-checkpoint-b70edb7cdaf5: Error response from daemon: No such image: repo-env-agent:checkpoint-b70edb7cdaf5

- checkpoint-cleanup-checkpoint-b716efd50c4e: Error response from daemon: No such image: repo-env-agent:checkpoint-b716efd50c4e

- checkpoint-cleanup-checkpoint-bb6b4a301e2c: Error response from daemon: No such image: repo-env-agent:checkpoint-bb6b4a301e2c

- checkpoint-cleanup-checkpoint-c6865273b508: Error response from daemon: No such image: repo-env-agent:checkpoint-c6865273b508

- checkpoint-cleanup-checkpoint-d6fc23d26762: Error response from daemon: No such image: repo-env-agent:checkpoint-d6fc23d26762

- checkpoint-cleanup-checkpoint-eb9fa8cf82ee: Error response from daemon: No such image: repo-env-agent:checkpoint-eb9fa8cf82ee

- checkpoint-cleanup-checkpoint-f2ed8dbcc1af: Error response from daemon: No such image: repo-env-agent:checkpoint-f2ed8dbcc1af

- checkpoint-cleanup-checkpoint-fbbe381d38fa: Error response from daemon: No such image: repo-env-agent:checkpoint-fbbe381d38fa

- checkpoint-cleanup-checkpoint-ff5dbdb8eefb: Error response from daemon: No such image: repo-env-agent:checkpoint-ff5dbdb8eefb

- image-cleanup-candidate-171336c4ccfb: Error response from daemon: No such image: repo-env-agent:candidate-171336c4ccfb

- image-cleanup-candidate-a64399c026b2: Error response from daemon: No such image: repo-env-agent:candidate-a64399c026b2

- image-cleanup-candidate-9be41849a42c: Error response from daemon: No such image: repo-env-agent:candidate-9be41849a42c

- image-cleanup-candidate-e728f6701dff: Error response from daemon: No such image: repo-env-agent:candidate-e728f6701dff


LLM 修复活动：局部提案请求 3 次，契约拒绝 2 次，实际执行修复 3 轮，外层重规划请求 0 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：1/5；实际候选执行：4 次，其中修复后执行 3 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 evaluation/logs/validation.json。
