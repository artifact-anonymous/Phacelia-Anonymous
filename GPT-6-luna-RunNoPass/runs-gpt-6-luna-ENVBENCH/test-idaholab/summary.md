# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：受阻；L3 测试执行：未执行。执行原因：django.core.exceptions.ImproperlyConfigured: Cannot import 'test'. Check that 'civet.apps.scheduleConfig.name' is correct.。

- 状态：`interrupted`
- 环境：`broken`
- 测试：`blocked`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=117, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 受阻 (blocked) | collected=0, passed=0, failed=0, errors=0, skipped=0 |
| L3 测试执行 | 未执行 (not_run) | — |

## 分层原因

L2 测试收集：

```text
django.core.exceptions.ImproperlyConfigured: Cannot import 'test'. Check that 'civet.apps.scheduleConfig.name' is correct.
Interpreter: /opt/venv/bin/python
t):
  File "/opt/venv/lib/python3.8/site-packages/django/apps/config.py", line 244, in create
    app_module = import_module(app_name)
  File "/usr/local/lib/python3.8/importlib/__init__.py", line 127, in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
  File "<frozen importlib._bootstrap>", line 1014, in _gcd_import
  File "<frozen importlib._bootstrap>", line 991, in _find_and_load
  File "<frozen importlib._bootstrap>", line 973, in _find_and_load_unlocked
ModuleNotFoundError: No module named 'test'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "./manage.py", line 26, in <module>
    execute_from_command_line(sys.argv)
  File "/opt/venv/lib/python3.8/site-packages/django/core/management/__init__.py", line 419, in execute_from_command_line
    utility.execute()
  File "/opt/venv/lib/python3.8/site-packages/django/core/management/__init__.py", line 395, in execute
    django.setup()
  File "/opt/venv/lib/python3.8/site-packages/django/__init__.py", line 24, in setup
    apps.populate(settings.INSTALLED_APPS)
  File "/opt/venv/lib/python3.8/site-packages/django/apps/registry.py", line 91, in populate
    app_config = AppConfig.create(entry)
  File "/opt/venv/lib/python3.8/site-packages/django/apps/config.py", line 246, in create
    raise ImproperlyConfigured(
django.core.exceptions.ImproperlyConfigured: Cannot import 'test'. Check that 'civet.apps.scheduleConfig.name' is correct.

```

L3 测试执行：

```text
Collection did not produce a complete nonempty suite.
```


评测阶段：`candidate`

- Executed checks identify a dependency, executable, ABI/library or Python-version failure.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`benchmark_default`；No repository architecture evidence; stable cross-host benchmark default.

错误：

```text
Interrupted by user
```

停止原因：Interrupted by user

LLM 修复活动：局部提案请求 3 次，契约拒绝 9 次，实际执行修复 1 轮，外层重规划请求 3 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：3/5；实际候选执行：2 次，其中修复后执行 1 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
