# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。执行原因：Observed exception sites (100/100 failure records): /opt/venv/lib/python3.9/site-packages/pandas/io/parsers/base_parser.py:988 × 47, /workspace/recbole/data/utils.py:104 × 33, /usr/local/lib/python3.9/unittest/case.py:688 × 19, /workspace/recbole/data/dataset/dataset.py:1284 × 1。未进入第二阶段：候选验证尚未通过。自动修复受阻：模型接口请求失败。

- 状态：`error`
- 环境：`broken`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=37, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=204, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=204, passed=22, failed=182, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因

L1 导入检查：

```text
Runtime-confirmed import sites: recbole.config, recbole.config.configurator, recbole.data, recbole.data.dataloader, recbole.data.dataloader.abstract_dataloader, recbole.data.dataloader.general_dataloader, recbole.data.dataloader.knowledge_dataloader, recbole.data.dataloader.user_dataloader, recbole.data.interaction, recbole.data.utils, recbole.evaluator, recbole.evaluator.base_metric
已实际导入（已观测位置）：recbole.config, recbole.config.configurator, recbole.data, recbole.data.dataloader, recbole.data.dataloader.abstract_dataloader, recbole.data.dataloader.general_dataloader, recbole.data.dataloader.knowledge_dataloader, recbole.data.dataloader.user_dataloader, recbole.data.interaction, recbole.data.utils, recbole.evaluator, recbole.evaluator.base_metric, recbole.evaluator.collector, recbole.evaluator.evaluator, recbole.evaluator.metrics, recbole.evaluator.register, recbole.evaluator.utils, recbole.quick_start, recbole.quick_start.quick_start, recbole.sampler, recbole.sampler.sampler, recbole.utils, recbole.utils.argument_list, recbole.utils.enum_type, recbole.utils.logger, recbole.utils.utils
```

L3 测试执行：

```text
Observed exception sites (100/100 failure records): /opt/venv/lib/python3.9/site-packages/pandas/io/parsers/base_parser.py:988 × 47, /workspace/recbole/data/utils.py:104 × 33, /usr/local/lib/python3.9/unittest/case.py:688 × 19, /workspace/recbole/data/dataset/dataset.py:1284 × 1
TypeError: expected str, bytes or os.PathLike object, not NoneType
tests/evaluation_setting/test_evaluation_setting.py:87: in test_tors
    objective_function(config_dict=config_dict,
recbole/quick_start/quick_start.py:391: in objective_function
    train_data, valid_data, test_data = load_split_dataloaders(config['dataloader_file'])
recbole/data/utils.py:104: in load_split_dataloaders
    with open(saved_dataloaders_file, 'rb') as f:
E   TypeError: expected str, bytes or os.PathLike object, not NoneType
WARNING  root:configurator.py:163 command line args [-p _repo_env_probe_plugin /workspace/tests] will not be used in RecBole
```


评测阶段：`candidate`

- Executed checks identify a dependency, executable, ABI/library or Python-version failure.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

错误：

```text
PlannerRequestError: HTTP 400: {"error":{"message":"Input tokens exceed the configured limit of 922000 tokens. Your messages resulted in 927441 tokens. Please reduce the length of the messages.【如果您遇到问题，欢迎加入QQ群咨询：1009368550】","type":"invalid_request_error","param":"messages","code":"context_length_exceeded"}}
```

停止原因：模型修复请求失败；候选尚未完成验收，已保留实际执行结果。

LLM 修复活动：局部提案请求 8 次，契约拒绝 3 次，实际执行修复 4 轮，外层重规划请求 2 次、选中新策略 2 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。
自动依赖取证查询 57 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：3/5；实际候选执行：7 次，其中修复后执行 4 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

供应商返回上下文长度超限；检查实际请求大小及供应商模型容量，不要通过增加网络重试处理。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
