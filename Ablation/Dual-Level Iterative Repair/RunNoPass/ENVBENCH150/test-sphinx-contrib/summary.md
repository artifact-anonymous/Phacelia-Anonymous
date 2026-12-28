# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。执行原因：AssertionError: assert 'the_source.py:docstring of the_source.public_function:1: (vaule)' in 'src/contents.rst:3: (vaule)  Pass a vaule\n'。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

- 状态：`candidate_inconclusive`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=12, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=67, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=67, passed=66, failed=1, errors=0, skipped=0, xfailed=0, xpassed=0 |

## 分层原因

L3 测试执行：

```text
AssertionError: assert 'the_source.py:docstring of the_source.public_function:1: (vaule)' in 'src/contents.rst:3: (vaule)  Pass a vaule\n'
y', '''
        #!/usr/bin/env python3
    
        def public_function(arg_name):
            """Does something useful.
    
            :param arg_name: Pass a vaule
            """
            return 1
        ''')
    
        add_file(srcdir, 'contents.rst', '''
        The Module
        ==========
    
        .. automodule:: the_source
           :members:
    
        ''')
    
        with working_dir(srcdir / '..'):
            with import_path(['.'] + sys.path):
                stdout, stderr, output_text = get_sphinx_output(
                    srcdir,
                    outdir,
                    'contents',
                )
    
        # Sphinx 5.1.0 and later reports line numbers for docstring
        # content.
        line_num = 'None:'
        if sphinx.version_info[:3] >= (5, 1, 0):
            line_num = '1:'
    
        # Expected string is too long for one line
        expected = (
            'the_source.py:'
            'docstring of the_source.public_function:'
        ) + line_num + (
            ' (vaule)'
        )
>       assert expected in output_text
E       AssertionError: assert 'the_source.py:docstring of the_source.public_function:1: (vaule)' in 'src/contents.rst:3: (vaule)  Pass a vaule\n'

tests/test_builder.py:306: AssertionError
fatal: not a git repository (or any of the parent directories): .git

INFO     test.filters:filters.py:242 Scanning contributors
WARNING  test.filters:filters.py:249 Called: git log --quiet --no-color --pretty=format:%(trailers:key=Co-Authored-By,separator=%x0A)%x0A%an%x0A%cn
WARNING  test.filters:filters.py:250 Failed to scan contributors: Command '['git', 'log', '--quiet', '--no-color', '--pretty=format:%(trailers:key=Co-Authored-By,separator=%x0A)%x0A%an%x0A%cn']' returned non-zero exit status 128.
```


评测阶段：`candidate`

- Test-body assertions failed; their cause may be code, fixtures or runtime configuration. Readiness is not established.

仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/test.yml:build runs-on='ubuntu-latest'

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 5 次回复未通过检查。本次构建执行了 5 个修复方案。
每轮只请求一次修复回复。无效和重复方案占用轮数，冻结复验沿用剩余额度。

Review the recorded repair/service evidence and rerun the builder in a new output directory.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
