# 运行结果

候选阶段未完成或存在问题，尚未独立验收。L1 导入检查：未执行；L2 测试收集：未执行；L3 测试执行：未执行。阻塞阶段：系统与项目依赖安装。执行原因：(6.11.0)。未进入第二阶段：Vanilla repair budget exhausted after 10 replies.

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
(6.11.0)
  - Installing markupsafe (2.1.5)
  - Installing mdurl (0.1.2)
  - Installing referencing (0.35.1)
  - Installing six (1.16.0)
  - Installing text-unidecode (1.3)
  - Installing babel (2.16.0)
  - Installing certifi (2024.8.30)
  - Installing charset-normalizer (3.3.2)
  - Installing click (8.1.7)
  - Installing greenlet (3.1.1)
  - Installing idna (3.10)
  - Installing importlib-resources (6.4.5)
  - Installing isodate (0.6.1)
  - Installing itsdangerous (2.2.0)
  - Installing jinja2 (3.1.4)
  - Installing jsonschema-specifications (2023.12.1)
  - Installing leather (0.4.0)
  - Installing markdown-it-py (3.0.0)
  - Installing msgpack (1.1.0)
  - Installing opentelemetry-api (1.27.0)
  - Installing ordered-set (4.1.0)
  - Installing packaging (24.1)
  - Installing parsedatetime (2.6)
  - Installing protobuf (4.25.5)
  - Installing pygments (2.18.0)
  - Installing python-slugify (8.0.4)
  - Installing pytimeparse (1.1.8)
  - Installing typing-extensions (4.12.2)
  - Installing urllib3 (1.26.20)
  - Installing werkzeug (2.2.3)
  - Installing agate (1.9.1)
  - Installing annotated-types (0.7.0)
  - Installing colorama (0.4.6)
  - Installing deepdiff (7.0.1)
  - Installing dnspython (2.6.1)
  - Installing flask (2.2.5)
  - Installing frozenlist (1.4.1)
  - Installing jsonschema (4.23.0)
  - Installing limits (3.13.0)
  - Installing marshmallow (3.22.0)
  - Installing mashumaro (3.13.1)
  - Installing multidict (6.1.0)
  - Installing opentelemetry-proto (1.27.0)
  - Installing opentelemetry-semantic-conventions (0.48b0)
  - Installing pathspec (0.12.1)
  - Installing pycparser (2.22)
  - Installing pydantic-core (2.23.4)
  - Installing pyjwt (2.9.0)
  - Installing python-dateutil (2.9.0.post0)
  - Installing pytz (2024.2)
  - Installing pyyaml (6.0.2)
  - Installing requests (2.32.3)
  - Installing rich (13.9.1)
  - Installing sqlalchemy (1.4.54)
  - Installing wtforms (3.1.2)
  - Installing aiohappyeyeballs (2.4.3)
  - Installing aiosignal (1.3.1)
  - Installing apispec (6.6.1)
  - Installing cffi (1.17.1)
  - Installing dbt-common (1.10.0)
  - Installing email-validator (2.2.0)
  - Installing flask-babel (2.0.0)
  - Installing flask-jwt-extended (4.6.0)
  - Installing flask-limiter (3.8.0)
  - Installing flask-login (0.6.3)
  - Installing flask-sqlalchemy (2.5.1)
  - Installing flask-wtf (1.2.1)
  - Installing googleapis-common-protos (1.65.0)
  - Installing grpcio (1.66.2)
  - Installing h11 (0.14.0)
  - Installing marshmallow-sqlalchemy (0.28.2)
  - Installing more-itertools (10.5.0)
  - Installing mypy-extensions (1.0.0)
  - Installing opentelemetry-exporter-otlp-proto-common (1.27.0)
  - Installing opentelemetry-sdk (1.27.0)
  - Installing prison (0.2.1)
  - Installing pyasn1 (0.6.1)
  - Installing pydantic (2.9.2)
  - Installing sniffio (1.3.1)
  - Installing sqlalchemy-utils (0.41.2)
  - Installing sqlparse (0.5.1)
  - Installing yarl (1.13.1)
  - Installing aiohttp (3.10.8)
  - Installing anyio (4.6.0)
  - Installing apache-airflow-providers-common-sql (1.17.1)
  - Installing asgiref (3.8.1)
  - Installing backports-tarfile (1.2.0)
  - Installing cachelib (0.9.0)
  - Installing cachetools (5.3.3)
  - Installing clickclick (20.10.2)
  - Installing cryptography (43.0.1)
  - Installing daff (1.3.46)
  - Installing dbt-adapters (1.7.0)
  - Installing dbt-extractor (0.5.1)
  - Installing dbt-semantic-interfaces (0.5.1)
  - Installing docutils (0.21.2)
  - Installing et-xmlfile (1.1.0)
  - Installing flask-appbuilder (4.5.0)
  - Installing fsspec (2024.9.0)
  - Installing google-re2 (1.1.20240702)
  - Installing graphql-core (3.2.4)
  - Installing httpcore (1.0.5)
  - Installing inflection (0.5.1)
  - Installing jeepney (0.8.0)
  - Installing jmespath (1.0.1)
  - Installing lockfile (0.12.2)
  - Installing logbook (1.5.3)
  - Installing mako (1.3.5)
  - Installing minimal-snowplow-tracker (0.0.2)
/tmp/tmpu7pjg2en/.venv/lib/python3.11/site-packages/setuptools/dist.py:765: BuildBackendWarning: License classifiers are deprecated.
!!

        ********************************************************************************
        Please consider removing the following classifiers in favor of a SPDX license expression:

        License :: OSI Approved :: MIT License

        See https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license for details.
        ********************************************************************************

!!
  self._finalize_license_expression()
/tmp/tmpu7pjg2en/.venv/lib/python3.11/site-packages/setuptools/command/sdist.py:126: BuildBackendWarning: `build_py` command does not inherit from setuptools' `build_py`.
!!

        ********************************************************************************
        Custom 'build_py' does not implement 'get_data_files_without_manifest'.
        Please extend command classes from setuptools instead of distutils.

        See https://peps.python.org/pep-0632/ for details.
        ********************************************************************************

