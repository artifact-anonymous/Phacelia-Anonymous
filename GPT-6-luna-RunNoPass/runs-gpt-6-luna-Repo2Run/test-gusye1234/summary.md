# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。执行原因：Observed exception sites (5/5 failure records): /workspace/nano_graphrag/_llm.py:66 × 2, /workspace/nano_graphrag/_op.py:705 × 1, /workspace/tests/test_rag.py:73 × 1, /workspace/nano_graphrag/_op.py:1101 × 1。未进入第二阶段：Interrupted by user

- 状态：`interrupted`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=29, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=78, passed=0, failed=0, errors=0, skipped=1, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=78, passed=73, failed=5, errors=0, skipped=1, xfailed=0, xpassed=0 |

## 分层原因

L3 测试执行：

```text
Observed exception sites (5/5 failure records): /workspace/nano_graphrag/_llm.py:66 × 2, /workspace/nano_graphrag/_op.py:705 × 1, /workspace/tests/test_rag.py:73 × 1, /workspace/nano_graphrag/_op.py:1101 × 1
AttributeError: 'str' object has no attribute 'chat
ssed 5 communities⠦ Processed 6 communities
INFO     nano-graphrag:kv_json.py:16 Load KV full_docs with 0 data
INFO     nano-graphrag:kv_json.py:16 Load KV text_chunks with 0 data
INFO     nano-graphrag:kv_json.py:16 Load KV llm_response_cache with 187 data
INFO     nano-graphrag:kv_json.py:16 Load KV community_reports with 0 data
INFO     nano-vectordb:dbs.py:81 Init {'embedding_dim': 384, 'metric': 'cosine', 'storage_file': './tests/nano_graphrag_cache_TEST/vdb_entities.json'} 0 data
INFO     nano-vectordb:dbs.py:81 Init {'embedding_dim': 384, 'metric': 'cosine', 'storage_file': './tests/nano_graphrag_cache_TEST/vdb_chunks.json'} 0 data
INFO     nano-graphrag:graphrag.py:279 [New Docs] inserting 1 docs
INFO     nano-graphrag:graphrag.py:299 [New Chunks] inserting 42 chunks
INFO     nano-graphrag:graphrag.py:301 Insert chunks for naive RAG
INFO     nano-graphrag:vdb_nanovectordb.py:29 Inserting 42 vectors to chunks
INFO     nano-graphrag:graphrag.py:308 [Entity Extraction]...
INFO     nano-graphrag:vdb_nanovectordb.py:29 Inserting 427 vectors to entities
INFO     nano-graphrag:graphrag.py:321 [Community Report]...
INFO     nano-graphrag:gdb_networkx.py:221 Each level has communities: {0: 17, 1: 27, 2: 9}
INFO     nano-graphrag:_op.py:643 Generating by levels: [2, 1, 0]
INFO     nano-graphrag:_utils.py:113 JSON data successfully extracted.
INFO     nano-graphrag:_utils.py:113 JSON data successfully extracted.
INFO     nano-graphrag:_utils.py:113 JSON data successfully extracted.
INFO     nano-graphrag:_utils.py:113 JSON data successfully extracted.
INFO     nano-graphrag:_utils.py:113 JSON data successfully extracted.
INFO     nano-graphrag:_utils.py:113 JSON data successfully extracted.
INFO     nano-graphrag:gdb_networkx.py:28 Writing graph with 429 nodes, 392 edges
```


评测阶段：`candidate`

- Failures require further diagnosis; they do not establish that the environment is ready.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/test.yml:test runs-on='ubuntu-latest'

错误：

```text
Interrupted by user
```

停止原因：Interrupted by user

第 2 次执行的逐项诊断（原始测试结果保留）

- `tests/test_rag.py::test_insert` (call) 需要进一步取证
- `tests/test_rag.py::test_local_query` (call) 需要进一步取证
- `tests/test_rag.py::test_global_query` (call) 需要进一步取证
- `tests/test_rag.py::test_naive_query` (call) 需要进一步取证
- `tests/test_rag.py::test_subcommunity_insert` (call) 需要进一步取证

LLM 修复活动：局部提案请求 1 次，契约拒绝 8 次，实际执行修复 1 轮，外层重规划请求 3 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。
自动依赖取证查询 14 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：3/5；实际候选执行：2 次，其中修复后执行 1 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
