# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：证据不足；L2 测试收集：受阻；L3 测试执行：未执行。执行原因：cov。

- 状态：`interrupted`
- 环境：`unknown`
- 测试：`blocked`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 证据不足 (insufficient_evidence) | scanned_files=483, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 受阻 (blocked) | collected=18372, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 未执行 (not_run) | — |

## 分层原因

L1 导入检查：

```text
Collection did not finish successfully; resolved individual imports do not establish complete L1 coverage.
```

L2 测试收集：

```text
cov[K⠏ [1/10] py313-cov[K⠋ [1/10] py313-cov[K⠙ [1/10] py313-cov[K⠹ [1/10] py313-cov[K⠸ [1/10] py313-cov[K⠼ [1/10] py313-cov[K⠴ [1/10] py313-cov[K⠦ [1/10] py313-cov[K⠧ [1/10] py313-cov[K⠇ [1/10] py313-cov[K⠏ [1/10] py313-cov[K⠋ [1/10] py313-cov[K⠙ [1/10] py313-cov[K⠹ [1/10] py313-cov[K⠸ [1/10] py313-cov[K⠼ [1/10] py313-cov[K⠴ [1/10] py313-cov[K⠦ [1/10] py313-cov[K⠧ [1/10] py313-cov[K⠇ [1/10] py313-cov[K⠏ [1/10] py313-cov[K⠋ [1/10] py313-cov[K⠙ [1/10] py313-cov[K⠹ [1/10] py313-cov[K⠸ [1/10] py313-cov[K⠼ [1/10] py313-cov[K⠴ [1/10] py313-cov[K⠦ [1/10] py313-cov[K⠧ [1/10] py313-cov[K⠇ [1/10] py313-cov[K⠏ [1/10] py313-cov[K⠋ [1/10] py313-cov[K⠙ [1/10] py313-cov[K⠹ [1/10] py313-cov[K⠸ [1/10] py313-cov[K⠼ [1/10] py313-cov[K⠴ [1/10] py313-cov[K⠦ [1/10] py313-cov[K⠧ [1/10] py313-cov[K⠇ [1/10] py313-cov[K⠏ [1/10] py313-cov[K⠋ [1/10] py313-cov[K⠙ [1/10] py313-cov[K⠹ [1/10] py313-cov[K⠸ [1/10] py313-cov[K⠼ [1/10] py313-cov[K⠴ [1/10] py313-cov[K⠦ [1/10] py313-cov[K⠧ [1/10] py313-cov[K⠇ [1/10] py313-cov[K⠏ [1/10] py313-cov[Kpy313-cov: OK ✔ in 2 minutes 13.96 seconds
[K⠋ [1/10] coverage-platform[K⠙ [1/10] coverage-platform[K⠹ [1/10] coverage-platform[K⠸ [1/10] coverage-platform[K⠼ [1/10] coverage-platform[K[K  towncrier-check: OK (0.78=setup[0.41]+cmd[0.37] seconds)
  docs-lint: FAIL code 1 (57.51=setup[3.28]+cmd[7.78,46.44] seconds)
  pre-commit: OK (88.17=setup[3.27]+cmd[84.90] seconds)
  py38-cov: OK (31.39=setup[0.67]+cmd[30.72] seconds)
  py39-cov: OK (29.25=setup[1.44]+cmd[27.81] seconds)
  py310-cov: OK (30.46=setup[1.47]+cmd[28.99] seconds)
  py311-cov: OK (27.22=setup[1.29]+cmd[25.93] seconds)
  py312-cov: OK (33.50=setup[1.37]+cmd[32.13] seconds)
  py313-cov: OK (133.96=setup[1.49]+cmd[132.47] seconds)
  coverage-platform: OK (0.53=setup[0.51]+cmd[0.02] seconds)
  evaluation failed :( (223.04 seconds)
```

L3 测试执行：

```text
Collection did not produce a complete nonempty suite.
```


评测阶段：`candidate`

- Static import findings have no complete successful runtime validation yet.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

错误：

```text
Interrupted by user
```

停止原因：Interrupted by user

LLM 修复活动：局部提案请求 2 次，契约拒绝 0 次，实际执行修复 2 轮，外层重规划请求 0 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：1/5；实际候选执行：3 次，其中修复后执行 2 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
