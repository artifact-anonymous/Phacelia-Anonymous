# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：未执行；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：initial_validation。执行原因：The selected CI entry requires Firefox `latest`, but the existing provider installs `firefox-esr`; the plan therefore does not establish the requested channel. I cannot safely prescribe a stable-channel installation without an authoritative publisher source, and the attempted Mozilla documentation read returned a browser/security challenge rather than installation guidance. Obtain usable official 。未进入第二阶段：The selected CI entry requires Firefox `latest`, but the existing provider installs `firefox-esr`; the plan therefore does not establish the requested channel. I cannot safely prescribe a stable-channel installation without an authoritative publisher source, and the attempted Mozilla documentation read returned a browser/security challenge rather than installation guidance. Obtain usable official installation or release evidence before amending the provider step. The service evidence does not indicate an external database requirement for this selected recipe: settings default to SQLite and tox runs a local live server.

- 状态：`model_blocked`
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
The selected CI entry requires Firefox `latest`, but the existing provider installs `firefox-esr`; the plan therefore does not establish the requested channel. I cannot safely prescribe a stable-channel installation without an authoritative publisher source, and the attempted Mozilla documentation read returned a browser/security challenge rather than installation guidance. Obtain usable official installation or release evidence before amending the provider step. The service evidence does not indicate an external database requirement for this selected recipe: settings default to SQLite and tox runs a local live server.
```

L2 测试收集：

```text
The selected CI entry requires Firefox `latest`, but the existing provider installs `firefox-esr`; the plan therefore does not establish the requested channel. I cannot safely prescribe a stable-channel installation without an authoritative publisher source, and the attempted Mozilla documentation read returned a browser/security challenge rather than installation guidance. Obtain usable official installation or release evidence before amending the provider step. The service evidence does not indicate an external database requirement for this selected recipe: settings default to SQLite and tox runs a local live server.
```

L3 测试执行：

```text
The selected CI entry requires Firefox `latest`, but the existing provider installs `firefox-esr`; the plan therefore does not establish the requested channel. I cannot safely prescribe a stable-channel installation without an authoritative publisher source, and the attempted Mozilla documentation read returned a browser/security challenge rather than installation guidance. Obtain usable official installation or release evidence before amending the provider step. The service evidence does not indicate an external database requirement for this selected recipe: settings default to SQLite and tox runs a local live server.
```


评测阶段：`candidate`

- The selected CI entry requires Firefox `latest`, but the existing provider installs `firefox-esr`; the plan therefore does not establish the requested channel. I cannot safely prescribe a stable-channel installation without an authoritative publisher source, and the attempted Mozilla documentation read returned a browser/security challenge rather than installation guidance. Obtain usable official installation or release evidence before amending the provider step. The service evidence does not indicate an external database requirement for this selected recipe: settings default to SQLite and tox runs a local live server.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`travis`；.travis.yml:tests-14 runtime architecture=x64

错误：

```text
The selected CI entry requires Firefox `latest`, but the existing provider installs `firefox-esr`; the plan therefore does not establish the requested channel. I cannot safely prescribe a stable-channel installation without an authoritative publisher source, and the attempted Mozilla documentation read returned a browser/security challenge rather than installation guidance. Obtain usable official installation or release evidence before amending the provider step. The service evidence does not indicate an external database requirement for this selected recipe: settings default to SQLite and tox runs a local live server.
```

停止原因：The selected CI entry requires Firefox `latest`, but the existing provider installs `firefox-esr`; the plan therefore does not establish the requested channel. I cannot safely prescribe a stable-channel installation without an authoritative publisher source, and the attempted Mozilla documentation read returned a browser/security challenge rather than installation guidance. Obtain usable official installation or release evidence before amending the provider step. The service evidence does not indicate an external database requirement for this selected recipe: settings default to SQLite and tox runs a local live server.

双层修复消融已开启。已用 0/10 轮，其中 0 次回复未通过检查。本次构建执行了 0 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。

The selected CI entry requires Firefox `latest`, but the existing provider installs `firefox-esr`; the plan therefore does not establish the requested channel. I cannot safely prescribe a stable-channel installation without an authoritative publisher source, and the attempted Mozilla documentation read returned a browser/security challenge rather than installation guidance. Obtain usable official installation or release evidence before amending the provider step. The service evidence does not indicate an external database requirement for this selected recipe: settings default to SQLite and tox runs a local live server.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
