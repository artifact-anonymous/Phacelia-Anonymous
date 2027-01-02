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
Collecting ibm-fms@ git+https://github.com/foundation-model-stack/foundation-model-stack@main
  Cloning https://github.com/foundation-model-stack/foundation-model-stack (to revision main) to /tmp/pip-install-ywh4zryt/ibm-fms_ee013a8a0f8b4bdd9872b793d88c3225
  Running command git clone --filter=blob:none --quiet https://github.com/foundation-model-stack/foundation-model-stack /tmp/pip-install-ywh4zryt/ibm-fms_ee013a8a0f8b4bdd9872b793d88c3225
  Resolved https://github.com/foundation-model-stack/foundation-model-stack to commit 5ea18712758baf9c3206d00213da0a0f045e5ce1
  Installing build dependencies: started
  Installing build dependencies: finished with status 'done'
  Getting requirements to build wheel: started
  Getting requirements to build wheel: finished with status 'done'
  Preparing metadata (pyproject.toml): started
  Preparing metadata (pyproject.toml): finished with status 'done'
INFO: pip is looking at multiple versions of ibm-fms to determine which version is compatible with other requirements. This could take a while.
ERROR: Package 'ibm-fms' requires a different Python: 3.10.22 not in '<3.13,>=3.11'

```

L2 测试收集：

```text
Looking in links: /opt/env-agent-wheels
Collecting ibm-fms@ git+https://github.com/foundation-model-stack/foundation-model-stack@main
  Cloning https://github.com/foundation-model-stack/foundation-model-stack (to revision main) to /tmp/pip-install-ywh4zryt/ibm-fms_ee013a8a0f8b4bdd9872b793d88c3225
  Running command git clone --filter=blob:none --quiet https://github.com/foundation-model-stack/foundation-model-stack /tmp/pip-install-ywh4zryt/ibm-fms_ee013a8a0f8b4bdd9872b793d88c3225
  Resolved https://github.com/foundation-model-stack/foundation-model-stack to commit 5ea18712758baf9c3206d00213da0a0f045e5ce1
  Installing build dependencies: started
  Installing build dependencies: finished with status 'done'
  Getting requirements to build wheel: started
  Getting requirements to build wheel: finished with status 'done'
  Preparing metadata (pyproject.toml): started
  Preparing metadata (pyproject.toml): finished with status 'done'
INFO: pip is looking at multiple versions of ibm-fms to determine which version is compatible with other requirements. This could take a while.
ERROR: Package 'ibm-fms' requires a different Python: 3.10.22 not in '<3.13,>=3.11'

```

L3 测试执行：

```text
Looking in links: /opt/env-agent-wheels
Collecting ibm-fms@ git+https://github.com/foundation-model-stack/foundation-model-stack@main
  Cloning https://github.com/foundation-model-stack/foundation-model-stack (to revision main) to /tmp/pip-install-ywh4zryt/ibm-fms_ee013a8a0f8b4bdd9872b793d88c3225
  Running command git clone --filter=blob:none --quiet https://github.com/foundation-model-stack/foundation-model-stack /tmp/pip-install-ywh4zryt/ibm-fms_ee013a8a0f8b4bdd9872b793d88c3225
  Resolved https://github.com/foundation-model-stack/foundation-model-stack to commit 5ea18712758baf9c3206d00213da0a0f045e5ce1
  Installing build dependencies: started
  Installing build dependencies: finished with status 'done'
  Getting requirements to build wheel: started
  Getting requirements to build wheel: finished with status 'done'
  Preparing metadata (pyproject.toml): started
  Preparing metadata (pyproject.toml): finished with status 'done'
INFO: pip is looking at multiple versions of ibm-fms to determine which version is compatible with other requirements. This could take a while.
ERROR: Package 'ibm-fms' requires a different Python: 3.10.22 not in '<3.13,>=3.11'

```


评测阶段：`candidate`

- Looking in links: /opt/env-agent-wheels
Collecting ibm-fms@ git+https://github.com/foundation-model-stack/foundation-model-stack@main
  Cloning https://github.com/foundation-model-stack/foundation-model-stack (to revision main) to /tmp/pip-install-ywh4zryt/ibm-fms_ee013a8a0f8b4bdd9872b793d88c3225
  Running command git clone --filter=blob:none --quiet https://github.com/foundation-model-stack/foundation-model-stack /tmp/pip-install-ywh4zryt/ibm-fms_ee013a8a0f8b4bdd9872b793d88c3225
  Resolved https://github.com/foundation-model-stack/foundation-model-stack to commit 5ea18712758baf9c3206d00213da0a0f045e5ce1
  Installing build dependencies: started
  Installing build dependencies: finished with status 'done'
  Getting requirements to build wheel: started
  Getting requirements to build wheel: finished with status 'done'
  Preparing metadata (pyproject.toml): started
  Preparing metadata (pyproject.toml): finished with status 'done'
INFO: pip is looking at multiple versions of ibm-fms to determine which version is compatible with other requirements. This could take a while.
ERROR: Package 'ibm-fms' requires a different Python: 3.10.22 not in '<3.13,>=3.11'


仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/pytest.yml:build runs-on='ubuntu-latest'

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 10 次回复未通过检查。本次构建执行了 0 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
