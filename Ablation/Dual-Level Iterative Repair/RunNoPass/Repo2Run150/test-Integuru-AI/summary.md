# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。执行原因：FileNotFoundError: [Errno 2] No such file or directory: 'test.har'。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

- 状态：`candidate_inconclusive`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=8, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=3, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=3, passed=0, failed=3, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因

L3 测试执行：

```text
FileNotFoundError: [Errno 2] No such file or directory: 'test.har'
tests/test_integration_agent.py:12: in setUp
    self.agent = IntegrationAgent(self.prompt, self.har_file_path, self.cookie_path)
integuru/agent.py:30: in __init__
    self.req_to_res_map: Dict[Request, str] = parse_har_file(har_file_path)
integuru/util/har_processing.py:98: in parse_har_file
    with open(har_file_path, 'r', encoding='utf-8') as file:
E   FileNotFoundError: [Errno 2] No such file or directory: 'test.har'
```


评测阶段：`candidate`

- Failures require further diagnosis; they do not establish that the environment is ready.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 3 次回复未通过检查。本次构建执行了 7 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
