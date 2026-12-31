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
Processing /workspace
  Installing build dependencies: started
  Installing build dependencies: finished with status 'done'
  Getting requirements to build wheel: started
  Getting requirements to build wheel: finished with status 'done'
  Preparing metadata (pyproject.toml): started
  Preparing metadata (pyproject.toml): finished with status 'done'
Collecting duckdb==0.10.0 (from rag-app==0.1.0)
  Using cached duckdb-0.10.0-cp311-cp311-manylinux_2_17_x86_64.manylinux2014_x86_64.whl.metadata (763 bytes)
Collecting instructor<0.7.0,>=0.6.4 (from rag-app==0.1.0)
  Using cached instructor-0.6.8-py3-none-any.whl.metadata (7.2 kB)
INFO: pip is looking at multiple versions of rag-app to determine which version is compatible with other requirements. This could take a while.
ERROR: Could not find a version that satisfies the requirement lancedb<0.7.0,>=0.6.1 (from rag-app) (from versions: 0.14.0, 0.15.0, 0.16.0, 0.17.0, 0.17.1, 0.18.0, 0.19.0, 0.20.0, 0.21.0, 0.21.1, 0.21.2, 0.22.0, 0.22.1, 0.23.0, 0.24.0, 0.24.1, 0.24.2, 0.24.3, 0.25.0, 0.25.1, 0.25.2, 0.25.3, 0.26.0, 0.26.1, 0.27.0, 0.27.1, 0.29.0, 0.29.1, 0.29.2, 0.30.0, 0.30.1, 0.30.2, 0.32.0, 0.33.0, 0.34.0, 0.36.0, 0.37.1, 0.38.0, 0.39.0, 0.40.0, 0.41.0, 0.42.0, 0.42.1)
ERROR: No matching distribution found for lancedb<0.7.0,>=0.6.1

```

L2 测试收集：

```text
Looking in links: /opt/env-agent-wheels
Processing /workspace
  Installing build dependencies: started
  Installing build dependencies: finished with status 'done'
  Getting requirements to build wheel: started
  Getting requirements to build wheel: finished with status 'done'
  Preparing metadata (pyproject.toml): started
  Preparing metadata (pyproject.toml): finished with status 'done'
Collecting duckdb==0.10.0 (from rag-app==0.1.0)
  Using cached duckdb-0.10.0-cp311-cp311-manylinux_2_17_x86_64.manylinux2014_x86_64.whl.metadata (763 bytes)
Collecting instructor<0.7.0,>=0.6.4 (from rag-app==0.1.0)
  Using cached instructor-0.6.8-py3-none-any.whl.metadata (7.2 kB)
INFO: pip is looking at multiple versions of rag-app to determine which version is compatible with other requirements. This could take a while.
ERROR: Could not find a version that satisfies the requirement lancedb<0.7.0,>=0.6.1 (from rag-app) (from versions: 0.14.0, 0.15.0, 0.16.0, 0.17.0, 0.17.1, 0.18.0, 0.19.0, 0.20.0, 0.21.0, 0.21.1, 0.21.2, 0.22.0, 0.22.1, 0.23.0, 0.24.0, 0.24.1, 0.24.2, 0.24.3, 0.25.0, 0.25.1, 0.25.2, 0.25.3, 0.26.0, 0.26.1, 0.27.0, 0.27.1, 0.29.0, 0.29.1, 0.29.2, 0.30.0, 0.30.1, 0.30.2, 0.32.0, 0.33.0, 0.34.0, 0.36.0, 0.37.1, 0.38.0, 0.39.0, 0.40.0, 0.41.0, 0.42.0, 0.42.1)
ERROR: No matching distribution found for lancedb<0.7.0,>=0.6.1

```

L3 测试执行：

```text
Looking in links: /opt/env-agent-wheels
Processing /workspace
  Installing build dependencies: started
  Installing build dependencies: finished with status 'done'
  Getting requirements to build wheel: started
  Getting requirements to build wheel: finished with status 'done'
  Preparing metadata (pyproject.toml): started
  Preparing metadata (pyproject.toml): finished with status 'done'
Collecting duckdb==0.10.0 (from rag-app==0.1.0)
  Using cached duckdb-0.10.0-cp311-cp311-manylinux_2_17_x86_64.manylinux2014_x86_64.whl.metadata (763 bytes)
Collecting instructor<0.7.0,>=0.6.4 (from rag-app==0.1.0)
  Using cached instructor-0.6.8-py3-none-any.whl.metadata (7.2 kB)
INFO: pip is looking at multiple versions of rag-app to determine which version is compatible with other requirements. This could take a while.
ERROR: Could not find a version that satisfies the requirement lancedb<0.7.0,>=0.6.1 (from rag-app) (from versions: 0.14.0, 0.15.0, 0.16.0, 0.17.0, 0.17.1, 0.18.0, 0.19.0, 0.20.0, 0.21.0, 0.21.1, 0.21.2, 0.22.0, 0.22.1, 0.23.0, 0.24.0, 0.24.1, 0.24.2, 0.24.3, 0.25.0, 0.25.1, 0.25.2, 0.25.3, 0.26.0, 0.26.1, 0.27.0, 0.27.1, 0.29.0, 0.29.1, 0.29.2, 0.30.0, 0.30.1, 0.30.2, 0.32.0, 0.33.0, 0.34.0, 0.36.0, 0.37.1, 0.38.0, 0.39.0, 0.40.0, 0.41.0, 0.42.0, 0.42.1)
ERROR: No matching distribution found for lancedb<0.7.0,>=0.6.1

```


评测阶段：`candidate`

- Looking in links: /opt/env-agent-wheels
Processing /workspace
  Installing build dependencies: started
  Installing build dependencies: finished with status 'done'
  Getting requirements to build wheel: started
  Getting requirements to build wheel: finished with status 'done'
  Preparing metadata (pyproject.toml): started
  Preparing metadata (pyproject.toml): finished with status 'done'
Collecting duckdb==0.10.0 (from rag-app==0.1.0)
  Using cached duckdb-0.10.0-cp311-cp311-manylinux_2_17_x86_64.manylinux2014_x86_64.whl.metadata (763 bytes)
Collecting instructor<0.7.0,>=0.6.4 (from rag-app==0.1.0)
  Using cached instructor-0.6.8-py3-none-any.whl.metadata (7.2 kB)
INFO: pip is looking at multiple versions of rag-app to determine which version is compatible with other requirements. This could take a while.
ERROR: Could not find a version that satisfies the requirement lancedb<0.7.0,>=0.6.1 (from rag-app) (from versions: 0.14.0, 0.15.0, 0.16.0, 0.17.0, 0.17.1, 0.18.0, 0.19.0, 0.20.0, 0.21.0, 0.21.1, 0.21.2, 0.22.0, 0.22.1, 0.23.0, 0.24.0, 0.24.1, 0.24.2, 0.24.3, 0.25.0, 0.25.1, 0.25.2, 0.25.3, 0.26.0, 0.26.1, 0.27.0, 0.27.1, 0.29.0, 0.29.1, 0.29.2, 0.30.0, 0.30.1, 0.30.2, 0.32.0, 0.33.0, 0.34.0, 0.36.0, 0.37.1, 0.38.0, 0.39.0, 0.40.0, 0.41.0, 0.42.0, 0.42.1)
ERROR: No matching distribution found for lancedb<0.7.0,>=0.6.1


仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 0 次回复未通过检查。本次构建执行了 10 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
