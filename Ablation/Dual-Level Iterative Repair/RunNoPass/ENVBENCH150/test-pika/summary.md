# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：证据不足；L2 测试收集：受阻；L3 测试执行：未执行。执行原因：rabbitmq exited:。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

- 状态：`candidate_failed`
- 环境：`broken`
- 测试：`blocked`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 证据不足 (insufficient_evidence) | scanned_files=43, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 受阻 (blocked) | — |
| L3 测试执行 | 未执行 (not_run) | — |

## 分层原因

L1 导入检查：

```text
Collection did not finish successfully; resolved individual imports do not establish complete L1 coverage.
```

L2 测试收集：

```text
rabbitmq exited:
=INFO REPORT==== 27-Dec-2026::10:14:36.452515 ===
    alarm_handler: {set,{system_memory_high_watermark,[]}}
2026-12-27 10:14:39.611058+00:00 [notice] <0.44.0> Application syslog exited with reason: stopped
2026-12-27 10:14:39.616770+00:00 [notice] <0.254.0> Logging: switching to configured handler(s); following messages may not be visible in this log output
[38;5;87m2026-12-27 10:14:39.618842+00:00 [notice] <0.254.0> Logging: configured log handlers are now ACTIVE[0m
2026-12-27 10:14:39.626530+00:00 [info] <0.254.0> ra: starting system quorum_queues[0m
2026-12-27 10:14:39.626704+00:00 [info] <0.254.0> starting Ra system: quorum_queues in directory: /var/lib/rabbitmq/mnesia/rabbit@b6d006a0fbc1/quorum/rabbit@b6d006a0fbc1[0m
2026-12-27 10:14:39.674143+00:00 [info] <0.268.0> ra system 'quorum_queues' running pre init for 0 registered servers[0m
2026-12-27 10:14:39.683000+00:00 [info] <0.269.0> ra: meta data store initialised for system quorum_queues. 0 record(s) recovered[0m
[38;5;87m2026-12-27 10:14:39.695851+00:00 [notice] <0.274.0> WAL: ra_log_wal init, open tbls: ra_log_open_mem_tables, closed tbls: ra_log_closed_mem_tables[0m
2026-12-27 10:14:39.821954+00:00 [info] <0.254.0> ra: starting system coordination[0m
2026-12-27 10:14:39.822042+00:00 [info] <0.254.0> starting Ra system: coordination in directory: /var/lib/rabbitmq/mnesia/rabbit@b6d006a0fbc1/coordination/rabbit@b6d006a0fbc1[0m
2026-12-27 10:14:39.823843+00:00 [info] <0.282.0> ra system 'coordination' running pre init for 0 registered servers[0m
2026-12-27 10:14:39.824295+00:00 [info] <0.283.0> ra: meta data store initialised for system coordination. 0 record(s) recovered[0m
[38;5;87m2026-12-27 10:14:39.824419+00:00 [notice] <0.288.0> WAL: ra_coordination_log_wal init, open tbls: ra_coordination_log_open_mem_tables, closed tbls: ra_coordination_log_closed_mem_tables[0m
2026-12-27 10:14:39.827942+00:00 [info] <0.254.0> ra: starting system coordination[0m
2026-12-27 10:14:39.827994+00:00 [info] <0.254.0> starting Ra system: coordination in directory: /var/lib/rabbitmq/mnesia/rabbit@b6d006a0fbc1/coordination/rabbit@b6d006a0fbc1[0m
2026-12-27 10:14:39.902759+00:00 [info] <0.254.0> Waiting for Khepri leader for 30000 ms, 9 retries left[0m
[38;5;87m2026-12-27 10:14:39.941622+00:00 [notice] <0.292.0> RabbitMQ metadata store: candidate -> leader in term: 1 machine version: 0[0m
2026-12-27 10:14:39.949881+00:00 [info] <0.254.0> Khepri leader elected[0m
2026-12-27 10:14:
```

L3 测试执行：

```text
Collection did not produce a complete nonempty suite.
```


评测阶段：`candidate`

- A required service failed startup/readiness; repository test validation is blocked.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/main.yaml:build runs-on='ubuntu-latest'

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 5 次回复未通过检查。本次构建执行了 5 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
