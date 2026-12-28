# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：未执行；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：系统与项目依赖安装。执行原因：Poe => black . --check。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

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
Poe => black . --check
All done! ✨ 🍰 ✨
130 files would be left unchanged.
Poe => ruff src --format=github
::error title=Ruff (D100),file=/workspace/src/biopsykit/io/tfm.py,line=1,col=1,endLine=1,endColumn=1::src/biopsykit/io/tfm.py:1:1: D100 Missing docstring in public module
::error title=Ruff (I001),file=/workspace/src/biopsykit/io/tfm.py,line=1,col=1,endLine=9,endColumn=1::src/biopsykit/io/tfm.py:1:1: I001 Import block is un-sorted or un-formatted
::error title=Ruff (D102),file=/workspace/src/biopsykit/io/tfm.py,line=39,col=9,endLine=39,endColumn=22::src/biopsykit/io/tfm.py:39:9: D102 Missing docstring in public method
::error title=Ruff (D102),file=/workspace/src/biopsykit/io/tfm.py,line=52,col=9,endLine=52,endColumn=19::src/biopsykit/io/tfm.py:52:9: D102 Missing docstring in public method
Error: Sequence aborted after failed subtask '_lint_ci' 

```

L2 测试收集：

```text
Poe => black . --check
All done! ✨ 🍰 ✨
130 files would be left unchanged.
Poe => ruff src --format=github
::error title=Ruff (D100),file=/workspace/src/biopsykit/io/tfm.py,line=1,col=1,endLine=1,endColumn=1::src/biopsykit/io/tfm.py:1:1: D100 Missing docstring in public module
::error title=Ruff (I001),file=/workspace/src/biopsykit/io/tfm.py,line=1,col=1,endLine=9,endColumn=1::src/biopsykit/io/tfm.py:1:1: I001 Import block is un-sorted or un-formatted
::error title=Ruff (D102),file=/workspace/src/biopsykit/io/tfm.py,line=39,col=9,endLine=39,endColumn=22::src/biopsykit/io/tfm.py:39:9: D102 Missing docstring in public method
::error title=Ruff (D102),file=/workspace/src/biopsykit/io/tfm.py,line=52,col=9,endLine=52,endColumn=19::src/biopsykit/io/tfm.py:52:9: D102 Missing docstring in public method
Error: Sequence aborted after failed subtask '_lint_ci' 

```

L3 测试执行：

```text
Poe => black . --check
All done! ✨ 🍰 ✨
130 files would be left unchanged.
Poe => ruff src --format=github
::error title=Ruff (D100),file=/workspace/src/biopsykit/io/tfm.py,line=1,col=1,endLine=1,endColumn=1::src/biopsykit/io/tfm.py:1:1: D100 Missing docstring in public module
::error title=Ruff (I001),file=/workspace/src/biopsykit/io/tfm.py,line=1,col=1,endLine=9,endColumn=1::src/biopsykit/io/tfm.py:1:1: I001 Import block is un-sorted or un-formatted
::error title=Ruff (D102),file=/workspace/src/biopsykit/io/tfm.py,line=39,col=9,endLine=39,endColumn=22::src/biopsykit/io/tfm.py:39:9: D102 Missing docstring in public method
::error title=Ruff (D102),file=/workspace/src/biopsykit/io/tfm.py,line=52,col=9,endLine=52,endColumn=19::src/biopsykit/io/tfm.py:52:9: D102 Missing docstring in public method
Error: Sequence aborted after failed subtask '_lint_ci' 

```


评测阶段：`candidate`

- Poe => black . --check
All done! ✨ 🍰 ✨
130 files would be left unchanged.
Poe => ruff src --format=github
::error title=Ruff (D100),file=/workspace/src/biopsykit/io/tfm.py,line=1,col=1,endLine=1,endColumn=1::src/biopsykit/io/tfm.py:1:1: D100 Missing docstring in public module
::error title=Ruff (I001),file=/workspace/src/biopsykit/io/tfm.py,line=1,col=1,endLine=9,endColumn=1::src/biopsykit/io/tfm.py:1:1: I001 Import block is un-sorted or un-formatted
::error title=Ruff (D102),file=/workspace/src/biopsykit/io/tfm.py,line=39,col=9,endLine=39,endColumn=22::src/biopsykit/io/tfm.py:39:9: D102 Missing docstring in public method
::error title=Ruff (D102),file=/workspace/src/biopsykit/io/tfm.py,line=52,col=9,endLine=52,endColumn=19::src/biopsykit/io/tfm.py:52:9: D102 Missing docstring in public method
Error: Sequence aborted after failed subtask '_lint_ci' 


仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/test-and-lint.yml:test_lint runs-on='ubuntu-latest'

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 9 次回复未通过检查。本次构建执行了 1 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
