# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。以上层级状态属于最终选中候选；最近执行的是另一候选：L1 导入检查：passed；L2 测试收集：passed；L3 测试执行：failed（collected=1, passed=0, failed=1, errors=0, skipped=0）。阻塞阶段：运行停止。执行原因：Interrupted by user。未进入第二阶段：Interrupted by user

- 状态：`interrupted`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=3, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=1, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=1, passed=0, failed=1, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 最近一次候选执行

此结果属于最近执行的候选，不代表最终选中候选或独立验收通过。

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | passed | — |
| L2 测试收集 | passed | collected=1, passed=0, failed=0, errors=0, skipped=0 |
| L3 测试执行 | failed | collected=1, passed=0, failed=1, errors=0, skipped=0 |

## 分层原因

L3 测试执行：

```text
RuntimeError: false INTERNAL ASSERT FAILED at "../aten/src/ATen/native/BatchLinearAlgebra.cpp":1537, please report a bug to PyTorch. torch.linalg.lstsq: (Batch element 0): Argument 6 has illegal value. Most certainly there is a bug in the implementation calling the backend library.
 | 6/100 [00:01<00:11,  8.40it/s, mse_loss=2.27e-5, reg_loss=0.757]  7%|▋         | 7/100 [00:01<00:10,  8.61it/s, mse_loss=2.27e-5, reg_loss=0.757]  7%|▋         | 7/100 [00:01<00:10,  8.61it/s, mse_loss=1.49e-5, reg_loss=0.792]  7%|▋         | 7/100 [00:01<00:10,  8.61it/s, mse_loss=1.2e-5, reg_loss=0.8]     9%|▉         | 9/100 [00:01<00:09,  9.83it/s, mse_loss=1.2e-5, reg_loss=0.8]  9%|▉         | 9/100 [00:01<00:09,  9.83it/s, mse_loss=1.21e-5, reg_loss=0.806]  9%|▉         | 9/100 [00:01<00:09,  9.83it/s, mse_loss=1.1e-5, reg_loss=0.81]   11%|█         | 11/100 [00:01<00:08, 10.69it/s, mse_loss=1.1e-5, reg_loss=0.81] 11%|█         | 11/100 [00:01<00:08, 10.69it/s, mse_loss=1.07e-5, reg_loss=0.811] 11%|█         | 11/100 [00:01<00:08, 10.69it/s, mse_loss=9.06e-6, reg_loss=0.817] 13%|█▎        | 13/100 [00:01<00:07, 11.23it/s, mse_loss=9.06e-6, reg_loss=0.817] 13%|█▎        | 13/100 [00:01<00:07, 11.23it/s, mse_loss=7.4e-6, reg_loss=0.819]  13%|█▎        | 13/100 [00:01<00:07, 11.23it/s, mse_loss=6.59e-6, reg_loss=0.823] 15%|█▌        | 15/100 [00:01<00:07, 11.47it/s, mse_loss=6.59e-6, reg_loss=0.823] 15%|█▌        | 15/100 [00:01<00:07, 11.47it/s, mse_loss=6.69e-6, reg_loss=0.821] 15%|█▌        | 15/100 [00:01<00:07, 11.47it/s, mse_loss=4.98e-6, reg_loss=0.827] 17%|█▋        | 17/100 [00:01<00:07, 11.51it/s, mse_loss=4.98e-6, reg_loss=0.827] 17%|█▋        | 17/100 [00:01<00:07, 11.51it/s, mse_loss=4.41e-6, reg_loss=0.822] 17%|█▋        | 17/100 [00:01<00:07, 11.51it/s, mse_loss=3.08e-6, reg_loss=0.821] 19%|█▉        | 19/100 [00:01<00:06, 11.64it/s, mse_loss=3.08e-6, reg_loss=0.821] 19%|█▉        | 19/100 [00:02<00:06, 11.64it/s, mse_loss=2.51e-6, reg_loss=0.834] 20%|██        | 20/100 [00:02<00:08,  9.00it/s, mse_loss=2.51e-6, reg_loss=0.834]

```


评测阶段：`candidate`

- Failures require further diagnosis; they do not establish that the environment is ready.

资源清理警告：
- checkpoint-cleanup-checkpoint-67e918f81924: Error response from daemon: No such image: repo-env-agent:checkpoint-67e918f81924

- checkpoint-cleanup-checkpoint-d9a0666636ee: Error response from daemon: No such image: repo-env-agent:checkpoint-d9a0666636ee


仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

错误：

```text
Interrupted by user
```

停止原因：Interrupted by user

诊断观察（引文已核验；不替代测试结果，不证明失败因果或不可修复）：

- 候选 `705198b52911` / `other_observation`：The test failure includes an Intel MKL SGELSY parameter error followed by a PyTorch internal assertion.

导出候选与最后一次执行不同：上面的验收结论属于导出候选 `8eabcd58a18b`；最后执行候选为 `705198b52911`。
最后一次执行的失败（不替代导出候选的验收结果）：

```text
RuntimeError: false INTERNAL ASSERT FAILED at "../aten/src/ATen/native/BatchLinearAlgebra.cpp":1537, please report a bug to PyTorch. torch.linalg.lstsq: (Batch element 0): Argument 6 has illegal value. Most certainly there is a bug in the implementation calling the backend library.
```

LLM 修复活动：局部提案请求 3 次，契约拒绝 10 次，实际执行修复 1 轮，外层重规划请求 4 次、选中新策略 1 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。
自动依赖取证查询 8 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：4/5；实际候选执行：3 次，其中修复后执行 1 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
