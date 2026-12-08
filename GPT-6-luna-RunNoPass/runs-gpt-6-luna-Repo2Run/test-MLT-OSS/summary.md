# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。以上层级状态属于最终选中候选；最近执行的是另一候选：L1 导入检查：insufficient_evidence；L2 测试收集：blocked；L3 测试执行：not_run。阻塞阶段：运行停止。执行原因：Interrupted by user。未进入第二阶段：Interrupted by user

- 状态：`interrupted`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=58, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=33, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=33, passed=18, failed=11, errors=4, skipped=0, xfailed=0, xpassed=0 |

## 最近一次候选执行

此结果属于最近执行的候选，不代表最终选中候选或独立验收通过。

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | insufficient_evidence | — |
| L2 测试收集 | blocked | — |
| L3 测试执行 | not_run | — |

## 分层原因

L3 测试执行：

```text
Observed exception sites (15/15 failure records): /opt/venv/lib/python3.11/site-packages/openai/_base_client.py:986 × 8, /opt/venv/lib/python3.11/site-packages/requests/adapters.py:622 × 5, /opt/venv/lib/python3.11/site-packages/pymysql/connections.py:716 × 1, /opt/venv/lib/python3.11/site-packages/sqlalchemy/orm/session.py:973 × 1
requests.exceptions.ConnectionError: HTTPConnectionPool(host='127.0.0.1', port=8086): Max retries exceeded with url: /api/v1/actions (Caused by NewConnectionError('<urllib3.connection.HTTPConnection object at 0x7ffff9cfed50>: Failed to establish a new connection: [Errno 111] Connection refused'))
llowing exception:
/opt/venv/lib/python3.11/site-packages/requests/adapters.py:589: in send
    resp = conn.urlopen(
/opt/venv/lib/python3.11/site-packages/urllib3/connectionpool.py:845: in urlopen
    retries = retries.increment(
/opt/venv/lib/python3.11/site-packages/urllib3/util/retry.py:515: in increment
    raise MaxRetryError(_pool, url, reason) from reason  # type: ignore[arg-type]
E   urllib3.exceptions.MaxRetryError: HTTPConnectionPool(host='127.0.0.1', port=8086): Max retries exceeded with url: /api/v1/actions (Caused by NewConnectionError('<urllib3.connection.HTTPConnection object at 0x7ffff9cfed50>: Failed to establish a new connection: [Errno 111] Connection refused'))

During handling of the above exception, another exception occurred:
tests/e2e/action_test.py:88: in test_create_action
    response = requests.post(api_url, headers=headers, json=valid_payload)
/opt/venv/lib/python3.11/site-packages/requests/api.py:115: in post
    return request("post", url, data=data, json=json, **kwargs)
/opt/venv/lib/python3.11/site-packages/requests/api.py:59: in request
    return session.request(method=method, url=url, **kwargs)
/opt/venv/lib/python3.11/site-packages/requests/sessions.py:589: in request
    resp = self.send(prep, **send_kwargs)
/opt/venv/lib/python3.11/site-packages/requests/sessions.py:703: in send
    r = adapter.send(request, **kwargs)
/opt/venv/lib/python3.11/site-packages/requests/adapters.py:622: in send
    raise ConnectionError(e, request=request)
E   requests.exceptions.ConnectionError: HTTPConnectionPool(host='127.0.0.1', port=8086): Max retries exceeded with url: /api/v1/actions (Caused by NewConnectionError('<urllib3.connection.HTTPConnection object at 0x7ffff9cfed50>: Failed to establish a new connection: [Errno 111] Connection refused'))
```


评测阶段：`candidate`

- Failures require further diagnosis; they do not establish that the environment is ready.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

Artifact Recovery：`interrupted`；Repository 候选=0；官方搜索轮数=2；Docker 已尝试候选=1；Docker 验证通过候选=0。

已下载服务镜像只读取证=9 次；这是启动方案取证，数据库运行及测试结果另行验证。

错误：

```text
Interrupted by user
```

停止原因：Interrupted by user

导出候选与最后一次执行不同：上面的验收结论属于导出候选 `4bc126dd500c`；最后执行候选为 `2dec7e17973d`。
最后一次执行的失败（不替代导出候选的验收结果）：

```text
sqlalchemy.exc.OperationalError: (pymysql.err.OperationalError) (2003, "Can't connect to MySQL server on 'db' ([Errno -2] Name or service not known)")
```

LLM 修复活动：局部提案请求 4 次，契约拒绝 3 次，实际执行修复 0 轮，外层重规划请求 1 次、选中新策略 1 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 6 次。
其中服务启动提案 1 次，服务提案拒绝 0 次；提案拒绝不计为数据库运行失败。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：3/5；实际候选执行：2 次，其中修复后执行 0 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
