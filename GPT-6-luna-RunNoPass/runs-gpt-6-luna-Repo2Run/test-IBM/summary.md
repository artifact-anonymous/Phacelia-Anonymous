# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。执行原因：AssertionError: Config has to be initialized with encoder config。未进入第二阶段：外层策略取证或决策额度已用尽，未产生可准入方案；保留实际候选结果与诊断缺口。

- 状态：`evidence_exhausted`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=6, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=4, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=4, passed=1, failed=3, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因

L3 测试执行：

```text
AssertionError: Config has to be initialized with encoder config
Traceback (most recent call last):
  File "/workspace/tests/test_inference_pipeline.py", line 20, in setUp
    model = FastFitTrainer(
  File "/workspace/fastfit/train.py", line 986, in export_model
    self.model.save_pretrained(temp_dir)
  File "/opt/venv/lib/python3.8/site-packages/transformers/modeling_utils.py", line 2815, in save_pretrained
    misplaced_generation_parameters = model_to_save.config._get_non_default_generation_parameters()
  File "/opt/venv/lib/python3.8/site-packages/transformers/configuration_utils.py", line 1041, in _get_non_default_generation_parameters
    default_config = self.__class__()
  File "/workspace/fastfit/modeling.py", line 259, in __init__
    assert "encoder" in kwargs, "Config has to be initialized with encoder config"
AssertionError: Config has to be initialized with encoder config

```


评测阶段：`candidate`

- Test-body assertions failed; their cause may be code, fixtures or runtime configuration. Readiness is not established.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/library_tests.yml:run-full-tests-suit runs-on='ubuntu-latest'

错误：

```text
PlannerRequestError: Research limit reached with explicit unresolved diagnostic gaps; existing test failures and candidate evidence are retained.
```

停止原因：外层策略取证或决策额度已用尽，未产生可准入方案；保留实际候选结果与诊断缺口。

诊断观察（引文已核验；不替代测试结果，不证明失败因果或不可修复）：

- 候选 `6882a9216d56` / `other_observation`：The inference pipeline setup fails with an encoder-config assertion.
- 候选 `6882a9216d56` / `other_observation`：The inference pipeline setup fails with an encoder-config assertion.
- 候选 `6882a9216d56` / `other_observation`：The inference pipeline setup fails with an encoder-config assertion.

第 1 次执行的逐项诊断（原始测试结果保留）

- `test_inference_pipeline.TestInferencePipeline.test_inference_pipeline_simple` (call) The inference pipeline setup fails with an encoder-config assertion.；需要进一步取证
- `test_inference_pipeline.TestInferencePipeline.test_inference_pipeline_with_batch` (call) The inference pipeline setup fails with an encoder-config assertion.；需要进一步取证
- `test_inference_pipeline.TestInferencePipeline.test_inference_pipeline_with_top_k` (call) The inference pipeline setup fails with an encoder-config assertion.；需要进一步取证

LLM 修复活动：局部提案请求 0 次，契约拒绝 3 次，实际执行修复 0 轮，外层重规划请求 2 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：2/5；实际候选执行：1 次，其中修复后执行 0 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

按 diagnostic_gaps 检查缺少的运行时或源码事实；后续观察建议尚未执行，原有测试失败仍然保留。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
