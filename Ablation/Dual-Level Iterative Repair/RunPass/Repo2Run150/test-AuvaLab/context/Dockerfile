# syntax=docker/dockerfile:1
FROM python:3.12-slim-bookworm@sha256:632b142d1919e68b62ff253ce73cec78dc0ea7ae7809f096f50e36311ac3d0b2 AS rea-ci-base
USER 0:0
LABEL org.opencontainers.image.revision="941a1d1273831ca2e84930e6e5d8eb1117448f52"
WORKDIR /workspace
COPY source/ /workspace/
COPY inputs/ /opt/env-agent-inputs/
SHELL ["/bin/bash", "-euo", "pipefail", "-c"]

ENV PATH="/opt/env-agent-tools/bin:/opt/venv/bin:/usr/local/bin:/usr/local/sbin:/usr/sbin:/usr/bin:/sbin:/bin" \
    SHELL="/bin/bash" \
    UV_PROJECT_ENVIRONMENT="/opt/venv" \
    UV_TOOL_BIN_DIR="/opt/env-agent-tools/bin" \
    UV_TOOL_DIR="/opt/tools/uv-installed" \
    VIRTUAL_ENV="/opt/venv"


FROM rea-ci-base AS rea-ci-step-0
RUN printf '%s\n' REPO_ENV_AGENT_STEP:0:bd28161506345d5db4fdb0e20031c4cd5fc2b5c049e78daf7e619e47c2bcb8dc; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels

FROM rea-ci-step-0 AS rea-ci-step-1
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:1:10a86d6a9d5d1f81d3e405d3ea8f1a3c90e1233096379d1d0e94124123a5f20e; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python -I -S - <<'REA_DEBIAN_HTTPS'
def configure_debian_https(apt_root):
    import os
    import re
    import shutil
    import tempfile
    from pathlib import Path

    root = Path(apt_root)
    sources = root / 'sources.list.d'
    mirror = re.compile(r'(?<!\S)http://((?:deb|security)\.debian\.org)(?=/|\s|$)', re.I)
    paths = [root / 'sources.list']
    if not sources.is_symlink():
        paths.extend(sorted(sources.glob('*.list')))
        paths.extend(sorted(sources.glob('*.sources')))
    for path in paths:
        if path.is_symlink() or not path.is_file():
            continue
        original = path.read_bytes()
        # APT source keywords and URLs are ASCII; preserve all other bytes.
        lines = original.decode('latin-1').splitlines(keepends=True)
        in_uris = False
        for index, line in enumerate(lines):
            active, marker, comment = line.partition('#')
            if path.suffix == '.sources':
                if not active.strip() and marker:
                    continue
                if not active[:1].isspace() or not active.strip():
                    in_uris = active.lower().startswith('uris:')
                if in_uris:
                    prefix, colon, value = active.partition(':') if not active[:1].isspace() else ('', '', active)
                    lines[index] = prefix + colon + mirror.sub(r'https://\1', value) + marker + comment
            elif re.match(r'^\s*deb(?:-src)?\s', active):
                lines[index] = mirror.sub(r'https://\1', active) + marker + comment
        updated = ''.join(lines).encode('latin-1')
        if updated != original:
            # Repeated or interrupted provisioning must never leave a partial source file.
            temp = tempfile.NamedTemporaryFile(dir=path.parent, delete=False)
            try:
                with temp:
                    temp.write(updated)
                shutil.copymode(path, temp.name)
                os.replace(temp.name, path)
            finally:
                if os.path.exists(temp.name):
                    os.unlink(temp.name)

configure_debian_https('/etc/apt')
REA_DEBIAN_HTTPS
REPO_ENV_STEP

FROM rea-ci-step-1 AS rea-ci-step-2
RUN printf '%s\n' REPO_ENV_AGENT_STEP:2:f5fd89e8d74e88bed8ee612089c91b7302db00ba71309f1797ba6f6fb9822765; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export REA_FROZEN_APT_ARCHIVES=c3293618796c14f671a07140e76ef55a64c3dc46fe301a56052e529f44441175; /usr/local/bin/python -I -S /opt/env-agent-inputs/apt-installer.py a0c0ca18d107c7add8da5e0881235cf5616294f984d78a447c38bc537e9634b9 c3293618796c14f671a07140e76ef55a64c3dc46fe301a56052e529f44441175 'mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends git && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends git) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends git))'

