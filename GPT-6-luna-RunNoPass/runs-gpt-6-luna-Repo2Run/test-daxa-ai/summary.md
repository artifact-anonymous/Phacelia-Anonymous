# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：证据不足；L2 测试收集：失败；L3 测试执行：未执行。执行原因：OSError: daxa-ai/pebblo-classifier-v2 is not a local folder and is not a valid model identifier listed on 'https://huggingface.co/models。未进入第二阶段：外层策略取证或决策额度已用尽，未产生可准入方案；保留实际候选结果与诊断缺口。

- 状态：`evidence_exhausted`
- 环境：`unknown`
- 测试：`blocked`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 证据不足 (insufficient_evidence) | scanned_files=69, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 失败 (failed) | collected=71, passed=0, failed=0, errors=6, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 未执行 (not_run) | — |

## 分层原因

L1 导入检查：

```text
Collection did not finish successfully; resolved individual imports do not establish complete L1 coverage.
```

L2 测试收集：

```text
OSError: daxa-ai/pebblo-classifier-v2 is not a local folder and is not a valid model identifier listed on 'https://huggingface.co/models
 ID: Root=1-6b0d2edb-3023204d74c764cf1a029452;b324b89d-bd8c-49f7-b3b2-a7fad95de123)
E   
E   Repository Not Found for url: https://huggingface.co/daxa-ai/pebblo-classifier-v2/resolve/a9a3816784cd6f5feb5a515e9536de78d64d6d49/tokenizer_config.json.
E   Please make sure you specified the correct `repo_id` and `repo_type`.
E   If you are trying to access a private or gated repo, make sure you are authenticated. For more details, see https://huggingface.co/docs/huggingface_hub/authentication

The above exception was the direct cause of the following exception:
tests/app/service/test_classification.py:8: in <module>
    from pebblo.app.service.classification import Classification
pebblo/app/service/classification.py:22: in <module>
    topic_classifier_obj = TopicClassifier()
pebblo/topic_classifier/topic_classifier.py:41: in __init__
    _tokenizer = AutoTokenizer.from_pretrained(
/opt/venv/lib/python3.10/site-packages/transformers/models/auto/tokenization_auto.py:767: in from_pretrained
    tokenizer_config = get_tokenizer_config(pretrained_model_name_or_path, **kwargs)
/opt/venv/lib/python3.10/site-packages/transformers/models/auto/tokenization_auto.py:600: in get_tokenizer_config
    resolved_config_file = cached_file(
/opt/venv/lib/python3.10/site-packages/transformers/utils/hub.py:421: in cached_file
    raise EnvironmentError(
E   OSError: daxa-ai/pebblo-classifier-v2 is not a local folder and is not a valid model identifier listed on 'https://huggingface.co/models'
E   If this is a private repository, make sure to pass a token having permission to this repo either by logging in with `huggingface-cli login` or by passing `token=<your_token>`
Note: Environment variable`HF_TOKEN` is set and is the current active token independently from the token you've just configured.

```

L3 测试执行：

```text
Collection did not produce a complete nonempty suite.
```


评测阶段：`candidate`

- Failures require further diagnosis; they do not establish that the environment is ready.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/tests.yml:RunUnitTests runs-on='ubuntu-latest'

错误：

```text
PlannerRequestError: Research limit reached with explicit unresolved diagnostic gaps; existing test failures and candidate evidence are retained.
```

停止原因：外层策略取证或决策额度已用尽，未产生可准入方案；保留实际候选结果与诊断缺口。

诊断观察（引文已核验；不替代测试结果，不证明失败因果或不可修复）：

- 候选 `e13214b37355` / `external_request_failure`：Collection requests tokenizer_config.json from the same Hugging Face repository and pinned revision and receives HTTP 404. The response does not establish whether the cause is an unavailable file, repository access, or another external condition.
- 候选 `e13214b37355` / `external_request_failure`：Each collection traceback records a 404 for tokenizer_config.json at the same Hugging Face repository and pinned revision, followed by RepositoryNotFoundError. The source trace shows TopicClassifier is constructed at module import, before the tests' later patches can take effect. Passive http_evidence was not recorded, so the response body and external cause are unknown.

LLM 修复活动：局部提案请求 2 次，契约拒绝 0 次，实际执行修复 0 轮，外层重规划请求 2 次、选中新策略 1 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。
自动依赖取证查询 6 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：2/5；实际候选执行：2 次，其中修复后执行 0 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

按 diagnostic_gaps 检查缺少的运行时或源码事实；后续观察建议尚未执行，原有测试失败仍然保留。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
