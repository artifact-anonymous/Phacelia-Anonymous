# 运行结果

独立验收未通过。L1 导入检查：通过；L2 测试收集：通过；L3 测试执行：失败。仅按选定的 CI 作业验收，全仓测试覆盖未确认。执行原因：requests.exceptions.ChunkedEncodingError: Response ended prematurely。

- 状态：`completed_with_findings`
- 环境：`unknown`
- 测试：`failed`
- 独立验收通过：`false`

| 层级 | 状态 | 计数 |
|---|---|---|
| L1 导入检查 | 通过 (passed) | scanned_files=36, explicit_total=0, explicit_passed=0 |
| L2 测试收集 | 通过 (passed) | collected=145, passed=0, failed=0, errors=0, skipped=0, xfailed=0, xpassed=0 |
| L3 测试执行 | 失败 (failed) | collected=145, passed=142, failed=1, errors=0, skipped=2, xfailed=0, xpassed=0 |

## 分层原因

L3 测试执行：

```text
requests.exceptions.ChunkedEncodingError: Response ended prematurely
ield from self.read_chunked(amt, decode_content=decode_content)
/opt/venv/lib/python3.11/site-packages/urllib3/response.py:1430: in read_chunked
    self._update_chunk_length()
/opt/venv/lib/python3.11/site-packages/urllib3/response.py:1354: in _update_chunk_length
    raise ProtocolError("Response ended prematurely") from None
E   urllib3.exceptions.ProtocolError: Response ended prematurely

During handling of the above exception, another exception occurred:
tests/test_011_bro.py:35: in test_gld_no_monitoringnet
    bro.get_bro_groundwater(bro_id, tube_nr=None, only_metadata=False)
hydropandas/io/bro.py:254: in get_bro_groundwater
    df, meta = measurements_from_gld(bro_id, crs=pyproj.CRS(crs), **kwargs)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
hydropandas/io/bro.py:419: in measurements_from_gld
    req = s.get(url.format(bro_id=bro_id), params=params)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/opt/venv/lib/python3.11/site-packages/requests/sessions.py:671: in get
    return self.request("GET", url, params=params, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/opt/venv/lib/python3.11/site-packages/requests/sessions.py:651: in request
    resp = self.send(prep, **send_kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/opt/venv/lib/python3.11/site-packages/requests/sessions.py:827: in send
    r.content
/opt/venv/lib/python3.11/site-packages/requests/models.py:1042: in content
    self._content = b"".join(self.iter_content(CONTENT_CHUNK_SIZE)) or b""
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/opt/venv/lib/python3.11/site-packages/requests/models.py:939: in generate
    raise ChunkedEncodingError(e)
E   requests.exceptions.ChunkedEncodingError: Response ended prematurely
```


评测阶段：`independent_replay`

- Failures require further diagnosis; they do not establish that the environment is ready.

双层修复消融已开启。已用 0/10 轮，其中 0 次回复未通过检查。本次构建执行了 0 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 evaluation/logs/validation.json。
