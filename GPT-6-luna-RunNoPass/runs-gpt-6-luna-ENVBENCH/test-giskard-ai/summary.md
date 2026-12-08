# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。阻塞阶段：运行停止。执行原因：外层策略取证或决策额度已用尽，未产生可准入方案；保留实际候选结果与诊断缺口。未进入第二阶段：外层策略取证或决策额度已用尽，未产生可准入方案；保留实际候选结果与诊断缺口。

- 状态：`evidence_exhausted`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=365, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=1023, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=995, passed=951, failed=14, errors=2, skipped=28, xfailed=0, xpassed=0 |

## 分层原因

L3 测试执行：

```text
Observed exception sites (13/16 failure records): /usr/local/lib/python3.9/urllib/request.py:1555 × 10, /opt/venv/lib/python3.9/site-packages/transformers/utils/hub.py:422 × 3
urllib.error.URLError: <urlopen error [Errno -5] No address associated with hostname>
est/fixtures.py:606: in _get_active_fixturedef
    fixturedef.execute(request=subrequest)
/opt/venv/lib/python3.9/site-packages/_pytest/fixtures.py:1076: in execute
    result = ihook.pytest_fixture_setup(fixturedef=self, request=request)
/opt/venv/lib/python3.9/site-packages/pluggy/_hooks.py:513: in __call__
    return self._hookexec(self.name, self._hookimpls.copy(), kwargs, firstresult)
/opt/venv/lib/python3.9/site-packages/pluggy/_manager.py:120: in _hookexec
    return self._inner_hookexec(hook_name, methods, kwargs, firstresult)
/opt/venv/lib/python3.9/site-packages/_pytest/setuponly.py:36: in pytest_fixture_setup
    return (yield)
/opt/venv/lib/python3.9/site-packages/_pytest/fixtures.py:1125: in pytest_fixture_setup
    result = call_fixture_func(fixturefunc, request, kwargs)
/opt/venv/lib/python3.9/site-packages/_pytest/fixtures.py:887: in call_fixture_func
    fixture_result = fixturefunc(**kwargs)
tests/fixtures/hotel_text__regression.py:36: in hotel_text_raw_data
    fetch_from_ftp(DATA_URL, DATA_PATH)
tests/url_utils.py:10: in fetch_from_ftp
    urlretrieve(url, file)
/usr/local/lib/python3.9/urllib/request.py:239: in urlretrieve
    with contextlib.closing(urlopen(url, data)) as fp:
/usr/local/lib/python3.9/urllib/request.py:214: in urlopen
    return opener.open(url, data, timeout)
/usr/local/lib/python3.9/urllib/request.py:517: in open
    response = self._open(req, data)
/usr/local/lib/python3.9/urllib/request.py:534: in _open
    result = self._call_chain(self.handle_open, protocol, protocol +
/usr/local/lib/python3.9/urllib/request.py:494: in _call_chain
    result = func(*args)
/usr/local/lib/python3.9/urllib/request.py:1555: in ftp_open
    raise URLError(msg)
E   urllib.error.URLError: <urlopen error [Errno -5] No address associated with hostname>
L3 source verification: Native preparation lacks a complete aggregate observation. Unobserved CI stages: step-23-test-1
```


评测阶段：`candidate`

- Failures require further diagnosis; they do not establish that the environment is ready.

资源清理警告：
- checkpoint-cleanup-checkpoint-0113505ab9a6: Error response from daemon: No such image: repo-env-agent:checkpoint-0113505ab9a6

- checkpoint-cleanup-checkpoint-018101e02130: Error response from daemon: No such image: repo-env-agent:checkpoint-018101e02130

- checkpoint-cleanup-checkpoint-084e74ddcf0b: Error response from daemon: No such image: repo-env-agent:checkpoint-084e74ddcf0b

