# syntax=docker/dockerfile:1
FROM python:3.9-slim-bookworm@sha256:a02e9c5406c416c504d6c9a1a306ff4080c3173f1008d192f953bd20382a2d5c AS rea-ci-base
USER 0:0
LABEL org.opencontainers.image.revision="e724a9f5d7d90e88c1575cdb06ccd573548f033b"
WORKDIR /workspace
COPY source/ /workspace/
COPY inputs/ /opt/env-agent-inputs/
SHELL ["/bin/bash", "-euo", "pipefail", "-c"]

ENV PATH="/opt/env-agent-tools/bin:/opt/venv/bin:/usr/local/bin:/usr/local/sbin:/usr/sbin:/usr/bin:/sbin:/bin" \
    SHELL="/bin/bash" \
    VIRTUAL_ENV="/opt/venv"


FROM rea-ci-base AS rea-ci-step-0
RUN printf '%s\n' REPO_ENV_AGENT_STEP:0:bd28161506345d5db4fdb0e20031c4cd5fc2b5c049e78daf7e619e47c2bcb8dc; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels

FROM rea-ci-step-0 AS rea-ci-step-1
RUN printf '%s\n' REPO_ENV_AGENT_STEP:1:7f52c7f365dc28a535e4d80b56c4c791df701b1ea2eee55d5676c7550f7405a6; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true --simulate install -y --no-install-recommends git && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends git) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends git))

FROM rea-ci-step-1 AS rea-ci-step-2
RUN printf '%s\n' REPO_ENV_AGENT_STEP:2:b5a267e71afb823c635274d988243b2346170a29098972727107d6ce73da6ce4; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends sudo && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends sudo) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends sudo))

FROM rea-ci-step-2 AS rea-ci-step-3
RUN printf '%s\n' REPO_ENV_AGENT_STEP:3:fcf51ee2fc76bfb8effaaca2f9109cbe0b4758268168e5a8eebd926312fa7f8a; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends build-essential patch pkg-config && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential patch pkg-config) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential patch pkg-config))

FROM rea-ci-step-3 AS rea-ci-step-4
RUN printf '%s\n' REPO_ENV_AGENT_STEP:4:2c616a68be81cf84899b6961a8923c320c8765412a0f852a3c623756a56fc70e; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pip && /opt/tools/pip/bin/python -m pip install --no-input pip==25.1.1 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pip/bin/pip /opt/env-agent-tools/bin/pip

FROM rea-ci-step-4 AS rea-ci-step-5
RUN printf '%s\n' REPO_ENV_AGENT_STEP:5:ab16f35e35d09db788bbd10d9d84f94fa88b402b51e182244ea47fe38a827b3b; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python -m venv /opt/venv

FROM rea-ci-step-5 AS rea-ci-step-6
RUN printf '%s\n' REPO_ENV_AGENT_STEP:6:2e45a24e7bb7a02f27dbd0b1406c5b05dc68cab3fe5ef2063d960ab3e34692ac; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pdm && /opt/tools/pip/bin/python -m pip --python /opt/tools/pdm/bin/python install --no-input pdm==2.15.4 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pdm/bin/pdm /opt/env-agent-tools/bin/pdm

