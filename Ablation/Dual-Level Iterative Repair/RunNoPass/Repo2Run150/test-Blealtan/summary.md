# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：未执行；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：系统与项目依赖安装。执行原因：infrastructure_failure。未进入第二阶段：Execution stopped at a controller, integrity or scope boundary.

- 状态：`provisioning_failed`
- 环境：`unknown`
- 测试：`not_run`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 未执行 (not_run) | — |
| L2 测试收集 | 未执行 (not_run) | — |
| L3 测试执行 | 未执行 (not_run) | — |

## 分层原因

L1 导入检查：

```text
infrastructure_failure
```

L2 测试收集：

```text
infrastructure_failure
```

L3 测试执行：

```text
infrastructure_failure
```


评测阶段：`candidate`

- infrastructure_failure

资源清理警告：
- checkpoint-cleanup-checkpoint-0c44419b06af: Error response from daemon: No such image: repo-env-agent:checkpoint-0c44419b06af

- checkpoint-cleanup-checkpoint-6927e0919e23: Error response from daemon: No such image: repo-env-agent:checkpoint-6927e0919e23

- checkpoint-cleanup-checkpoint-6b10bab2baed: Error response from daemon: No such image: repo-env-agent:checkpoint-6b10bab2baed

- checkpoint-cleanup-checkpoint-883259e59fe4: Error response from daemon: No such image: repo-env-agent:checkpoint-883259e59fe4

- checkpoint-cleanup-checkpoint-950ddf71b4eb: Error response from daemon: No such image: repo-env-agent:checkpoint-950ddf71b4eb

- checkpoint-cleanup-checkpoint-f87494e0f8ed: Error response from daemon: No such image: repo-env-agent:checkpoint-f87494e0f8ed

- image-cleanup-candidate-55b2bf7aeafc: Error response from daemon: No such image: repo-env-agent:candidate-55b2bf7aeafc


仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

停止原因：Execution stopped at a controller, integrity or scope boundary.

双层修复消融已开启。已用 2/10 轮，其中 0 次回复未通过检查。本次构建执行了 2 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
