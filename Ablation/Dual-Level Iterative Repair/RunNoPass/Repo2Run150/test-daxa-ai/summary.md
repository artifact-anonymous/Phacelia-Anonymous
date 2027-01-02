# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：未执行；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：系统与项目依赖安装。执行原因：。未进入第二阶段：候选验证尚未通过。自动修复受阻：模型接口请求失败，已请求 1 次。

- 状态：`error`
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
Fetching 17 files:   0%|          | 0/17 [00:00<?, ?it/s]Fetching 17 files:  47%|████▋     | 8/17 [00:01<00:01,  4.58it/s]Fetching 17 files:  71%|███████   | 12/17 [00:20<00:08,  1.67s/it]Fetching 17 files:  76%|███████▋  | 13/17 [01:35<00:29,  7.33s/it]Fetching 17 files:  82%|████████▏ | 14/17 [07:33<01:37, 32.38s/it]Fetching 17 files:  88%|████████▊ | 15/17 [20:28<02:43, 81.92s/it]Fetching 17 files:  94%|█████████▍| 16/17 [46:08<02:53, 173.02s/it]
```

L2 测试收集：

```text
Fetching 17 files:   0%|          | 0/17 [00:00<?, ?it/s]Fetching 17 files:  47%|████▋     | 8/17 [00:01<00:01,  4.58it/s]Fetching 17 files:  71%|███████   | 12/17 [00:20<00:08,  1.67s/it]Fetching 17 files:  76%|███████▋  | 13/17 [01:35<00:29,  7.33s/it]Fetching 17 files:  82%|████████▏ | 14/17 [07:33<01:37, 32.38s/it]Fetching 17 files:  88%|████████▊ | 15/17 [20:28<02:43, 81.92s/it]Fetching 17 files:  94%|█████████▍| 16/17 [46:08<02:53, 173.02s/it]
```

L3 测试执行：

```text
Fetching 17 files:   0%|          | 0/17 [00:00<?, ?it/s]Fetching 17 files:  47%|████▋     | 8/17 [00:01<00:01,  4.58it/s]Fetching 17 files:  71%|███████   | 12/17 [00:20<00:08,  1.67s/it]Fetching 17 files:  76%|███████▋  | 13/17 [01:35<00:29,  7.33s/it]Fetching 17 files:  82%|████████▏ | 14/17 [07:33<01:37, 32.38s/it]Fetching 17 files:  88%|████████▊ | 15/17 [20:28<02:43, 81.92s/it]Fetching 17 files:  94%|█████████▍| 16/17 [46:08<02:53, 173.02s/it]
```


评测阶段：`candidate`

- Fetching 17 files:   0%|          | 0/17 [00:00<?, ?it/s]Fetching 17 files:  47%|████▋     | 8/17 [00:01<00:01,  4.58it/s]Fetching 17 files:  71%|███████   | 12/17 [00:20<00:08,  1.67s/it]Fetching 17 files:  76%|███████▋  | 13/17 [01:35<00:29,  7.33s/it]Fetching 17 files:  82%|████████▏ | 14/17 [07:33<01:37, 32.38s/it]Fetching 17 files:  88%|████████▊ | 15/17 [20:28<02:43, 81.92s/it]Fetching 17 files:  94%|█████████▍| 16/17 [46:08<02:53, 173.02s/it]

资源清理警告：
- checkpoint-cleanup-checkpoint-0afa5e541a12: Error response from daemon: No such image: repo-env-agent:checkpoint-0afa5e541a12

- checkpoint-cleanup-checkpoint-4f658d92613a: Error response from daemon: No such image: repo-env-agent:checkpoint-4f658d92613a

- checkpoint-cleanup-checkpoint-5022224f955b: Error response from daemon: No such image: repo-env-agent:checkpoint-5022224f955b

- checkpoint-cleanup-checkpoint-964fe4efb1c3: Error response from daemon: No such image: repo-env-agent:checkpoint-964fe4efb1c3

- checkpoint-cleanup-checkpoint-a04f113a7ae5: Error response from daemon: No such image: repo-env-agent:checkpoint-a04f113a7ae5

- checkpoint-cleanup-checkpoint-a9d61f90c41b: Error response from daemon: No such image: repo-env-agent:checkpoint-a9d61f90c41b

- checkpoint-cleanup-checkpoint-b21984ba7935: Error response from daemon: No such image: repo-env-agent:checkpoint-b21984ba7935

- checkpoint-cleanup-checkpoint-cef8550049ca: Error response from daemon: No such image: repo-env-agent:checkpoint-cef8550049ca

- checkpoint-cleanup-checkpoint-dcb0b418d3ad: Error response from daemon: No such image: repo-env-agent:checkpoint-dcb0b418d3ad

- checkpoint-cleanup-checkpoint-e21c8ed2cee9: Error response from daemon: No such image: repo-env-agent:checkpoint-e21c8ed2cee9

- checkpoint-cleanup-checkpoint-e27b1ea95880: Error response from daemon: No such image: repo-env-agent:checkpoint-e27b1ea95880

- checkpoint-cleanup-checkpoint-e8774a9876a0: Error response from daemon: No such image: repo-env-agent:checkpoint-e8774a9876a0

- checkpoint-cleanup-checkpoint-e9833a22113b: Error response from daemon: No such image: repo-env-agent:checkpoint-e9833a22113b

- checkpoint-cleanup-checkpoint-f2f382372964: Error response from daemon: No such image: repo-env-agent:checkpoint-f2f382372964

- image-cleanup-candidate-bc7073300bb7: Error response from daemon: No such image: repo-env-agent:candidate-bc7073300bb7

- image-cleanup-candidate-772c6a991e59: Error response from daemon: No such image: repo-env-agent:candidate-772c6a991e59


仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/tests.yml:RunUnitTests runs-on='ubuntu-latest'

错误：

```text
PlannerRequestError: HTTP 403: {"error":{"code":"unsupported_country_region_territory","message":"Country, region, or territory not supported","param":null,"type":"request_forbidden"}}
```

停止原因：模型修复请求失败；候选尚未完成验收，已保留实际执行结果。

双层修复消融已开启。已用 4/10 轮，其中 0 次回复未通过检查。本次构建执行了 4 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

根据 repair_blocker 检查模型供应商连接或配置；恢复后在新输出目录重试。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
