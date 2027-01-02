# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：受阻。执行原因：ValueError: The extracted string is not a valid Python literal: [{'query':'img[data-testid="lang-switch"]。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

- 状态：`candidate_inconclusive`
- 环境：`unknown`
- 测试：`blocked`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=1, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=1, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 受阻 (blocked) | collected=1, passed=0, failed=0, errors=1, skipped=0, xfailed=0, xpassed=0 |

验证范围为仓库内的 unittest 用例。5 个 CI 候选均未执行，各作业的阻塞原因见 report.json 的 entry_review.blocker_groups。

## 分层原因

L3 测试执行：

```text
ValueError: The extracted string is not a valid Python literal: [{'query':'img[data-testid="lang-switch"]
Traceback (most recent call last):
  File "/opt/venv/lib/python3.10/site-packages/lavague/core/utilities/format_utils.py", line 192, in extract_and_eval
    result = ast.literal_eval(list_string)
  File "/usr/local/lib/python3.10/ast.py", line 64, in literal_eval
    node_or_string = parse(node_or_string.lstrip(" \t"), mode='eval')
  File "/usr/local/lib/python3.10/ast.py", line 50, in parse
    return compile(source, filename, mode, flags,
  File "<unknown>", line 1
    [{'query':'img[data-testid="lang-switch"]
              ^
SyntaxError: unterminated string literal (detected at line 1)

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/workspace/tests/lavague-core/lavague/core/utilities/test_format_utils.py", line 14, in test_extract_and_eval
    extract_and_eval(
  File "/opt/venv/lib/python3.10/site-packages/lavague/core/utilities/format_utils.py", line 195, in extract_and_eval
    raise ValueError(
ValueError: The extracted string is not a valid Python literal: [{'query':'img[data-testid="lang-switch"]

```


评测阶段：`candidate`

- Failures require further diagnosis; they do not establish that the environment is ready.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 2 次回复未通过检查。本次构建执行了 8 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
