# 运行结果

独立环境验收通过。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：通过。

- 状态：`verified`
- 环境：`ready`
- 测试：`passed`
- 独立验收通过：`true`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=69, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=343, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 通过 (passed) | collected=343, passed=343, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因


评测阶段：`independent_replay`

- Inventory, import screening, collection and executed tests passed.

资源清理警告：
- checkpoint-cleanup-checkpoint-015717953bca: Error response from daemon: No such image: repo-env-agent:checkpoint-015717953bca

- checkpoint-cleanup-checkpoint-1167519c25f0: Error response from daemon: No such image: repo-env-agent:checkpoint-1167519c25f0

- checkpoint-cleanup-checkpoint-2ad69b2fc5e1: Error response from daemon: No such image: repo-env-agent:checkpoint-2ad69b2fc5e1

- checkpoint-cleanup-checkpoint-2eab00f76b6c: Error response from daemon: No such image: repo-env-agent:checkpoint-2eab00f76b6c

- checkpoint-cleanup-checkpoint-3649c2bfd191: Error response from daemon: No such image: repo-env-agent:checkpoint-3649c2bfd191

- checkpoint-cleanup-checkpoint-3be7869daa72: Error response from daemon: No such image: repo-env-agent:checkpoint-3be7869daa72

- checkpoint-cleanup-checkpoint-727b597531ba: Error response from daemon: No such image: repo-env-agent:checkpoint-727b597531ba

- checkpoint-cleanup-checkpoint-76f5023bcd39: Error response from daemon: No such image: repo-env-agent:checkpoint-76f5023bcd39

- checkpoint-cleanup-checkpoint-80c9f8f9820c: Error response from daemon: No such image: repo-env-agent:checkpoint-80c9f8f9820c

- checkpoint-cleanup-checkpoint-9c4f6963ce08: Error response from daemon: No such image: repo-env-agent:checkpoint-9c4f6963ce08

- checkpoint-cleanup-checkpoint-cb706258c5a8: Error response from daemon: No such image: repo-env-agent:checkpoint-cb706258c5a8

- checkpoint-cleanup-checkpoint-d7696a8d523e: Error response from daemon: No such image: repo-env-agent:checkpoint-d7696a8d523e

- checkpoint-cleanup-checkpoint-ec8e1c166fff: Error response from daemon: No such image: repo-env-agent:checkpoint-ec8e1c166fff

- checkpoint-cleanup-checkpoint-f0219914b9ad: Error response from daemon: No such image: repo-env-agent:checkpoint-f0219914b9ad

- checkpoint-cleanup-checkpoint-f7a77346956e: Error response from daemon: No such image: repo-env-agent:checkpoint-f7a77346956e

- checkpoint-cleanup-checkpoint-27990e48ca39: Error response from daemon: No such image: repo-env-agent:checkpoint-27990e48ca39

- checkpoint-cleanup-checkpoint-293da0802666: Error response from daemon: No such image: repo-env-agent:checkpoint-293da0802666

- checkpoint-cleanup-checkpoint-5e23b16b5cb9: Error response from daemon: No such image: repo-env-agent:checkpoint-5e23b16b5cb9

- checkpoint-cleanup-checkpoint-6a1ad1244bbf: Error response from daemon: No such image: repo-env-agent:checkpoint-6a1ad1244bbf

- checkpoint-cleanup-checkpoint-7b445c0adf3d: Error response from daemon: No such image: repo-env-agent:checkpoint-7b445c0adf3d

- checkpoint-cleanup-checkpoint-a7ffd49a0cc8: Error response from daemon: No such image: repo-env-agent:checkpoint-a7ffd49a0cc8

- checkpoint-cleanup-checkpoint-cfb67719f12e: Error response from daemon: No such image: repo-env-agent:checkpoint-cfb67719f12e

- checkpoint-cleanup-checkpoint-e5c0b294ebda: Error response from daemon: No such image: repo-env-agent:checkpoint-e5c0b294ebda

- checkpoint-cleanup-checkpoint-e865121a1a3a: Error response from daemon: No such image: repo-env-agent:checkpoint-e865121a1a3a

- checkpoint-cleanup-checkpoint-fa1ef5df143c: Error response from daemon: No such image: repo-env-agent:checkpoint-fa1ef5df143c

- image-cleanup-candidate-bfb3f512f72c: Error response from daemon: No such image: repo-env-agent:candidate-bfb3f512f72c


LLM 修复活动：局部提案请求 4 次，契约拒绝 2 次，实际执行修复 2 轮，外层重规划请求 0 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。
自动依赖取证查询 5 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：1/5；实际候选执行：3 次，其中修复后执行 2 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 evaluation/logs/validation.json。