!!
  self._add_data_files(self._safe_data_files(build_py))
/tmp/tmpu7pjg2en/.venv/lib/python3.11/site-packages/setuptools/dist.py:765: BuildBackendWarning: License classifiers are deprecated.
!!

        ********************************************************************************
        Please consider removing the following classifiers in favor of a SPDX license expression:

        License :: OSI Approved :: MIT License

        See https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license for details.
        ********************************************************************************

!!
  self._finalize_license_expression()
/tmp/tmpu7pjg2en/.venv/lib/python3.11/site-packages/setuptools/command/sdist.py:126: BuildBackendWarning: `build_py` command does not inherit from setuptools' `build_py`.
!!

        ********************************************************************************
        Custom 'build_py' does not implement 'get_data_files_without_manifest'.
        Please extend command classes from setuptools instead of distutils.

        See https://peps.python.org/pep-0632/ for details.
        ********************************************************************************

!!
  self._add_data_files(self._safe_data_files(build_py))
  - Installing networkx (3.3)
  - Installing numpy (1.26.4)
<string>:64: BuildBackendWarning: The test command is disabled and references to it are deprecated.
!!

        ********************************************************************************
        Please remove any references to `setuptools.command.test` in all supported versions of the affected package.

        This deprecation is overdue, please update your project and remove deprecated
        calls to avoid build errors in the future.
        ********************************************************************************

!!
/tmp/tmpv3c1h220/.venv/lib/python3.11/site-packages/setuptools/_distutils/dist.py:318: BuildBackendWarning: Unknown distribution option: 'tests_require'
  warnings.warn(msg)
/tmp/tmpbatkmgnf/.venv/lib/python3.11/site-packages/setuptools/dist.py:765: BuildBackendWarning: License classifiers are deprecated.
!!

        ********************************************************************************
        Please consider removing the following classifiers in favor of a SPDX license expression:

        License :: OSI Approved :: Apache Software License

        See https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license for details.
        ********************************************************************************

!!
  self._finalize_license_expression()
<string>:64: BuildBackendWarning: The test command is disabled and references to it are deprecated.
!!

        ********************************************************************************
        Please remove any references to `setuptools.command.test` in all supported versions of the affected package.

        This deprecation is overdue, please update your project and remove deprecated
        calls to avoid build errors in the future.
        ********************************************************************************

!!
/tmp/tmpv3c1h220/.venv/lib/python3.11/site-packages/setuptools/_distutils/dist.py:318: BuildBackendWarning: Unknown distribution option: 'tests_require'
  warnings.warn(msg)
/tmp/tmpv3c1h220/.venv/lib/python3.11/site-packages/setuptools/_distutils/dist.py:318: BuildBackendWarning: Unknown distribution option: 'tests_require'
  warnings.warn(msg)
  - Installing oauthlib (3.2.2)
/tmp/tmpbatkmgnf/.venv/lib/python3.11/site-packages/setuptools/dist.py:765: BuildBackendWarning: License classifiers are deprecated.
!!

        ********************************************************************************
        Please consider removing the following classifiers in favor of a SPDX license expression:

        License :: OSI Approved :: Apache Software License

        See https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license for details.
        ********************************************************************************

!!
  self._finalize_license_expression()
  - Installing opentelemetry-exporter-otlp-proto-grpc (1.27.0)
  - Installing opentelemetry-exporter-otlp-proto-http (1.27.0)
  - Installing pyasn1-modules (0.4.1)
  - Installing requests-toolbelt (1.0.0)
  - Installing rsa (4.9)
  - Downgrading setuptools (79.0.1 -> 75.1.0)
  - Installing typing-inspect (0.9.0)
  - Installing tzdata (2024.2)
  - Installing uc-micro-py (1.0.3)
  - Installing wirerope (0.4.7)

  ChefBuildError

  Backend subprocess exited when trying to invoke get_requires_for_build_wheel
  
  Traceback (most recent call last):
    File "/root/.local/venv/lib/python3.11/site-packages/pyproject_hooks/_in_process/_in_process.py", line 406, in <module>
      main()
    File "/root/.local/venv/lib/python3.11/site-packages/pyproject_hooks/_in_process/_in_process.py", line 381, in main
      json_out["return_val"] = hook(**hook_input["kwargs"])
                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    File "/root/.local/venv/lib/python3.11/site-packages/pyproject_hooks/_in_process/_in_process.py", line 149, in get_requires_for_build_wheel
      return hook(config_settings)
             ^^^^^^^^^^^^^^^^^^^^^
    File "/tmp/tmpf38zob99/.venv/lib/python3.11/site-packages/setuptools/build_meta.py", line 333, in get_requires_for_build_wheel
      return self._get_build_requires(config_settings, requirements=[])
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    File "/tmp/tmpf38zob99/.venv/lib/python3.11/site-packages/setuptools/build_meta.py", line 301, in _get_build_requires
      self.run_setup()
    File "/tmp/tmpf38zob99/.venv/lib/python3.11/site-packages/setuptools/build_meta.py", line 520, in run_setup
      super().run_setup(setup_script=setup_script)
    File "/tmp/tmpf38zob99/.venv/lib/python3.11/site-packages/setuptools/build_meta.py", line 317, in run_setup
      exec(code, locals())  # noqa: S102 # exec is intentional here
      ^^^^^^^^^^^^^^^^^^^^
    File "<string>", line 2, in <module>
  ModuleNotFoundError: No module named 'pkg_resources'
  

  at ~/.local/venv/lib/python3.11/site-packages/poetry/installation/chef.py:164 in _prepare
      160│ 
      161│                 error = ChefBuildError("\n\n".join(message_parts))
      162│ 
      163│             if error is not None:
    → 164│                 raise error from None
      165│ 
      166│             return path
      167│ 
      168│     def _prepare_sdist(self, archive: Path, destination: Path | None = None) -> Path:

Note: This error originates from the build backend, and is likely not a problem with poetry but with wirerope (0.4.7) not supporting PEP 517 builds. You can verify this by running 'pip wheel --no-cache-dir --use-pep517 "wirerope (==0.4.7)"'.


