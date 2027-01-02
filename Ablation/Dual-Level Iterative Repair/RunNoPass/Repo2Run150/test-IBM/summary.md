# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：未执行；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：base_image_pull。执行原因：Insufficient time for a complete validation: 4041.6s remain, 5124.1s estimated including completion reserve。未进入第二阶段：Insufficient time for a complete validation: 4041.6s remain, 5124.1s estimated including completion reserve

- 状态：`validation_budget_insufficient`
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
Insufficient time for a complete validation: 4041.6s remain, 5124.1s estimated including completion reserve
```

L2 测试收集：

```text
Insufficient time for a complete validation: 4041.6s remain, 5124.1s estimated including completion reserve
```

L3 测试执行：

```text
Insufficient time for a complete validation: 4041.6s remain, 5124.1s estimated including completion reserve
```


评测阶段：`candidate`

- Insufficient time for a complete validation: 4041.6s remain, 5124.1s estimated including completion reserve

资源清理警告：
- checkpoint-cleanup-checkpoint-01121b97213c: Error response from daemon: No such image: repo-env-agent:checkpoint-01121b97213c

- checkpoint-cleanup-checkpoint-0b439afa8716: Error response from daemon: No such image: repo-env-agent:checkpoint-0b439afa8716

- checkpoint-cleanup-checkpoint-11024e2bbc8f: Error response from daemon: No such image: repo-env-agent:checkpoint-11024e2bbc8f

- checkpoint-cleanup-checkpoint-11d78bb500cf: Error response from daemon: No such image: repo-env-agent:checkpoint-11d78bb500cf

- checkpoint-cleanup-checkpoint-168f408a0b4a: Error response from daemon: No such image: repo-env-agent:checkpoint-168f408a0b4a

- checkpoint-cleanup-checkpoint-187f0d38f6e8: Error response from daemon: No such image: repo-env-agent:checkpoint-187f0d38f6e8

- checkpoint-cleanup-checkpoint-1ba94a8d6b2f: Error response from daemon: No such image: repo-env-agent:checkpoint-1ba94a8d6b2f

- checkpoint-cleanup-checkpoint-1d9307946b2c: Error response from daemon: No such image: repo-env-agent:checkpoint-1d9307946b2c

- checkpoint-cleanup-checkpoint-2110d611caad: Error response from daemon: No such image: repo-env-agent:checkpoint-2110d611caad

- checkpoint-cleanup-checkpoint-2184ed8f8739: Error response from daemon: No such image: repo-env-agent:checkpoint-2184ed8f8739

- checkpoint-cleanup-checkpoint-25d9c9452e07: Error response from daemon: No such image: repo-env-agent:checkpoint-25d9c9452e07

- checkpoint-cleanup-checkpoint-2aa432b5ab9f: Error response from daemon: No such image: repo-env-agent:checkpoint-2aa432b5ab9f

- checkpoint-cleanup-checkpoint-2d564ff9b692: Error response from daemon: No such image: repo-env-agent:checkpoint-2d564ff9b692

- checkpoint-cleanup-checkpoint-2f84e96bed6b: Error response from daemon: No such image: repo-env-agent:checkpoint-2f84e96bed6b

- checkpoint-cleanup-checkpoint-3a22b9c2d21d: Error response from daemon: No such image: repo-env-agent:checkpoint-3a22b9c2d21d

- checkpoint-cleanup-checkpoint-3d0120c31cf6: Error response from daemon: No such image: repo-env-agent:checkpoint-3d0120c31cf6

- checkpoint-cleanup-checkpoint-439f3d49ecdb: Error response from daemon: No such image: repo-env-agent:checkpoint-439f3d49ecdb

- checkpoint-cleanup-checkpoint-45b0de8cdf50: Error response from daemon: No such image: repo-env-agent:checkpoint-45b0de8cdf50

- checkpoint-cleanup-checkpoint-4b1318c1ab97: Error response from daemon: No such image: repo-env-agent:checkpoint-4b1318c1ab97

- checkpoint-cleanup-checkpoint-51f7aafc1abd: Error response from daemon: No such image: repo-env-agent:checkpoint-51f7aafc1abd

- checkpoint-cleanup-checkpoint-53bf75d76aa6: Error response from daemon: No such image: repo-env-agent:checkpoint-53bf75d76aa6

- checkpoint-cleanup-checkpoint-54ecb28f74db: Error response from daemon: No such image: repo-env-agent:checkpoint-54ecb28f74db

- checkpoint-cleanup-checkpoint-559a301bce7e: Error response from daemon: No such image: repo-env-agent:checkpoint-559a301bce7e

- checkpoint-cleanup-checkpoint-572d96bc4c20: Error response from daemon: No such image: repo-env-agent:checkpoint-572d96bc4c20

- checkpoint-cleanup-checkpoint-596c9d79fce1: Error response from daemon: No such image: repo-env-agent:checkpoint-596c9d79fce1

- checkpoint-cleanup-checkpoint-5c800378c3bd: Error response from daemon: No such image: repo-env-agent:checkpoint-5c800378c3bd

- checkpoint-cleanup-checkpoint-5cfd6c807267: Error response from daemon: No such image: repo-env-agent:checkpoint-5cfd6c807267

- checkpoint-cleanup-checkpoint-61707ff44be5: Error response from daemon: No such image: repo-env-agent:checkpoint-61707ff44be5

- checkpoint-cleanup-checkpoint-62f0ee022f34: Error response from daemon: No such image: repo-env-agent:checkpoint-62f0ee022f34

- checkpoint-cleanup-checkpoint-64b86a8726f6: Error response from daemon: No such image: repo-env-agent:checkpoint-64b86a8726f6

- checkpoint-cleanup-checkpoint-69796238e5ab: Error response from daemon: No such image: repo-env-agent:checkpoint-69796238e5ab

- checkpoint-cleanup-checkpoint-6dae940a29bb: Error response from daemon: No such image: repo-env-agent:checkpoint-6dae940a29bb

- checkpoint-cleanup-checkpoint-70ea7f929f42: Error response from daemon: No such image: repo-env-agent:checkpoint-70ea7f929f42

- checkpoint-cleanup-checkpoint-78398968c666: Error response from daemon: No such image: repo-env-agent:checkpoint-78398968c666

- checkpoint-cleanup-checkpoint-7c5fa26f22a9: Error response from daemon: No such image: repo-env-agent:checkpoint-7c5fa26f22a9

- checkpoint-cleanup-checkpoint-804e7784a969: Error response from daemon: No such image: repo-env-agent:checkpoint-804e7784a969

- checkpoint-cleanup-checkpoint-8498cf035ea7: Error response from daemon: No such image: repo-env-agent:checkpoint-8498cf035ea7

- checkpoint-cleanup-checkpoint-85d581a187cf: Error response from daemon: No such image: repo-env-agent:checkpoint-85d581a187cf

- checkpoint-cleanup-checkpoint-898eba575444: Error response from daemon: No such image: repo-env-agent:checkpoint-898eba575444

- checkpoint-cleanup-checkpoint-8a10a0186df9: Error response from daemon: No such image: repo-env-agent:checkpoint-8a10a0186df9

- checkpoint-cleanup-checkpoint-8b9cdebdbbb0: Error response from daemon: No such image: repo-env-agent:checkpoint-8b9cdebdbbb0

- checkpoint-cleanup-checkpoint-956fedf848e3: Error response from daemon: No such image: repo-env-agent:checkpoint-956fedf848e3

- checkpoint-cleanup-checkpoint-966ac5ae5513: Error response from daemon: No such image: repo-env-agent:checkpoint-966ac5ae5513

- checkpoint-cleanup-checkpoint-976d5e0e2515: Error response from daemon: No such image: repo-env-agent:checkpoint-976d5e0e2515

- checkpoint-cleanup-checkpoint-996bea15a860: Error response from daemon: No such image: repo-env-agent:checkpoint-996bea15a860

- checkpoint-cleanup-checkpoint-a3d2ce5cd735: Error response from daemon: No such image: repo-env-agent:checkpoint-a3d2ce5cd735

- checkpoint-cleanup-checkpoint-a53d90e40a4e: Error response from daemon: No such image: repo-env-agent:checkpoint-a53d90e40a4e

- checkpoint-cleanup-checkpoint-a5ef3e0638bc: Error response from daemon: No such image: repo-env-agent:checkpoint-a5ef3e0638bc

- checkpoint-cleanup-checkpoint-aa3184fb7a29: Error response from daemon: No such image: repo-env-agent:checkpoint-aa3184fb7a29

- checkpoint-cleanup-checkpoint-aa824aaa3ce2: Error response from daemon: No such image: repo-env-agent:checkpoint-aa824aaa3ce2

- checkpoint-cleanup-checkpoint-aac869056b4b: Error response from daemon: No such image: repo-env-agent:checkpoint-aac869056b4b

- checkpoint-cleanup-checkpoint-ab6c961a682a: Error response from daemon: No such image: repo-env-agent:checkpoint-ab6c961a682a

- checkpoint-cleanup-checkpoint-ab7f1487fd25: Error response from daemon: No such image: repo-env-agent:checkpoint-ab7f1487fd25

- checkpoint-cleanup-checkpoint-b1f4bfec4e0d: Error response from daemon: No such image: repo-env-agent:checkpoint-b1f4bfec4e0d

- checkpoint-cleanup-checkpoint-b786a6f9b546: Error response from daemon: No such image: repo-env-agent:checkpoint-b786a6f9b546

- checkpoint-cleanup-checkpoint-ba29c74dd1bf: Error response from daemon: No such image: repo-env-agent:checkpoint-ba29c74dd1bf

- checkpoint-cleanup-checkpoint-c3c74e212453: Error response from daemon: No such image: repo-env-agent:checkpoint-c3c74e212453

- checkpoint-cleanup-checkpoint-c5f8cb4b5fdc: Error response from daemon: No such image: repo-env-agent:checkpoint-c5f8cb4b5fdc

- checkpoint-cleanup-checkpoint-c867173de7d8: Error response from daemon: No such image: repo-env-agent:checkpoint-c867173de7d8

- checkpoint-cleanup-checkpoint-cc7b3a526d68: Error response from daemon: No such image: repo-env-agent:checkpoint-cc7b3a526d68

- checkpoint-cleanup-checkpoint-ce72ce43bb06: Error response from daemon: No such image: repo-env-agent:checkpoint-ce72ce43bb06

- checkpoint-cleanup-checkpoint-cf75950db4f0: Error response from daemon: No such image: repo-env-agent:checkpoint-cf75950db4f0

- checkpoint-cleanup-checkpoint-fc1d21b683b8: Error response from daemon: No such image: repo-env-agent:checkpoint-fc1d21b683b8

- image-cleanup-candidate-8171f4622045: Error response from daemon: No such image: repo-env-agent:candidate-8171f4622045

- image-cleanup-candidate-764147531a0a: Error response from daemon: No such image: repo-env-agent:candidate-764147531a0a

- image-cleanup-candidate-1a8f6aab66ee: Error response from daemon: No such image: repo-env-agent:candidate-1a8f6aab66ee

- image-cleanup-candidate-a5d65b4ce658: Error response from daemon: No such image: repo-env-agent:candidate-a5d65b4ce658

- image-cleanup-candidate-c3c279b83fd5: Error response from daemon: No such image: repo-env-agent:candidate-c3c279b83fd5

- image-cleanup-candidate-ade3bb1f4ff8: Error response from daemon: No such image: repo-env-agent:candidate-ade3bb1f4ff8

- image-cleanup-candidate-c0ef27a898c7: Error response from daemon: No such image: repo-env-agent:candidate-c0ef27a898c7

- image-cleanup-candidate-ff623578fc80: Error response from daemon: No such image: repo-env-agent:candidate-ff623578fc80


仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/library_tests.yml:run-full-tests-suit runs-on='ubuntu-latest'

错误：

```text
Insufficient time for a complete validation: 4041.6s remain, 5124.1s estimated including completion reserve
```

停止原因：Insufficient time for a complete validation: 4041.6s remain, 5124.1s estimated including completion reserve

双层修复消融已开启。已用 9/10 轮，其中 1 次回复未通过检查。本次构建执行了 8 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
