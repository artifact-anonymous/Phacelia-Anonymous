# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：未执行；L2 测试收集：未执行；L3 测试执行：未执行。

- 状态：`started`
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
Provisioning completed; candidate validation is pending.
```

L2 测试收集：

```text
Provisioning completed; candidate validation is pending.
```

L3 测试执行：

```text
Provisioning completed; candidate validation is pending.
```


评测阶段：`candidate`

- Provisioning completed; candidate validation is pending.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

诊断观察（引文已核验；不替代测试结果，不证明失败因果或不可修复）：

- 候选 `71d774fff2f6` / `other_observation`：The Ideogram interaction recorded a stale element, while the JSME helper recorded click interception. These are observed interaction failures; the evidence does not establish that a package version or browser setting caused them.
- 候选 `71d774fff2f6` / `other_observation`：Two JSME tests exceeded their per-test deadline while waiting on HTTP/WebDriver activity. Their observations do not determine why the local application or WebDriver stopped making progress.
- 候选 `71d774fff2f6` / `other_observation`：Dash could not load its React entry point in the JSME style test. The captured Selenium wait and loading error do not establish whether browser startup, the app server, or another cause produced this failure.

LLM 修复活动：局部提案请求 3 次，契约拒绝 2 次，实际执行修复 2 轮，外层重规划请求 1 次、选中新策略 1 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：2/5；实际候选执行：4 次，其中修复后执行 2 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
