# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：证据不足；L2 测试收集：受阻；L3 测试执行：未执行。执行原因：************* Module pywal.__main__。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

- 状态：`candidate_inconclusive`
- 环境：`unknown`
- 测试：`blocked`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 证据不足 (insufficient_evidence) | scanned_files=17, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 受阻 (blocked) | errors=1 |
| L3 测试执行 | 未执行 (not_run) | — |

## 分层原因

L1 导入检查：

```text
Collection did not finish successfully; resolved individual imports do not establish complete L1 coverage.
```

L2 测试收集：

```text
************* Module pywal.__main__
py:236:11: C0209: Formatting a regular string which could be an f-string (consider-using-f-string)
pywal/util.py:241:11: C0209: Formatting a regular string which could be an f-string (consider-using-f-string)
pywal/util.py:288:4: R1732: Consider using 'with' for resource-allocating operations (consider-using-with)
************* Module pywal.wallpaper
pywal/wallpaper.py:60:0: R1711: Useless return at end of function or method (useless-return)
pywal/wallpaper.py:124:21: C0209: Formatting a regular string which could be an f-string (consider-using-f-string)
pywal/wallpaper.py:146:10: C0209: Formatting a regular string which could be an f-string (consider-using-f-string)
pywal/wallpaper.py:166:19: C0209: Formatting a regular string which could be an f-string (consider-using-f-string)
************* Module setup
setup.py:11:12: R1732: Consider using 'with' for resource-allocating operations (consider-using-with)
setup.py:11:12: W1514: Using open without explicitly specifying an encoding (unspecified-encoding)
setup.py:13:11: C0209: Formatting a regular string which could be an f-string (consider-using-f-string)
setup.py:1:0: R0801: Similar lines in 2 files
==pywal.backends.fast_colorthief:[22:37]
==pywal.backends.modern_colorthief:[23:38]
    return [util.rgb_to_hex(color) for color in raw_colors]


def adjust(cols, light, cols16):
    """Create palette."""
    cols.sort(key=util.rgb_to_yiq)
    raw_colors = [*cols, *cols]

    return colors.generic_adjust(raw_colors, light, cols16)


def get(img, light=False, cols16=False):
    """Get colorscheme."""
    cols = gen_colors(img)
    return adjust(cols, light, cols16) (duplicate-code)

----------------------------------------------------------------------
Your code has been rated at 9.47/10 -- below fail-under threshold (10)



```

L3 测试执行：

```text
Collection did not produce a complete nonempty suite.
```


评测阶段：`candidate`

- Failures require further diagnosis; they do not establish that the environment is ready.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`travis`；.travis.yml:tests-1 runtime architecture=x64

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 10 次回复未通过检查。本次构建执行了 0 个修复方案。
每轮只请求一次修复回复。无效和重复方案占用轮数，冻结复验沿用剩余额度。

Review the recorded repair/service evidence and rerun the builder in a new output directory.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
