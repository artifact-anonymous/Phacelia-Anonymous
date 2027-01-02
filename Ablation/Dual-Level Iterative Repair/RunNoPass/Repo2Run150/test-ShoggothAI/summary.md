# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：未执行；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：系统与项目依赖安装。执行原因：Looking in links: /opt/env-agent-wheels。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

- 状态：`provisioning_failed`
- 环境：`unknown`
- 测试：`not_run`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 未执行 (not_run) | — |
| L2 测试收集 | 未执行 (not_run) | — |
| L3 测试执行 | 未执行 (not_run) | — |

## 分层原因

L1 导入检查：

```text
Looking in links: /opt/env-agent-wheels
Collecting motleycache (from -r requirements-extra.txt (line 1))
  Downloading motleycache-0.0.4-py3-none-any.whl.metadata (4.1 kB)
Collecting lunary==1.1.5 (from -r requirements-extra.txt (line 2))
  Downloading lunary-1.1.5-py3-none-any.whl.metadata (1.6 kB)
Collecting llama-index==0.11.2 (from -r requirements-extra.txt (line 3))
  Downloading llama_index-0.11.2-py3-none-any.whl.metadata (11 kB)
Collecting crewai==0.51.1 (from -r requirements-extra.txt (line 4))
  Downloading crewai-0.51.1-py3-none-any.whl.metadata (14 kB)
Collecting duckduckgo-search==5.3.0b4 (from -r requirements-extra.txt (line 5))
  Downloading duckduckgo_search-5.3.0b4-py3-none-any.whl.metadata (18 kB)
ERROR: Ignored the following yanked versions: 6.12
ERROR: Could not find a version that satisfies the requirement pglast==6.3 (from versions: 5.10, 6.17, 7.20, 7.21, 7.22, 7.23, 7.24, 7.25, 8.3, 8.4, 8.5, 8.6, 8.7, 8.8, 8.9)
ERROR: No matching distribution found for pglast==6.3

```

L2 测试收集：

```text
Looking in links: /opt/env-agent-wheels
Collecting motleycache (from -r requirements-extra.txt (line 1))
  Downloading motleycache-0.0.4-py3-none-any.whl.metadata (4.1 kB)
Collecting lunary==1.1.5 (from -r requirements-extra.txt (line 2))
  Downloading lunary-1.1.5-py3-none-any.whl.metadata (1.6 kB)
Collecting llama-index==0.11.2 (from -r requirements-extra.txt (line 3))
  Downloading llama_index-0.11.2-py3-none-any.whl.metadata (11 kB)
Collecting crewai==0.51.1 (from -r requirements-extra.txt (line 4))
  Downloading crewai-0.51.1-py3-none-any.whl.metadata (14 kB)
Collecting duckduckgo-search==5.3.0b4 (from -r requirements-extra.txt (line 5))
  Downloading duckduckgo_search-5.3.0b4-py3-none-any.whl.metadata (18 kB)
ERROR: Ignored the following yanked versions: 6.12
ERROR: Could not find a version that satisfies the requirement pglast==6.3 (from versions: 5.10, 6.17, 7.20, 7.21, 7.22, 7.23, 7.24, 7.25, 8.3, 8.4, 8.5, 8.6, 8.7, 8.8, 8.9)
ERROR: No matching distribution found for pglast==6.3

```

L3 测试执行：

```text
Looking in links: /opt/env-agent-wheels
Collecting motleycache (from -r requirements-extra.txt (line 1))
  Downloading motleycache-0.0.4-py3-none-any.whl.metadata (4.1 kB)
Collecting lunary==1.1.5 (from -r requirements-extra.txt (line 2))
  Downloading lunary-1.1.5-py3-none-any.whl.metadata (1.6 kB)
Collecting llama-index==0.11.2 (from -r requirements-extra.txt (line 3))
  Downloading llama_index-0.11.2-py3-none-any.whl.metadata (11 kB)
Collecting crewai==0.51.1 (from -r requirements-extra.txt (line 4))
  Downloading crewai-0.51.1-py3-none-any.whl.metadata (14 kB)
Collecting duckduckgo-search==5.3.0b4 (from -r requirements-extra.txt (line 5))
  Downloading duckduckgo_search-5.3.0b4-py3-none-any.whl.metadata (18 kB)
ERROR: Ignored the following yanked versions: 6.12
ERROR: Could not find a version that satisfies the requirement pglast==6.3 (from versions: 5.10, 6.17, 7.20, 7.21, 7.22, 7.23, 7.24, 7.25, 8.3, 8.4, 8.5, 8.6, 8.7, 8.8, 8.9)
ERROR: No matching distribution found for pglast==6.3

```


评测阶段：`candidate`

- Looking in links: /opt/env-agent-wheels
Collecting motleycache (from -r requirements-extra.txt (line 1))
  Downloading motleycache-0.0.4-py3-none-any.whl.metadata (4.1 kB)
Collecting lunary==1.1.5 (from -r requirements-extra.txt (line 2))
  Downloading lunary-1.1.5-py3-none-any.whl.metadata (1.6 kB)
Collecting llama-index==0.11.2 (from -r requirements-extra.txt (line 3))
  Downloading llama_index-0.11.2-py3-none-any.whl.metadata (11 kB)
Collecting crewai==0.51.1 (from -r requirements-extra.txt (line 4))
  Downloading crewai-0.51.1-py3-none-any.whl.metadata (14 kB)
Collecting duckduckgo-search==5.3.0b4 (from -r requirements-extra.txt (line 5))
  Downloading duckduckgo_search-5.3.0b4-py3-none-any.whl.metadata (18 kB)
ERROR: Ignored the following yanked versions: 6.12
ERROR: Could not find a version that satisfies the requirement pglast==6.3 (from versions: 5.10, 6.17, 7.20, 7.21, 7.22, 7.23, 7.24, 7.25, 8.3, 8.4, 8.5, 8.6, 8.7, 8.8, 8.9)
ERROR: No matching distribution found for pglast==6.3


仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/test.yml:test runs-on='ubuntu-latest'

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 10 次回复未通过检查。本次构建执行了 0 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
