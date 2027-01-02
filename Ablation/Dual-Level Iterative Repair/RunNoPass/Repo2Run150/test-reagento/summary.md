# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：证据不足；L2 测试收集：受阻；L3 测试执行：未执行。执行原因：-py3-none-any.whl。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

- 状态：`candidate_failed`
- 环境：`broken`
- 测试：`blocked`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 证据不足 (insufficient_evidence) | scanned_files=150, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 受阻 (blocked) | collected=347, passed=0, failed=0, errors=0, skipped=1, xfailed=0, xpassed=0 |
| L3 测试执行 | 未执行 (not_run) | — |

## 分层原因

L1 导入检查：

```text
Collection did not finish successfully; resolved individual imports do not establish complete L1 coverage.; Statically resolved in test interpreter (execution unconfirmed): aiogram, aiogram.dispatcher.event.handler, aiogram.filters, aiogram.fsm.state, aiogram.types, aiogram_dialog, aiogram_dialog.test_tools, aiogram_dialog.test_tools.keyboard, aiogram_dialog.widgets.kbd, aiogram_dialog.widgets.text, aiohttp, aiohttp.abc
已在测试解释器静态解析（不代表已执行）：aiogram, aiogram.dispatcher.event.handler, aiogram.filters, aiogram.fsm.state, aiogram.types, aiogram_dialog, aiogram_dialog.test_tools, aiogram_dialog.test_tools.keyboard, aiogram_dialog.widgets.kbd, aiogram_dialog.widgets.text, aiohttp, aiohttp.abc, aiohttp.test_utils, aiohttp.typedefs, aiohttp.web, aiohttp.web_app, aiohttp.web_request, aiohttp.web_response, aiohttp.web_routedef, arq, arq.typing, asgi_lifespan, click, click.testing, fastapi, fastapi.routing, fastapi.testclient, faststream, faststream.__about__, faststream.broker.message, faststream.nats, faststream.types, faststream.utils.context, flask, flask.sansio.scaffold, flask.typing, google.protobuf, google.protobuf.internal, google.protobuf.message, grpc, grpc.aio, litestar, litestar.contrib.htmx.request, litestar.enums, litestar.testing, litestar.types, sanic, sanic.models.handler_types, sanic_routing, starlette.applications, starlette.requests, starlette.responses, starlette.routing, starlette.testclient, starlette.types, starlette.websockets, taskiq, telebot, telebot.types
```

L2 测试收集：

```text
-py3-none-any.whl
click-817: commands[0]> pytest --cov=dishka --cov-append --cov-report=term-missing -v tests/integrations/click
============================= test session starts ==============================
platform linux -- Python 3.10.22, pytest-8.4.2, pluggy-1.7.0 -- /workspace/.tox/click-817/bin/python3
cachedir: .tox/click-817/.pytest_cache
rootdir: /workspace
configfile: pyproject.toml
plugins: asyncio-0.24.0, repeat-0.9.4, cov-5.0.0
asyncio: mode=strict, default_loop_scope=None
collecting ... collected 4 items

<Dir workspace>
  <Dir tests>
    <Package integrations>
      <Package click>
        <Module test_click.py>
          <Function test_app_dependency[dishka_app]>
          <Function test_app_dependency[dishka_auto_app]>
          <Function test_app_dependency_with_nested_groups>
          <Function test_app_dependency_with_option>

========================== 4 tests collected in 1.55s ==========================
  unit: OK (7.15=setup[1.27]+cmd[5.87] seconds)
  real_world_example: OK (5.17=setup[0.40]+cmd[4.77] seconds)
  fastapi-0096: OK (3.97=setup[0.44]+cmd[3.54] seconds)
  fastapi-0109: OK (4.12=setup[0.42]+cmd[3.69] seconds)
  aiohttp-393: OK (3.42=setup[0.40]+cmd[3.03] seconds)
  flask-302: OK (3.19=setup[0.41]+cmd[2.78] seconds)
  litestar-230: OK (4.70=setup[0.41]+cmd[4.29] seconds)
  aiogram-330: OK (8.69=setup[0.44]+cmd[8.25] seconds)
  telebot-415: OK (2.98=setup[0.38]+cmd[2.60] seconds)
  starlette-0270: OK (3.21=setup[0.38]+cmd[2.84] seconds)
  faststream-047: FAIL code 5 (3.30=setup[0.38]+cmd[2.91] seconds)
  faststream-050: OK (3.59=setup[0.38]+cmd[3.21] seconds)
  arq-0250: OK (2.98=setup[0.38]+cmd[2.60] seconds)
  taskiq-0110: OK (3.32=setup[0.38]+cmd[2.94] seconds)
  sanic-23121: OK (3.37=setup[0.38]+cmd[2.99] seconds)
  aiogram-dialog-210: OK (24.86=setup[0.37]+cmd[12.59,11.91] seconds)
  grpcio-1641: OK (3.00=setup[0.37]+cmd[2.62] seconds)
  click-817: OK (2.65=setup[0.37]+cmd[2.28] seconds)
  evaluation failed :( (93.79 seconds)
```

L3 测试执行：

```text
Collection did not produce a complete nonempty suite.
```


评测阶段：`candidate`

- Executed checks identify a dependency, executable, ABI/library or Python-version failure.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 7 次回复未通过检查。本次构建执行了 3 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