```

L2 测试收集：

```text
(6.11.0)
  - Installing markupsafe (2.1.5)
  - Installing mdurl (0.1.2)
  - Installing referencing (0.35.1)
  - Installing six (1.16.0)
  - Installing text-unidecode (1.3)
  - Installing babel (2.16.0)
  - Installing certifi (2024.8.30)
  - Installing charset-normalizer (3.3.2)
  - Installing click (8.1.7)
  - Installing greenlet (3.1.1)
  - Installing idna (3.10)
  - Installing importlib-resources (6.4.5)
  - Installing isodate (0.6.1)
  - Installing itsdangerous (2.2.0)
  - Installing jinja2 (3.1.4)
  - Installing jsonschema-specifications (2023.12.1)
  - Installing leather (0.4.0)
  - Installing markdown-it-py (3.0.0)
  - Installing msgpack (1.1.0)
  - Installing opentelemetry-api (1.27.0)
  - Installing ordered-set (4.1.0)
  - Installing packaging (24.1)
  - Installing parsedatetime (2.6)
  - Installing protobuf (4.25.5)
  - Installing pygments (2.18.0)
  - Installing python-slugify (8.0.4)
  - Installing pytimeparse (1.1.8)
  - Installing typing-extensions (4.12.2)
  - Installing urllib3 (1.26.20)
  - Installing werkzeug (2.2.3)
  - Installing agate (1.9.1)
  - Installing annotated-types (0.7.0)
  - Installing colorama (0.4.6)
  - Installing deepdiff (7.0.1)
  - Installing dnspython (2.6.1)
  - Installing flask (2.2.5)
  - Installing frozenlist (1.4.1)
  - Installing jsonschema (4.23.0)
  - Installing limits (3.13.0)
  - Installing marshmallow (3.22.0)
  - Installing mashumaro (3.13.1)
  - Installing multidict (6.1.0)
  - Installing opentelemetry-proto (1.27.0)
  - Installing opentelemetry-semantic-conventions (0.48b0)
  - Installing pathspec (0.12.1)
  - Installing pycparser (2.22)
  - Installing pydantic-core (2.23.4)
  - Installing pyjwt (2.9.0)
  - Installing python-dateutil (2.9.0.post0)
  - Installing pytz (2024.2)
  - Installing pyyaml (6.0.2)
  - Installing requests (2.32.3)
  - Installing rich (13.9.1)
  - Installing sqlalchemy (1.4.54)
  - Installing wtforms (3.1.2)
  - Installing aiohappyeyeballs (2.4.3)
  - Installing aiosignal (1.3.1)
  - Installing apispec (6.6.1)
  - Installing cffi (1.17.1)
  - Installing dbt-common (1.10.0)
  - Installing email-validator (2.2.0)
  - Installing flask-babel (2.0.0)
  - Installing flask-jwt-extended (4.6.0)
  - Installing flask-limiter (3.8.0)
  - Installing flask-login (0.6.3)
  - Installing flask-sqlalchemy (2.5.1)
  - Installing flask-wtf (1.2.1)
  - Installing googleapis-common-protos (1.65.0)
  - Installing grpcio (1.66.2)
  - Installing h11 (0.14.0)
  - Installing marshmallow-sqlalchemy (0.28.2)
  - Installing more-itertools (10.5.0)
  - Installing mypy-extensions (1.0.0)
  - Installing opentelemetry-exporter-otlp-proto-common (1.27.0)
  - Installing opentelemetry-sdk (1.27.0)
  - Installing prison (0.2.1)
  - Installing pyasn1 (0.6.1)
  - Installing pydantic (2.9.2)
  - Installing sniffio (1.3.1)
  - Installing sqlalchemy-utils (0.41.2)
  - Installing sqlparse (0.5.1)
  - Installing yarl (1.13.1)
  - Installing aiohttp (3.10.8)
  - Installing anyio (4.6.0)
  - Installing apache-airflow-providers-common-sql (1.17.1)
  - Installing asgiref (3.8.1)
  - Installing backports-tarfile (1.2.0)
  - Installing cachelib (0.9.0)
  - Installing cachetools (5.3.3)
  - Installing clickclick (20.10.2)
  - Installing cryptography (43.0.1)
  - Installing daff (1.3.46)
  - Installing dbt-adapters (1.7.0)
  - Installing dbt-extractor (0.5.1)
  - Installing dbt-semantic-interfaces (0.5.1)
  - Installing docutils (0.21.2)
  - Installing et-xmlfile (1.1.0)
  - Installing flask-appbuilder (4.5.0)
  - Installing fsspec (2024.9.0)
  - Installing google-re2 (1.1.20240702)
  - Installing graphql-core (3.2.4)
  - Installing httpcore (1.0.5)
  - Installing inflection (0.5.1)
  - Installing jeepney (0.8.0)
  - Installing jmespath (1.0.1)
  - Installing lockfile (0.12.2)
  - Installing logbook (1.5.3)
  - Installing mako (1.3.5)
  - Installing minimal-snowplow-tracker (0.0.2)
/tmp/tmpu7pjg2en/.venv/lib/python3.11/site-packages/setuptools/dist.py:765: BuildBackendWarning: License classifiers are deprecated.
!!

        ********************************************************************************
        Please consider removing the following classifiers in favor of a SPDX license expression:

        License :: OSI Approved :: MIT License

        See https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license for details.
        ********************************************************************************

!!
  self._finalize_license_expression()
/tmp/tmpu7pjg2en/.venv/lib/python3.11/site-packages/setuptools/command/sdist.py:126: BuildBackendWarning: `build_py` command does not inherit from setuptools' `build_py`.
!!

        ********************************************************************************
        Custom 'build_py' does not implement 'get_data_files_without_manifest'.
        Please extend command classes from setuptools instead of distutils.

        See https://peps.python.org/pep-0632/ for details.
        ********************************************************************************

!!
  self._add_data_files(self._safe_data_files(build_py))
/tmp/tmpu7pjg2en/.venv/lib/python3.11/site-packages/setuptools/dist.py:765: BuildBackendWarning: License classifiers are deprecated.
!!

        ********************************************************************************
        Please consider removing the following classifiers in favor of a SPDX license expression:

        License :: OSI Approved :: MIT License

        See https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license for details.
        ********************************************************************************

