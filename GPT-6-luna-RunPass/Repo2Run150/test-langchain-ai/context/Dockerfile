# syntax=docker/dockerfile:1
FROM python:3.10-slim-bookworm@sha256:2559be987fd64d61badbdafd303ea58a9ccab36d6c3c08bce219e762177d2eca
LABEL org.opencontainers.image.revision="064e5b9506da5f18cb1ccfdcca8ee54f2a089524"
WORKDIR /workspace
COPY source/ /workspace/
COPY inputs/ /opt/env-agent-inputs/
SHELL ["/bin/bash", "-euo", "pipefail", "-c"]

ENV PATH="/opt/venv/bin:/opt/env-agent-tools/bin:/usr/local/bin:/usr/local/sbin:/usr/sbin:/usr/bin:/sbin:/bin" \
    PIP_CACHE_DIR="/opt/env-agent-cache/pip" \
    PIP_DEFAULT_TIMEOUT="120" \
    PIP_DISABLE_PIP_VERSION_CHECK="1" \
    PIP_FIND_LINKS="/opt/env-agent-wheels /opt/env-agent-inputs/wheels" \
    PIP_NO_CACHE_DIR="" \
    PIP_NO_INPUT="1" \
    PIP_RESUME_RETRIES="10" \
    PIP_RETRIES="5" \
    PYTHONUNBUFFERED="1" \
    SHELL="/bin/bash" \
    UV_CACHE_DIR="/opt/env-agent-cache/uv" \
    UV_NO_CACHE="false" \
    VIRTUAL_ENV="/opt/venv"

RUN if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels

RUN if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; ((apt-get -o Acquire::Retries=8 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=8 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true update) || (sleep 4 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=8 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true update) || (sleep 8 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=8 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true update)) && apt-get --simulate install -y --no-install-recommends make postgresql-client && ((apt-get -o Acquire::Retries=8 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true install -y --fix-missing --no-install-recommends make postgresql-client) || (sleep 2 && rm -rf /var/cache/apt/archives/partial/* && (dpkg --configure -a || apt-get -o Acquire::Retries=8 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true install -y --fix-broken --no-install-recommends) && apt-get -o Acquire::Retries=8 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true install -y --fix-missing --no-install-recommends make postgresql-client) || (sleep 4 && rm -rf /var/cache/apt/archives/partial/* && (dpkg --configure -a || apt-get -o Acquire::Retries=8 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true install -y --fix-broken --no-install-recommends) && apt-get -o Acquire::Retries=8 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true install -y --fix-missing --no-install-recommends make postgresql-client) || (sleep 8 && rm -rf /var/cache/apt/archives/partial/* && (dpkg --configure -a || apt-get -o Acquire::Retries=8 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true install -y --fix-broken --no-install-recommends) && apt-get -o Acquire::Retries=8 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true install -y --fix-missing --no-install-recommends make postgresql-client))

RUN if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pip && /opt/tools/pip/bin/python -m pip install --no-input pip==25.1.1 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pip/bin/pip /opt/env-agent-tools/bin/pip

RUN if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python -m venv /opt/venv

RUN if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/poetry && /opt/tools/poetry/bin/python -m pip install --no-input poetry==1.7.1 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/poetry/bin/poetry /opt/env-agent-tools/bin/poetry

RUN if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export POETRY_INSTALLER_MAX_WORKERS=4; export POETRY_NO_INTERACTION=1; export POETRY_VERSION=1.7.1; export POETRY_VIRTUALENVS_CREATE=false; export WORKDIR=.; /opt/tools/poetry/bin/poetry install --with test,lint,typing,docs

RUN if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && cp -a /opt/env-agent-inputs/wheels/. /opt/env-agent-wheels/

RUN <<'REPO_ENV_STEP'
if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
from pip._vendor.packaging.specifiers import SpecifierSet
version = subprocess.check_output(['/opt/venv/bin/python', '-c',
    'import platform; print(platform.python_version())'], text=True).strip()
if version.split('.')[:2] != ['3', '10']: raise RuntimeError(('Python version changed', version))
constraints = ['<4.0,>=3.9.0']
if not any(version in SpecifierSet(spec) for spec in constraints): raise RuntimeError(('requires-python violated', version))
PY
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PIP_CONSTRAINT=/opt/env-agent-inputs/project-constraints.txt; export UV_CONSTRAINT=/opt/env-agent-inputs/project-constraints.txt; /usr/local/bin/python - <<'PY'
import subprocess
import sys
probe = """
from importlib.metadata import version, PackageNotFoundError
try:
    version('pytest')
except PackageNotFoundError:
    raise SystemExit(42)
"""
result = subprocess.run(['/opt/venv/bin/python', '-c', probe])
if result.returncode == 42:
    raise SystemExit(subprocess.call(['/opt/tools/pip/bin/python', '-m', 'pip', '--python', '/opt/venv/bin/python', 'install', 'pytest==8.3.5']))
raise SystemExit(result.returncode)
PY
REPO_ENV_STEP

RUN test -x /opt/tools/poetry/bin/poetry && /opt/tools/poetry/bin/poetry --version >/dev/null && test -x /opt/venv/bin/python && /opt/venv/bin/python --version >/dev/null
CMD ["/opt/venv/bin/python", "--version"]