FROM rea-ci-step-2 AS rea-ci-step-3
RUN printf '%s\n' REPO_ENV_AGENT_STEP:3:fb9108a4a45d4b6fe37e04410fe682109e119ad6c5abb005bf3113ef6800caff; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export REA_FROZEN_APT_ARCHIVES=03cff399a48bd6e2bf09a5bc4f4c738fd2e829f9f7dba2bcc23062f75c0a8072; /usr/local/bin/python -I -S /opt/env-agent-inputs/apt-installer.py 09c34836ab102875612858167cf827b94108172452f88f22b7b07aaba6590fee 03cff399a48bd6e2bf09a5bc4f4c738fd2e829f9f7dba2bcc23062f75c0a8072 'mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends build-essential patch pkg-config && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential patch pkg-config) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential patch pkg-config))'

FROM rea-ci-step-3 AS rea-ci-step-4
RUN printf '%s\n' REPO_ENV_AGENT_STEP:4:26ecc30cb72c704a7ac4be0df310265ba94a3aa2d73bd561efe6f848cf099d76; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pip && /opt/tools/pip/bin/python -m pip install --no-input pip==26.0.1 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pip/bin/pip /opt/env-agent-tools/bin/pip

FROM rea-ci-step-4 AS rea-ci-step-5
RUN printf '%s\n' REPO_ENV_AGENT_STEP:5:ab16f35e35d09db788bbd10d9d84f94fa88b402b51e182244ea47fe38a827b3b; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python -m venv /opt/venv

FROM rea-ci-step-5 AS rea-ci-step-6
RUN printf '%s\n' REPO_ENV_AGENT_STEP:6:bbf31de763407d08f6bc06cdbf8e53b274649e15c0ea9d9ff413d89b72d91f50; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export REA_FROZEN_APT_ARCHIVES=51e6045b7732e45e313e63b5b16ad0bf8290df69a46a6b477acd330b1ec00d60; /usr/local/bin/python -I -S /opt/env-agent-inputs/apt-installer.py 3a2ad3a59f4cd8542f7b1567f93b9e2485e3d6b86c91542bcc4eb5e8aa443098 51e6045b7732e45e313e63b5b16ad0bf8290df69a46a6b477acd330b1ec00d60 'mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends ca-certificates curl && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends ca-certificates curl) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends ca-certificates curl))'

FROM rea-ci-step-6 AS rea-ci-step-7
RUN printf '%s\n' REPO_ENV_AGENT_STEP:7:ff66f1e7f153dc43a69ec1a0b0a8885450dbbb69744e1b6531cba2d4e7d5d2b2; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export GITHUB_ACTIONS=true; curl -LsSf https://astral.sh/uv/install.sh | sh

FROM rea-ci-step-7 AS rea-ci-step-8
RUN printf '%s\n' REPO_ENV_AGENT_STEP:8:f086cbad9c5c1957a8e1240a55eec04d9b7320ee0c45a7be83ffdc5c75d87eab; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/uv && /opt/tools/pip/bin/python -m pip --python /opt/tools/uv/bin/python install --no-input uv==0.6.17 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/uv/bin/uv /opt/env-agent-tools/bin/uv

FROM rea-ci-step-8 AS rea-ci-step-9
RUN printf '%s\n' REPO_ENV_AGENT_STEP:9:e49d717341ec851744ecd845216355ab4110701764a26c9196638d45b31bc9e2; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export GITHUB_ACTIONS=true; uv pip install --python /opt/venv/bin/python -r requirements.txt

FROM rea-ci-step-9 AS rea-ci-step-10
RUN printf '%s\n' REPO_ENV_AGENT_STEP:10:dd6a12bdacc4897e645835ff04121298a2b25cc6031d7f8f7d5dd8e973c080e7; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PIP_PREFER_BINARY=1; export PIP_UPLOADED_PRIOR_TO=2024-11-21T09:45:11Z; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install -r requirements.txt -e . --constraint /opt/env-agent-inputs/constraints-5e9e782492abe769.txt

