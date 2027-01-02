# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：受阻。执行原因：Process terminated by signal 9 (returncode=-9). Last active test: tests/test_conv.py::test_moewavkan_conv_3d[0.0-1-True]. Completed 716/3079 selected items.。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

- 状态：`candidate_inconclusive`
- 环境：`unknown`
- 测试：`blocked`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=58, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=3079, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 受阻 (blocked) | collected=3079, passed=716, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因

L3 测试执行：

```text
Process terminated by signal 9 (returncode=-9). Last active test: tests/test_conv.py::test_moewavkan_conv_3d[0.0-1-True]. Completed 716/3079 selected items.
```


评测阶段：`candidate`

- Failures require further diagnosis; they do not establish that the environment is ready.

资源清理警告：
- checkpoint-cleanup-checkpoint-0baef4d8244a: Error response from daemon: No such image: repo-env-agent:checkpoint-0baef4d8244a

- checkpoint-cleanup-checkpoint-0f8d8844fdd3: Error response from daemon: No such image: repo-env-agent:checkpoint-0f8d8844fdd3

- checkpoint-cleanup-checkpoint-1bb5553a6943: Error response from daemon: No such image: repo-env-agent:checkpoint-1bb5553a6943

- checkpoint-cleanup-checkpoint-1cbc19aa11af: Error response from daemon: No such image: repo-env-agent:checkpoint-1cbc19aa11af

- checkpoint-cleanup-checkpoint-20bf9abd6933: Error response from daemon: No such image: repo-env-agent:checkpoint-20bf9abd6933

- checkpoint-cleanup-checkpoint-23c182035dd1: Error response from daemon: No such image: repo-env-agent:checkpoint-23c182035dd1

- checkpoint-cleanup-checkpoint-3275e141ed6a: Error response from daemon: No such image: repo-env-agent:checkpoint-3275e141ed6a

- checkpoint-cleanup-checkpoint-33a31c3340d9: Error response from daemon: No such image: repo-env-agent:checkpoint-33a31c3340d9

- checkpoint-cleanup-checkpoint-3acb630d3979: Error response from daemon: No such image: repo-env-agent:checkpoint-3acb630d3979

- checkpoint-cleanup-checkpoint-41b2ac502142: Error response from daemon: No such image: repo-env-agent:checkpoint-41b2ac502142

- checkpoint-cleanup-checkpoint-4de9e3147705: Error response from daemon: No such image: repo-env-agent:checkpoint-4de9e3147705

- checkpoint-cleanup-checkpoint-502048bbae18: Error response from daemon: No such image: repo-env-agent:checkpoint-502048bbae18

- checkpoint-cleanup-checkpoint-5fa95d9b0830: Error response from daemon: No such image: repo-env-agent:checkpoint-5fa95d9b0830

- checkpoint-cleanup-checkpoint-60b40157c005: Error response from daemon: No such image: repo-env-agent:checkpoint-60b40157c005

- checkpoint-cleanup-checkpoint-643658944fae: Error response from daemon: No such image: repo-env-agent:checkpoint-643658944fae

- checkpoint-cleanup-checkpoint-6a5f34d805d3: Error response from daemon: No such image: repo-env-agent:checkpoint-6a5f34d805d3

- checkpoint-cleanup-checkpoint-7559c477923c: Error response from daemon: No such image: repo-env-agent:checkpoint-7559c477923c

- checkpoint-cleanup-checkpoint-77c66b3e0f82: Error response from daemon: No such image: repo-env-agent:checkpoint-77c66b3e0f82

- checkpoint-cleanup-checkpoint-7e12c3b09c8f: Error response from daemon: No such image: repo-env-agent:checkpoint-7e12c3b09c8f

- checkpoint-cleanup-checkpoint-7ece390153ac: Error response from daemon: No such image: repo-env-agent:checkpoint-7ece390153ac

- checkpoint-cleanup-checkpoint-81ea4b0c2569: Error response from daemon: No such image: repo-env-agent:checkpoint-81ea4b0c2569

- checkpoint-cleanup-checkpoint-8cb45aa2cb43: Error response from daemon: No such image: repo-env-agent:checkpoint-8cb45aa2cb43

- checkpoint-cleanup-checkpoint-951600527486: Error response from daemon: No such image: repo-env-agent:checkpoint-951600527486

- checkpoint-cleanup-checkpoint-99d130f4456b: Error response from daemon: No such image: repo-env-agent:checkpoint-99d130f4456b

- checkpoint-cleanup-checkpoint-9a9592ca5816: Error response from daemon: No such image: repo-env-agent:checkpoint-9a9592ca5816

- checkpoint-cleanup-checkpoint-9f86c8503a6c: Error response from daemon: No such image: repo-env-agent:checkpoint-9f86c8503a6c

- checkpoint-cleanup-checkpoint-a31c3f9b1731: Error response from daemon: No such image: repo-env-agent:checkpoint-a31c3f9b1731

- checkpoint-cleanup-checkpoint-ae47a88a7df0: Error response from daemon: No such image: repo-env-agent:checkpoint-ae47a88a7df0

- checkpoint-cleanup-checkpoint-af5ee32d4c87: Error response from daemon: No such image: repo-env-agent:checkpoint-af5ee32d4c87

- checkpoint-cleanup-checkpoint-bb1dc8294e86: Error response from daemon: No such image: repo-env-agent:checkpoint-bb1dc8294e86

- checkpoint-cleanup-checkpoint-bc0f8002ff32: Error response from daemon: No such image: repo-env-agent:checkpoint-bc0f8002ff32

- checkpoint-cleanup-checkpoint-da5677e92e59: Error response from daemon: No such image: repo-env-agent:checkpoint-da5677e92e59

- checkpoint-cleanup-checkpoint-e062956d153f: Error response from daemon: No such image: repo-env-agent:checkpoint-e062956d153f

- checkpoint-cleanup-checkpoint-eb0074d3abe6: Error response from daemon: No such image: repo-env-agent:checkpoint-eb0074d3abe6

- checkpoint-cleanup-checkpoint-f29e33f08b68: Error response from daemon: No such image: repo-env-agent:checkpoint-f29e33f08b68

- checkpoint-cleanup-checkpoint-f489a76d5791: Error response from daemon: No such image: repo-env-agent:checkpoint-f489a76d5791

- checkpoint-cleanup-checkpoint-fc7fe70a1256: Error response from daemon: No such image: repo-env-agent:checkpoint-fc7fe70a1256

- image-cleanup-candidate-74017e3efd2c: Error response from daemon: No such image: repo-env-agent:candidate-74017e3efd2c

- image-cleanup-candidate-31268c290a6f: Error response from daemon: No such image: repo-env-agent:candidate-31268c290a6f

- image-cleanup-candidate-08abeb970857: Error response from daemon: No such image: repo-env-agent:candidate-08abeb970857

- image-cleanup-candidate-9132e0ae8562: Error response from daemon: No such image: repo-env-agent:candidate-9132e0ae8562

- image-cleanup-candidate-6d4a738af84c: Error response from daemon: No such image: repo-env-agent:candidate-6d4a738af84c

- image-cleanup-candidate-dae488d446bc: Error response from daemon: No such image: repo-env-agent:candidate-dae488d446bc


仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 4 次回复未通过检查。本次构建执行了 6 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
