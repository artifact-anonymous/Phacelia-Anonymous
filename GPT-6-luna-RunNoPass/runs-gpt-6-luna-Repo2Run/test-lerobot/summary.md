# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。阻塞阶段：运行停止。执行原因：Insufficient time for a complete validation: 8057.5s remain, 9402.3s estimated including completion reserve。未进入第二阶段：Insufficient time for a complete validation: 8057.5s remain, 9402.3s estimated including completion reserve

- 状态：`validation_budget_insufficient`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=69, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=310, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=310, passed=133, failed=44, errors=0, skipped=133, xfailed=0, xpassed=0 |

## 分层原因

L3 测试执行：

```text
Observed exception sites (44/44 failure records): /workspace/lerobot/common/datasets/utils.py:364 × 34, /opt/venv/lib/python3.10/site-packages/torchvision/transforms/v2/_transform.py:55 × 6, /opt/venv/lib/python3.10/site-packages/gym_pusht/envs/pusht.py:452 × 4
TypeError: stack(): argument 'tensors' (position 1) must be tuple of Tensors, not Column
r([ 0.0000,  0.0000,  0.0000,  0.0000,  0.0000,  0.0000,  0.0000,  0.0000,
        91.2229])
    clamped relative goal position target: tensor([0., 0., 0., 0., 0., 0., 0., 0., 5.])
WARNING  root:manipulator.py:35 Relative goal position magnitude had to be clamped to be safe.
  requested relative goal position target: tensor([ 0.0000,  0.0000,  0.0000,  0.0000,  0.0000,  0.0000,  0.0000,  0.0000,
        89.2486])
    clamped relative goal position target: tensor([0., 0., 0., 0., 0., 0., 0., 0., 5.])
WARNING  root:manipulator.py:35 Relative goal position magnitude had to be clamped to be safe.
  requested relative goal position target: tensor([ 0.0000,  0.0000,  0.0000,  0.0000,  0.0000,  0.0000,  0.0000,  0.0000,
        91.2229])
    clamped relative goal position target: tensor([0., 0., 0., 0., 0., 0., 0., 0., 5.])
WARNING  root:manipulator.py:35 Relative goal position magnitude had to be clamped to be safe.
  requested relative goal position target: tensor([ 0.0000,  0.0000,  0.0000,  0.0000,  0.0000,  0.0000,  0.0000,  0.0000,
        89.2486])
    clamped relative goal position target: tensor([0., 0., 0., 0., 0., 0., 0., 0., 5.])
WARNING  root:manipulator.py:35 Relative goal position magnitude had to be clamped to be safe.
  requested relative goal position target: tensor([ 0.0000,  0.0000,  0.0000,  0.0000,  0.0000,  0.0000,  0.0000,  0.0000,
        91.2229])
    clamped relative goal position target: tensor([0., 0., 0., 0., 0., 0., 0., 0., 5.])
WARNING  root:manipulator.py:35 Relative goal position magnitude had to be clamped to be safe.
  requested relative goal position target: tensor([ 0.0000,  0.0000,  0.0000,  0.0000,  0.0000,  0.0000,  0.0000,  0.0000,
        89.2486])
    clamped relative goal position target: tensor([0., 0., 0., 0., 0., 0., 0., 0., 5.])
```


评测阶段：`candidate`

依赖模式：兼容性恢复；结果不代表原始锁文件可复现。

- pyav==13.1.0 → av==13.1.0：Publisher documentation for PyAV 13.1.0 directs users to install `av`, and the official `av==13.1.0` release lists a compatible CPython 3.10 Linux x86_64 wheel. This preserves the version as a bounded distribution-rename compatibility attempt; installation and suite compatibility remain to be verified.
- Failures require further diagnosis; they do not establish that the environment is ready.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/test.yml:pytest runs-on='ubuntu-latest'

错误：

```text
Insufficient time for a complete validation: 8057.5s remain, 9402.3s estimated including completion reserve
```

停止原因：Insufficient time for a complete validation: 8057.5s remain, 9402.3s estimated including completion reserve

导出候选与最后一次执行不同：上面的验收结论属于导出候选 `c7b08911cc3d`；最后执行候选为 `acef8c98a7f2`。

LLM 修复活动：局部提案请求 3 次，契约拒绝 0 次，实际执行修复 3 轮，外层重规划请求 0 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 2 次。
自动依赖取证查询 6 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：1/5；实际候选执行：4 次，其中修复后执行 3 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
