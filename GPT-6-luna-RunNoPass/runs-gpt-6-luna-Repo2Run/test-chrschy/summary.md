# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。执行原因：Observed exception sites (4/4 failure records): /workspace/src/fact_finder/tools/entity_detector.py:29 × 2, /workspace/src/fact_finder/utils.py:35 × 1, /workspace/src/fact_finder/tools/semantic_scholar_search_api_wrapper.py:19 × 1。未进入第二阶段：Interrupted by user

- 状态：`interrupted`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=86, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=121, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=121, passed=113, failed=1, errors=3, skipped=4, xfailed=0, xpassed=0 |

## 分层原因

L3 测试执行：

```text
Observed exception sites (4/4 failure records): /workspace/src/fact_finder/tools/entity_detector.py:29 × 2, /workspace/src/fact_finder/utils.py:35 × 1, /workspace/src/fact_finder/tools/semantic_scholar_search_api_wrapper.py:19 × 1
AssertionError: An OpenAI API key has to be set as environment variable OPENAI_API_KEY.
tests/chains/test_subgraph_extractor_chain.py:26: in llm
    return load_chat_model()
           ^^^^^^^^^^^^^^^^^
src/fact_finder/utils.py:35: in load_chat_model
    assert OPENAI_API_KEY is not None, "An OpenAI API key has to be set as environment variable OPENAI_API_KEY."
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
E   AssertionError: An OpenAI API key has to be set as environment variable OPENAI_API_KEY.
```


评测阶段：`candidate`

- Failures require further diagnosis; they do not establish that the environment is ready.

修复验证：独立探针未确认；已继续原始范围的三层评测，以实际测试结果为准。
独立探针未确认：import:sentence_transformers@/opt/venv/bin/python

资源清理警告：
- checkpoint-cleanup-checkpoint-1c5ba7c2d3c4: Error response from daemon: No such image: repo-env-agent:checkpoint-1c5ba7c2d3c4

- checkpoint-cleanup-checkpoint-bf4daad4d18d: Error response from daemon: No such image: repo-env-agent:checkpoint-bf4daad4d18d


仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

错误：

```text
Interrupted by user
```

停止原因：Interrupted by user

诊断观察（引文已核验；不替代测试结果，不证明失败因果或不可修复）：

- 候选 `e4e0b31af6cc` / `environment_constraint`：EntityDetector reads both required settings and raises during fixture setup when either is absent.
- 候选 `e4e0b31af6cc` / `environment_constraint`：The second EntityDetector test independently fails in fixture setup with the same missing-setting check.

LLM 修复活动：局部提案请求 3 次，契约拒绝 1 次，实际执行修复 1 轮，外层重规划请求 1 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。
自动依赖取证查询 87 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：1/5；实际候选执行：2 次，其中修复后执行 1 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