!!
  self._finalize_license_expression()
/tmp/tmpu7pjg2en/.venv/lib/python3.11/site-packages/setuptools/command/sdist.py:126: BuildBackendWarning: `build_py` command does not inherit from setuptools' `build_py`.
!!

        ********************************************************************************
        Custom 'build_py' does not implement 'get_data_files_without_manifest'.
        Please extend command classes from setuptools instead of distutils.

        See https://peps.python.org/pep-0632/ for details.
        ********************************************************************************

!!
  self._add_data_files(self._safe_data_files(build_py))
  - Installing networkx (3.3)
  - Installing numpy (1.26.4)
<string>:64: BuildBackendWarning: The test command is disabled and references to it are deprecated.
!!

        ********************************************************************************
        Please remove any references to `setuptools.command.test` in all supported versions of the affected package.

        This deprecation is overdue, please update your project and remove deprecated
        calls to avoid build errors in the future.
        ********************************************************************************

!!
/tmp/tmpv3c1h220/.venv/lib/python3.11/site-packages/setuptools/_distutils/dist.py:318: BuildBackendWarning: Unknown distribution option: 'tests_require'
  warnings.warn(msg)
/tmp/tmpbatkmgnf/.venv/lib/python3.11/site-packages/setuptools/dist.py:765: BuildBackendWarning: License classifiers are deprecated.
!!

        ********************************************************************************
        Please consider removing the following classifiers in favor of a SPDX license expression:

        License :: OSI Approved :: Apache Software License

        See https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license for details.
        ********************************************************************************

!!
  self._finalize_license_expression()
<string>:64: BuildBackendWarning: The test command is disabled and references to it are deprecated.
!!

        ********************************************************************************
        Please remove any references to `setuptools.command.test` in all supported versions of the affected package.

        This deprecation is overdue, please update your project and remove deprecated
        calls to avoid build errors in the future.
        ********************************************************************************

!!
/tmp/tmpv3c1h220/.venv/lib/python3.11/site-packages/setuptools/_distutils/dist.py:318: BuildBackendWarning: Unknown distribution option: 'tests_require'
  warnings.warn(msg)
/tmp/tmpv3c1h220/.venv/lib/python3.11/site-packages/setuptools/_distutils/dist.py:318: BuildBackendWarning: Unknown distribution option: 'tests_require'
  warnings.warn(msg)
  - Installing oauthlib (3.2.2)
/tmp/tmpbatkmgnf/.venv/lib/python3.11/site-packages/setuptools/dist.py:765: BuildBackendWarning: License classifiers are deprecated.
!!

        ********************************************************************************
        Please consider removing the following classifiers in favor of a SPDX license expression:

        License :: OSI Approved :: Apache Software License

        See https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license for details.
        ********************************************************************************

!!
  self._finalize_license_expression()
  - Installing opentelemetry-exporter-otlp-proto-grpc (1.27.0)
  - Installing opentelemetry-exporter-otlp-proto-http (1.27.0)
  - Installing pyasn1-modules (0.4.1)
  - Installing requests-toolbelt (1.0.0)
  - Installing rsa (4.9)
  - Downgrading setuptools (79.0.1 -> 75.1.0)
  - Installing typing-inspect (0.9.0)
  - Installing tzdata (2024.2)
  - Installing uc-micro-py (1.0.3)
  - Installing wirerope (0.4.7)

  ChefBuildError

  Backend subprocess exited when trying to invoke get_requires_for_build_wheel
  
  Traceback (most recent call last):
    File "/root/.local/venv/lib/python3.11/site-packages/pyproject_hooks/_in_process/_in_process.py", line 406, in <module>
      main()
    File "/root/.local/venv/lib/python3.11/site-packages/pyproject_hooks/_in_process/_in_process.py", line 381, in main
      json_out["return_val"] = hook(**hook_input["kwargs"])
                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    File "/root/.local/venv/lib/python3.11/site-packages/pyproject_hooks/_in_process/_in_process.py", line 149, in get_requires_for_build_wheel
      return hook(config_settings)
             ^^^^^^^^^^^^^^^^^^^^^
    File "/tmp/tmpf38zob99/.venv/lib/python3.11/site-packages/setuptools/build_meta.py", line 333, in get_requires_for_build_wheel
      return self._get_build_requires(config_settings, requirements=[])
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    File "/tmp/tmpf38zob99/.venv/lib/python3.11/site-packages/setuptools/build_meta.py", line 301, in _get_build_requires
      self.run_setup()
    File "/tmp/tmpf38zob99/.venv/lib/python3.11/site-packages/setuptools/build_meta.py", line 520, in run_setup
      super().run_setup(setup_script=setup_script)
    File "/tmp/tmpf38zob99/.venv/lib/python3.11/site-packages/setuptools/build_meta.py", line 317, in run_setup
      exec(code, locals())  # noqa: S102 # exec is intentional here
      ^^^^^^^^^^^^^^^^^^^^
    File "<string>", line 2, in <module>
  ModuleNotFoundError: No module named 'pkg_resources'
  

  at ~/.local/venv/lib/python3.11/site-packages/poetry/installation/chef.py:164 in _prepare
      160│ 
      161│                 error = ChefBuildError("\n\n".join(message_parts))
      162│ 
      163│             if error is not None:
    → 164│                 raise error from None
      165│ 
      166│             return path
      167│ 
      168│     def _prepare_sdist(self, archive: Path, destination: Path | None = None) -> Path:

Note: This error originates from the build backend, and is likely not a problem with poetry but with wirerope (0.4.7) not supporting PEP 517 builds. You can verify this by running 'pip wheel --no-cache-dir --use-pep517 "wirerope (==0.4.7)"'.


