# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：有待核实项；L2 测试收集：通过；L3 测试执行：失败。以上层级状态属于最终选中候选；最近执行的是另一候选：L1 导入检查：blocked；L2 测试收集：not_run；L3 测试执行：not_run。阻塞阶段：运行停止。执行原因：诊断证据保存或传输不完整；保留实际测试结果，未基于缺失证据生成或执行修复。未进入第二阶段：诊断证据保存或传输不完整；保留实际测试结果，未基于缺失证据生成或执行修复。

- 状态：`evidence_incomplete`
- 环境：`broken`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 有待核实项 (findings) | scanned_files=732, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=1081, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=1081, passed=1061, failed=10, errors=10, skipped=0, xfailed=0, xpassed=0 |

## 最近一次候选执行

此结果属于最近执行的候选，不代表最终选中候选或独立验收通过。

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | blocked | — |
| L2 测试收集 | not_run | — |
| L3 测试执行 | not_run | — |

## 分层原因

L1 导入检查：

```text
静态扫描未解析模块：command_runner, diagrams, diagrams.aws.compute, diagrams.aws.database, diagrams.aws.network, diagrams.aws.storage, diagrams.onprem.database, diagrams.programming.framework, invoke, stacks.command_runner_stack, stacks.wdiv_s3_trigger_stack, stacks.wdiv_stack；不等同于这些包都必须安装。
```

L3 测试执行：

```text
Observed exception sites (23/29 failure records): /opt/venv/lib/python3.10/site-packages/tidylib/tidy.py:97 × 10, /usr/local/lib/python3.10/subprocess.py:526 × 7, /opt/venv/lib/python3.10/site-packages/playwright/_impl/_connection.py:513 × 4, /usr/local/lib/python3.10/unittest/case.py:675 × 2
Missing system packages: libdbus-1-3, libatk1.0-0, libatk-bridge2.0-0, libcups2, libdrm2, libatspi2.0-0, libx11-6, libxcomposite1, libxdamage1, libxext6, libxfixes3, libxrandr2, libgbm1, libxcb1, libxkbcommon0, libpango-1.0-0, libcairo2, libasound2
st['apiName']}: {error}") from None
E   playwright._impl._errors.Error: BrowserType.launch: 
E   ╔══════════════════════════════════════════════════════╗
E   ║ Host system is missing dependencies to run browsers. ║
E   ║ Please install them with the following command:      ║
E   ║                                                      ║
E   ║     playwright install-deps                          ║
E   ║                                                      ║
E   ║ Alternatively, use apt:                              ║
E   ║     apt-get install libdbus-1-3\                     ║
E   ║         libatk1.0-0\                                 ║
E   ║         libatk-bridge2.0-0\                          ║
E   ║         libcups2\                                    ║
E   ║         libdrm2\                                     ║
E   ║         libatspi2.0-0\                               ║
E   ║         libx11-6\                                    ║
E   ║         libxcomposite1\                              ║
E   ║         libxdamage1\                                 ║
E   ║         libxext6\                                    ║
E   ║         libxfixes3\                                  ║
E   ║         libxrandr2\                                  ║
E   ║         libgbm1\                                     ║
E   ║         libxcb1\                                     ║
E   ║         libxkbcommon0\                               ║
E   ║         libpango-1.0-0\                              ║
E   ║         libcairo2\                                   ║
E   ║         libasound2                                   ║
E   ║                                                      ║
E   ║ <3 Playwright Team                                   ║
E   ╚══════════════════════════════════════════════════════╝
```


评测阶段：`candidate`

- Executed checks identify a dependency, executable, ABI/library or Python-version failure.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

已下载服务镜像只读取证=1 次；这是启动方案取证，数据库运行及测试结果另行验证。

错误：

```text
PlannerRequestError: Original failure evidence is incomplete; no repair decision requested
```

停止原因：诊断证据保存或传输不完整；保留实际测试结果，未基于缺失证据生成或执行修复。

导出候选与最后一次执行不同：上面的验收结论属于导出候选 `c910abc5251b`；最后执行候选为 `080ad4b961c7`。
最后一次执行的失败（不替代导出候选的验收结果）：

```text
container_failure
```

LLM 修复活动：局部提案请求 2 次，契约拒绝 2 次，实际执行修复 2 轮，外层重规划请求 0 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：1/5；实际候选执行：3 次，其中修复后执行 2 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

检查 diagnostic_evidence_coverage、failure_evidence_coverage、diagnostic_archive_coverage 与原文归档完整性，恢复缺失原文后再生成修复方案；不要将证据丢失当作依赖故障反复重装。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
