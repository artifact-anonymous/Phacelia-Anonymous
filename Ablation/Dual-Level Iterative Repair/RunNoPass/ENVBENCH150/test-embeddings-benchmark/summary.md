# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。执行原因：Observed exception sites (11/11 failure records): /opt/venv/lib/python3.9/site-packages/transformers/models/rag/configuration_rag.py:128 × 10, /workspace/tests/test_all_abstasks.py:79 × 1。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

- 状态：`candidate_inconclusive`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=600, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=1311, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=1311, passed=1095, failed=11, errors=0, skipped=205, xfailed=0, xpassed=0 |

## 分层原因

L3 测试执行：

```text
Observed exception sites (11/11 failure records): /opt/venv/lib/python3.9/site-packages/transformers/models/rag/configuration_rag.py:128 × 10, /workspace/tests/test_all_abstasks.py:79 × 1
AssertionError: Datasets not available on Hugging Face:
on b5d54f8f3b61ae17845046286940f03c6bc79bc7
E             mteb/sib200 - revision a74d7350ea12af010cfb1c21e34f1f81fd2e615b
E             ryzzlestrizzle/multi-wiki-clustering-p2p - revision d4d92f8f28be71035be6a96bdfd4e200cf62faa8
E             navjordj/SNL_summarization - revision 3d3d27aa7af8941408cefc3991ada5d12a4273d1
E             navjordj/SNL_summarization - revision 3d3d27aa7af8941408cefc3991ada5d12a4273d1
E             navjordj/VG_summarization - revision d4c5a8ba10ae71224752c727094ac4c46947fa29
E             navjordj/VG_summarization - revision d4c5a8ba10ae71224752c727094ac4c46947fa29
E             PL-MTEB/8tags-clustering - revision 78b962b130c6690659c65abf67bf1c2f030606b6
E             PL-MTEB/plsc-clustering-s2s - revision 39bcadbac6b1eddad7c1a0a176119ce58060289a
E             PL-MTEB/plsc-clustering-s2s - revision 39bcadbac6b1eddad7c1a0a176119ce58060289a
E             PL-MTEB/plsc-clustering-p2p - revision 8436dd4c05222778013d6642ee2f3fa1722bca9b
E             PL-MTEB/plsc-clustering-p2p - revision 8436dd4c05222778013d6642ee2f3fa1722bca9b
E             ai-forever/georeview-clustering-p2p - revision 97a313c8fc85b47f13f33e7e9a95c1ad888c7fec
E             ai-forever/ru-scibench-grnti-classification - revision 673a610d6d3dd91a547a0d57ae1b56f37ebbf6a1
E             ai-forever/ru-scibench-oecd-classification - revision 26c88e99dcaba32bb45d0e1bfc21902337f6d471
E             sbx/superlim-2 - revision ef1661775d746e0844b299164773db733bdc0bf6
E             sbx/superlim-2 - revision ef1661775d746e0844b299164773db733bdc0bf6
E             C-MTEB/CLSClusteringS2S - revision e458b3f5414b62b7f9f83499ac1f5497ae2e869f
E             C-MTEB/CLSClusteringP2P - revision 4b6227591c6c1a73bc76b1055f3b7f3588e72476
E           assert False

tests/test_all_abstasks.py:79: AssertionError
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
