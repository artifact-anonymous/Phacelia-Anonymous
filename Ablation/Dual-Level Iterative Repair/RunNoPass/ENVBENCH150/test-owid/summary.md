# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：未执行；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：系统与项目依赖安装。执行原因：Unable to find installation candidates for streamlit-nightly (1.35.1.dev20240610) during metadata preflight; immutable lock and configured source retained。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

- 状态：`provisioning_failed`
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
[dependency-preflight] Checking selected dependency metadata: 330
[dependency-preflight] evidence: {"status": "unavailable", "selected_count": 330, "selection": {"args": ["--no-interaction", "--with", "dev"], "cwd": "/workspace", "poetry_executable": "/opt/tools/poetry/bin/poetry", "tool": {"python": "/opt/tools/poetry/bin/python", "prefix": "/opt/tools/poetry", "versions": {"poetry": "1.6.1", "poetry-core": "1.7.0"}}, "environment": {"path": "/opt/venv", "python": "/opt/venv/bin/python"}}, "checked_count": 330, "deferred_packages": [], "source_builds": ["antlr4-python3-runtime", "paginate", "petl", "sh", "stringcase", "cdsapi", "mkdocs-exclude", "odfpy", "wikipedia", "world-bank-data"], "failure": {"name": "streamlit-nightly", "version": "1.35.1.dev20240610", "source_type": "index", "source_reference": null, "locked_files": [{"file": "streamlit_nightly-1.35.1.dev20240610-py2.py3-none-any.whl", "hash": "sha256:7e64918f6837da02bc5c71d8986bc8a8f53a8240b3fa854c048110372ae5102e"}, {"file": "streamlit_nightly-1.35.1.dev20240610.tar.gz", "hash": "sha256:1c701d176ce53743f920de1d39028b3b80ecdadd762edba8f9bc6eb41068ddbf"}], "locked_files_total": 2, "repository": "PyPI", "source_url": "https://pypi.org/simple/", "official_availability": {"url": "https://pypi.org/pypi/streamlit-nightly/1.35.1.dev20240610/json", "package": "streamlit-nightly", "version": "1.35.1.dev20240610", "locked_files": [{"file": "streamlit_nightly-1.35.1.dev20240610-py2.py3-none-any.whl", "hash": "sha256:7e64918f6837da02bc5c71d8986bc8a8f53a8240b3fa854c048110372ae5102e"}, {"file": "streamlit_nightly-1.35.1.dev20240610.tar.gz", "hash": "sha256:1c701d176ce53743f920de1d39028b3b80ecdadd762edba8f9bc6eb41068ddbf"}], "scope": "official_release_listing", "direct_artifact_availability": "unchecked", "status": "release_absent", "http_status": 404, "missing_confirmed": true}, "candidates": 0, "raw_candidates": 0, "candidate_records": [], "candidate_records_truncated": false, "rejected_candidates": {}, "reason": "no_index_candidates", "status": "unavailable", "source_build": false}, "receipt_status": "written"}
Unable to find installation candidates for streamlit-nightly (1.35.1.dev20240610) during metadata preflight; immutable lock and configured source retained

```

L2 测试收集：

```text
[dependency-preflight] Checking selected dependency metadata: 330
[dependency-preflight] evidence: {"status": "unavailable", "selected_count": 330, "selection": {"args": ["--no-interaction", "--with", "dev"], "cwd": "/workspace", "poetry_executable": "/opt/tools/poetry/bin/poetry", "tool": {"python": "/opt/tools/poetry/bin/python", "prefix": "/opt/tools/poetry", "versions": {"poetry": "1.6.1", "poetry-core": "1.7.0"}}, "environment": {"path": "/opt/venv", "python": "/opt/venv/bin/python"}}, "checked_count": 330, "deferred_packages": [], "source_builds": ["antlr4-python3-runtime", "paginate", "petl", "sh", "stringcase", "cdsapi", "mkdocs-exclude", "odfpy", "wikipedia", "world-bank-data"], "failure": {"name": "streamlit-nightly", "version": "1.35.1.dev20240610", "source_type": "index", "source_reference": null, "locked_files": [{"file": "streamlit_nightly-1.35.1.dev20240610-py2.py3-none-any.whl", "hash": "sha256:7e64918f6837da02bc5c71d8986bc8a8f53a8240b3fa854c048110372ae5102e"}, {"file": "streamlit_nightly-1.35.1.dev20240610.tar.gz", "hash": "sha256:1c701d176ce53743f920de1d39028b3b80ecdadd762edba8f9bc6eb41068ddbf"}], "locked_files_total": 2, "repository": "PyPI", "source_url": "https://pypi.org/simple/", "official_availability": {"url": "https://pypi.org/pypi/streamlit-nightly/1.35.1.dev20240610/json", "package": "streamlit-nightly", "version": "1.35.1.dev20240610", "locked_files": [{"file": "streamlit_nightly-1.35.1.dev20240610-py2.py3-none-any.whl", "hash": "sha256:7e64918f6837da02bc5c71d8986bc8a8f53a8240b3fa854c048110372ae5102e"}, {"file": "streamlit_nightly-1.35.1.dev20240610.tar.gz", "hash": "sha256:1c701d176ce53743f920de1d39028b3b80ecdadd762edba8f9bc6eb41068ddbf"}], "scope": "official_release_listing", "direct_artifact_availability": "unchecked", "status": "release_absent", "http_status": 404, "missing_confirmed": true}, "candidates": 0, "raw_candidates": 0, "candidate_records": [], "candidate_records_truncated": false, "rejected_candidates": {}, "reason": "no_index_candidates", "status": "unavailable", "source_build": false}, "receipt_status": "written"}
Unable to find installation candidates for streamlit-nightly (1.35.1.dev20240610) during metadata preflight; immutable lock and configured source retained