- checkpoint-cleanup-checkpoint-0b136f60f5f9: Error response from daemon: No such image: repo-env-agent:checkpoint-0b136f60f5f9

- checkpoint-cleanup-checkpoint-3c11321fa071: Error response from daemon: No such image: repo-env-agent:checkpoint-3c11321fa071

- checkpoint-cleanup-checkpoint-4369f04b82b2: Error response from daemon: No such image: repo-env-agent:checkpoint-4369f04b82b2

- checkpoint-cleanup-checkpoint-75239e3c86e4: Error response from daemon: No such image: repo-env-agent:checkpoint-75239e3c86e4

- checkpoint-cleanup-checkpoint-9c6c08e52240: Error response from daemon: No such image: repo-env-agent:checkpoint-9c6c08e52240

- checkpoint-cleanup-checkpoint-a77358604cc3: Error response from daemon: No such image: repo-env-agent:checkpoint-a77358604cc3

- checkpoint-cleanup-checkpoint-af19d26bcb7b: Error response from daemon: No such image: repo-env-agent:checkpoint-af19d26bcb7b

- checkpoint-cleanup-checkpoint-b2e0989ce1b1: Error response from daemon: No such image: repo-env-agent:checkpoint-b2e0989ce1b1

- checkpoint-cleanup-checkpoint-ce1489b4178c: Error response from daemon: No such image: repo-env-agent:checkpoint-ce1489b4178c

- checkpoint-cleanup-checkpoint-e637ce0e2aa6: Error response from daemon: No such image: repo-env-agent:checkpoint-e637ce0e2aa6

- checkpoint-cleanup-checkpoint-ed1f4903cd06: Error response from daemon: No such image: repo-env-agent:checkpoint-ed1f4903cd06

- checkpoint-cleanup-checkpoint-f0ca583b4697: Error response from daemon: No such image: repo-env-agent:checkpoint-f0ca583b4697

- checkpoint-cleanup-checkpoint-fd2dfe88dad2: Error response from daemon: No such image: repo-env-agent:checkpoint-fd2dfe88dad2


仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/build-python.yml:call-full-ci/build-python runs-on='ubuntu-latest'

错误：

```text
PlannerRequestError: Research limit reached with explicit unresolved diagnostic gaps; existing test failures and candidate evidence are retained.
```

停止原因：外层策略取证或决策额度已用尽，未产生可准入方案；保留实际候选结果与诊断缺口。

诊断观察（引文已核验；不替代测试结果，不证明失败因果或不可修复）：

- 候选 `ffb0dd70c21b` / `other_observation`：The repository's PDM dependency-install step exited with a TypeError while resolving its lockfile; the exception's cause is not established.
- 候选 `82cfd4d9456c` / `external_request_failure`：The Hugging Face tests report that the requested model identifier could not be found. A recorded 404 HEAD response is not enough to establish the full response contract, resource availability, or an environment-controlled remedy.

导出候选与最后一次执行不同：上面的验收结论属于导出候选 `82cfd4d9456c`；最后执行候选为 `ffb0dd70c21b`。
最后一次执行的失败（不替代导出候选的验收结果）：

```text
WARNING: Lockfile is generated on an older version of PDM
STATUS: Resolving packages from lockfile...
See /root/.local/state/pdm/log/pdm-install-30vevfj4.log for detailed debug log.
[TypeError]: super(type, obj): obj must be an instance or subtype of type
WARNING: Add '-v' to see the detailed traceback
```

LLM 修复活动：局部提案请求 6 次，契约拒绝 8 次，实际执行修复 2 轮，外层重规划请求 3 次、选中新策略 1 次，重复或不可执行提案 0 次，前置步骤解析 3 次，制品搜索 0 次。
自动依赖取证查询 12 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：3/5；实际候选执行：4 次，其中修复后执行 2 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

按 diagnostic_gaps 检查缺少的运行时或源码事实；后续观察建议尚未执行，原有测试失败仍然保留。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