```

L3 测试执行：

```text
(6.11.0)
  - Installing markupsafe (2.1.5)
  - Installing mdurl (0.1.2)
  - Installing referencing (0.35.1)
  - Installing six (1.16.0)
  - Installing text-unidecode (1.3)
  - Installing babel (2.16.0)
  - Installing certifi (2024.8.30)
  - Installing charset-normalizer (3.3.2)
  - Installing click (8.1.7)
  - Installing greenlet (3.1.1)
  - Installing idna (3.10)
  - Installing importlib-resources (6.4.5)
  - Installing isodate (0.6.1)
  - Installing itsdangerous (2.2.0)
  - Installing jinja2 (3.1.4)
  - Installing jsonschema-specifications (2023.12.1)
  - Installing leather (0.4.0)
  - Installing markdown-it-py (3.0.0)
  - Installing msgpack (1.1.0)
  - Installing opentelemetry-api (1.27.0)
  - Installing ordered-set (4.1.0)
  - Installing packaging (24.1)
  - Installing parsedatetime (2.6)
  - Installing protobuf (4.25.5)
  - Installing pygments (2.18.0)
  - Installing python-slugify (8.0.4)
  - Installing pytimeparse (1.1.8)
  - Installing typing-extensions (4.12.2)
  - Installing urllib3 (1.26.20)
  - Installing werkzeug (2.2.3)
  - Installing agate (1.9.1)
  - Installing annotated-types (0.7.0)
  - Installing colorama (0.4.6)
  - Installing deepdiff (7.0.1)
  - Installing dnspython (2.6.1)
  - Installing flask (2.2.5)
  - Installing frozenlist (1.4.1)
  - Installing jsonschema (4.23.0)
  - Installing limits (3.13.0)
  - Installing marshmallow (3.22.0)
  - Installing mashumaro (3.13.1)
  - Installing multidict (6.1.0)
  - Installing opentelemetry-proto (1.27.0)
  - Installing opentelemetry-semantic-conventions (0.48b0)
  - Installing pathspec (0.12.1)
  - Installing pycparser (2.22)
  - Installing pydantic-core (2.23.4)
  - Installing pyjwt (2.9.0)
  - Installing python-dateutil (2.9.0.post0)
  - Installing pytz (2024.2)
  - Installing pyyaml (6.0.2)
  - Installing requests (2.32.3)
  - Installing rich (13.9.1)
  - Installing sqlalchemy (1.4.54)
  - Installing wtforms (3.1.2)
  - Installing aiohappyeyeballs (2.4.3)
  - Installing aiosignal (1.3.1)
  - Installing apispec (6.6.1)
  - Installing cffi (1.17.1)
  - Installing dbt-common (1.10.0)
  - Installing email-validator (2.2.0)
  - Installing flask-babel (2.0.0)
  - Installing flask-jwt-extended (4.6.0)
  - Installing flask-limiter (3.8.0)
  - Installing flask-login (0.6.3)
  - Installing flask-sqlalchemy (2.5.1)
  - Installing flask-wtf (1.2.1)
  - Installing googleapis-common-protos (1.65.0)
  - Installing grpcio (1.66.2)
  - Installing h11 (0.14.0)
  - Installing marshmallow-sqlalchemy (0.28.2)
  - Installing more-itertools (10.5.0)
  - Installing mypy-extensions (1.0.0)
  - Installing opentelemetry-exporter-otlp-proto-common (1.27.0)
  - Installing opentelemetry-sdk (1.27.0)
  - Installing prison (0.2.1)
  - Installing pyasn1 (0.6.1)
  - Installing pydantic (2.9.2)
  - Installing sniffio (1.3.1)
  - Installing sqlalchemy-utils (0.41.2)
  - Installing sqlparse (0.5.1)
  - Installing yarl (1.13.1)
  - Installing aiohttp (3.10.8)
  - Installing anyio (4.6.0)
  - Installing apache-airflow-providers-common-sql (1.17.1)
  - Installing asgiref (3.8.1)
  - Installing backports-tarfile (1.2.0)
  - Installing cachelib (0.9.0)
  - Installing cachetools (5.3.3)
  - Installing clickclick (20.10.2)
  - Installing cryptography (43.0.1)
  - Installing daff (1.3.46)
  - Installing dbt-adapters (1.7.0)
  - Installing dbt-extractor (0.5.1)
  - Installing dbt-semantic-interfaces (0.5.1)
  - Installing docutils (0.21.2)
  - Installing et-xmlfile (1.1.0)
  - Installing flask-appbuilder (4.5.0)
  - Installing fsspec (2024.9.0)
  - Installing google-re2 (1.1.20240702)
  - Installing graphql-core (3.2.4)
  - Installing httpcore (1.0.5)
  - Installing inflection (0.5.1)
  - Installing jeepney (0.8.0)
  - Installing jmespath (1.0.1)
  - Installing lockfile (0.12.2)
  - Installing logbook (1.5.3)
  - Installing mako (1.3.5)
  - Installing minimal-snowplow-tracker (0.0.2)
/tmp/tmpu7pjg2en/.venv/lib/python3.11/site-packages/setuptools/dist.py:765: BuildBackendWarning: License classifiers are deprecated.
!!

        ********************************************************************************
        Please consider removing the following classifiers in favor of a SPDX license expression:

        License :: OSI Approved :: MIT License

        See https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license for details.
        ********************************************************************************

!!
  self._finalize_license_expression()
/tmp/tmpu7pjg2en/.venv/lib/python3.11/site-packages/setuptools/command/sdist.py:126: BuildBackendWarning: `build_py` command does not inherit from setuptools' `build_py`.
!!

        ********************************************************************************
        Custom 'build_py' does not implement 'get_data_files_without_manifest'.
        Please extend command classes from setuptools instead of distutils.

        See https://peps.python.org/pep-0632/ for details.
        ********************************************************************************

!!
  self._add_data_files(self._safe_data_files(build_py))
/tmp/tmpu7pjg2en/.venv/lib/python3.11/site-packages/setuptools/dist.py:765: BuildBackendWarning: License classifiers are deprecated.
!!

        ********************************************************************************
        Please consider removing the following classifiers in favor of a SPDX license expression:

        License :: OSI Approved :: MIT License

        See https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license for details.
        ********************************************************************************

!!
  self._finalize_license_expression()