FROM rea-ci-step-10 AS rea-ci-step-11
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:11:db773b23d7fbce2e9ddd69837a800839a717abbe8f173d4ce7eee418e02a4690; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
from pip._vendor.packaging.specifiers import SpecifierSet
version = subprocess.check_output(['/opt/venv/bin/python', '-c',
    'import platform; print(platform.python_version())'], text=True).strip()
if version.split('.')[:2] != ['3', '12']: raise RuntimeError(('Python version changed', version))
constraints = ['']
if not any(version in SpecifierSet(spec) for spec in constraints): raise RuntimeError(('requires-python violated', version))
PY
REPO_ENV_STEP

FROM rea-ci-step-11 AS rea-ci-step-12
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:12:0eb9510050806740897886ada8086f3f24a8faef33c4c2cba16705fbb6642fb7; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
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

FROM rea-ci-step-12 AS rea-ci-step-13
RUN printf '%s\n' REPO_ENV_AGENT_STEP:13:d9b18a69b59ec34ee7f24f6c8f045729d7242b8d94931b25f43bdc87ae3c9107; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && cp -a /opt/env-agent-inputs/wheels/. /opt/env-agent-wheels/ # frozen-wheel-recipe:0bf7b3683ceb09936d271b1b023e94623223751a75319aa9163c0df51e3fdbef

FROM rea-ci-step-13 AS rea-ci-step-14
RUN printf '%s\n' REPO_ENV_AGENT_STEP:14:376abc242bf715ce77583cb2120062cbe7654952da984c729658fbcb671862b7; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PIP_CONSTRAINT=''; export PIP_EDITABLE=''; export PIP_REQUIREMENT=''; /opt/tools/pip/bin/python -m pip --python /opt/tools/uv/bin/python install --no-input --no-deps pip===25.0.1 uv===0.6.17 && /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install --no-input --no-deps aiohappyeyeballs===2.7.1 aiohttp===3.14.5 aiosignal===1.4.0 annotated-types===0.9.0 anyio===4.16.0 attrs===26.1.0 certifi===2026.11.20 charset-normalizer===3.5.3 cloudpickle===3.1.3 distro===1.9.0 et-xmlfile===2.0.0 frozenlist===1.8.0 h11===0.16.0 httpcore===1.0.9 httpx===0.29.0 idna===3.22 iniconfig===2.3.1 jiter===0.21.0 joblib===1.6.0 jsonpatch===1.49 jsonpointer===3.13 langchain===0.3.0 langchain-core===0.3.0 langchain-openai===0.2.0 langchain-text-splitters===0.3.0 langsmith===0.1.147 multidict===7.3.0 neo4j===5.24.0 numpy===1.26.4 openai===1.45.0 openpyxl===3.1.5 orjson===3.13.0 packaging===24.2 pip===25.0.1 pluggy===1.7.0 propcache===0.5.4 pydantic===2.14.4 pydantic-core===2.50.5 pydantic-settings===2.5.2 pypdf===4.3.1 pytest===8.2.2 python-dotenv===1.2.5 pytz===2026.6 pyyaml===6.0.5 regex===2026.12.31 requests===2.34.2 requests-toolbelt===1.0.0 scikit-learn===1.5.2 scipy===1.17.1 sniffio===1.3.1 sqlalchemy===2.1.10 tenacity===8.5.0 threadpoolctl===3.8.0 tiktoken===0.14.0 tqdm===4.70.2 typing-extensions===4.16.0 typing-inspection===0.4.5 urllib3===2.8.1 yarl===1.25.1 && /opt/tools/pip/bin/python -m pip --python /opt/tools/pip/bin/python install --no-input --no-deps pip===26.0.1

FROM rea-ci-step-14 AS rea-ci-step-15
RUN printf '%s\n' REPO_ENV_AGENT_STEP:15:9a187a546d4805c7ed0f610ff4e8936e759568db58936051d4fbd003a40dd6f2; test -x /opt/tools/pip/bin/python && /opt/tools/pip/bin/python -m pip --version >/dev/null && test -x /opt/venv/bin/python && /opt/venv/bin/python --version >/dev/null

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

FROM rea-ci-step-15
COPY --from=rea-ci-audit-15 /opt/rea-ci-result.json /opt/env-agent-ci-artifacts.json
CMD ["/opt/venv/bin/python", "--version"]
