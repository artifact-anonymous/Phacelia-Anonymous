# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：证据不足；L2 测试收集：通过；L3 测试执行：失败。执行原因：Observed exception sites (17/17 failure records): /workspace/.venv/lib/python3.9/site-packages/plotly/express/_imshow.py:555 × 16, /workspace/src/qibocal/protocols/two_qubit_interaction/chsh/protocol.py:83 × 1。

- 状态：`interrupted`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 证据不足 (insufficient_evidence) | scanned_files=132, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=1135, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=1134, passed=1117, failed=17, errors=0, skipped=0, xfailed=0, xpassed=0 |

上表为最近执行的第 3 个候选。已保存的最佳候选来自第 2 次执行（41998f871c49）。

- L1 导入检查 insufficient_evidence
- L2 测试收集 passed (collected=1135, completed=0, passed=0, failed=0, errors=0, skipped=0, timed_out_tests=0)
- L3 测试执行 failed (collected=1134, completed=1134, passed=1118, failed=16, errors=0, skipped=0, timed_out_tests=0)

## 分层原因

L1 导入检查：

```text
L1 did not cover the source files selected by L2. Static scan does not cover its own collected source files: doc/source/tutorials/advanced.rst; doc/source/tutorials/advanced.rst: invalid syntax (advanced.rst, line 222); Runtime-confirmed import sites: click, click.testing, jinja2, numpy, numpy.typing, pandas, plotly.express, plotly.graph_objects, plotly.subplots, pydantic.dataclasses, qibo, qibo.backends
已实际导入（已观测位置）：click, click.testing, jinja2, numpy, numpy.typing, pandas, plotly.express, plotly.graph_objects, plotly.subplots, pydantic.dataclasses, qibo, qibo.backends, qibo.backends.abstract, qibo.config, qibo.models, qibo.noise, qibo.quantum_info, qibo.result, qibo.transpiler.pipeline, qibo.transpiler.unroller, qibolab, qibolab.native, qibolab.platform, qibolab.pulses, qibolab.qubits, qibolab.serialize, qibolab.sweeper, scipy, scipy.linalg, scipy.optimize, scipy.signal, sklearn.metrics, sklearn.model_selection
```

L3 测试执行：

```text
Observed exception sites (17/17 failure records): /workspace/.venv/lib/python3.9/site-packages/plotly/express/_imshow.py:555 × 16, /workspace/src/qibocal/protocols/two_qubit_interaction/chsh/protocol.py:83 × 1
AttributeError: 'NoneType' object has no attribute 'layout
nts.dummy.DummyLocalOscillator object at 0x7fffd2dd7a60>.
INFO     qibo.config:platform.py:194 Minimal execution time (sequence): 2e-05
INFO     qibo.config:dummy.py:91 Disconnecting dummy instrument.
INFO     qibo.config:platform.py:148 Connecting to instrument <qibolab.instruments.dummy.DummyInstrument object at 0x7fffd2dd74c0>.
INFO     qibo.config:dummy.py:88 Connecting to dummy instrument.
INFO     qibo.config:platform.py:148 Connecting to instrument <qibolab.instruments.dummy.DummyLocalOscillator object at 0x7fffd2dd7a60>.
INFO     qibo.config:platform.py:194 Minimal execution time (sequence): 4.04e-05
INFO     qibo.config:dummy.py:91 Disconnecting dummy instrument.
INFO     qibo.config:platform.py:148 Connecting to instrument <qibolab.instruments.dummy.DummyInstrument object at 0x7fffd2dd74c0>.
INFO     qibo.config:dummy.py:88 Connecting to dummy instrument.
INFO     qibo.config:platform.py:148 Connecting to instrument <qibolab.instruments.dummy.DummyLocalOscillator object at 0x7fffd2dd7a60>.
INFO     qibo.config:platform.py:194 Minimal execution time (sequence): 4.04e-05
INFO     qibo.config:dummy.py:91 Disconnecting dummy instrument.
INFO     qibo.config:platform.py:148 Connecting to instrument <qibolab.instruments.dummy.DummyInstrument object at 0x7fffd2dd74c0>.
INFO     qibo.config:dummy.py:88 Connecting to dummy instrument.
INFO     qibo.config:platform.py:148 Connecting to instrument <qibolab.instruments.dummy.DummyLocalOscillator object at 0x7fffd2dd7a60>.
INFO     qibo.config:platform.py:194 Minimal execution time (sequence): 2.08e-05
INFO     qibo.config:dummy.py:91 Disconnecting dummy instrument.
INFO     qibocal.config:operation.py:48 Finished acquisition in less than 1 second.
INFO     qibocal.config:operation.py:48 Finished fit in less than 1 second.
L3 source verification: Native preparation lacks a complete aggregate observation; interrupted sessions cannot certify lifecycle completion
```


评测阶段：`candidate`

- Failures require further diagnosis; they do not establish that the environment is ready.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.repo-env-workflows/a9d5668d8ecfacabc7d9f955/.github/workflows/rules-poetry.yml:build[1]/build runs-on='ubuntu-latest'

错误：

```text
Interrupted by user
```

停止原因：Interrupted by user

LLM 修复活动：局部提案请求 2 次，契约拒绝 0 次，实际执行修复 2 轮，外层重规划请求 0 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：1/5；实际候选执行：3 次，其中修复后执行 2 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