/tmp/tmpu7pjg2en/.venv/lib/python3.11/site-packages/setuptools/command/sdist.py:126: BuildBackendWarning: `build_py` command does not inherit from setuptools' `build_py`.
!!

        ********************************************************************************
        Custom 'build_py' does not implement 'get_data_files_without_manifest'.
        Please extend command classes from setuptools instead of distutils.

        See https://peps.python.org/pep-0632/ for details.
        ********************************************************************************

!!
  self._add_data_files(self._safe_data_files(build_py))
  - Installing networkx (3.3)
  - Installing numpy (1.26.4)
<string>:64: BuildBackendWarning: The test command is disabled and references to it are deprecated.
!!

        ********************************************************************************
        Please remove any references to `setuptools.command.test` in all supported versions of the affected package.

        This deprecation is overdue, please update your project and remove deprecated
        calls to avoid build errors in the future.
        ********************************************************************************

!!
/tmp/tmpv3c1h220/.venv/lib/python3.11/site-packages/setuptools/_distutils/dist.py:318: BuildBackendWarning: Unknown distribution option: 'tests_require'
  warnings.warn(msg)
/tmp/tmpbatkmgnf/.venv/lib/python3.11/site-packages/setuptools/dist.py:765: BuildBackendWarning: License classifiers are deprecated.
!!

        ********************************************************************************
        Please consider removing the following classifiers in favor of a SPDX license expression:

        License :: OSI Approved :: Apache Software License

        See https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license for details.
        ********************************************************************************

!!
  self._finalize_license_expression()
<string>:64: BuildBackendWarning: The test command is disabled and references to it are deprecated.
!!

        ********************************************************************************
        Please remove any references to `setuptools.command.test` in all supported versions of the affected package.

        This deprecation is overdue, please update your project and remove deprecated
        calls to avoid build errors in the future.
        ********************************************************************************

!!
/tmp/tmpv3c1h220/.venv/lib/python3.11/site-packages/setuptools/_distutils/dist.py:318: BuildBackendWarning: Unknown distribution option: 'tests_require'
  warnings.warn(msg)
/tmp/tmpv3c1h220/.venv/lib/python3.11/site-packages/setuptools/_distutils/dist.py:318: BuildBackendWarning: Unknown distribution option: 'tests_require'
  warnings.warn(msg)
  - Installing oauthlib (3.2.2)
/tmp/tmpbatkmgnf/.venv/lib/python3.11/site-packages/setuptools/dist.py:765: BuildBackendWarning: License classifiers are deprecated.
!!

        ********************************************************************************
        Please consider removing the following classifiers in favor of a SPDX license expression:

        License :: OSI Approved :: Apache Software License

        See https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license for details.
        ********************************************************************************

!!
  self._finalize_license_expression()
  - Installing opentelemetry-exporter-otlp-proto-grpc (1.27.0)
  - Installing opentelemetry-exporter-otlp-proto-http (1.27.0)
  - Installing pyasn1-modules (0.4.1)
  - Installing requests-toolbelt (1.0.0)
  - Installing rsa (4.9)
  - Downgrading setuptools (79.0.1 -> 75.1.0)
  - Installing typing-inspect (0.9.0)
  - Installing tzdata (2024.2)
  - Installing uc-micro-py (1.0.3)
  - Installing wirerope (0.4.7)

  ChefBuildError

  Backend subprocess exited when trying to invoke get_requires_for_build_wheel
  
  Traceback (most recent call last):
    File "/root/.local/venv/lib/python3.11/site-packages/pyproject_hooks/_in_process/_in_process.py", line 406, in <module>
      main()
    File "/root/.local/venv/lib/python3.11/site-packages/pyproject_hooks/_in_process/_in_process.py", line 381, in main
      json_out["return_val"] = hook(**hook_input["kwargs"])
                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    File "/root/.local/venv/lib/python3.11/site-packages/pyproject_hooks/_in_process/_in_process.py", line 149, in get_requires_for_build_wheel
      return hook(config_settings)
             ^^^^^^^^^^^^^^^^^^^^^
    File "/tmp/tmpf38zob99/.venv/lib/python3.11/site-packages/setuptools/build_meta.py", line 333, in get_requires_for_build_wheel
      return self._get_build_requires(config_settings, requirements=[])
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    File "/tmp/tmpf38zob99/.venv/lib/python3.11/site-packages/setuptools/build_meta.py", line 301, in _get_build_requires
      self.run_setup()
    File "/tmp/tmpf38zob99/.venv/lib/python3.11/site-packages/setuptools/build_meta.py", line 520, in run_setup
      super().run_setup(setup_script=setup_script)
    File "/tmp/tmpf38zob99/.venv/lib/python3.11/site-packages/setuptools/build_meta.py", line 317, in run_setup
      exec(code, locals())  # noqa: S102 # exec is intentional here
      ^^^^^^^^^^^^^^^^^^^^
    File "<string>", line 2, in <module>
  ModuleNotFoundError: No module named 'pkg_resources'
  

  at ~/.local/venv/lib/python3.11/site-packages/poetry/installation/chef.py:164 in _prepare
      160│ 
      161│                 error = ChefBuildError("\n\n".join(message_parts))
      162│ 
      163│             if error is not None:
    → 164│                 raise error from None
      165│ 
      166│             return path
      167│ 
      168│     def _prepare_sdist(self, archive: Path, destination: Path | None = None) -> Path:

Note: This error originates from the build backend, and is likely not a problem with poetry but with wirerope (0.4.7) not supporting PEP 517 builds. You can verify this by running 'pip wheel --no-cache-dir --use-pep517 "wirerope (==0.4.7)"'.


