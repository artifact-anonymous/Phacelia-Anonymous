# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：有待核实项；L2 测试收集：失败；L3 测试执行：未执行。执行原因：ModuleNotFoundError: No module named 'moat.util.pp。未进入第二阶段：外层策略取证或决策额度已用尽，未产生可准入方案；保留实际候选结果与诊断缺口。

- 状态：`evidence_exhausted`
- 环境：`broken`
- 测试：`blocked`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 有待核实项 (findings) | scanned_files=60, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 失败 (failed) | collected=0, passed=0, failed=0, errors=20, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 未执行 (not_run) | — |

## 分层原因

L1 导入检查：

```text
静态扫描未解析模块：moat._dev_fix, moat.kv.client, moat.kv.server, moat.util；不等同于这些包都必须安装。
```

L2 测试收集：

```text
ModuleNotFoundError: No module named 'moat.util.pp
ImportError while importing test module '/workspace/tests/mqtt/protocol/test_handler.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/local/lib/python3.11/importlib/__init__.py:126: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/mqtt/protocol/test_handler.py:13: in <module>
    from moat.mqtt.mqtt.constants import QOS_0, QOS_1, QOS_2
moat/mqtt/mqtt/__init__.py:5: in <module>
    from .connack import ConnackPacket
moat/mqtt/mqtt/connack.py:5: in <module>
    from ..codecs import read_or_raise
moat/mqtt/codecs.py:19: in <module>
    from moat.util import packer as dkv_packer
.tox/py311/lib/python3.11/site-packages/moat/util/__init__.py:17: in <module>
    from .config import CFG, ensure_cfg  # noqa: E402, F401
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.tox/py311/lib/python3.11/site-packages/moat/util/config.py:10: in <module>
    from .yaml import yload
.tox/py311/lib/python3.11/site-packages/moat/util/yaml.py:19: in <module>
    from moat.lib.codec.proxy import name2obj
.tox/py311/lib/python3.11/site-packages/moat/lib/codec/proxy.py:34: in <module>
    from moat.util.pp import pop_kw, push_kw
E   ModuleNotFoundError: No module named 'moat.util.pp'
```

L3 测试执行：

```text
Collection did not produce a complete nonempty suite.
```


评测阶段：`candidate`

- Executed checks identify a dependency, executable, ABI/library or Python-version failure.

修复验证：通过，继续三层评测。

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`travis`；.travis.yml:tests-1 runtime architecture=x64

错误：

```text
PlannerRequestError: Research limit reached with explicit unresolved diagnostic gaps; existing test failures and candidate evidence are retained.
```

停止原因：外层策略取证或决策额度已用尽，未产生可准入方案；保留实际候选结果与诊断缺口。

LLM 修复活动：局部提案请求 4 次，契约拒绝 6 次，实际执行修复 0 轮，外层重规划请求 2 次、选中新策略 1 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：2/5；实际候选执行：2 次，其中修复后执行 0 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

按 diagnostic_gaps 检查缺少的运行时或源码事实；后续观察建议尚未执行，原有测试失败仍然保留。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
