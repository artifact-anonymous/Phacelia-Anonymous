# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。执行原因：11 × builtins.RuntimeError: Kernel didn't respond in 60 seconds；11 × builtins.RuntimeError: Kernel didn't respond in 60 seconds；1 × builtins.ModuleNotFoundError: No module named 'pkg_resources'。未进入第二阶段：候选验证尚未通过。自动修复受阻：模型接口请求失败。

- 状态：`error`
- 环境：`broken`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=35, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=282, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=282, passed=269, failed=12, errors=0, skipped=1, xfailed=0, xpassed=0 |

## 分层原因

L3 测试执行异常分组（按实际异常和抛出位置）

- 11 × builtins.RuntimeError: Kernel didn't respond in 60 seconds
- 11 × builtins.RuntimeError: Kernel didn't respond in 60 seconds
- 1 × builtins.ModuleNotFoundError: No module named 'pkg_resources'
- 1 × builtins.ModuleNotFoundError: No module named 'pkg_resources'

L3 测试执行：

```text
RuntimeError: Kernel didn't respond in 60 seconds
tests/test_notebooks.py:33: in test_notebook
    ep.preprocess(nb, {"metadata": {"path": NOTEBOOK_DIR}})
/opt/venv/lib/python3.10/site-packages/nbconvert/preprocessors/execute.py:97: in preprocess
    with self.setup_kernel():
/opt/venv/lib/python3.10/contextlib.py:135: in __enter__
    return next(self.gen)
/opt/venv/lib/python3.10/site-packages/nbclient/client.py:603: in setup_kernel
    self.start_new_kernel_client()
/opt/venv/lib/python3.10/site-packages/jupyter_core/utils/__init__.py:165: in wrapped
    return loop.run_until_complete(inner)
/opt/venv/lib/python3.10/asyncio/base_events.py:649: in run_until_complete
    return future.result()
/opt/venv/lib/python3.10/site-packages/nbclient/client.py:566: in async_start_new_kernel_client
    await ensure_async(self.kc.wait_for_ready(timeout=self.startup_timeout))
/opt/venv/lib/python3.10/site-packages/jupyter_core/utils/__init__.py:214: in ensure_async
    result = await obj
/opt/venv/lib/python3.10/site-packages/jupyter_client/client.py:211: in _async_wait_for_ready
    raise RuntimeError("Kernel didn't respond in %d seconds" % timeout)
E   RuntimeError: Kernel didn't respond in 60 seconds
ERROR    traitlets:client.py:568 Error occurred while starting new kernel client for kernel cd049734-db42-470f-b348-ebc3ee482df0: Kernel didn't respond in 60 seconds
```


评测阶段：`candidate`

- Executed checks identify a dependency, executable, ABI/library or Python-version failure.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/release.yml:release runs-on='ubuntu-latest'

错误：

```text
PlannerRequestError: Path must use exact object keys and nonnegative list indices.
```

停止原因：模型修复请求失败；候选尚未完成验收，已保留实际执行结果。

LLM 修复活动：局部提案请求 2 次，契约拒绝 0 次，实际执行修复 1 轮，外层重规划请求 0 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：1/5；实际候选执行：2 次，其中修复后执行 1 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

根据 repair_blocker 检查模型供应商连接或配置；恢复后在新输出目录重试。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
