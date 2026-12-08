# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：未执行；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：recipe_resolution。执行原因：Initial planning exhausted the shared environment search budget: LLM recipe translation failed: Resolution for unmodeled_run_step:Install Ubuntu compilers#step-5: Recipe must preserve the source prerequisite operation, environment and order: conda install gcc_linux-64. {"required_cwd": ".", "matching_steps": [], "matching_steps_truncated": false, "required_env": {"HYDRA_LAUNCHER": "fork", "TERM": 。未进入第二阶段：Initial planning exhausted the shared environment search budget: LLM recipe translation failed: Resolution for unmodeled_run_step:Install Ubuntu compilers#step-5: Recipe must preserve the source prerequisite operation, environment and order: conda install gcc_linux-64. {"required_cwd": ".", "matching_steps": [], "matching_steps_truncated": false, "required_env": {"HYDRA_LAUNCHER": "fork", "TERM": "xterm-256color", "CI": "true", "GITHUB_ACTIONS": "true"}}. Add the exact source operation, arguments and required environment at required_cwd in source order; installing its tool or changing package constraints is not equivalent.

- 状态：`planning_failed`
- 环境：`insufficient_evidence`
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
Initial planning exhausted the shared environment search budget: LLM recipe translation failed: Resolution for unmodeled_run_step:Install Ubuntu compilers#step-5: Recipe must preserve the source prerequisite operation, environment and order: conda install gcc_linux-64. {"required_cwd": ".", "matching_steps": [], "matching_steps_truncated": false, "required_env": {"HYDRA_LAUNCHER": "fork", "TERM": "xterm-256color", "CI": "true", "GITHUB_ACTIONS": "true"}}. Add the exact source operation, arguments and required environment at required_cwd in source order; installing its tool or changing package constraints is not equivalent.
```

L2 测试收集：

```text
Initial planning exhausted the shared environment search budget: LLM recipe translation failed: Resolution for unmodeled_run_step:Install Ubuntu compilers#step-5: Recipe must preserve the source prerequisite operation, environment and order: conda install gcc_linux-64. {"required_cwd": ".", "matching_steps": [], "matching_steps_truncated": false, "required_env": {"HYDRA_LAUNCHER": "fork", "TERM": "xterm-256color", "CI": "true", "GITHUB_ACTIONS": "true"}}. Add the exact source operation, arguments and required environment at required_cwd in source order; installing its tool or changing package constraints is not equivalent.
```

L3 测试执行：

```text
Initial planning exhausted the shared environment search budget: LLM recipe translation failed: Resolution for unmodeled_run_step:Install Ubuntu compilers#step-5: Recipe must preserve the source prerequisite operation, environment and order: conda install gcc_linux-64. {"required_cwd": ".", "matching_steps": [], "matching_steps_truncated": false, "required_env": {"HYDRA_LAUNCHER": "fork", "TERM": "xterm-256color", "CI": "true", "GITHUB_ACTIONS": "true"}}. Add the exact source operation, arguments and required environment at required_cwd in source order; installing its tool or changing package constraints is not equivalent.
```


评测阶段：`candidate`

- Initial planning exhausted the shared environment search budget: LLM recipe translation failed: Resolution for unmodeled_run_step:Install Ubuntu compilers#step-5: Recipe must preserve the source prerequisite operation, environment and order: conda install gcc_linux-64. {"required_cwd": ".", "matching_steps": [], "matching_steps_truncated": false, "required_env": {"HYDRA_LAUNCHER": "fork", "TERM": "xterm-256color", "CI": "true", "GITHUB_ACTIONS": "true"}}. Add the exact source operation, arguments and required environment at required_cwd in source order; installing its tool or changing package constraints is not equivalent.

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/basic.yml:test-libE runs-on='ubuntu-latest'

错误：

```text
Initial planning exhausted the shared environment search budget: LLM recipe translation failed: Resolution for unmodeled_run_step:Install Ubuntu compilers#step-5: Recipe must preserve the source prerequisite operation, environment and order: conda install gcc_linux-64. {"required_cwd": ".", "matching_steps": [], "matching_steps_truncated": false, "required_env": {"HYDRA_LAUNCHER": "fork", "TERM": "xterm-256color", "CI": "true", "GITHUB_ACTIONS": "true"}}. Add the exact source operation, arguments and required environment at required_cwd in source order; installing its tool or changing package constraints is not equivalent.
```

停止原因：Initial planning exhausted the shared environment search budget: LLM recipe translation failed: Resolution for unmodeled_run_step:Install Ubuntu compilers#step-5: Recipe must preserve the source prerequisite operation, environment and order: conda install gcc_linux-64. {"required_cwd": ".", "matching_steps": [], "matching_steps_truncated": false, "required_env": {"HYDRA_LAUNCHER": "fork", "TERM": "xterm-256color", "CI": "true", "GITHUB_ACTIONS": "true"}}. Add the exact source operation, arguments and required environment at required_cwd in source order; installing its tool or changing package constraints is not equivalent.

测试覆盖配置：`repository`。
- `--runextra`：未启用，相应 marker 的测试按仓库规则跳过；来源 `libensemble/tests/unit_tests/conftest.py:19`。
- `--runextra`：未启用，相应 marker 的测试按仓库规则跳过；来源 `libensemble/tests/unit_tests_mpi_import/conftest.py:19`。
- `--runextra`：未启用，相应 marker 的测试按仓库规则跳过；来源 `libensemble/tests/unit_tests_nompi/conftest.py:15`。
如需启用已识别的 pytest 覆盖开关，在新运行中使用 `--test-profile full`；测试范围在首次执行前固定。

LLM 修复活动：局部提案请求 0 次，契约拒绝 15 次，实际执行修复 0 轮，外层重规划请求 0 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 15 次，制品搜索 0 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：5/5；实际候选执行：0 次，其中修复后执行 0 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

Review initial_plan_review and llm_plan_rejected events or recipe evidence; no invalid plan was executed.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
