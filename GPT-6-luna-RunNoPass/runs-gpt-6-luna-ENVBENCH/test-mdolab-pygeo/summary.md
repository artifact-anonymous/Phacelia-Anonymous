# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。阻塞阶段：运行停止。执行原因：Controller integrity audit blocked preparation at prepare-pygeo-test-input-files: CI generated file is linked, special, privileged or exceeds observation limit: input_files/input_files.tar.gz. Preserve this failure; replanning the earlier environment cannot resolve it.。未进入第二阶段：Controller integrity audit blocked preparation at prepare-pygeo-test-input-files: CI generated file is linked, special, privileged or exceeds observation limit: input_files/input_files.tar.gz. Preserve this failure; replanning the earlier environment cannot resolve it.

- 状态：`candidate_inconclusive`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=58, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=277, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=277, passed=2, failed=254, errors=4, skipped=17, xfailed=0, xpassed=0 |

## 分层原因

L1 导入检查：

```text
Runtime-confirmed import sites: commonUtils
已实际导入（已观测位置）：commonUtils
```

L3 测试执行：

```text
--------------------------------------------------------------------------
--------------------------------------------------------------------------
mpirun has detected an attempt to run as root.

Running as root is *strongly* discouraged as any mistake (e.g., in
defining TMPDIR) or bug can result in catastrophic damage to the OS
file system, leaving your system in an unusable state.

We strongly suggest that you run mpirun as a non-root user.

You can override this protection by adding the --allow-run-as-root option
to the cmd line or by setting two environment variables in the following way:
the variable OMPI_ALLOW_RUN_AS_ROOT=1 to indicate the desire to override this
protection, and OMPI_ALLOW_RUN_AS_ROOT_CONFIRM=1 to confirm the choice and
add one more layer of certainty that you want to do so.
We reiterate our advice against doing so - please proceed at your own risk.
--------------------------------------------------------------------------

```


评测阶段：`candidate`

- Failures require further diagnosis; they do not establish that the environment is ready.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

停止原因：Controller integrity audit blocked preparation at prepare-pygeo-test-input-files: CI generated file is linked, special, privileged or exceeds observation limit: input_files/input_files.tar.gz. Preserve this failure; replanning the earlier environment cannot resolve it.

修复搜索停止原因（失败分支）：Controller integrity audit blocked preparation at prepare-pygeo-test-input-files: CI generated file is linked, special, privileged or exceeds observation limit: input_files/input_files.tar.gz. Preserve this failure; replanning the earlier environment cannot resolve it.

导出候选与最后一次执行不同：上面的验收结论属于导出候选 `4422bcb00a83`；最后执行候选为 `191861478d3a`。
最后一次执行的失败（不替代导出候选的验收结果）：

```text
CI generated file is linked, special, privileged or exceeds observation limit: input_files/input_files.tar.gz. Source integrity verification failed; 49 changed paths. ["input_files/2x1x8_rectangle.stl", "input_files/2x1x8_rectangle.xyz", "input_files/CRMTailRoot.dat", "input_files/CRMTailTip.dat", "input_files/axiTestFFD.xyz", "input_files/blob_bwb_wing.stl", "input_files/bodyFFD.xyz", "input_files/box1.cgns"]
```

LLM 修复活动：局部提案请求 4 次，契约拒绝 0 次，实际执行修复 4 轮，外层重规划请求 0 次、选中新策略 0 次，重复或不可执行提案 0 次，前置步骤解析 0 次，制品搜索 0 次。

修复过程与模型请求记录：`logs/progress.log`；结构化事件：`logs/events.jsonl`。

策略搜索轮次：1/5；实际候选执行：5 次，其中修复后执行 4 次。未通过校验的提案不计为环境执行失败。网络、镜像拉取、Artifact Recovery 与 LLM 协议重试均使用独立小预算；单个小循环不消耗环境计数，只有完整 repair/artifact 前沿耗尽才会升级一次 environment attempt。

Review the recorded repair/service evidence and rerun the builder in a new output directory.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