FROM rea-ci-step-6 AS rea-ci-step-7
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:7:dacda45ec8ab0513f46d7ffd83eb4d4899dd2b12adb41bcb5cf2c68891b7d4c8; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PYTHONHOME=''; export PYTHONNOUSERSITE=1; export PYTHONPATH=''; /opt/tools/pdm/bin/python -I -c 'def runtime_tool_probe(tool, modules, installer_python=None):
    """Observe this interpreter and exercise its installed tool/plugin cohort.

    Self-contained for delivery to an isolated tool interpreter. Probe files are
    temporary; repository configuration, commands and tests are never replaced.
    A passing probe covers only the named capabilities, not project acceptance.
    """
    import hashlib
    import importlib
    try:
        import importlib.metadata as metadata
    except ImportError:
        import importlib_metadata as metadata
    import json
    import os
    from pathlib import Path
    import platform
    import signal
    import subprocess
    import sys
    import tempfile
    import traceback

    def digest(value):
        return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()

    groups = {'"'"'tox'"'"': ['"'"'tox'"'"'], '"'"'nox'"'"': [], '"'"'pdm'"'"': ['"'"'pdm'"'"'],
              '"'"'poetry'"'"': ['"'"'poetry.plugin'"'"', '"'"'poetry.application.plugin'"'"'],
              '"'"'hatch'"'"': ['"'"'hatch'"'"'], '"'"'pipenv'"'"': []}.get(tool, [])
    packages, plugins = [], []
    for dist in metadata.distributions():
        package = {'"'"'name'"'"': dist.metadata.get('"'"'Name'"'"'), '"'"'version'"'"': dist.version}
        if not package['"'"'name'"'"']:
            continue
        packages.append(package)
        for entry in dist.entry_points:
            if entry.group in groups:
                plugins.append({**package, '"'"'group'"'"': entry.group, '"'"'entry_point'"'"': entry.name,
                                '"'"'value'"'"': entry.value, '"'"'requires_dist'"'"': list(dist.requires or [])})
    packages.sort(key=lambda value: (value['"'"'name'"'"'].lower(), value['"'"'version'"'"']))
    plugins.sort(key=lambda value: (value['"'"'group'"'"'], value['"'"'name'"'"'], value['"'"'entry_point'"'"']))
    policy = {key: value for key, value in os.environ.items()
              if key.startswith(('"'"'PIP_'"'"', '"'"'UV_'"'"', '"'"'TOX_'"'"', '"'"'NOX_'"'"', '"'"'PDM_'"'"', '"'"'POETRY_'"'"', '"'"'HATCH_'"'"', '"'"'PIPENV_'"'"',
                                 '"'"'PYTHON'"'"', '"'"'VIRTUALENV_'"'"')) or key in {'"'"'PATH'"'"', '"'"'VIRTUAL_ENV'"'"'}}
    identity = {'"'"'tool'"'"': tool, '"'"'python'"'"': sys.executable, '"'"'environment'"'"': sys.prefix,
                '"'"'python_version'"'"': platform.python_version(), '"'"'platform'"'"': sys.platform,
                '"'"'machine'"'"': platform.machine(), '"'"'packages_sha256'"'"': digest(packages),
                '"'"'policy_sha256'"'"': digest(policy), '"'"'probe_schema'"'"': 1}
    record = {'"'"'kind'"'"': '"'"'tool_compatibility'"'"', **identity, '"'"'combination_id'"'"': digest([identity, plugins]),
              '"'"'plugins'"'"': plugins, '"'"'capabilities'"'"': [], '"'"'status'"'"': '"'"'checking'"'"',
              '"'"'scope'"'"': '"'"'temporary_capability_probe_not_repository_test_result'"'"'}
    print(json.dumps({'"'"'kind'"'"': '"'"'tool_dependency_inventory'"'"', **identity, '"'"'packages'"'"': packages}), flush=True)
    print(json.dumps(record), flush=True)
    stage = '"'"'tool_metadata'"'"'

    def invoke(argv, directory, *, environment=None, capability, plugin_receipt=None):
        nonlocal stage
        stage = capability
        with subprocess.Popen(argv, cwd=directory, env=environment, start_new_session=True,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True) as process:
            try:
                stdout, stderr = process.communicate(timeout=60)
            except subprocess.TimeoutExpired:
                # Native tools create children too; a timed-out check must not
                # leave installers or environment creation running behind it.
                try:
                    os.killpg(process.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                stdout, stderr = process.communicate()
                record['"'"'native_error_tail'"'"'] = (stdout + stderr)[-6000:]
                raise
            result = subprocess.CompletedProcess(argv, process.returncode, stdout, stderr)
        if result.stdout:
            print(result.stdout, end='"'"''"'"' if result.stdout.endswith('"'"'\n'"'"') else '"'"'\n'"'"', flush=True)
        if result.stderr:
            print(result.stderr, end='"'"''"'"' if result.stderr.endswith('"'"'\n'"'"') else '"'"'\n'"'"', file=sys.stderr, flush=True)
        observed = {'"'"'capability'"'"': capability, '"'"'returncode'"'"': result.returncode,
                    '"'"'status'"'"': '"'"'passed'"'"' if result.returncode == 0 else '"'"'failed'"'"'}
        if plugin_receipt is not None:
            if plugin_receipt.is_file():
                observed['"'"'loaded_plugins'"'"'] = json.loads(plugin_receipt.read_text())
            elif result.returncode == 0:
                raise RuntimeError('"'"'Native tool exited without completing the plugin observation'"'"')
        record['"'"'capabilities'"'"'].append(observed)
        if result.returncode:
            record['"'"'native_error_tail'"'"'] = (result.stdout + result.stderr)[-6000:]
            raise RuntimeError('"'"'Tool capability failed: '"'"' + capability + '"'"' (exit '"'"' + str(result.returncode) + '"'"')'"'"')

    try:
        dist = metadata.distribution(tool)
        record['"'"'version'"'"'] = dist.version
        files = {str(path) for path in dist.files or []}
        selected = [name for name in modules if name.replace('"'"'.'"'"', '"'"'/'"'"') + '"'"'.py'"'"' in files
                    or name.replace('"'"'.'"'"', '"'"'/'"'"') + '"'"'/__init__.py'"'"' in files]
        stage = '"'"'keypath_imports'"'"'
        for name in selected:
            importlib.import_module(name)
        record['"'"'capabilities'"'"'].append({'"'"'capability'"'"': stage, '"'"'modules'"'"': selected,
                                      '"'"'status'"'"': '"'"'passed'"'"' if selected else '"'"'unverified'"'"'})
        with tempfile.TemporaryDirectory(prefix='"'"'rea-tool-probe-'"'"', dir='"'"'/tmp'"'"') as folder:
            root = Path(folder)
            if installer_python:
                invoke([installer_python, '"'"'-m'"'"', '"'"'pip'"'"', '"'"'--python'"'"', sys.executable, '"'"'check'"'"'], root,
                       capability='"'"'declared_dependency_consistency'"'"')
            # Plugin discovery belongs to the host CLI. Observe modules actually
            # loaded by that process, rather than calling entry points ourselves.
            launcher = root / '"'"'observe_tool.py'"'"'
            receipt = root / '"'"'loaded-plugins.json'"'"'
            launcher.write_text('"'"'import json, runpy, sys\n'"'"'
                '"'"'tool, receipt, plugins = sys.argv[1:4]\n'"'"'
                '"'"'sys.argv = [tool] + sys.argv[4:]\n'"'"'
                '"'"'try:\n    runpy.run_module(tool, run_name="__main__", alter_sys=True)\n'"'"'
                '"'"'finally:\n'"'"'
                '"'"'    loaded = [p for p in json.loads(plugins) if p["value"].split(":", 1)[0] in sys.modules]\n'"'"'
                '"'"'    with open(receipt, "w") as f: json.dump(loaded, f)\n'"'"')
            environment = dict(os.environ)
            # The synthetic operation must not be redirected into a checkout
            # by user-level native configuration selectors. Actual repository
            # execution still receives its original configuration/environment.
            removed = [key for key in environment if key.startswith(('"'"'TOX_'"'"', '"'"'NOX_'"'"')) or key == '"'"'TOXENV'"'"']
            for key in removed:
                environment.pop(key)
            record['"'"'probe_only_removed_selectors'"'"'] = sorted(removed)
            environment.update(PIP_NO_INDEX='"'"'1'"'"', PIP_DISABLE_PIP_VERSION_CHECK='"'"'1'"'"',
                               VIRTUALENV_DOWNLOAD='"'"'0'"'"', VIRTUALENV_OVERRIDE_APP_DATA=str(root / '"'"'virtualenv-cache'"'"'))
            environment['"'"'PATH'"'"'] = str(Path(sys.executable).parent) + os.pathsep + environment.get('"'"'PATH'"'"', '"'"''"'"')
            argv = [sys.executable, str(launcher), tool, str(receipt), json.dumps(plugins)]
            native_report = root / '"'"'native-report.json'"'"'
            if tool == '"'"'tox'"'"':
                config = root / '"'"'tox.ini'"'"'
                config.write_text('"'"'[tox]\nenvlist = rea-probe\nskipsdist = true\n'"'"'
                    '"'"'[testenv]\nbasepython = '"'"' + sys.executable + '"'"'\n'"'"'
                    '"'"'skip_install = true\npackage = skip\n'"'"')
                invoke([*argv, '"'"'-c'"'"', str(config), '"'"'-e'"'"', '"'"'rea-probe'"'"', '"'"'--notest'"'"',
                        '"'"'--result-json'"'"', str(native_report)], root, environment=environment,
                       capability='"'"'environment_setup_and_dependency_report'"'"', plugin_receipt=receipt)
                stage = '"'"'native_report_validation'"'"'
                report = json.loads(native_report.read_text())
                native = report['"'"'testenvs'"'"']['"'"'rea-probe'"'"']
                # Older tox reports commands rather than an aggregate result.
                result = native.get('"'"'result'"'"')
                if (not native.get('"'"'python'"'"') or '"'"'installed_packages'"'"' not in native
                        or result is not None and (result.get('"'"'success'"'"') is not True or result.get('"'"'skipped'"'"'))):
                    raise RuntimeError('"'"'Native tool report does not prove completed environment preparation'"'"')
            elif tool == '"'"'nox'"'"':
                config = root / '"'"'noxfile.py'"'"'
                config.write_text('"'"'import nox, sys\n@nox.session(python=False)\n'"'"'
                    '"'"'def compatibility(session):\n'"'"'
                    '"'"'    session.run(sys.executable, "-c", "print(42)", external=True)\n'"'"')
                invoke([*argv, '"'"'-f'"'"', str(config), '"'"'-s'"'"', '"'"'compatibility'"'"', '"'"'--report'"'"', str(native_report)], root,
                       environment=environment, capability='"'"'native_session_dispatch'"'"', plugin_receipt=receipt)
                stage = '"'"'native_report_validation'"'"'
                sessions = json.loads(native_report.read_text()).get('"'"'sessions'"'"', [])
                if not sessions or any(session.get('"'"'result'"'"') != '"'"'success'"'"' for session in sessions):
                    raise RuntimeError('"'"'Native tool report does not prove completed session dispatch'"'"')
            else:
                invoke([*argv, '"'"'--version'"'"'], root, environment=environment,
                       capability='"'"'cli_startup'"'"', plugin_receipt=receipt)
        record['"'"'status'"'"'] = '"'"'passed'"'"' if selected else '"'"'unverified'"'"'
    except Exception as exc:
        record.update(status='"'"'unverified'"'"' if isinstance(exc, subprocess.TimeoutExpired) else '"'"'failed'"'"',
                      failed_capability=stage, error_type=type(exc).__name__, error=str(exc))
        traceback.print_exc()
        print(json.dumps(record), flush=True)
        raise SystemExit(1)
    print(json.dumps(record), flush=True)

runtime_tool_probe('"'"'pdm'"'"', ['"'"'pdm.models.session'"'"', '"'"'pdm.models.repositories'"'"', '"'"'pdm.models.repositories.base'"'"'], installer_python="/opt/tools/pip/bin/python")'
REPO_ENV_STEP

FROM rea-ci-step-7 AS rea-ci-step-8
RUN printf '%s\n' REPO_ENV_AGENT_STEP:8:2562298300d65479e0d1e3e74fb75ffdc152ecf124936461bc969aaefba69a7e; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PDM_CHECK_UPDATE=false; export PDM_IGNORE_ACTIVE_VENV=0; export PDM_PYTHON=/opt/venv/bin/python; /opt/tools/pdm/bin/pdm use -f /opt/venv/bin/python

FROM rea-ci-step-8 AS rea-ci-step-9
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:9:975ed1fb603c451e73edb23ff37d9685e914022ad8e58644158ab201a8d56b23; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export GITHUB_ACTIONS=true; export GSK_DISABLE_ANALYTICS=true; export GSK_DISABLE_SENTRY=true; printf '%s\n' 'Controller: host swap reclamation is inapplicable to an image filesystem; no kernel swap setting changed.' &&
rm -f /swapfile &&
rm -rf /usr/local/lib/android &&
apt update &&
/usr/local/bin/python -c 'def remove_installed_packages(executable, flags, patterns):
    import fnmatch
    import subprocess
    # A runner image'"'"'s preinstalled packages need not exist in a slim image.
    # Remove every installed match; never hide a real removal error.
    result = subprocess.run(['"'"'dpkg-query'"'"', '"'"'-W'"'"', '"'"'-f=${binary:Package}\t${Status}\n'"'"'],
                            check=True, capture_output=True, text=True)
    installed = [line.split('"'"'\t'"'"')[0] for line in result.stdout.splitlines()
                 if line.endswith('"'"'\tinstall ok installed'"'"')]
    selected = sorted({name for name in installed for pattern in patterns
                       if fnmatch.fnmatchcase(name.split('"'"':'"'"')[0], pattern)})
    if selected:
        subprocess.run([executable, '"'"'remove'"'"', *flags, *selected], check=True)
    print('"'"'Container host-cleanup package matches: '"'"' + repr(selected), flush=True)

remove_installed_packages('"'"'apt'"'"', ['"'"'-y'"'"'], ['"'"'google-cloud-cli'"'"', '"'"'microsoft-edge-stable'"'"', '"'"'dotnet-sdk-*'"'"', '"'"'llvm-*'"'"', '"'"'google-chrome-stable'"'"', '"'"'temurin-*'"'"'])' &&
apt autoremove -y &&
apt autoclean -y
REPO_ENV_STEP

FROM rea-ci-step-9 AS rea-ci-step-10
RUN printf '%s\n' REPO_ENV_AGENT_STEP:10:0c07d53380a2f0d4aef9743744578dab140587aa5635944e7bc49a20810c9a6f; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; apt-get install -y --no-install-recommends libgcc-s1 && test -f /lib/x86_64-linux-gnu/libgcc_s.so.1 && printf '%s\n' 'export LD_PRELOAD=/lib/x86_64-linux-gnu/libgcc_s.so.1' >> /opt/env-agent-runtime.env

FROM rea-ci-step-10 AS rea-ci-step-11
RUN printf '%s\n' REPO_ENV_AGENT_STEP:11:d8ae726a10f72b9b57d49bc33f371c6e8db242bd7366c8afdb41475448979522; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/pip/bin/python -m pip --python /opt/tools/pdm/bin/python install --no-input --upgrade --upgrade-strategy only-if-needed pdm==2.16.1 --dry-run --report /tmp/rea-resolution-02080314d9d9.json && /opt/tools/pdm/bin/python -c 'import json; d=json.load(open('"'"'/tmp/rea-resolution-02080314d9d9.json'"'"')); print("REA_RESOLUTION: "+json.dumps({"executed":False,"packages":[{"name":i["metadata"]["name"],"version":i["metadata"]["version"]} for i in d.get("install",[])]},sort_keys=True))' && /opt/tools/pip/bin/python -m pip --python /opt/tools/pdm/bin/python install --no-input --upgrade --upgrade-strategy only-if-needed pdm==2.16.1 && /opt/tools/pip/bin/python -m pip --python /opt/tools/pdm/bin/python check

FROM rea-ci-step-11 AS rea-ci-step-12
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:12:dacda45ec8ab0513f46d7ffd83eb4d4899dd2b12adb41bcb5cf2c68891b7d4c8; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PYTHONHOME=''; export PYTHONNOUSERSITE=1; export PYTHONPATH=''; /opt/tools/pdm/bin/python -I -c 'def runtime_tool_probe(tool, modules, installer_python=None):
    """Observe this interpreter and exercise its installed tool/plugin cohort.

    Self-contained for delivery to an isolated tool interpreter. Probe files are
    temporary; repository configuration, commands and tests are never replaced.
    A passing probe covers only the named capabilities, not project acceptance.
    """
    import hashlib
    import importlib
    try:
        import importlib.metadata as metadata
    except ImportError:
        import importlib_metadata as metadata
    import json
    import os
    from pathlib import Path
    import platform
    import signal
    import subprocess
    import sys
    import tempfile
    import traceback

    def digest(value):
        return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()

    groups = {'"'"'tox'"'"': ['"'"'tox'"'"'], '"'"'nox'"'"': [], '"'"'pdm'"'"': ['"'"'pdm'"'"'],
              '"'"'poetry'"'"': ['"'"'poetry.plugin'"'"', '"'"'poetry.application.plugin'"'"'],
              '"'"'hatch'"'"': ['"'"'hatch'"'"'], '"'"'pipenv'"'"': []}.get(tool, [])
    packages, plugins = [], []
    for dist in metadata.distributions():
        package = {'"'"'name'"'"': dist.metadata.get('"'"'Name'"'"'), '"'"'version'"'"': dist.version}
        if not package['"'"'name'"'"']:
            continue
        packages.append(package)
        for entry in dist.entry_points:
            if entry.group in groups:
                plugins.append({**package, '"'"'group'"'"': entry.group, '"'"'entry_point'"'"': entry.name,
                                '"'"'value'"'"': entry.value, '"'"'requires_dist'"'"': list(dist.requires or [])})
    packages.sort(key=lambda value: (value['"'"'name'"'"'].lower(), value['"'"'version'"'"']))
    plugins.sort(key=lambda value: (value['"'"'group'"'"'], value['"'"'name'"'"'], value['"'"'entry_point'"'"']))
    policy = {key: value for key, value in os.environ.items()
              if key.startswith(('"'"'PIP_'"'"', '"'"'UV_'"'"', '"'"'TOX_'"'"', '"'"'NOX_'"'"', '"'"'PDM_'"'"', '"'"'POETRY_'"'"', '"'"'HATCH_'"'"', '"'"'PIPENV_'"'"',
                                 '"'"'PYTHON'"'"', '"'"'VIRTUALENV_'"'"')) or key in {'"'"'PATH'"'"', '"'"'VIRTUAL_ENV'"'"'}}
    identity = {'"'"'tool'"'"': tool, '"'"'python'"'"': sys.executable, '"'"'environment'"'"': sys.prefix,
                '"'"'python_version'"'"': platform.python_version(), '"'"'platform'"'"': sys.platform,
                '"'"'machine'"'"': platform.machine(), '"'"'packages_sha256'"'"': digest(packages),
                '"'"'policy_sha256'"'"': digest(policy), '"'"'probe_schema'"'"': 1}
    record = {'"'"'kind'"'"': '"'"'tool_compatibility'"'"', **identity, '"'"'combination_id'"'"': digest([identity, plugins]),
              '"'"'plugins'"'"': plugins, '"'"'capabilities'"'"': [], '"'"'status'"'"': '"'"'checking'"'"',
              '"'"'scope'"'"': '"'"'temporary_capability_probe_not_repository_test_result'"'"'}
    print(json.dumps({'"'"'kind'"'"': '"'"'tool_dependency_inventory'"'"', **identity, '"'"'packages'"'"': packages}), flush=True)
    print(json.dumps(record), flush=True)
    stage = '"'"'tool_metadata'"'"'

    def invoke(argv, directory, *, environment=None, capability, plugin_receipt=None):
        nonlocal stage
        stage = capability
        with subprocess.Popen(argv, cwd=directory, env=environment, start_new_session=True,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True) as process:
            try:
                stdout, stderr = process.communicate(timeout=60)
            except subprocess.TimeoutExpired:
                # Native tools create children too; a timed-out check must not
                # leave installers or environment creation running behind it.
                try:
                    os.killpg(process.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                stdout, stderr = process.communicate()
                record['"'"'native_error_tail'"'"'] = (stdout + stderr)[-6000:]
                raise
            result = subprocess.CompletedProcess(argv, process.returncode, stdout, stderr)
        if result.stdout:
            print(result.stdout, end='"'"''"'"' if result.stdout.endswith('"'"'\n'"'"') else '"'"'\n'"'"', flush=True)
        if result.stderr:
            print(result.stderr, end='"'"''"'"' if result.stderr.endswith('"'"'\n'"'"') else '"'"'\n'"'"', file=sys.stderr, flush=True)
        observed = {'"'"'capability'"'"': capability, '"'"'returncode'"'"': result.returncode,
                    '"'"'status'"'"': '"'"'passed'"'"' if result.returncode == 0 else '"'"'failed'"'"'}
        if plugin_receipt is not None:
            if plugin_receipt.is_file():
                observed['"'"'loaded_plugins'"'"'] = json.loads(plugin_receipt.read_text())
            elif result.returncode == 0:
                raise RuntimeError('"'"'Native tool exited without completing the plugin observation'"'"')
        record['"'"'capabilities'"'"'].append(observed)
        if result.returncode:
            record['"'"'native_error_tail'"'"'] = (result.stdout + result.stderr)[-6000:]
            raise RuntimeError('"'"'Tool capability failed: '"'"' + capability + '"'"' (exit '"'"' + str(result.returncode) + '"'"')'"'"')

    try:
        dist = metadata.distribution(tool)
        record['"'"'version'"'"'] = dist.version
        files = {str(path) for path in dist.files or []}
        selected = [name for name in modules if name.replace('"'"'.'"'"', '"'"'/'"'"') + '"'"'.py'"'"' in files
                    or name.replace('"'"'.'"'"', '"'"'/'"'"') + '"'"'/__init__.py'"'"' in files]
        stage = '"'"'keypath_imports'"'"'
        for name in selected:
            importlib.import_module(name)
        record['"'"'capabilities'"'"'].append({'"'"'capability'"'"': stage, '"'"'modules'"'"': selected,
                                      '"'"'status'"'"': '"'"'passed'"'"' if selected else '"'"'unverified'"'"'})
        with tempfile.TemporaryDirectory(prefix='"'"'rea-tool-probe-'"'"', dir='"'"'/tmp'"'"') as folder:
            root = Path(folder)
            if installer_python:
                invoke([installer_python, '"'"'-m'"'"', '"'"'pip'"'"', '"'"'--python'"'"', sys.executable, '"'"'check'"'"'], root,
                       capability='"'"'declared_dependency_consistency'"'"')
            # Plugin discovery belongs to the host CLI. Observe modules actually
            # loaded by that process, rather than calling entry points ourselves.
            launcher = root / '"'"'observe_tool.py'"'"'
            receipt = root / '"'"'loaded-plugins.json'"'"'
            launcher.write_text('"'"'import json, runpy, sys\n'"'"'
                '"'"'tool, receipt, plugins = sys.argv[1:4]\n'"'"'
                '"'"'sys.argv = [tool] + sys.argv[4:]\n'"'"'
                '"'"'try:\n    runpy.run_module(tool, run_name="__main__", alter_sys=True)\n'"'"'
                '"'"'finally:\n'"'"'
                '"'"'    loaded = [p for p in json.loads(plugins) if p["value"].split(":", 1)[0] in sys.modules]\n'"'"'
                '"'"'    with open(receipt, "w") as f: json.dump(loaded, f)\n'"'"')
            environment = dict(os.environ)
            # The synthetic operation must not be redirected into a checkout
            # by user-level native configuration selectors. Actual repository
            # execution still receives its original configuration/environment.
            removed = [key for key in environment if key.startswith(('"'"'TOX_'"'"', '"'"'NOX_'"'"')) or key == '"'"'TOXENV'"'"']
            for key in removed:
                environment.pop(key)
            record['"'"'probe_only_removed_selectors'"'"'] = sorted(removed)
            environment.update(PIP_NO_INDEX='"'"'1'"'"', PIP_DISABLE_PIP_VERSION_CHECK='"'"'1'"'"',
                               VIRTUALENV_DOWNLOAD='"'"'0'"'"', VIRTUALENV_OVERRIDE_APP_DATA=str(root / '"'"'virtualenv-cache'"'"'))
            environment['"'"'PATH'"'"'] = str(Path(sys.executable).parent) + os.pathsep + environment.get('"'"'PATH'"'"', '"'"''"'"')
            argv = [sys.executable, str(launcher), tool, str(receipt), json.dumps(plugins)]
            native_report = root / '"'"'native-report.json'"'"'
            if tool == '"'"'tox'"'"':
                config = root / '"'"'tox.ini'"'"'
                config.write_text('"'"'[tox]\nenvlist = rea-probe\nskipsdist = true\n'"'"'
                    '"'"'[testenv]\nbasepython = '"'"' + sys.executable + '"'"'\n'"'"'
                    '"'"'skip_install = true\npackage = skip\n'"'"')
                invoke([*argv, '"'"'-c'"'"', str(config), '"'"'-e'"'"', '"'"'rea-probe'"'"', '"'"'--notest'"'"',
                        '"'"'--result-json'"'"', str(native_report)], root, environment=environment,
                       capability='"'"'environment_setup_and_dependency_report'"'"', plugin_receipt=receipt)
                stage = '"'"'native_report_validation'"'"'
                report = json.loads(native_report.read_text())
                native = report['"'"'testenvs'"'"']['"'"'rea-probe'"'"']
                # Older tox reports commands rather than an aggregate result.
                result = native.get('"'"'result'"'"')
                if (not native.get('"'"'python'"'"') or '"'"'installed_packages'"'"' not in native
                        or result is not None and (result.get('"'"'success'"'"') is not True or result.get('"'"'skipped'"'"'))):
                    raise RuntimeError('"'"'Native tool report does not prove completed environment preparation'"'"')
            elif tool == '"'"'nox'"'"':
                config = root / '"'"'noxfile.py'"'"'
                config.write_text('"'"'import nox, sys\n@nox.session(python=False)\n'"'"'
                    '"'"'def compatibility(session):\n'"'"'
                    '"'"'    session.run(sys.executable, "-c", "print(42)", external=True)\n'"'"')
                invoke([*argv, '"'"'-f'"'"', str(config), '"'"'-s'"'"', '"'"'compatibility'"'"', '"'"'--report'"'"', str(native_report)], root,
                       environment=environment, capability='"'"'native_session_dispatch'"'"', plugin_receipt=receipt)
                stage = '"'"'native_report_validation'"'"'
                sessions = json.loads(native_report.read_text()).get('"'"'sessions'"'"', [])
                if not sessions or any(session.get('"'"'result'"'"') != '"'"'success'"'"' for session in sessions):
                    raise RuntimeError('"'"'Native tool report does not prove completed session dispatch'"'"')
            else:
                invoke([*argv, '"'"'--version'"'"'], root, environment=environment,
                       capability='"'"'cli_startup'"'"', plugin_receipt=receipt)
        record['"'"'status'"'"'] = '"'"'passed'"'"' if selected else '"'"'unverified'"'"'
    except Exception as exc:
        record.update(status='"'"'unverified'"'"' if isinstance(exc, subprocess.TimeoutExpired) else '"'"'failed'"'"',
                      failed_capability=stage, error_type=type(exc).__name__, error=str(exc))
        traceback.print_exc()
        print(json.dumps(record), flush=True)
        raise SystemExit(1)
    print(json.dumps(record), flush=True)

runtime_tool_probe('"'"'pdm'"'"', ['"'"'pdm.models.session'"'"', '"'"'pdm.models.repositories'"'"', '"'"'pdm.models.repositories.base'"'"'], installer_python="/opt/tools/pip/bin/python")'
REPO_ENV_STEP

FROM rea-ci-step-12 AS rea-ci-step-13
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:13:49e7be835d025169dfafef7bb2197408c825f60af29b8f97c9131425783b5673; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export GITHUB_ACTIONS=true; export GSK_DISABLE_ANALYTICS=true; export GSK_DISABLE_SENTRY=true; pdm install -G :all
pdm list

REPO_ENV_STEP

FROM rea-ci-step-13 AS rea-ci-step-14
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:14:c0165fbe5128e6a150d795bd7ecf7d85602d693e0b713b975fb36b0b45c28301; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
from pip._vendor.packaging.specifiers import SpecifierSet
version = subprocess.check_output(['/opt/venv/bin/python', '-c',
    'import platform; print(platform.python_version())'], text=True).strip()
if version.split('.')[:2] != ['3', '9']: raise RuntimeError(('Python version changed', version))
constraints = ['<3.12,>=3.9']
if not any(version in SpecifierSet(spec) for spec in constraints): raise RuntimeError(('requires-python violated', version))
PY
REPO_ENV_STEP

FROM rea-ci-step-14 AS rea-ci-step-15
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:15:0eb9510050806740897886ada8086f3f24a8faef33c4c2cba16705fbb6642fb7; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
import sys
probe = """
from importlib.util import find_spec
if find_spec('pytest') is None:
    raise SystemExit(42)
"""
result = subprocess.run(['/opt/venv/bin/python', '-c', probe])
if result.returncode == 42:
    raise SystemExit(subprocess.call(['/opt/tools/pip/bin/python', '-m', 'pip', '--python', '/opt/venv/bin/python', 'install', 'pytest==8.3.5']))
raise SystemExit(result.returncode)
PY
REPO_ENV_STEP

FROM rea-ci-step-15 AS rea-ci-step-16
RUN printf '%s\n' REPO_ENV_AGENT_STEP:16:2af9751e320b50110835356158ab122fc40726c89402d111cb5a3249da59f407; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && /opt/tools/pip/bin/python -m pip wheel --wheel-dir /opt/env-agent-wheels setuptools && /opt/tools/pip/bin/python -m pip wheel --wheel-dir /opt/env-agent-wheels wheel

FROM rea-ci-step-16 AS rea-ci-step-17
RUN printf '%s\n' REPO_ENV_AGENT_STEP:17:0ee050611ed458f161aa95fa39324549ae258019171dbc415fe1c8134f377bb5; test -x /opt/tools/pdm/bin/pdm && /opt/tools/pdm/bin/pdm --version >/dev/null && test -x /opt/venv/bin/python && /opt/venv/bin/python --version >/dev/null

FROM rea-ci-base AS rea-ci-auditor
COPY ci-integrity/ /opt/rea-ci-audit/

FROM rea-ci-auditor AS rea-ci-audit-0
RUN --network=none --mount=type=bind,from=rea-ci-step-0,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 0 --output /opt/rea-ci-result.json

FROM rea-ci-auditor AS rea-ci-audit-1
COPY --from=rea-ci-audit-0 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-1,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 1 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-auditor AS rea-ci-audit-2
COPY --from=rea-ci-audit-1 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-2,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 2 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-auditor AS rea-ci-audit-3
COPY --from=rea-ci-audit-2 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-3,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 3 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-auditor AS rea-ci-audit-4
COPY --from=rea-ci-audit-3 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-4,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 4 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-auditor AS rea-ci-audit-5
COPY --from=rea-ci-audit-4 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-5,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 5 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-auditor AS rea-ci-audit-6
COPY --from=rea-ci-audit-5 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-6,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 6 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-auditor AS rea-ci-audit-7
COPY --from=rea-ci-audit-6 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-7,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 7 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-auditor AS rea-ci-audit-8
COPY --from=rea-ci-audit-7 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-8,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 8 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-auditor AS rea-ci-audit-9
COPY --from=rea-ci-audit-8 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-9,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 9 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-auditor AS rea-ci-audit-10
COPY --from=rea-ci-audit-9 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-10,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 10 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-auditor AS rea-ci-audit-11
COPY --from=rea-ci-audit-10 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-11,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 11 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-auditor AS rea-ci-audit-12
COPY --from=rea-ci-audit-11 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-12,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 12 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-auditor AS rea-ci-audit-13
COPY --from=rea-ci-audit-12 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-13,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 13 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-auditor AS rea-ci-audit-14
COPY --from=rea-ci-audit-13 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-14,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 14 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-auditor AS rea-ci-audit-15
COPY --from=rea-ci-audit-14 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-15,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 15 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-auditor AS rea-ci-audit-16
COPY --from=rea-ci-audit-15 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-16,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 16 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-auditor AS rea-ci-audit-17
COPY --from=rea-ci-audit-16 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-17,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 17 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-step-17
COPY --from=rea-ci-audit-17 /opt/rea-ci-result.json /opt/env-agent-ci-artifacts.json
CMD ["/opt/venv/bin/python", "--version"]
