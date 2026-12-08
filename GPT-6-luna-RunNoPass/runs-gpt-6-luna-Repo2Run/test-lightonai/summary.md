# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。执行原因：TypeError: add_items(): incompatible function arguments. The following argument types are supported:。未进入第二阶段：Environment proposal search budget reached without another executable candidate. Last rejection: LLM produced no new admissible environment strategy within this strategy correction limit; last rejection: LLM produced invalid environment plans 3 times: Cannot prove inline write target is outside the repository; use a literal absolute environment path or a directly bound function argument

- 状态：`model_blocked`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=35, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=27, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=23, passed=18, failed=5, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因

L3 测试执行：

```text
TypeError: add_items(): incompatible function arguments. The following argument types are supported:
>> model = models.ColBERT(
060     ...     model_name_or_path="sentence-transformers/all-MiniLM-L6-v2",
061     ... )
062 
063     >>> documents_embeddings = model.encode(
064     ...     ["fruits are healthy.", "fruits are good for health.", "fruits are bad for health."],
065     ...     is_query=False,
066     ... )
067 
068     >>> index = index.add_documents(
UNEXPECTED EXCEPTION: TypeError('add_items(): incompatible function arguments. The following argument types are supported:\n    1. add_items(self, vectors: ndarray[dtype=float32], ids: collections.abc.Sequence[int] | None = None, num_threads: int = -1) -> list[int]\n\nInvoked with types: voyager.voyager_ext.FloatIndex, list')
Traceback (most recent call last):
  File "/usr/local/lib/python3.10/doctest.py", line 1350, in __run
    exec(compile(example.source, filename, "single",
  File "<doctest pylate.indexes.voyager.Voyager[4]>", line 1, in <module>
  File "/workspace/pylate/indexes/voyager.py", line 216, in add_documents
    embeddings_ids = self.index.add_items(
TypeError: add_items(): incompatible function arguments. The following argument types are supported:
    1. add_items(self, vectors: ndarray[dtype=float32], ids: collections.abc.Sequence[int] | None = None, num_threads: int = -1) -> list[int]

Invoked with types: voyager.voyager_ext.FloatIndex, list
/workspace/pylate/indexes/voyager.py:68: UnexpectedException
Adding documents to the index (bs=2000):   0%|          | 0/1 [00:00<?, ?it/s]Adding documents to the index (bs=2000):   0%|          | 0/1 [00:00<?, ?it/s]

WARNING  pylate.models.colbert:colbert.py:275 The checkpoint does not contain a linear projection layer. Adding one with output dimensions (384, 128).
WARNING  pylate.models.colbert:colbert.py:278 Created a PyLate model from base encoder.
```


评测阶段：`candidate`

- L2/L3 test selection mismatch: L2 collected=27, L3 collected=23, passed=18. Selection SHA256: L2=fb8b9a7bad9a844790555179fe380ca68cc4563b991f6e9e5140370fdec8c723, L3=f5e5ecd92057420053d26a1ad7f88751aa1bb9e82d135c75bc1954fefae33700. Only in L2 (4): {"cwd": ".", "environment": "3.10.22", "implementation": "CPython", "name": null, "python": "3.10.22"}::tests/test_contrastive.py::test_contrastive_training; {"cwd": ".", "environment": "3.10.22", "implementation": "CPython", "name": null, "python": "3.10.22"}::tests/test_kd.py::test_kd_training. Only in L3 (0): . Inspect dynamic parametrization, collection hooks and L2/L3 runtime differences. Passing L3 tests does not establish identical test selection.

资源清理警告：
- checkpoint-cleanup-checkpoint-0927589a971d: Error response from daemon: No such image: repo-env-agent:checkpoint-0927589a971d

- checkpoint-cleanup-checkpoint-115d396e16bc: Error response from daemon: No such image: repo-env-agent:checkpoint-115d396e16bc

- checkpoint-cleanup-checkpoint-59bdb4665255: Error response from daemon: No such image: repo-env-agent:checkpoint-59bdb4665255

- checkpoint-cleanup-checkpoint-6bf561c48886: Error response from daemon: No such image: repo-env-agent:checkpoint-6bf561c48886

- checkpoint-cleanup-checkpoint-88b3ceac76d9: Error response from daemon: No such image: repo-env-agent:checkpoint-88b3ceac76d9

- image-cleanup-candidate-2861a5a6c3f0: Error response from daemon: No such image: repo-env-agent:candidate-2861a5a6c3f0


仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

错误：

```text
Environment proposal search budget reached without another executable candidate. Last rejection: LLM produced no new admissible environment strategy within this strategy correction limit; last rejection: LLM produced invalid environment plans 3 times: Cannot prove inline write target is outside the repository; use a literal absolute environment path or a directly bound function argument
```

停止原因：Environment proposal search budget reached without another executable candidate. Last rejection: LLM produced no new admissible environment strategy within this strategy correction limit; last rejection: LLM produced invalid environment plans 3 times: Cannot prove inline write target is outside the repository; use a literal absolute environment path or a directly bound function argument

诊断观察（引文已核验；不替代测试结果，不证明失败因果或不可修复）：

- 候选 `d92cb8fae3a0` / `external_request_failure`：The BEIR download operation failed with a TLS EOF; the cause of the connection termination is unknown.
- 候选 `d92cb8fae3a0` / `other_observation`：The model-loading failure reports a missing pooling configuration file; the related runtime cache contents and effective cache behavior are not established by the preparation-image listing.
- 候选 `d92cb8fae3a0` / `external_request_failure`：The dataset-loading calls report Hub connection errors caused by SSL failures; the cause of those connection failures is unknown.
- 候选 `d92cb8fae3a0` / `other_observation`：The distillation evaluator reached the Sentence Transformers pooling loader, which could not open the required cached config. This does not determine why the cache is incomplete or whether prefetching all required model files will succeed.
- 候选 `d92cb8fae3a0` / `external_request_failure`：Model and dataset Hub operations reported TLS EOFs or an SSL reachability error. These observations do not identify the routing layer or prove an external policy refusal.

LLM 修复活动：局部提案请求 8 次，契约拒绝 7 次，实际执行修复 1 轮，外层重规划请求 4 次、选中新策略 3 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。
自动依赖取证查询 4 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：5/5；实际候选执行：5 次，其中修复后执行 1 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

Review the recorded repair/service evidence and rerun the builder in a new output directory.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