```

L3 测试执行：

```text
[dependency-preflight] Checking selected dependency metadata: 330
[dependency-preflight] evidence: {"status": "unavailable", "selected_count": 330, "selection": {"args": ["--no-interaction", "--with", "dev"], "cwd": "/workspace", "poetry_executable": "/opt/tools/poetry/bin/poetry", "tool": {"python": "/opt/tools/poetry/bin/python", "prefix": "/opt/tools/poetry", "versions": {"poetry": "1.6.1", "poetry-core": "1.7.0"}}, "environment": {"path": "/opt/venv", "python": "/opt/venv/bin/python"}}, "checked_count": 330, "deferred_packages": [], "source_builds": ["antlr4-python3-runtime", "paginate", "petl", "sh", "stringcase", "cdsapi", "mkdocs-exclude", "odfpy", "wikipedia", "world-bank-data"], "failure": {"name": "streamlit-nightly", "version": "1.35.1.dev20240610", "source_type": "index", "source_reference": null, "locked_files": [{"file": "streamlit_nightly-1.35.1.dev20240610-py2.py3-none-any.whl", "hash": "sha256:7e64918f6837da02bc5c71d8986bc8a8f53a8240b3fa854c048110372ae5102e"}, {"file": "streamlit_nightly-1.35.1.dev20240610.tar.gz", "hash": "sha256:1c701d176ce53743f920de1d39028b3b80ecdadd762edba8f9bc6eb41068ddbf"}], "locked_files_total": 2, "repository": "PyPI", "source_url": "https://pypi.org/simple/", "official_availability": {"url": "https://pypi.org/pypi/streamlit-nightly/1.35.1.dev20240610/json", "package": "streamlit-nightly", "version": "1.35.1.dev20240610", "locked_files": [{"file": "streamlit_nightly-1.35.1.dev20240610-py2.py3-none-any.whl", "hash": "sha256:7e64918f6837da02bc5c71d8986bc8a8f53a8240b3fa854c048110372ae5102e"}, {"file": "streamlit_nightly-1.35.1.dev20240610.tar.gz", "hash": "sha256:1c701d176ce53743f920de1d39028b3b80ecdadd762edba8f9bc6eb41068ddbf"}], "scope": "official_release_listing", "direct_artifact_availability": "unchecked", "status": "release_absent", "http_status": 404, "missing_confirmed": true}, "candidates": 0, "raw_candidates": 0, "candidate_records": [], "candidate_records_truncated": false, "rejected_candidates": {}, "reason": "no_index_candidates", "status": "unavailable", "source_build": false}, "receipt_status": "written"}
Unable to find installation candidates for streamlit-nightly (1.35.1.dev20240610) during metadata preflight; immutable lock and configured source retained

```


评测阶段：`candidate`

- [dependency-preflight] Checking selected dependency metadata: 330
[dependency-preflight] evidence: {"status": "unavailable", "selected_count": 330, "selection": {"args": ["--no-interaction", "--with", "dev"], "cwd": "/workspace", "poetry_executable": "/opt/tools/poetry/bin/poetry", "tool": {"python": "/opt/tools/poetry/bin/python", "prefix": "/opt/tools/poetry", "versions": {"poetry": "1.6.1", "poetry-core": "1.7.0"}}, "environment": {"path": "/opt/venv", "python": "/opt/venv/bin/python"}}, "checked_count": 330, "deferred_packages": [], "source_builds": ["antlr4-python3-runtime", "paginate", "petl", "sh", "stringcase", "cdsapi", "mkdocs-exclude", "odfpy", "wikipedia", "world-bank-data"], "failure": {"name": "streamlit-nightly", "version": "1.35.1.dev20240610", "source_type": "index", "source_reference": null, "locked_files": [{"file": "streamlit_nightly-1.35.1.dev20240610-py2.py3-none-any.whl", "hash": "sha256:7e64918f6837da02bc5c71d8986bc8a8f53a8240b3fa854c048110372ae5102e"}, {"file": "streamlit_nightly-1.35.1.dev20240610.tar.gz", "hash": "sha256:1c701d176ce53743f920de1d39028b3b80ecdadd762edba8f9bc6eb41068ddbf"}], "locked_files_total": 2, "repository": "PyPI", "source_url": "https://pypi.org/simple/", "official_availability": {"url": "https://pypi.org/pypi/streamlit-nightly/1.35.1.dev20240610/json", "package": "streamlit-nightly", "version": "1.35.1.dev20240610", "locked_files": [{"file": "streamlit_nightly-1.35.1.dev20240610-py2.py3-none-any.whl", "hash": "sha256:7e64918f6837da02bc5c71d8986bc8a8f53a8240b3fa854c048110372ae5102e"}, {"file": "streamlit_nightly-1.35.1.dev20240610.tar.gz", "hash": "sha256:1c701d176ce53743f920de1d39028b3b80ecdadd762edba8f9bc6eb41068ddbf"}], "scope": "official_release_listing", "direct_artifact_availability": "unchecked", "status": "release_absent", "http_status": 404, "missing_confirmed": true}, "candidates": 0, "raw_candidates": 0, "candidate_records": [], "candidate_records_truncated": false, "rejected_candidates": {}, "reason": "no_index_candidates", "status": "unavailable", "source_build": false}, "receipt_status": "written"}
Unable to find installation candidates for streamlit-nightly (1.35.1.dev20240610) during metadata preflight; immutable lock and configured source retained


仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`default_amd64`；No explicit target architecture requirement; default=linux/amd64; host architecture=arm64.

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 9 次回复未通过检查。本次构建执行了 1 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
