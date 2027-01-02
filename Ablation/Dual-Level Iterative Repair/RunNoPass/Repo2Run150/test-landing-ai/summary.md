# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：未执行；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：recipe_resolution。执行原因：unit_test: LLM recipe translation failed: Reviewed CI environment variable was introduced outside its binding: LANDINGAI_DEV_API_KEY。未进入第二阶段：unit_test: LLM recipe translation failed: Reviewed CI environment variable was introduced outside its binding: LANDINGAI_DEV_API_KEY

- 状态：`ci_job_blocked`
- 环境：`insufficient_evidence`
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
unit_test: LLM recipe translation failed: Reviewed CI environment variable was introduced outside its binding: LANDINGAI_DEV_API_KEY
```

L2 测试收集：

```text
unit_test: LLM recipe translation failed: Reviewed CI environment variable was introduced outside its binding: LANDINGAI_DEV_API_KEY
```

L3 测试执行：

```text
unit_test: LLM recipe translation failed: Reviewed CI environment variable was introduced outside its binding: LANDINGAI_DEV_API_KEY
```


评测阶段：`candidate`

- unit_test: LLM recipe translation failed: Reviewed CI environment variable was introduced outside its binding: LANDINGAI_DEV_API_KEY

错误：

```text
unit_test: LLM recipe translation failed: Reviewed CI environment variable was introduced outside its binding: LANDINGAI_DEV_API_KEY
```

双层修复消融已开启。每个 CI 作业最多使用 10 次普通提示词回复。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 jobs/job-N/logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
