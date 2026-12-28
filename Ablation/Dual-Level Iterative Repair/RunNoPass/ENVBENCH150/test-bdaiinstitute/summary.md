# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。执行原因：1 个用例超时：tests/base/test_transforms3d_plot.py::Test3D::test_animate。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

- 状态：`candidate_inconclusive`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=44, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=324, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=324, passed=323, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因

L3 测试执行：

```text
TestTimeout: exceeded 300.0 seconds
TestTimeout: exceeded 300.0 seconds

============================= test session starts ==============================
platform linux -- Python 3.7.17, pytest-7.4.4, pluggy-1.2.0
rootdir: /workspace
plugins: xvfb-3.0.0, timeout-2.4.0
collected 324 items

tests/test_baseposelist.py ...........                                   [  3%]
tests/test_dualquaternion.py ............                                [  7%]
tests/test_geom2d.py .................                                   [ 12%]
tests/test_geom3d.py ..................                                  [ 17%]
tests/test_pose2d.py ............................                        [ 26%]
tests/test_pose3d.py .............................                       [ 35%]
tests/test_quaternion.py ................................                [ 45%]
tests/test_spatialvector.py ........                                     [ 47%]
tests/test_twist.py .........................                            [ 55%]
tests/base/test_argcheck.py ..........                                   [ 58%]
tests/base/test_graphics.py .............                                [ 62%]
tests/base/test_numeric.py ......                                        [ 64%]
tests/base/test_quaternions.py ......                                    [ 66%]
tests/base/test_symbolic.py ....                                         [ 67%]
tests/base/test_transforms.py ........                                   [ 70%]
tests/base/test_transforms2d.py ..................                       [ 75%]
tests/base/test_transforms3d.py .............................            [ 84%]
tests/base/test_transforms3d_plot.py 
```


评测阶段：`candidate`

- Failures require further diagnosis; they do not establish that the environment is ready.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/master.yml:codecov runs-on='ubuntu-latest'

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 7 次回复未通过检查。本次构建执行了 3 个修复方案。
每轮只请求一次修复回复。无效和重复方案占用轮数，冻结复验沿用剩余额度。

Review the recorded repair/service evidence and rerun the builder in a new output directory.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
