# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。执行原因：Observed exception sites (13/13 failure records): /usr/local/lib/python3.9/unittest/mock.py:1377 × 6, /workspace/nano_graphrag/entity_extraction/module.py:276 × 2, /workspace/nano_graphrag/_llm.py:66 × 2, /workspace/nano_graphrag/_op.py:705 × 1。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

- 状态：`candidate_inconclusive`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=29, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=78, passed=0, failed=0, errors=0, skipped=1, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=78, passed=65, failed=9, errors=4, skipped=1, xfailed=0, xpassed=0 |

## 分层原因

L3 测试执行：

```text
Observed exception sites (13/13 failure records): /usr/local/lib/python3.9/unittest/mock.py:1377 × 6, /workspace/nano_graphrag/entity_extraction/module.py:276 × 2, /workspace/nano_graphrag/_llm.py:66 × 2, /workspace/nano_graphrag/_op.py:705 × 1
AttributeError: module 'dspy' has no attribute 'TypedChainOfThought'
tests/entity_extraction/test_extract.py:206: in test_extract_entities_dspy_with_empty_chunks
    result = await extract_entities_dspy(chunks, mock_graph_storage, mock_vector_storage, global_config)
nano_graphrag/entity_extraction/extract.py:87: in extract_entities_dspy
    entity_extractor = TypedEntityRelationshipExtractor(num_refine_turns=1, self_refine=True)
/opt/venv/lib/python3.9/site-packages/dspy/primitives/program.py:24: in __call__
    cls.__init__(obj, *args, **kwargs)
nano_graphrag/entity_extraction/module.py:276: in __init__
    self.extractor = dspy.TypedChainOfThought(signature=CombinedExtraction, max_retries=max_retries)
E   AttributeError: module 'dspy' has no attribute 'TypedChainOfThought'
```


评测阶段：`candidate`

- Failures require further diagnosis; they do not establish that the environment is ready.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/test.yml:test runs-on='ubuntu-latest'

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 7 次回复未通过检查。本次构建执行了 3 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
