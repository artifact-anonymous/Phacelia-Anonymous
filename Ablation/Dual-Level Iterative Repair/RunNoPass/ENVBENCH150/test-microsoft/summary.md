# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：通过。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

- 状态：`candidate_failed`
- 环境：`broken`
- 测试：`passed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=290, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=2279, passed=0, failed=0, errors=0, skipped=1, xfailed=0, xpassed=0 |
| L3 测试执行 | 通过 (passed) | collected=2279, passed=2279, failed=0, errors=0, skipped=1, xfailed=0, xpassed=0 |

## 分层原因


评测阶段：`candidate`

- Selected tests skipped after dependency import errors. /opt/venv/bin/python: Skipped: could not import 'cv2': libgthread-2.0.so.0: cannot open shared object file: No such file or directory

资源清理警告：
- checkpoint-cleanup-checkpoint-020b8793d169: Error response from daemon: No such image: repo-env-agent:checkpoint-020b8793d169

- checkpoint-cleanup-checkpoint-080ae57a4697: Error response from daemon: No such image: repo-env-agent:checkpoint-080ae57a4697

- checkpoint-cleanup-checkpoint-089ce3fec155: Error response from daemon: No such image: repo-env-agent:checkpoint-089ce3fec155

- checkpoint-cleanup-checkpoint-08db8d7e4ba1: Error response from daemon: No such image: repo-env-agent:checkpoint-08db8d7e4ba1

- checkpoint-cleanup-checkpoint-08f361d45436: Error response from daemon: No such image: repo-env-agent:checkpoint-08f361d45436

- checkpoint-cleanup-checkpoint-0be8e93e11ae: Error response from daemon: No such image: repo-env-agent:checkpoint-0be8e93e11ae

- checkpoint-cleanup-checkpoint-1afcf2e673dd: Error response from daemon: No such image: repo-env-agent:checkpoint-1afcf2e673dd

- checkpoint-cleanup-checkpoint-2bbb8311530f: Error response from daemon: No such image: repo-env-agent:checkpoint-2bbb8311530f

- checkpoint-cleanup-checkpoint-3139c1559c8a: Error response from daemon: No such image: repo-env-agent:checkpoint-3139c1559c8a

- checkpoint-cleanup-checkpoint-42e25aa1dd8a: Error response from daemon: No such image: repo-env-agent:checkpoint-42e25aa1dd8a

- checkpoint-cleanup-checkpoint-4bd50e6c88ca: Error response from daemon: No such image: repo-env-agent:checkpoint-4bd50e6c88ca

- checkpoint-cleanup-checkpoint-5f268d24344d: Error response from daemon: No such image: repo-env-agent:checkpoint-5f268d24344d

- checkpoint-cleanup-checkpoint-6eeef927408a: Error response from daemon: No such image: repo-env-agent:checkpoint-6eeef927408a

- checkpoint-cleanup-checkpoint-7596add590f8: Error response from daemon: No such image: repo-env-agent:checkpoint-7596add590f8

- checkpoint-cleanup-checkpoint-7e235be5cf98: Error response from daemon: No such image: repo-env-agent:checkpoint-7e235be5cf98

- checkpoint-cleanup-checkpoint-8959b6c82473: Error response from daemon: No such image: repo-env-agent:checkpoint-8959b6c82473

- checkpoint-cleanup-checkpoint-92989b368a7d: Error response from daemon: No such image: repo-env-agent:checkpoint-92989b368a7d

- checkpoint-cleanup-checkpoint-9eae6a8b219a: Error response from daemon: No such image: repo-env-agent:checkpoint-9eae6a8b219a

- checkpoint-cleanup-checkpoint-ad5e989978be: Error response from daemon: No such image: repo-env-agent:checkpoint-ad5e989978be

- checkpoint-cleanup-checkpoint-e412ce5578b0: Error response from daemon: No such image: repo-env-agent:checkpoint-e412ce5578b0

- checkpoint-cleanup-checkpoint-f585682fd779: Error response from daemon: No such image: repo-env-agent:checkpoint-f585682fd779

- image-cleanup-candidate-6fad1efcf997: Error response from daemon: No such image: repo-env-agent:candidate-6fad1efcf997

- image-cleanup-candidate-b8aca7e5ad35: Error response from daemon: No such image: repo-env-agent:candidate-b8aca7e5ad35

- image-cleanup-candidate-9717f4869779: Error response from daemon: No such image: repo-env-agent:candidate-9717f4869779


仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/tests.yaml:latest runs-on='ubuntu-latest'

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 4 次回复未通过检查。本次构建执行了 6 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
