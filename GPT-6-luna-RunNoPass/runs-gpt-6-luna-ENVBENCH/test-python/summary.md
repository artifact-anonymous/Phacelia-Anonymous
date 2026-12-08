# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：有待核实项；L2 测试收集：失败；L3 测试执行：未执行。执行原因：ModuleNotFoundError: No module named 'test。未进入第二阶段：Environment proposal search budget reached without another executable candidate. Last rejection: LLM produced no new admissible environment strategy within this strategy correction limit; last rejection: LLM produced invalid environment plans 3 times: Cannot prove inline write target is outside the repository; use a literal absolute environment path or a directly bound function argument

- 状态：`model_blocked`
- 环境：`broken`
- 测试：`blocked`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 有待核实项 (findings) | scanned_files=21, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 失败 (failed) | collected=116, passed=0, failed=0, errors=8, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 未执行 (not_run) | — |

## 分层原因

L1 导入检查：

```text
静态扫描未解析模块：jaraco.test.cpython, pyfakefs.fake_filesystem_unittest, zipp；不等同于这些包都必须安装。
```

L2 测试收集：

```text
ModuleNotFoundError: No module named 'test
ImportError while importing test module '/workspace/tests/compat/py312.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
tests/compat/py312.py:3: in <module>
    from .py39 import import_helper
tests/compat/py39.py:4: in <module>
    os_helper = try_import('os_helper') or from_test_support(
.tox/diffcov/lib/python3.11/site-packages/jaraco/test/cpython.py:27: in from_test_support
    import test.support
E   ModuleNotFoundError: No module named 'test'
```

L3 测试执行：

```text
Collection did not produce a complete nonempty suite.
```


评测阶段：`candidate`

- Executed checks identify a dependency, executable, ABI/library or Python-version failure.

资源清理警告：
- checkpoint-cleanup-checkpoint-2f8de5c40cea: Error response from daemon: No such image: repo-env-agent:checkpoint-2f8de5c40cea

- checkpoint-cleanup-checkpoint-3f7b07831f79: Error response from daemon: No such image: repo-env-agent:checkpoint-3f7b07831f79

- checkpoint-cleanup-checkpoint-63ff9b73e481: Error response from daemon: No such image: repo-env-agent:checkpoint-63ff9b73e481

- checkpoint-cleanup-checkpoint-758eff576a73: Error response from daemon: No such image: repo-env-agent:checkpoint-758eff576a73

- checkpoint-cleanup-checkpoint-7f09a35b462a: Error response from daemon: No such image: repo-env-agent:checkpoint-7f09a35b462a

- checkpoint-cleanup-checkpoint-84c5baff7766: Error response from daemon: No such image: repo-env-agent:checkpoint-84c5baff7766

- checkpoint-cleanup-checkpoint-9bc9b57adc55: Error response from daemon: No such image: repo-env-agent:checkpoint-9bc9b57adc55

- checkpoint-cleanup-checkpoint-b4fcf88f0fd7: Error response from daemon: No such image: repo-env-agent:checkpoint-b4fcf88f0fd7

- checkpoint-cleanup-checkpoint-c03dee2baecf: Error response from daemon: No such image: repo-env-agent:checkpoint-c03dee2baecf

- checkpoint-cleanup-checkpoint-e6ad2a3dd941: Error response from daemon: No such image: repo-env-agent:checkpoint-e6ad2a3dd941

- checkpoint-cleanup-checkpoint-f2b22798d847: Error response from daemon: No such image: repo-env-agent:checkpoint-f2b22798d847

- checkpoint-cleanup-checkpoint-fb0007f905b8: Error response from daemon: No such image: repo-env-agent:checkpoint-fb0007f905b8

- checkpoint-cleanup-checkpoint-fd703024e77e: Error response from daemon: No such image: repo-env-agent:checkpoint-fd703024e77e

- checkpoint-cleanup-checkpoint-fe7ace52e719: Error response from daemon: No such image: repo-env-agent:checkpoint-fe7ace52e719

- image-cleanup-candidate-9eb43ba39474: Error response from daemon: No such image: repo-env-agent:candidate-9eb43ba39474


仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/main.yml:collateral runs-on='ubuntu-latest'

错误：

```text
Environment proposal search budget reached without another executable candidate. Last rejection: LLM produced no new admissible environment strategy within this strategy correction limit; last rejection: LLM produced invalid environment plans 3 times: Cannot prove inline write target is outside the repository; use a literal absolute environment path or a directly bound function argument
```

停止原因：Environment proposal search budget reached without another executable candidate. Last rejection: LLM produced no new admissible environment strategy within this strategy correction limit; last rejection: LLM produced invalid environment plans 3 times: Cannot prove inline write target is outside the repository; use a literal absolute environment path or a directly bound function argument

LLM 修复活动：局部提案请求 4 次，契约拒绝 13 次，实际执行修复 0 轮，外层重规划请求 4 次、选中新策略 1 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：5/5；实际候选执行：2 次，其中修复后执行 0 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

Review the recorded repair/service evidence and rerun the builder in a new output directory.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
