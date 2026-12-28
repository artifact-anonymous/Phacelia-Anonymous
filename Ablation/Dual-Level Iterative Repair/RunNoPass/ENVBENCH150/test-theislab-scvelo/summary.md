# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。执行原因：AssertionError:。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

- 状态：`candidate_inconclusive`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=76, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=3466, passed=0, failed=0, errors=0, skipped=1, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=3466, passed=3430, failed=28, errors=0, skipped=9, xfailed=0, xpassed=0 |

## 分层原因

L3 测试执行：

```text
AssertionError:
tests/preprocessing/test_neighbors.py:1826: in test_pca_not_yet_calculated
    np.testing.assert_almost_equal(
/usr/local/lib/python3.9/contextlib.py:79: in inner
    return func(*args, **kwds)
/usr/local/lib/python3.9/contextlib.py:79: in inner
    return func(*args, **kwds)
/usr/local/lib/python3.9/contextlib.py:79: in inner
    return func(*args, **kwds)
E   AssertionError: 
E   Arrays are not almost equal to 2 decimals
E   
E   Mismatched elements: 297 / 1000 (29.7%)
E   Max absolute difference: 12.347588
E   Max relative difference: 2.0005355
E    x: array([[-2.23e+00, -4.39e-01,  3.34e+00,  6.77e-01, -1.51e-01,  3.01e+00,
E            3.65e+00, -2.68e+00,  3.75e-02,  5.67e-01],
E          [-1.09e+00,  1.78e-01,  4.54e+00,  1.68e-01,  3.48e+00, -1.11e+00,...
E    y: array([[-2.23e+00, -4.39e-01,  3.34e+00,  6.77e-01, -1.51e-01, -3.01e+00,
E            3.65e+00,  2.68e+00,  3.75e-02, -5.67e-01],
E          [-1.09e+00,  1.78e-01,  4.54e+00,  1.68e-01,  3.48e+00,  1.11e+00,...
```


评测阶段：`candidate`

- Failures require further diagnosis; they do not establish that the environment is ready.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 0 次回复未通过检查。本次构建执行了 10 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
