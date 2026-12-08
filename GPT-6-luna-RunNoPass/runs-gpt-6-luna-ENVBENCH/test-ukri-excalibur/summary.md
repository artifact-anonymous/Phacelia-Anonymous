# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：未执行；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：运行停止。执行原因：模型修复请求失败；候选尚未完成验收，已保留实际执行结果。未进入第二阶段：候选验证尚未通过。自动修复受阻：模型接口请求失败。

- 状态：`error`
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
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/git/git_2.30.2-1%2bdeb11u5_amd64.deb  404  Not Found [IP: 199.232.162.132 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/n/nvidia-settings/libxnvctrl0_535.309.01-0%2bdeb11u1_amd64.deb  404  Not Found [IP: 199.232.162.132 443]
E: Unable to fetch some archives, maybe run apt-get update or try with --fix-missing?
```

L2 测试收集：

```text
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/git/git_2.30.2-1%2bdeb11u5_amd64.deb  404  Not Found [IP: 199.232.162.132 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/n/nvidia-settings/libxnvctrl0_535.309.01-0%2bdeb11u1_amd64.deb  404  Not Found [IP: 199.232.162.132 443]
E: Unable to fetch some archives, maybe run apt-get update or try with --fix-missing?
```

L3 测试执行：

```text
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/git/git_2.30.2-1%2bdeb11u5_amd64.deb  404  Not Found [IP: 199.232.162.132 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/n/nvidia-settings/libxnvctrl0_535.309.01-0%2bdeb11u1_amd64.deb  404  Not Found [IP: 199.232.162.132 443]
E: Unable to fetch some archives, maybe run apt-get update or try with --fix-missing?
```


评测阶段：`candidate`

- E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/g/git/git_2.30.2-1%2bdeb11u5_amd64.deb  404  Not Found [IP: 199.232.162.132 443]
E: Failed to fetch https://deb.debian.org/debian-security/pool/updates/main/n/nvidia-settings/libxnvctrl0_535.309.01-0%2bdeb11u1_amd64.deb  404  Not Found [IP: 199.232.162.132 443]
E: Unable to fetch some archives, maybe run apt-get update or try with --fix-missing?

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/ci.yml:test runs-on='ubuntu-latest'

错误：

```text
PlannerRequestError: OSError: Tunnel connection failed: 503 Service Unavailable
```

停止原因：模型修复请求失败；候选尚未完成验收，已保留实际执行结果。

诊断观察（引文已核验；不替代测试结果，不证明失败因果或不可修复）：

- 候选 `ad302ea94d95` / `external_request_failure`：APT fetched Bullseye package indexes, then failed to retrieve package archives referenced by the security index.

导出候选与最后一次执行不同：上面的验收结论属于导出候选 `ad302ea94d95`；最后执行候选为 `680b8e905080`。
最后一次执行的失败（不替代导出候选的验收结果）：

```text
{"stage": "version_source_preflight", "status": "unavailable", "error": "Git metadata inspection failed: fatal: not a git repository (or any of the parent directories): .git"}
```

LLM 修复活动：局部提案请求 5 次，契约拒绝 12 次，实际执行修复 1 轮，外层重规划请求 4 次、选中新策略 1 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：4/5；实际候选执行：3 次，其中修复后执行 1 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

根据 repair_blocker 检查模型供应商连接或配置；恢复后在新输出目录重试。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
