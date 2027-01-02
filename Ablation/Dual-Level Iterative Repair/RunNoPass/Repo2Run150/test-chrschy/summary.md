# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。执行原因：Observed exception sites (4/4 failure records): /workspace/src/fact_finder/tools/entity_detector.py:29 × 2, /workspace/tests/chains/test_subgraph_extractor_chain.py:17 × 1, /workspace/src/fact_finder/tools/semantic_scholar_search_api_wrapper.py:19 × 1。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

- 状态：`candidate_inconclusive`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=86, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=121, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=121, passed=113, failed=2, errors=2, skipped=4, xfailed=0, xpassed=0 |

## 分层原因

L3 测试执行：

```text
Observed exception sites (4/4 failure records): /workspace/src/fact_finder/tools/entity_detector.py:29 × 2, /workspace/tests/chains/test_subgraph_extractor_chain.py:17 × 1, /workspace/src/fact_finder/tools/semantic_scholar_search_api_wrapper.py:19 × 1
AssertionError: assert [] == [{'d': {'id':...ondo'})}, ...]
tests/chains/test_subgraph_extractor_chain.py:17: in test_subgraph_extraction_chain
    assert result[chain.output_key][chain.output_key] == expected_graph_result
E   AssertionError: assert [] == [{'d': {'id':...ondo'})}, ...]
E     
E     Right contains 32 more items, first extra item: {'d': {'id': 'dr:bayphth0000509', 'index': 14141, 'name': 'phenytoin', 'source': 'drugbank'}, 'dis': {'id': 'sd:baypht...source': 'drugbank'}, 'indication', {'id': 'sd:bayphth009438', 'index': 84209, 'name': 'epilepsy', 'source': 'mondo'})}
E     Use -v to get more diff
```


评测阶段：`candidate`

- Failures require further diagnosis; they do not establish that the environment is ready.

资源清理警告：
- checkpoint-cleanup-checkpoint-1939d97b2b7c: Error response from daemon: No such image: repo-env-agent:checkpoint-1939d97b2b7c

- checkpoint-cleanup-checkpoint-3206057f3ed0: Error response from daemon: No such image: repo-env-agent:checkpoint-3206057f3ed0

- checkpoint-cleanup-checkpoint-50edb653a331: Error response from daemon: No such image: repo-env-agent:checkpoint-50edb653a331

- checkpoint-cleanup-checkpoint-616ffdaecae5: Error response from daemon: No such image: repo-env-agent:checkpoint-616ffdaecae5

- checkpoint-cleanup-checkpoint-61d2e579d638: Error response from daemon: No such image: repo-env-agent:checkpoint-61d2e579d638

- checkpoint-cleanup-checkpoint-7c75c14490a9: Error response from daemon: No such image: repo-env-agent:checkpoint-7c75c14490a9

- checkpoint-cleanup-checkpoint-a8b339d8324d: Error response from daemon: No such image: repo-env-agent:checkpoint-a8b339d8324d

- checkpoint-cleanup-checkpoint-ab1a1a254c1c: Error response from daemon: No such image: repo-env-agent:checkpoint-ab1a1a254c1c

- checkpoint-cleanup-checkpoint-b3323bda44e2: Error response from daemon: No such image: repo-env-agent:checkpoint-b3323bda44e2

- checkpoint-cleanup-checkpoint-dd0fe073ad5d: Error response from daemon: No such image: repo-env-agent:checkpoint-dd0fe073ad5d

- checkpoint-cleanup-checkpoint-ee54df900ff9: Error response from daemon: No such image: repo-env-agent:checkpoint-ee54df900ff9

- checkpoint-cleanup-checkpoint-f53a28d1b3b2: Error response from daemon: No such image: repo-env-agent:checkpoint-f53a28d1b3b2

- checkpoint-cleanup-checkpoint-f5a93f767c48: Error response from daemon: No such image: repo-env-agent:checkpoint-f5a93f767c48

- image-cleanup-candidate-33c42fb4791f: Error response from daemon: No such image: repo-env-agent:candidate-33c42fb4791f

- image-cleanup-candidate-be610453b684: Error response from daemon: No such image: repo-env-agent:candidate-be610453b684

- image-cleanup-candidate-372ea83a3ef3: Error response from daemon: No such image: repo-env-agent:candidate-372ea83a3ef3


仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 7 次回复未通过检查。本次构建执行了 3 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
