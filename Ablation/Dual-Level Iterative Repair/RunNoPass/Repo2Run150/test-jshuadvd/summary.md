# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：未执行；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：initial_validation。执行原因：PlannerRequestError: HTTP 403: {"error":{"code":"unsupported_country_region_territory","message":"Country, region, or territory not supported","param":null,"type":"request_forbidden"}}。未进入第二阶段：初始必要缺口尚未补全；已停止请求，未执行不完整的方案。

- 状态：`initial_review_failed`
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
PlannerRequestError: HTTP 403: {"error":{"code":"unsupported_country_region_territory","message":"Country, region, or territory not supported","param":null,"type":"request_forbidden"}}
```

L2 测试收集：

```text
PlannerRequestError: HTTP 403: {"error":{"code":"unsupported_country_region_territory","message":"Country, region, or territory not supported","param":null,"type":"request_forbidden"}}
```

L3 测试执行：

```text
PlannerRequestError: HTTP 403: {"error":{"code":"unsupported_country_region_territory","message":"Country, region, or territory not supported","param":null,"type":"request_forbidden"}}
```


评测阶段：`candidate`

- PlannerRequestError: HTTP 403: {"error":{"code":"unsupported_country_region_territory","message":"Country, region, or territory not supported","param":null,"type":"request_forbidden"}}

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

错误：

```text
PlannerRequestError: HTTP 403: {"error":{"code":"unsupported_country_region_territory","message":"Country, region, or territory not supported","param":null,"type":"request_forbidden"}}
```

停止原因：初始必要缺口尚未补全；已停止请求，未执行不完整的方案。

双层修复消融已开启。已用 0/10 轮，其中 0 次回复未通过检查。本次构建执行了 0 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。

根据 repair_blocker 检查模型供应商连接或配置；恢复后在新输出目录重试。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
