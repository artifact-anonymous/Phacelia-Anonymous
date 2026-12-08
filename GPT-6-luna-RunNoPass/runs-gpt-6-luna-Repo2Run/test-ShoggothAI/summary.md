# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：证据不足；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：运行停止。执行原因：Interrupted by user。未进入第二阶段：Interrupted by user

- 状态：`interrupted`
- 环境：`broken`
- 测试：`not_run`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 证据不足 (insufficient_evidence) | scanned_files=70, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 未执行 (not_run) | — |
| L3 测试执行 | 未执行 (not_run) | — |

## 分层原因

L1 导入检查：

```text
Test collection did not start; runtime evidence for L1 is unavailable.
```

L2 测试收集：

```text
dependency_conflict: llama-index-workflows 2.26.1 has requirement pydantic>=2.11.5, but you have pydantic 2.10.6.
typing-inspection 0.4.5 has requirement typing-extensions>=4.15.0, but you have typing-extensions 4.12.2.
virtualenv 21.16.0 has requirement packaging>=26.3, but you have packaging 24.2.
virtualenv 21.16.0 has requirement platformdirs<5,>=4.4, but you have platformdirs 4.3.6.
httpcore2 2.18.0 has requirement h11>=0.16, but you have h11 0.14.0.
langchain-classic 1.1.0 has requirement langchain-core<2.0.0,>=1.4.7, but you have langchain-core 0.3.44.
langchain-classic 1.1.0 has requirement langchain-text-splitters<2.0.0,>=1.1.2, but you have langchain-text-splitters 0.3.6.
langchain-classic 1.1.0 has requirement langsmith<1.0.0,>=0.14.4, but you have langsmith 0.3.13.
langchain-protocol 0.0.22 has requirement typing-extensions<5.0.0,>=4.13.0, but you have typing-extensions 4.12.2.
motleycache 0.0.4 has requirement httpx<0.28.0,>=0.27.0, but you have httpx 0.28.1.
llama-index-llms-openai 0.9.1 has requirement openai<4,>=1.108.1, but you have openai 1.66.2.
llama-index-instrumentation 0.6.0 has requirement pydantic>=2.11.5, but you have pydantic 2.10.6.
google-api-core 2.45.0 has requirement requests<3.0.0,>=2.33.0, but you have requests 2.32.3.
httpx2 2.18.0 has requirement anyio>=4.10; sys_platform != "emscripten", but you have anyio 4.8.0.
httpx2 2.18.0 has requirement idna>=3.18, but you have idna 3.10.
lunary 1.4.42 has requirement aiohttp<4.0.0,>=3.13.3, but you have aiohttp 3.11.13.
lunary 1.4.42 has requirement langchain-community<0.5.0,>=0.4.1, but you have langchain-community 0.3.19.
lunary 1.4.42 has requirement pydantic<3.0.0,>=2.12.5, but you have pydantic 2.10.6.
lunary 1.4.42 has requirement tenacity<9.0.0,>=8.2.3, but you have tenacity 9.0.0.


```

L3 测试执行：

```text
dependency_conflict: llama-index-workflows 2.26.1 has requirement pydantic>=2.11.5, but you have pydantic 2.10.6.
typing-inspection 0.4.5 has requirement typing-extensions>=4.15.0, but you have typing-extensions 4.12.2.
virtualenv 21.16.0 has requirement packaging>=26.3, but you have packaging 24.2.
virtualenv 21.16.0 has requirement platformdirs<5,>=4.4, but you have platformdirs 4.3.6.
httpcore2 2.18.0 has requirement h11>=0.16, but you have h11 0.14.0.
langchain-classic 1.1.0 has requirement langchain-core<2.0.0,>=1.4.7, but you have langchain-core 0.3.44.
langchain-classic 1.1.0 has requirement langchain-text-splitters<2.0.0,>=1.1.2, but you have langchain-text-splitters 0.3.6.
langchain-classic 1.1.0 has requirement langsmith<1.0.0,>=0.14.4, but you have langsmith 0.3.13.
langchain-protocol 0.0.22 has requirement typing-extensions<5.0.0,>=4.13.0, but you have typing-extensions 4.12.2.
motleycache 0.0.4 has requirement httpx<0.28.0,>=0.27.0, but you have httpx 0.28.1.
llama-index-llms-openai 0.9.1 has requirement openai<4,>=1.108.1, but you have openai 1.66.2.
llama-index-instrumentation 0.6.0 has requirement pydantic>=2.11.5, but you have pydantic 2.10.6.
google-api-core 2.45.0 has requirement requests<3.0.0,>=2.33.0, but you have requests 2.32.3.
httpx2 2.18.0 has requirement anyio>=4.10; sys_platform != "emscripten", but you have anyio 4.8.0.
httpx2 2.18.0 has requirement idna>=3.18, but you have idna 3.10.
lunary 1.4.42 has requirement aiohttp<4.0.0,>=3.13.3, but you have aiohttp 3.11.13.
lunary 1.4.42 has requirement langchain-community<0.5.0,>=0.4.1, but you have langchain-community 0.3.19.
lunary 1.4.42 has requirement pydantic<3.0.0,>=2.12.5, but you have pydantic 2.10.6.
lunary 1.4.42 has requirement tenacity<9.0.0,>=8.2.3, but you have tenacity 9.0.0.


```


评测阶段：`candidate`

- pip check reported incompatible or missing dependencies in /opt/venv/bin/python.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/test.yml:test runs-on='ubuntu-latest'

错误：

```text
Interrupted by user
```

停止原因：Interrupted by user

导出候选与最后一次执行不同：上面的验收结论属于导出候选 `57a11e3c3cd8`；最后执行候选为 `402eebbb93ed`。
最后一次执行的失败（不替代导出候选的验收结果）：

```text
lunary==1.3.0, lunary==1.3.1, lunary==1.3.2, lunary==1.3.3, lunary==1.4.0, lunary==1.4.1, lunary==1.4.10, lunary==1.4.11, lunary==1.4.12, lunary==1.4.13, lunary==1.4.14, lunary==1.4.15, lunary==1.4.16, lunary==1.4.17, lunary==1.4.18, lunary==1.4.19, lunary==1.4.2, lunary==1.4.20, lunary==1.4.21, lunary==1.4.23, lunary==1.4.24, lunary==1.4.25, lunary==1.4.26, lunary==1.4.27, lunary==1.4.28, lunary==1.4.29, lunary==1.4.3, lunary==1.4.30, lunary==1.4.31, lunary==1.4.32, lunary==1.4.33, lunary==1.4.
```

LLM 修复活动：局部提案请求 3 次，契约拒绝 1 次，实际执行修复 1 轮，外层重规划请求 1 次、选中新策略 1 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 1 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：2/5；实际候选执行：3 次，其中修复后执行 1 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
