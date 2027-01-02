# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：未执行；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：base_image_pull。执行原因：Insufficient time for a complete validation: 7943.2s remain, 8048.6s estimated including completion reserve。未进入第二阶段：Insufficient time for a complete validation: 7943.2s remain, 8048.6s estimated including completion reserve

- 状态：`validation_budget_insufficient`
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
Insufficient time for a complete validation: 7943.2s remain, 8048.6s estimated including completion reserve
```

L2 测试收集：

```text
Insufficient time for a complete validation: 7943.2s remain, 8048.6s estimated including completion reserve
```

L3 测试执行：

```text
Insufficient time for a complete validation: 7943.2s remain, 8048.6s estimated including completion reserve
```


评测阶段：`candidate`

- Insufficient time for a complete validation: 7943.2s remain, 8048.6s estimated including completion reserve

资源清理警告：
- checkpoint-cleanup-checkpoint-037bbbc946e2: Error response from daemon: No such image: repo-env-agent:checkpoint-037bbbc946e2

- checkpoint-cleanup-checkpoint-07961db920b0: Error response from daemon: No such image: repo-env-agent:checkpoint-07961db920b0

- checkpoint-cleanup-checkpoint-13fcbcf87368: Error response from daemon: No such image: repo-env-agent:checkpoint-13fcbcf87368

- checkpoint-cleanup-checkpoint-1d19e460133d: Error response from daemon: No such image: repo-env-agent:checkpoint-1d19e460133d

- checkpoint-cleanup-checkpoint-2421c862fdba: Error response from daemon: No such image: repo-env-agent:checkpoint-2421c862fdba

- checkpoint-cleanup-checkpoint-2505f42e6fd8: Error response from daemon: No such image: repo-env-agent:checkpoint-2505f42e6fd8

- checkpoint-cleanup-checkpoint-268beb79bcf8: Error response from daemon: No such image: repo-env-agent:checkpoint-268beb79bcf8

- checkpoint-cleanup-checkpoint-2b9705d36d0e: Error response from daemon: No such image: repo-env-agent:checkpoint-2b9705d36d0e

- checkpoint-cleanup-checkpoint-39c4e9a55cc1: Error response from daemon: No such image: repo-env-agent:checkpoint-39c4e9a55cc1

- checkpoint-cleanup-checkpoint-400f90c6d441: Error response from daemon: No such image: repo-env-agent:checkpoint-400f90c6d441

- checkpoint-cleanup-checkpoint-4cfd3c6314fa: Error response from daemon: No such image: repo-env-agent:checkpoint-4cfd3c6314fa

- checkpoint-cleanup-checkpoint-52ad3a9643f6: Error response from daemon: No such image: repo-env-agent:checkpoint-52ad3a9643f6

- checkpoint-cleanup-checkpoint-52bec431587f: Error response from daemon: No such image: repo-env-agent:checkpoint-52bec431587f

- checkpoint-cleanup-checkpoint-612a2ff531d2: Error response from daemon: No such image: repo-env-agent:checkpoint-612a2ff531d2

- checkpoint-cleanup-checkpoint-6287f06105ce: Error response from daemon: No such image: repo-env-agent:checkpoint-6287f06105ce

- checkpoint-cleanup-checkpoint-641b67a6b3df: Error response from daemon: No such image: repo-env-agent:checkpoint-641b67a6b3df

- checkpoint-cleanup-checkpoint-6695bb848825: Error response from daemon: No such image: repo-env-agent:checkpoint-6695bb848825

- checkpoint-cleanup-checkpoint-7053ff1e63c2: Error response from daemon: No such image: repo-env-agent:checkpoint-7053ff1e63c2

- checkpoint-cleanup-checkpoint-724859bb369e: Error response from daemon: No such image: repo-env-agent:checkpoint-724859bb369e

- checkpoint-cleanup-checkpoint-7d4f74e87e08: Error response from daemon: No such image: repo-env-agent:checkpoint-7d4f74e87e08

- checkpoint-cleanup-checkpoint-83ecb669e627: Error response from daemon: No such image: repo-env-agent:checkpoint-83ecb669e627

- checkpoint-cleanup-checkpoint-87cf36f4cad4: Error response from daemon: No such image: repo-env-agent:checkpoint-87cf36f4cad4

- checkpoint-cleanup-checkpoint-934555df63c8: Error response from daemon: No such image: repo-env-agent:checkpoint-934555df63c8

- checkpoint-cleanup-checkpoint-9f2b383c65da: Error response from daemon: No such image: repo-env-agent:checkpoint-9f2b383c65da

- checkpoint-cleanup-checkpoint-a2a6a38fbd33: Error response from daemon: No such image: repo-env-agent:checkpoint-a2a6a38fbd33

- checkpoint-cleanup-checkpoint-d24cd14f006c: Error response from daemon: No such image: repo-env-agent:checkpoint-d24cd14f006c

- checkpoint-cleanup-checkpoint-d4a70cbf5d51: Error response from daemon: No such image: repo-env-agent:checkpoint-d4a70cbf5d51

- checkpoint-cleanup-checkpoint-e1cacc1b2e46: Error response from daemon: No such image: repo-env-agent:checkpoint-e1cacc1b2e46

- checkpoint-cleanup-checkpoint-e9ba53ceac74: Error response from daemon: No such image: repo-env-agent:checkpoint-e9ba53ceac74

- checkpoint-cleanup-checkpoint-e9c24f38fc85: Error response from daemon: No such image: repo-env-agent:checkpoint-e9c24f38fc85

- checkpoint-cleanup-checkpoint-f29ed30e8baf: Error response from daemon: No such image: repo-env-agent:checkpoint-f29ed30e8baf

- checkpoint-cleanup-checkpoint-f3eb079f3b5a: Error response from daemon: No such image: repo-env-agent:checkpoint-f3eb079f3b5a

- checkpoint-cleanup-checkpoint-f7ac54d97e9e: Error response from daemon: No such image: repo-env-agent:checkpoint-f7ac54d97e9e

- checkpoint-cleanup-checkpoint-fd59befe10dc: Error response from daemon: No such image: repo-env-agent:checkpoint-fd59befe10dc

- checkpoint-cleanup-checkpoint-fe739c9d58c1: Error response from daemon: No such image: repo-env-agent:checkpoint-fe739c9d58c1

- checkpoint-cleanup-checkpoint-ff1b3f1973b9: Error response from daemon: No such image: repo-env-agent:checkpoint-ff1b3f1973b9

- image-cleanup-candidate-2a12b0d9a5e1: Error response from daemon: No such image: repo-env-agent:candidate-2a12b0d9a5e1

- image-cleanup-candidate-8a36ad209f99: Error response from daemon: No such image: repo-env-agent:candidate-8a36ad209f99

- image-cleanup-candidate-cd5adabf4413: Error response from daemon: No such image: repo-env-agent:candidate-cd5adabf4413


仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/ci-testing.yml:pytester runs-on='ubuntu-22.04'

错误：

```text
Insufficient time for a complete validation: 7943.2s remain, 8048.6s estimated including completion reserve
```

停止原因：Insufficient time for a complete validation: 7943.2s remain, 8048.6s estimated including completion reserve

双层修复消融已开启。已用 5/10 轮，其中 0 次回复未通过检查。本次构建执行了 5 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
