# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：受阻；L2 测试收集：受阻；L3 测试执行：失败。未进入第二阶段：候选验证尚未通过。自动修复受阻：模型接口请求失败。

- 状态：`ci_job_blocked`
- 环境：`insufficient_evidence`
- 测试：`incomplete`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 受阻 (blocked) | — |
| L2 测试收集 | 受阻 (blocked) | — |
| L3 测试执行 | 失败 (failed) | — |

## 分层原因


评测阶段：`candidate`

- test_notebooks: PlannerRequestError: HTTP 403: {"error":{"code":"unsupported_country_region_territory","message":"Country, region, or territory not supported","param":null,"type":"request_forbidden"}}

错误：

```text
test_notebooks: PlannerRequestError: HTTP 403: {"error":{"code":"unsupported_country_region_territory","message":"Country, region, or territory not supported","param":null,"type":"request_forbidden"}}
```

双层修复消融已开启。每个 CI 作业最多使用 10 次普通提示词回复。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 jobs/job-N/logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