```


评测阶段：`candidate`

- (6.11.0)
  - Installing markupsafe (2.1.5)
  - Installing mdurl (0.1.2)
  - Installing referencing (0.35.1)
  - Installing six (1.16.0)
  - Installing text-unidecode (1.3)
  - Installing babel (2.16.0)
  - Installing certifi (2024.8.30)
  - Installing charset-normalizer (3.3.2)
  - Installing click (8.1.7)
  - Installing greenlet (3.1.1)
  - Installing idna (3.10)
  - Installing importlib-resources (6.4.5)
  - Installing isodate (0.6.1)
  - Installing itsdangerous (2.2.0)
  - Installing jinja2 (3.1.4)
  - Installing jsonschema-specifications (2023.12.1)
  - Installing leather (0.4.0)
  - Installing markdown-it-py (3.0.0)
  - Installing msgpack (1.1.0)
  - Installing opentelemetry-api (1.27.0)
  - Installing ordered-set (4.1.0)
  - Installing packaging (24.1)
  - Installing parsedatetime (2.6)
  - Installing protobuf (4.25.5)
  - Installing pygments (2.18.0)
  - Installing python-slugify (8.0.4)
  - Installing pytimeparse (1.1.8)
  - Installing typing-extensions (4.12.2)
  - Installing urllib3 (1.26.20)
  - Installing werkzeug (2.2.3)
  - Installing agate (1.9.1)
  - Installing annotated-types (0.7.0)
  - Installing colorama (0.4.6)
  - Installing deepdiff (7.0.1)
  - Installing dnspython (2.6.1)
  - Installing flask (2.2.5)
  - Installing frozenlist (1.4.1)
  - Installing jsonschema (4.23.0)
  - Installing limits (3.13.0)
  - Installing marshmallow (3.22.0)
  - Installing mashumaro (3.13.1)
  - Installing multidict (6.1.0)
  - Installing opentelemetry-proto (1.27.0)
  - Installing opentelemetry-semantic-conventions (0.48b0)
  - Installing pathspec (0.12.1)
  - Installing pycparser (2.22)
  - Installing pydantic-core (2.23.4)
  - Installing pyjwt (2.9.0)
  - Installing python-dateutil (2.9.0.post0)
  - Installing pytz (2024.2)
  - Installing pyyaml (6.0.2)
  - Installing requests (2.32.3)
  - Installing rich (13.9.1)
  - Installing sqlalchemy (1.4.54)
  - Installing wtforms (3.1.2)
  - Installing aiohappyeyeballs (2.4.3)
  - Installing aiosignal (1.3.1)
  - Installing apispec (6.6.1)
  - Installing cffi (1.17.1)
  - Installing dbt-common (1.10.0)
  - Installing email-validator (2.2.0)
  - Installing flask-babel (2.0.0)
  - Installing flask-jwt-extended (4.6.0)
  - Installing flask-limiter (3.8.0)
  - Installing flask-login (0.6.3)
  - Installing flask-sqlalchemy (2.5.1)
  - Installing flask-wtf (1.2.1)
  - Installing googleapis-common-protos (1.65.0)
  - Installing grpcio (1.66.2)
  - Installing h11 (0.14.0)
  - Installing marshmallow-sqlalchemy (0.28.2)
  - Installing more-itertools (10.5.0)
  - Installing mypy-extensions (1.0.0)
  - Installing opentelemetry-exporter-otlp-proto-common (1.27.0)
  - Installing opentelemetry-sdk (1.27.0)
  - Installing prison (0.2.1)
  - Installing pyasn1 (0.6.1)
  - Installing pydantic (2.9.2)
  - Installing sniffio (1.3.1)
  - Installing sqlalchemy-utils (0.41.2)
  - Installing sqlparse (0.5.1)
  - Installing yarl (1.13.1)
  - Installing aiohttp (3.10.8)
  - Installing anyio (4.6.0)
  - Installing apache-airflow-providers-common-sql (1.17.1)
  - Installing asgiref (3.8.1)
  - Installing backports-tarfile (1.2.0)
  - Installing cachelib (0.9.0)
  - Installing cachetools (5.3.3)
  - Installing clickclick (20.10.2)
  - Installing cryptography (43.0.1)
  - Installing daff (1.3.46)
  - Installing dbt-adapters (1.7.0)
  - Installing dbt-extractor (0.5.1)
  - Installing dbt-semantic-interfaces (0.5.1)
  - Installing docutils (0.21.2)
  - Installing et-xmlfile (1.1.0)
  - Installing flask-appbuilder (4.5.0)
  - Installing fsspec (2024.9.0)
  - Installing google-re2 (1.1.20240702)
  - Installing graphql-core (3.2.4)
  - Installing httpcore (1.0.5)
  - Installing inflection (0.5.1)
  - Installing jeepney (0.8.0)
  - Installing jmespath (1.0.1)
  - Installing lockfile (0.12.2)
  - Installing logbook (1.5.3)
  - Installing mako (1.3.5)
  - Installing minimal-snowplow-tracker (0.0.2)
/tmp/tmpu7pjg2en/.venv/lib/python3.11/site-packages/setuptools/dist.py:765: BuildBackendWarning: License classifiers are deprecated.
!!

        ********************************************************************************
        Please consider removing the following classifiers in favor of a SPDX license expression:

        License :: OSI Approved :: MIT License

        See https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license for details.
        ********************************************************************************

!!
  self._finalize_license_expression()
/tmp/tmpu7pjg2en/.venv/lib/python3.11/site-packages/setuptools/command/sdist.py:126: BuildBackendWarning: `build_py` command does not inherit from setuptools' `build_py`.
!!

        ********************************************************************************
        Custom 'build_py' does not implement 'get_data_files_without_manifest'.
        Please extend command classes from setuptools instead of distutils.

        See https://peps.python.org/pep-0632/ for details.
        ********************************************************************************

!!
  self._add_data_files(self._safe_data_files(build_py))
/tmp/tmpu7pjg2en/.venv/lib/python3.11/site-packages/setuptools/dist.py:765: BuildBackendWarning: License classifiers are deprecated.
!!

        ********************************************************************************
        Please consider removing the following classifiers in favor of a SPDX license expression:

        License :: OSI Approved :: MIT License

        See https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license for details.
        ********************************************************************************

!!
  self._finalize_license_expression()
/tmp/tmpu7pjg2en/.venv/lib/python3.11/site-packages/setuptools/command/sdist.py:126: BuildBackendWarning: `build_py` command does not inherit from setuptools' `build_py`.
!!

        ********************************************************************************
        Custom 'build_py' does not implement 'get_data_files_without_manifest'.
        Please extend command classes from setuptools instead of distutils.

        See https://peps.python.org/pep-0632/ for details.
        ********************************************************************************

!!
  self._add_data_files(self._safe_data_files(build_py))
  - Installing networkx (3.3)
  - Installing numpy (1.26.4)
<string>:64: BuildBackendWarning: The test command is disabled and references to it are deprecated.
!!

        ********************************************************************************
        Please remove any references to `setuptools.command.test` in all supported versions of the affected package.

        This deprecation is overdue, please update your project and remove deprecated
        calls to avoid build errors in the future.
        ********************************************************************************

!!
/tmp/tmpv3c1h220/.venv/lib/python3.11/site-packages/setuptools/_distutils/dist.py:318: BuildBackendWarning: Unknown distribution option: 'tests_require'
  warnings.warn(msg)
/tmp/tmpbatkmgnf/.venv/lib/python3.11/site-packages/setuptools/dist.py:765: BuildBackendWarning: License classifiers are deprecated.
!!

        ********************************************************************************
        Please consider removing the following classifiers in favor of a SPDX license expression:

        License :: OSI Approved :: Apache Software License

        See https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license for details.
        ********************************************************************************

!!
  self._finalize_license_expression()
<string>:64: BuildBackendWarning: The test command is disabled and references to it are deprecated.
!!

        ********************************************************************************
        Please remove any references to `setuptools.command.test` in all supported versions of the affected package.

        This deprecation is overdue, please update your project and remove deprecated
        calls to avoid build errors in the future.
        ********************************************************************************

!!
/tmp/tmpv3c1h220/.venv/lib/python3.11/site-packages/setuptools/_distutils/dist.py:318: BuildBackendWarning: Unknown distribution option: 'tests_require'
  warnings.warn(msg)
/tmp/tmpv3c1h220/.venv/lib/python3.11/site-packages/setuptools/_distutils/dist.py:318: BuildBackendWarning: Unknown distribution option: 'tests_require'
  warnings.warn(msg)
  - Installing oauthlib (3.2.2)
/tmp/tmpbatkmgnf/.venv/lib/python3.11/site-packages/setuptools/dist.py:765: BuildBackendWarning: License classifiers are deprecated.
!!

        ********************************************************************************
        Please consider removing the following classifiers in favor of a SPDX license expression:

        License :: OSI Approved :: Apache Software License

        See https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license for details.
        ********************************************************************************

!!
  self._finalize_license_expression()
  - Installing opentelemetry-exporter-otlp-proto-grpc (1.27.0)
  - Installing opentelemetry-exporter-otlp-proto-http (1.27.0)
  - Installing pyasn1-modules (0.4.1)
  - Installing requests-toolbelt (1.0.0)
  - Installing rsa (4.9)
  - Downgrading setuptools (79.0.1 -> 75.1.0)
  - Installing typing-inspect (0.9.0)
  - Installing tzdata (2024.2)
  - Installing uc-micro-py (1.0.3)
  - Installing wirerope (0.4.7)

  ChefBuildError

  Backend subprocess exited when trying to invoke get_requires_for_build_wheel
  
  Traceback (most recent call last):
    File "/root/.local/venv/lib/python3.11/site-packages/pyproject_hooks/_in_process/_in_process.py", line 406, in <module>
      main()
    File "/root/.local/venv/lib/python3.11/site-packages/pyproject_hooks/_in_process/_in_process.py", line 381, in main
      json_out["return_val"] = hook(**hook_input["kwargs"])
                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    File "/root/.local/venv/lib/python3.11/site-packages/pyproject_hooks/_in_process/_in_process.py", line 149, in get_requires_for_build_wheel
      return hook(config_settings)
             ^^^^^^^^^^^^^^^^^^^^^
    File "/tmp/tmpf38zob99/.venv/lib/python3.11/site-packages/setuptools/build_meta.py", line 333, in get_requires_for_build_wheel
      return self._get_build_requires(config_settings, requirements=[])
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    File "/tmp/tmpf38zob99/.venv/lib/python3.11/site-packages/setuptools/build_meta.py", line 301, in _get_build_requires
      self.run_setup()
    File "/tmp/tmpf38zob99/.venv/lib/python3.11/site-packages/setuptools/build_meta.py", line 520, in run_setup
      super().run_setup(setup_script=setup_script)
    File "/tmp/tmpf38zob99/.venv/lib/python3.11/site-packages/setuptools/build_meta.py", line 317, in run_setup
      exec(code, locals())  # noqa: S102 # exec is intentional here
      ^^^^^^^^^^^^^^^^^^^^
    File "<string>", line 2, in <module>
  ModuleNotFoundError: No module named 'pkg_resources'
  

  at ~/.local/venv/lib/python3.11/site-packages/poetry/installation/chef.py:164 in _prepare
      160│ 
      161│                 error = ChefBuildError("\n\n".join(message_parts))
      162│ 
      163│             if error is not None:
    → 164│                 raise error from None
      165│ 
      166│             return path
      167│ 
      168│     def _prepare_sdist(self, archive: Path, destination: Path | None = None) -> Path:

Note: This error originates from the build backend, and is likely not a problem with poetry but with wirerope (0.4.7) not supporting PEP 517 builds. You can verify this by running 'pip wheel --no-cache-dir --use-pep517 "wirerope (==0.4.7)"'.



仓库 CI 含外部服务线索；请核对 plan.json 中 test.services 是否覆盖本次测试所需服务。

目标平台：`linux/amd64`；来源：`github_actions`；.github/workflows/tests.yml:test runs-on=['ubuntu-latest']

停止原因：Vanilla repair budget exhausted after 10 replies.

双层修复消融已开启。已用 10/10 轮，其中 10 次回复未通过检查。本次构建执行了 0 个修复方案。
每轮只请求一次修复回复。无效回复和未改变当前配置的回复都占用轮数，冻结复验沿用剩余额度。
构建和冻结复验不会因执行失败自动重跑。模型可以重新提交与当前配置不同的历史方案。

Review the last execution and the repair replies in report.json.

逐层错误、计数与日志路径见 report.json 的 evaluation.layers；完整探针数据（若已执行）见 logs/validation.json。

候选检查通过后，仍需从生成的 Dockerfile 独立重建验收。
