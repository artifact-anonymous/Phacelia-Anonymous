# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：未执行；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：entry_review。执行原因：Unconfirmed repository CI scope: ['altair', 'hierarchicalforecast', 'marimo', 'minimum_versions', 'mkdocs', 'not_so_old_versions', 'pretty_old_versions', 'pytest-38', 'pytest-coverage', 'pytest-windows', 'scikit-lego', 'tubular'] (filtered tests: ['scikit-lego'], missing test paths: 205)。未进入第二阶段：Unconfirmed repository CI scope: ['altair', 'hierarchicalforecast', 'marimo', 'minimum_versions', 'mkdocs', 'not_so_old_versions', 'pretty_old_versions', 'pytest-38', 'pytest-coverage', 'pytest-windows', 'scikit-lego', 'tubular'] (filtered tests: ['scikit-lego'], missing test paths: 205)

- 状态：`entry_unresolved`
- 环境：`insufficient_evidence`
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
Unconfirmed repository CI scope: ['altair', 'hierarchicalforecast', 'marimo', 'minimum_versions', 'mkdocs', 'not_so_old_versions', 'pretty_old_versions', 'pytest-38', 'pytest-coverage', 'pytest-windows', 'scikit-lego', 'tubular'] (filtered tests: ['scikit-lego'], missing test paths: 205)
```

L2 测试收集：

```text
Unconfirmed repository CI scope: ['altair', 'hierarchicalforecast', 'marimo', 'minimum_versions', 'mkdocs', 'not_so_old_versions', 'pretty_old_versions', 'pytest-38', 'pytest-coverage', 'pytest-windows', 'scikit-lego', 'tubular'] (filtered tests: ['scikit-lego'], missing test paths: 205)
```

L3 测试执行：

```text
Unconfirmed repository CI scope: ['altair', 'hierarchicalforecast', 'marimo', 'minimum_versions', 'mkdocs', 'not_so_old_versions', 'pretty_old_versions', 'pytest-38', 'pytest-coverage', 'pytest-windows', 'scikit-lego', 'tubular'] (filtered tests: ['scikit-lego'], missing test paths: 205)
```


评测阶段：`candidate`

- Unconfirmed repository CI scope: ['altair', 'hierarchicalforecast', 'marimo', 'minimum_versions', 'mkdocs', 'not_so_old_versions', 'pretty_old_versions', 'pytest-38', 'pytest-coverage', 'pytest-windows', 'scikit-lego', 'tubular'] (filtered tests: ['scikit-lego'], missing test paths: 205)

错误：

```text
Unconfirmed repository CI scope: ['altair', 'hierarchicalforecast', 'marimo', 'minimum_versions', 'mkdocs', 'not_so_old_versions', 'pretty_old_versions', 'pytest-38', 'pytest-coverage', 'pytest-windows', 'scikit-lego', 'tubular'] (filtered tests: ['scikit-lego'], missing test paths: 205)
```

停止原因：Unconfirmed repository CI scope: ['altair', 'hierarchicalforecast', 'marimo', 'minimum_versions', 'mkdocs', 'not_so_old_versions', 'pretty_old_versions', 'pytest-38', 'pytest-coverage', 'pytest-windows', 'scikit-lego', 'tubular'] (filtered tests: ['scikit-lego'], missing test paths: 205)

双层修复消融已开启。已用 0/10 轮，其中 0 次回复未通过检查。本次构建执行了 0 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。

Review the recorded test entry candidates and their source prerequisites.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
