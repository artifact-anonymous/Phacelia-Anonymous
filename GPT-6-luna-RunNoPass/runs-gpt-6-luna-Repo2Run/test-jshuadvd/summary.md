# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。执行原因：Observed exception sites (9/9 failure records): /usr/local/lib/python3.11/gzip.py:174 × 3, /workspace/src/main.py:253 × 3, /workspace/src/main.py:495 × 2, /workspace/tests/test_main.py:37 × 1。未进入第二阶段：Interrupted by user

- 状态：`interrupted`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=7, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=29, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=29, passed=8, failed=9, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因

L3 测试执行：

```text
Observed exception sites (9/9 failure records): /usr/local/lib/python3.11/gzip.py:174 × 3, /workspace/src/main.py:253 × 3, /workspace/src/main.py:495 × 2, /workspace/tests/test_main.py:37 × 1
Process terminated by signal 9 (returncode=-9). Last active test: tests/test_train.py::test_preprocess_data. Completed 17/29 selected items.
```


评测阶段：`candidate`

- Failures require further diagnosis; they do not establish that the environment is ready.

修复验证：通过，继续三层评测。

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

错误：

```text
Interrupted by user
```

停止原因：Interrupted by user

第 2 次执行的逐项诊断（原始测试结果保留）

- `tests/test_main.py::test_load_data` (call) 核对实际 HTTP 调用和测试 fixture
- `tests/test_main.py::test_rope_positional_encoding` (call) 需要进一步取证
- `tests/test_main.py::test_longrope_model_forward` (call) 需要进一步取证
- `tests/test_main.py::test_extend_context` (call) 核对目标执行环境和运行时依赖
- `tests/test_main.py::test_recover_short_context` (call) 需要进一步取证
- `tests/test_main.py::test_progressive_extension` (call) 需要进一步取证
- `tests/test_main.py::test_short_context_recovery` (call) 需要进一步取证
- `tests/test_main.py::test_longrope_model_forward_with_extended_context` (call) 需要进一步取证
- `tests/test_main.py::test_longrope_model_forward_with_short_context` (call) 需要进一步取证

LLM 修复活动：局部提案请求 2 次，契约拒绝 1 次，实际执行修复 1 轮，外层重规划请求 0 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。
自动依赖取证查询 12 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：1/5；实际候选执行：2 次，其中修复后执行 1 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
