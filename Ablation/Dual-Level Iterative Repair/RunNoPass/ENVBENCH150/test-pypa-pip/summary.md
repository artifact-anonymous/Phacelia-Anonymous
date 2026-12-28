# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。执行原因：Observed exception sites (12/12 failure records): /workspace/tests/lib/__init__.py:474 × 11, /workspace/.nox/test-3-10/lib/python3.10/site-packages/scripttest/__init__.py:437 × 1。未进入第二阶段：Execution stopped at a controller, integrity or scope boundary.

- 状态：`candidate_inconclusive`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=460, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=2860, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=2860, passed=2749, failed=12, errors=0, skipped=72, xfailed=27, xpassed=0 |

## 分层原因

L3 测试执行：

```text
Observed exception sites (12/12 failure records): /workspace/tests/lib/__init__.py:474 × 11, /workspace/.nox/test-3-10/lib/python3.10/site-packages/scripttest/__init__.py:437 × 1
RuntimeError: stderr has an unexpected warning (pass allow_stderr_warning=True to permit this):
    Unlike errors logged with logger.error(), these errors are
            # sent directly to stderr and so bypass any configured log formatter.
            # The "--- Logging error ---" string is used in Python 3.4+, and
            # "Logged from file " is used in Python 2.
            if line.startswith(("--- Logging error ---", "Logged from file ")):
                reason = "stderr has a logging error, which is never allowed"
                msg = make_check_stderr_message(stderr, line=line, reason=reason)
                raise RuntimeError(msg)
            if allow_stderr_error:
                continue
    
            if line.startswith("ERROR: "):
                reason = (
                    "stderr has an unexpected error "
                    "(pass allow_stderr_error=True to permit this)"
                )
                msg = make_check_stderr_message(stderr, line=line, reason=reason)
                raise RuntimeError(msg)
            if allow_stderr_warning:
                continue
    
            if line.startswith("WARNING: "):
                reason = (
                    "stderr has an unexpected warning "
                    "(pass allow_stderr_warning=True to permit this)"
                )
                msg = make_check_stderr_message(stderr, line=line, reason=reason)
>               raise RuntimeError(msg)
E               RuntimeError: stderr has an unexpected warning (pass allow_stderr_warning=True to permit this):
E                Caused by line: 'WARNING: In-process build dependencies are enabled, PIP_CONSTRAINT will have no effect for build dependencies'
E                Complete stderr: WARNING: In-process build dependencies are enabled, PIP_CONSTRAINT will have no effect for build dependencies

tests/lib/__init__.py:474: RuntimeError
```


评测阶段：`candidate`

- Test scope regression: Collected test identities changed without proof that the previous selection was preserved.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

停止原因：Execution stopped at a controller, integrity or scope boundary.

双层修复消融已开启。已用 8/10 轮，其中 3 次回复未通过检查。本次构建执行了 5 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
