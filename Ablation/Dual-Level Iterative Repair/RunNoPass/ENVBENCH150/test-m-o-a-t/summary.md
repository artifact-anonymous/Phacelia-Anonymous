# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：有待核实项；L2 测试收集：失败；L3 测试执行：未执行。执行原因：ModuleNotFoundError: No module named 'moat.util.pp'。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

- 状态：`candidate_failed`
- 环境：`broken`
- 测试：`blocked`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 有待核实项 (findings) | scanned_files=60, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 失败 (failed) | collected=7, passed=0, failed=0, errors=18, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 未执行 (not_run) | — |

## 分层原因

L1 导入检查：

```text
Static unresolved imports (4): moat._dev_fix, moat.kv.client, moat.kv.server, moat.util
静态扫描未解析模块：moat._dev_fix, moat.kv.client, moat.kv.server, moat.util；不等同于这些包都必须安装。
```

L2 测试收集：

```text
ModuleNotFoundError: No module named 'moat.util.pp'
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
Observed nested exceptions:
builtins.ModuleNotFoundError: No module named 'moat.util.pp'
```

L3 测试执行：

```text
Collection did not produce a complete nonempty suite.
```


评测阶段：`candidate`

- pip check reported 1 dependency conflict in /workspace/.tox/py311/bin/python3 (test_session, collect.pip_check). moat-kv 0.70.24 has requirement moat-mqtt~=0.42.3, but you have moat-mqtt 0.40.2.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`travis`；.travis.yml:tests-1 runtime architecture=x64

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 1 次回复未通过检查。本次构建执行了 9 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
