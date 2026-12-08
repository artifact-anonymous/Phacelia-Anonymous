# syntax=docker/dockerfile:1
FROM cimg/base:stable-18.04@sha256:b9d04f6139ee63eec388352a7b036418fc8980e08089917c9febe8b63cf9cb50 AS rea-ci-base
USER 0:0
LABEL org.opencontainers.image.revision="2e682d84e789d82dd11ab1f329f2dd1966fa6b54"
WORKDIR /workspace
COPY source/ /workspace/
ENTRYPOINT []
RUN ["/bin/sh", "-c", "set -eu\nif [ \"$(id -u)\" != 0 ]; then\n    echo 'CI job image must use root for environment provisioning' >&2; exit 1\nfi\nif [ ! -r /etc/os-release ]; then echo 'CI job image lacks OS metadata' >&2; exit 1; fi\n. /etc/os-release\ncase \"$ID\" in debian|ubuntu) ;; *) echo 'CI job image must be Debian or Ubuntu' >&2; exit 1 ;; esac\nrea_python=''\nfor rea_candidate in python3.8 python3 python; do\n    if command -v \"$rea_candidate\" >/dev/null 2>&1; then\n        if rea_python=$(\"$rea_candidate\" -c 'import ensurepip, os, sys; assert tuple(sys.version_info[:2]) == (3, 8); print(os.path.realpath(sys.executable))' 2>/dev/null); then break; fi\n        rea_python=''\n    fi\ndone\nif [ -z \"$rea_python\" ]; then\n    apt-get update\n    DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends bash ca-certificates python3 python3-venv\n    /usr/bin/python3 -m venv /opt/env-agent-bootstrap/uv\n    /opt/env-agent-bootstrap/uv/bin/python -m pip install --disable-pip-version-check --no-input --no-cache-dir --only-binary=:all: uv==0.6.17\n    export UV_PYTHON_INSTALL_DIR=/opt/env-agent-python UV_PYTHON_DOWNLOADS=automatic UV_NATIVE_TLS=true UV_NO_CONFIG=true UV_NO_CACHE=true\n    /opt/env-agent-bootstrap/uv/bin/uv python install 3.8\n    rea_python=$(/opt/env-agent-bootstrap/uv/bin/uv python find --managed-python --no-python-downloads 3.8)\n    rea_python=$(\"$rea_python\" -c 'import ensurepip, os, sys; assert tuple(sys.version_info[:2]) == (3, 8); print(os.path.realpath(sys.executable))')\nelif ! command -v bash >/dev/null 2>&1; then\n    apt-get update\n    DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends bash ca-certificates\nfi\nmkdir -p /usr/local/bin /github/home\n\"$rea_python\" - <<'REA_PYTHON_ACCESS'\ndef runtime_prepare_interpreter_access():\n    \"\"\"Grant root traversal only where selected Python paths require it.\n\n    A UID 0 process without DAC capabilities still obeys directory permissions.\n    Preserve modes and other users' permissions wherever possible; do not make\n    a user's home world-readable or recursively change unrelated image files.\n    This controller script runs before the frozen repository is copied in.\n    \"\"\"\n    import json\n    import os\n    import pathlib\n    import stat\n    import sys\n    import sysconfig\n\n    paths = [os.path.realpath(sys.executable), sys.base_prefix]\n    paths.extend(sysconfig.get_path(key) for key in ('stdlib', 'platstdlib', 'purelib', 'platlib'))\n    directories = set()\n    for value in paths:\n        if not value:\n            continue\n        path = pathlib.Path(value).resolve()\n        directories.update(path.parents)\n        if path.is_dir():\n            directories.add(path)\n    changed = []\n    for path in sorted(directories, key=lambda p: (len(p.parts), str(p))):\n        if not path.is_dir():\n            continue\n        current = path.stat()\n        permission = (stat.S_IXUSR if current.st_uid == 0 else\n                      stat.S_IXGRP if current.st_gid == 0 else stat.S_IXOTH)\n        if current.st_mode & permission:\n            continue\n        # Make only this obstructing directory traversable by the runtime UID.\n        # Changing ownership avoids granting access to every other image user.\n        if current.st_uid != 0:\n            os.chown(str(path), 0, -1)\n        if not current.st_mode & stat.S_IXUSR:\n            os.chmod(str(path), stat.S_IMODE(current.st_mode) | stat.S_IXUSR)\n        changed.append(str(path))\n    print(json.dumps({'kind': 'controller_python_access', 'runtime_uid': 0,\n                      'policy': 'selected_interpreter_ancestor_traversal', 'changed': changed}))\n\nruntime_prepare_interpreter_access()\nREA_PYTHON_ACCESS\n\"$rea_python\" - <<'REA_PYTHON_ALIASES'\nimport os, pathlib, shlex, sys\nreal = os.path.realpath(sys.executable)\nfor name in ('python', 'python3', 'python3.8'):\n    alias = pathlib.Path('/usr/local/bin') / name\n    if str(alias) == real:\n        continue\n    alias.unlink(missing_ok=True)\n    if pathlib.Path(real).parent == alias.parent:\n        alias.symlink_to(real)\n    else:\n        alias.write_text('#!/bin/sh\\nexec ' + shlex.quote(real) + ' \"$@\"\\n')\n        alias.chmod(0o755)\nREA_PYTHON_ALIASES\n/usr/local/bin/python -c 'import ensurepip, os, sys; assert tuple(sys.version_info[:2]) == (3, 8); print(os.path.realpath(sys.executable))'"]
COPY inputs/ /opt/env-agent-inputs/
SHELL ["/bin/bash", "-euo", "pipefail", "-c"]

ENV PATH="/opt/env-agent-tools/bin:/opt/venv/bin:/usr/local/bin:/usr/local/sbin:/usr/sbin:/usr/bin:/sbin:/bin" \
    SHELL="/bin/bash" \
    VIRTUAL_ENV="/opt/venv"


FROM rea-ci-base AS rea-ci-step-0
RUN printf '%s\n' REPO_ENV_AGENT_STEP:0:bd28161506345d5db4fdb0e20031c4cd5fc2b5c049e78daf7e619e47c2bcb8dc; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels

FROM rea-ci-step-0 AS rea-ci-step-1
RUN printf '%s\n' REPO_ENV_AGENT_STEP:1:b8a597e7bdf0a221f8883096985573580fb442da7d53041bca92e8bf74d5eac0; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true --simulate install -y --no-install-recommends git && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends git) || (sleep 2 && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends git))

FROM rea-ci-step-1 AS rea-ci-step-2
RUN printf '%s\n' REPO_ENV_AGENT_STEP:2:84870498bc7d3ff2d719554fdc6e9ba6ec9f647c154db3fc9e18981dc9676fd1; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends expect fish openjdk-11-jre rsync zsh && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends expect fish openjdk-11-jre rsync zsh) || (sleep 2 && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends expect fish openjdk-11-jre rsync zsh))

FROM rea-ci-step-2 AS rea-ci-step-3
RUN printf '%s\n' REPO_ENV_AGENT_STEP:3:ce1799a101e1d0ab0073c5e77d485eea486eb63ba65327506caea885434cacf8; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends build-essential patch pkg-config && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends build-essential patch pkg-config) || (sleep 2 && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends build-essential patch pkg-config))

FROM rea-ci-step-3 AS rea-ci-step-4
RUN printf '%s\n' REPO_ENV_AGENT_STEP:4:b6647585c45ce878700fa282613f3ffb9521c212ed690fc4ac017165c93d14f5; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pip && /opt/tools/pip/bin/python -m pip install --no-input pip==25.0.1 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pip/bin/pip /opt/env-agent-tools/bin/pip

FROM rea-ci-step-4 AS rea-ci-step-5
RUN printf '%s\n' REPO_ENV_AGENT_STEP:5:ab16f35e35d09db788bbd10d9d84f94fa88b402b51e182244ea47fe38a827b3b; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python -m venv /opt/venv

FROM rea-ci-step-5 AS rea-ci-step-6
RUN printf '%s\n' REPO_ENV_AGENT_STEP:6:d97ad581bbd027224bf9149b6776932c2f5c68e55b68ff955c0a096a324ff411; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/nox && /opt/tools/pip/bin/python -m pip --python /opt/tools/nox/bin/python install --no-input nox==2024.10.9 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/nox/bin/nox /opt/env-agent-tools/bin/nox

FROM rea-ci-step-6 AS rea-ci-step-7
RUN printf '%s\n' REPO_ENV_AGENT_STEP:7:16a15ca9a72c08bfed8ecedcc33ad1bbabd74fa0b56570dd0518b4a2a9feee8c; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true --simulate install -y --no-install-recommends ca-certificates curl && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends ca-certificates curl) || (sleep 2 && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends ca-certificates curl))

FROM rea-ci-step-7 AS rea-ci-step-8
RUN <<'REPO_ENV_STEP'
cd /workspace/.repo-env-ci/a4beead77528e735fc30/project; printf '%s\n' REPO_ENV_AGENT_STEP:8:2d1692875641ebb7a90d10e6ad4d519bdbfad1888504ae5ded553da90a20e1dd; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export CIRCLECI=true; export CIRCLE_WORKING_DIRECTORY=/workspace/.repo-env-ci/a4beead77528e735fc30/project; export GITHUB_WORKSPACE=/workspace/.repo-env-ci/a4beead77528e735fc30; curl -o Miniconda3-py38_4.8.3-Linux-x86_64.sh https://repo.anaconda.com/miniconda/Miniconda3-py38_4.8.3-Linux-x86_64.sh
bash ./Miniconda3-py38_4.8.3-Linux-x86_64.sh -b

REPO_ENV_STEP

FROM rea-ci-step-8 AS rea-ci-step-9
RUN <<'REPO_ENV_STEP'
cd /workspace/.repo-env-ci/a4beead77528e735fc30/project; printf '%s\n' REPO_ENV_AGENT_STEP:9:b70f2536def0cf7f5a69780bc89eb40d35fab6c0fd794743a0ff84e677160463; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export CIRCLECI=true; export CIRCLE_WORKING_DIRECTORY=/workspace/.repo-env-ci/a4beead77528e735fc30/project; export GITHUB_WORKSPACE=/workspace/.repo-env-ci/a4beead77528e735fc30; ~/miniconda3/bin/conda init bash
~/miniconda3/bin/conda create -n hydra python=3.8 -yqc conda-forge

REPO_ENV_STEP

FROM rea-ci-step-9 AS rea-ci-step-10
RUN cd /workspace/.repo-env-ci/a4beead77528e735fc30/project; printf '%s\n' REPO_ENV_AGENT_STEP:10:df4f095a26503ef0c20f9a164cae032eb70ae4b42efee64d655daa30b7a855a3; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export CIRCLECI=true; export CIRCLE_WORKING_DIRECTORY=/workspace/.repo-env-ci/a4beead77528e735fc30/project; export GITHUB_WORKSPACE=/workspace/.repo-env-ci/a4beead77528e735fc30; export NOX_PYTHON_VERSIONS=3.8; export PATH='$HOME/miniconda3/envs/hydra/bin:$PATH'; export USE_OMEGACONF_DEV_VERSION=1; /opt/tools/pip/bin/python -m pip --python /opt/tools/nox/bin/python install nox dataclasses --progress-bar off

FROM rea-ci-step-10 AS rea-ci-step-11
RUN cd /workspace/.repo-env-ci/a4beead77528e735fc30/project; printf '%s\n' REPO_ENV_AGENT_STEP:11:bb0d9f36eb3f9936a10c53d992d7c2343de57805c73d0346dfa6f10ddfa502ef; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export CIRCLECI=true; export CIRCLE_WORKING_DIRECTORY=/workspace/.repo-env-ci/a4beead77528e735fc30/project; export GITHUB_WORKSPACE=/workspace/.repo-env-ci/a4beead77528e735fc30; export NOX_PYTHON_VERSIONS=3.8; export PATH='$HOME/miniconda3/envs/hydra/bin:$PATH'; export USE_OMEGACONF_DEV_VERSION=1; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install dataclasses --progress-bar off

FROM rea-ci-step-11 AS rea-ci-step-12
RUN cd /workspace/.repo-env-ci/a4beead77528e735fc30/project; printf '%s\n' REPO_ENV_AGENT_STEP:12:6e2aaa6153f9968cebcdbc7ce9a4272a06a4a27a9b565b97a13369b3f19a9118; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install -r requirements/dev.txt -e .

FROM rea-ci-step-12 AS rea-ci-step-13
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:13:339cf9a55f4512af51b37842dda5e9ec317e67c40c54c3cfc5100b93d49a7c58; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
from pip._vendor.packaging.specifiers import SpecifierSet
version = subprocess.check_output(['/opt/venv/bin/python', '-c',
    'import platform; print(platform.python_version())'], text=True).strip()
if version.split('.')[:2] != ['3', '8']: raise RuntimeError(('Python version changed', version))
constraints = ['']
if not any(version in SpecifierSet(spec) for spec in constraints): raise RuntimeError(('requires-python violated', version))
PY
REPO_ENV_STEP

FROM rea-ci-step-13 AS rea-ci-step-14
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:14:0eb9510050806740897886ada8086f3f24a8faef33c4c2cba16705fbb6642fb7; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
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

FROM rea-ci-step-14 AS rea-ci-step-15
RUN printf '%s\n' REPO_ENV_AGENT_STEP:15:f086cbad9c5c1957a8e1240a55eec04d9b7320ee0c45a7be83ffdc5c75d87eab; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/uv && /opt/tools/pip/bin/python -m pip --python /opt/tools/uv/bin/python install --no-input uv==0.6.17 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/uv/bin/uv /opt/env-agent-tools/bin/uv

FROM rea-ci-step-15 AS rea-ci-step-16
RUN cd /workspace/project; printf '%s\n' REPO_ENV_AGENT_STEP:16:38153f3102c47a22b44b6078015d6a9d0a3ec5e28f0af33608eec7ccfa3da46e; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export CIRCLECI=true; export CIRCLE_WORKING_DIRECTORY=/workspace/.repo-env-ci/a4beead77528e735fc30/project; export GITHUB_WORKSPACE=/workspace/.repo-env-ci/a4beead77528e735fc30; export NOX_PYTHON_VERSIONS=3.8; export USE_OMEGACONF_DEV_VERSION=1; ( test -x /opt/tools/nox/bin/nox || ( /usr/local/bin/python -m venv /opt/tools/nox && /opt/tools/pip/bin/python -m pip --python /opt/tools/nox/bin/python install --no-input nox==2024.10.9 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/nox/bin/nox /opt/env-agent-tools/bin/nox ) ) && nox --version

FROM rea-ci-step-16 AS rea-ci-step-17
RUN printf '%s\n' REPO_ENV_AGENT_STEP:17:a85f24258b73218d65d8d7e64b0bd0eee3165d7c27a653a59690adc4e3be5b8e; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && /opt/tools/pip/bin/python -m pip wheel --wheel-dir /opt/env-agent-wheels 'setuptools>=40.8.0' && /opt/tools/pip/bin/python -m pip wheel --wheel-dir /opt/env-agent-wheels wheel

FROM rea-ci-step-17 AS rea-ci-step-18
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:18:3c2536b816168afb2226d57dec63c15fcf7e87215da9b0e1d4c10e9404ec98a7; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/nox/bin/python -c 'def runtime_tool_probe(tool, modules, installer_python=None):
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

runtime_tool_probe('"'"'nox'"'"', ['"'"'nox'"'"', '"'"'nox.sessions'"'"', '"'"'nox.virtualenv'"'"'], installer_python="/opt/tools/pip/bin/python")'
REPO_ENV_STEP

FROM rea-ci-step-18 AS rea-ci-step-19
RUN <<'REPO_ENV_STEP'
cd /workspace/project; printf '%s\n' REPO_ENV_AGENT_STEP:19:cd8581a59cfc85ce1e3d56d8a0aa658e2d4d2eeaa036c73a26370f2978fb4410; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export CIRCLECI=true; export CIRCLE_WORKING_DIRECTORY=/workspace/.repo-env-ci/a4beead77528e735fc30/project; export GITHUB_WORKSPACE=/workspace/.repo-env-ci/a4beead77528e735fc30; export NOX_PYTHON_VERSIONS=3.8; export USE_OMEGACONF_DEV_VERSION=1; /usr/local/bin/python - <<'REA_NOX_LAUNCH'
# argv: ["nox", "-s", "test_core", "-ts", "--install-only", "--reuse-existing-virtualenvs"]
import re
from pathlib import PurePosixPath
def python_invocation(argv):
    """Parse CPython's interface boundary without changing execution argv.

    Short options can be clustered; -W/-X consume the rest of a cluster or
    the next word, and -m/-c end interpreter option parsing. Unknown options
    stay unknown. In particular, module-looking operands are never scanned
    as commands. Kept here so the standalone target probe shares this parser.
    """
    if not argv or not all(isinstance(word, str) for word in argv) or not re.fullmatch(r'python(?:[23](?:\.\d+)?)?', PurePosixPath(argv[0]).name):
        return None
    options, flags = [], []

    def result(kind, target, end):
        return {'kind': kind, 'target': target, 'end': end, 'args': list(argv[end:]),
                'options': list(options), 'flags': list(flags)}

    index = 1
    while index < len(argv):
        word = argv[index]
        if word == '--':
            if index + 1 >= len(argv):
                return None
            target = argv[index + 1]
            return result('stdin' if target == '-' else 'script', target, index + 2)
        if word == '-':
            return result('stdin', '-', index + 1)
        if not word.startswith('-'):
            return result('script', word, index + 1)
        if word in {'--help', '--help-env', '--help-xoptions', '--help-all', '--version'}:
            return result('inspect', word, index + 1)
        if word == '--check-hash-based-pycs':
            if index + 1 >= len(argv) or argv[index + 1] not in {'default', 'always', 'never'}:
                return None
            options.extend(argv[index:index + 2])
            index += 2
            continue
        if word.startswith('--'):
            return None
        position = 1
        while position < len(word):
            flag = word[position]
            if flag in 'mcWX':
                value = word[position + 1:]
                if not value:
                    index += 1
                    if index >= len(argv):
                        return None
                    value = argv[index]
                if flag in 'mc':
                    return result('module' if flag == 'm' else 'command', value, index + 1)
                options.extend(['-' + flag, value])
                break
            if flag in 'hV?':
                return result('inspect', '-' + flag, index + 1)
            if flag not in 'bBdEiIOPqRsSuvx':
                return None
            flags.append(flag)
            options.append('-' + flag)
            position += 1
        index += 1
    return None

def run_nox_preparation(command, adapter_source):
    """Resolve a Python console script or an explicit python -m nox launch.

    Self-contained for embedding in container recipes (Python 3.7+). Do not
    realpath the Python executable: venv symlinks carry interpreter ownership.
    Unknown launchers fail visibly instead of borrowing another installation.
    """
    import json
    import os
    from pathlib import Path
    import re
    import shlex
    import shutil
    import subprocess

    args = list(command)
    env = dict(os.environ)
    if args[:1] == ['env']:
        args.pop(0)
        while args and re.fullmatch(r'[A-Za-z_]\w*=.*', args[0], re.S):
            key, value = args.pop(0).split('=', 1)
            env[key] = value
    if not args:
        raise ValueError('Missing Nox launcher')
    launcher = shutil.which(args[0], path=env.get('PATH'))
    if not launcher:
        raise FileNotFoundError('Nox preparation launcher is not executable on PATH: ' + args[0])
    launcher = os.path.abspath(launcher)
    invocation = python_invocation(args)
    module = bool(invocation and invocation['kind'] == 'module' and invocation['target'] == 'nox')
    if module:
        interpreter, options, tail = launcher, invocation['options'], invocation['args']
    else:
        with open(launcher, 'rb') as stream:
            header = stream.readline(4096)
        if not header.startswith(b'#!') or not header.endswith(b'\n'):
            raise ValueError('Nox launcher has no supported Python shebang: ' + launcher)
        words = shlex.split(header[2:].decode('utf-8').strip())
        split_env = words[:2] == ['/usr/bin/env', '-S']
        if len(words) > 2 and not split_env:
            raise ValueError('Unsupported multi-argument Nox shebang: ' + launcher)
        if words[:1] == ['/usr/bin/env']:
            words.pop(0)
            if words[:1] == ['-S']:
                words.pop(0)
        if (not words or not re.fullmatch(r'python(?:\d+(?:\.\d+)*)?', Path(words[0]).name)
                or any(option not in {'-s', '-E', '-I', '-B', '-u'} for option in words[1:])):
            raise ValueError('Nox preparation requires an evidenced Python launcher: ' + launcher)
        interpreter = shutil.which(words[0], path=env.get('PATH'))
        if not interpreter:
            raise FileNotFoundError('Nox launcher interpreter is unavailable: ' + words[0])
        options, tail = words[1:], args[1:]
    # Run the actual console script, preserving custom entrypoint behavior.
    # Module invocations keep their explicitly selected Python and cwd imports.
    source = ('import runpy, sys\n'
              + ('' if module or '-I' in options else 'sys.path[0] = ' + repr(str(Path(launcher).resolve().parent)) + '\n')
              + adapter_source + '\n'
              + 'sys.argv = ' + repr(['nox' if module else launcher, *tail]) + '\n'
              + '_verify = _install_nox_setup_adapter(preparing=True)\n'
              + 'try:\n    ' + ('runpy.run_module("nox", run_name="__main__")' if module else
                                 'runpy.run_path(' + repr(launcher) + ', run_name="__main__")') + '\n'
              + 'except SystemExit as exc:\n    if exc.code not in (None, 0):\n        raise\n'
              + '_verify()\n')
    print('[repo-env-setup] Nox launcher: ' + json.dumps(
        {'launcher': launcher, 'python': interpreter, 'module': module}), flush=True)
    result = subprocess.run([interpreter, *options, '-c', source], env=env)
    if result.returncode:
        raise SystemExit(result.returncode if result.returncode > 0 else 128 - result.returncode)

run_nox_preparation(['nox', '-s', 'test_core', '-ts', '--install-only', '--reuse-existing-virtualenvs'], 'import re\nfrom pathlib import PurePosixPath\ndef python_invocation(argv):\n    """Parse CPython\'s interface boundary without changing execution argv.\n\n    Short options can be clustered; -W/-X consume the rest of a cluster or\n    the next word, and -m/-c end interpreter option parsing. Unknown options\n    stay unknown. In particular, module-looking operands are never scanned\n    as commands. Kept here so the standalone target probe shares this parser.\n    """\n    if not argv or not all(isinstance(word, str) for word in argv) or not re.fullmatch(r\'python(?:[23](?:\\.\\d+)?)?\', PurePosixPath(argv[0]).name):\n        return None\n    options, flags = [], []\n\n    def result(kind, target, end):\n        return {\'kind\': kind, \'target\': target, \'end\': end, \'args\': list(argv[end:]),\n                \'options\': list(options), \'flags\': list(flags)}\n\n    index = 1\n    while index < len(argv):\n        word = argv[index]\n        if word == \'--\':\n            if index + 1 >= len(argv):\n                return None\n            target = argv[index + 1]\n            return result(\'stdin\' if target == \'-\' else \'script\', target, index + 2)\n        if word == \'-\':\n            return result(\'stdin\', \'-\', index + 1)\n        if not word.startswith(\'-\'):\n            return result(\'script\', word, index + 1)\n        if word in {\'--help\', \'--help-env\', \'--help-xoptions\', \'--help-all\', \'--version\'}:\n            return result(\'inspect\', word, index + 1)\n        if word == \'--check-hash-based-pycs\':\n            if index + 1 >= len(argv) or argv[index + 1] not in {\'default\', \'always\', \'never\'}:\n                return None\n            options.extend(argv[index:index + 2])\n            index += 2\n            continue\n        if word.startswith(\'--\'):\n            return None\n        position = 1\n        while position < len(word):\n            flag = word[position]\n            if flag in \'mcWX\':\n                value = word[position + 1:]\n                if not value:\n                    index += 1\n                    if index >= len(argv):\n                        return None\n                    value = argv[index]\n                if flag in \'mc\':\n                    return result(\'module\' if flag == \'m\' else \'command\', value, index + 1)\n                options.extend([\'-\' + flag, value])\n                break\n            if flag in \'hV?\':\n                return result(\'inspect\', \'-\' + flag, index + 1)\n            if flag not in \'bBdEiIOPqRsSuvx\':\n                return None\n            flags.append(flag)\n            options.append(\'-\' + flag)\n            position += 1\n        index += 1\n    return None\n\ndef _prepare_missing_nox_python(runner, *, uv=\'/opt/tools/uv/bin/uv\',\n                                directory=\'/opt/env-agent-python\', bin_directory=\'/opt/env-agent-tools/bin\'):\n    """Supply an exact CPython requested by a selected Nox session during setup.\n\n    Called only after Nox\'s own resolver reports a missing interpreter. Keep\n    custom paths, implementations and backend policies under native control.\n    Self-contained because online preparation embeds this source in its owner.\n    """\n    import json\n    import os\n    from pathlib import Path\n    import re\n    import shlex\n    import subprocess\n    import sys\n\n    requested = getattr(runner.func, \'python\', None)\n    if not isinstance(requested, str):\n        return False\n    match = re.fullmatch(r\'(?:python)?(3\\.\\d+(?:\\.\\d+)?)\', requested)\n    backend = (getattr(runner.global_config, \'force_venv_backend\', None)\n               or getattr(runner.func, \'venv_backend\', None)\n               or getattr(runner.global_config, \'default_venv_backend\', \'virtualenv\'))\n    if (not match or not isinstance(backend, str)\n            or not set(backend.split(\'|\')) <= {\'virtualenv\', \'venv\', \'uv\'}):\n        return False\n    # A custom executable PATH remains authoritative. Never replace a project\n    # interpreter or change the unversioned python/python3 defaults.\n    if bin_directory not in os.environ.get(\'PATH\', \'\').split(os.pathsep) or not os.access(uv, os.X_OK):\n        return False\n    version = match[1]\n    alias = Path(bin_directory) / (\'python\' + version)\n    if os.path.lexists(alias):\n        return False\n    env = dict(os.environ, UV_PYTHON_INSTALL_DIR=directory, UV_PYTHON_DOWNLOADS=\'automatic\',\n               UV_NATIVE_TLS=\'true\', UV_NO_CONFIG=\'true\', UV_NO_CACHE=\'true\')\n    # Compatible with pinned uv 0.6.17: --default is preview-only and cannot\n    # accept multiple targets. Neither default aliases nor preview are needed.\n    print(\'[repo-env-setup] Preparing Nox interpreter: \' + json.dumps(\n        {\'session\': str(runner.name), \'python\': requested, \'backend\': backend}), file=sys.stderr, flush=True)\n    subprocess.run([uv, \'python\', \'install\', version], env=env, check=True)\n    found = subprocess.check_output([uv, \'python\', \'find\', \'--managed-python\', \'--no-python-downloads\', version],\n                                    env=env, universal_newlines=True).strip()\n    executable = Path(found).resolve()\n    if not executable.is_file() or Path(directory).resolve() not in executable.parents:\n        raise RuntimeError(\'Nox Python installation resolved outside its managed environment: \' + found)\n    identity = json.loads(subprocess.check_output([str(executable), \'-c\',\n        \'import json, sys; print(json.dumps([sys.implementation.name, list(sys.version_info[:3])]))\'],\n        env=env, universal_newlines=True))\n    expected = [int(part) for part in version.split(\'.\')]\n    if identity[0] != \'cpython\' or identity[1][:len(expected)] != expected:\n        raise RuntimeError(\'Nox Python installation does not match the requested CPython \' + version)\n    alias.parent.mkdir(parents=True, exist_ok=True)\n    # Exec wrappers preserve the real executable/home for relocatable Python\n    # and venv creation. A cross-directory symlink can record the wrong home.\n    with alias.open(\'x\') as stream:\n        stream.write(\'#!/bin/sh\\nexec \' + shlex.quote(str(executable)) + \' "$@"\\n\')\n    alias.chmod(0o755)\n    print(\'[repo-env-setup] Nox interpreter prepared: \' + json.dumps(\n        {\'session\': str(runner.name), \'python\': requested, \'executable\': str(executable), \'alias\': str(alias)}),\n        file=sys.stderr, flush=True)\n    return True\n\ndef _install_nox_setup_adapter(*, preparing=False):\n    """Prepare literal installer runs in their Nox venv; reuse only recorded runs.\n\n    This self-contained function is also embedded in the online preparation\n    command. Repository files and test commands are never rewritten.\n    """\n    import hashlib\n    import json\n    import os\n    from pathlib import Path\n    import re\n    import sys\n    from nox.sessions import Session\n\n    if getattr(Session.run, \'_repo_env_setup_adapter\', False):\n        return getattr(Session.run, \'_repo_env_verify_preparation\', None)\n    original = Session.run\n    original_install = getattr(Session, \'run_install\', Session.run_always)\n    install_methods = {name: getattr(Session, name) for name in (\'install\', \'conda_install\')\n                       if hasattr(Session, name)}\n    reset = set()\n\n    verify_preparation = None\n    if preparing:\n        from nox import tasks\n        from nox.sessions import SessionRunner\n        from nox.virtualenv import InterpreterNotFound\n        original_create_venv = SessionRunner._create_venv\n\n        def create_venv(runner):\n            try:\n                return original_create_venv(runner)\n            except InterpreterNotFound:\n                if not _prepare_missing_nox_python(runner):\n                    raise\n            # A fresh native venv object discards the failed resolver cache.\n            # Session names, requested Python and backend stay unchanged.\n            return original_create_venv(runner)\n\n        SessionRunner._create_venv = create_venv\n        original_manifest = tasks.run_manifest\n        observed = {\'complete\': False, \'sessions\': [], \'problem\': \'No Nox session manifest was executed.\'}\n\n        def run_manifest(manifest, global_config):\n            # Snapshot the selected sessions before Nox consumes its iterator.\n            # Notifications/dependencies may add more, but cannot replace any\n            # originally selected session. Skips are not completed preparation.\n            selected = {id(session) for session, enabled in manifest.list_all_sessions() if enabled}\n            observed[\'problem\'] = \'Nox stopped before the selected session preparation completed.\'\n            results = original_manifest(manifest, global_config)\n            finished = set()\n            for result in results:\n                status = getattr(getattr(result, \'status\', None), \'name\', \'\')\n                session = getattr(result, \'session\', None)\n                observed[\'sessions\'].append({\'name\': str(getattr(session, \'name\', \'?\')), \'status\': status})\n                if status == \'SUCCESS\':\n                    finished.add(id(session))\n            observed[\'complete\'] = (bool(selected) and selected <= finished and bool(results)\n                                    and all(item[\'status\'] == \'SUCCESS\' for item in observed[\'sessions\']))\n            observed[\'problem\'] = \'One or more selected Nox sessions were absent, skipped or unsuccessful.\'\n            return results\n\n        def verify_preparation():\n            if not observed[\'complete\']:\n                raise RuntimeError(\'[repo-env-setup] Nox preparation incomplete: \' + observed[\'problem\']\n                                   + \' Sessions: \' + json.dumps(observed[\'sessions\'], sort_keys=True)\n                                   + \' Inspect the original output, entry guards and runtime prerequisites.\')\n            print(\'[repo-env-setup] Nox preparation verified: \' + json.dumps(observed[\'sessions\'], sort_keys=True),\n                  file=sys.stderr, flush=True)\n\n        tasks.run_manifest = run_manifest\n\n    def installer(args):\n        if not args or not all(isinstance(arg, (str, os.PathLike)) for arg in args):\n            return False\n        argv = [os.fspath(arg) for arg in args]\n        parsed = python_invocation(argv)\n        if parsed:\n            if parsed[\'kind\'] != \'module\':\n                return False\n            argv = [parsed[\'target\'], *parsed[\'args\']]\n        if not argv:\n            return False\n        tool, tail = Path(argv[0]).name, argv[1:]\n        return (tool in {\'poetry\', \'pdm\'} and tail[:1] in ([\'install\'], [\'sync\']) or\n                tool in {\'pip\', \'pip3\'} and tail[:1] == [\'install\'] or\n                tool == \'uv\' and (tail[:1] == [\'sync\'] or tail[:2] == [\'pip\', \'install\']))\n\n    def version_query(args):\n        # A literal version query is setup input even when its output is used\n        # by Python control flow. Never infer this from silent=True: tests and\n        # arbitrary scripts may also capture output. Module/-c/script operands\n        # must not be mistaken for interpreter options.\n        if not args or not all(isinstance(arg, (str, os.PathLike)) for arg in args):\n            return False\n        argv = [os.fspath(arg) for arg in args]\n        parsed = python_invocation(argv)\n        if parsed:\n            return ((parsed[\'kind\'] == \'inspect\' and parsed[\'target\'] in {\'--version\', \'-V\'}\n                     and not parsed[\'args\']) or\n                    (parsed[\'kind\'] == \'module\' and parsed[\'args\'] == [\'--version\']))\n        return len(argv) == 2 and argv[1] == \'--version\'\n\n    def prepared_install(method, native, session, args, kwargs):\n        if not getattr(session.virtualenv, \'is_sandboxed\', False):\n            return native(session, *args, **kwargs)\n        location = getattr(session.virtualenv, \'location\', None)\n        if not location:\n            return native(session, *args, **kwargs)\n        receipt = Path(location) / \'.repo-env-setup.json\'\n        try:\n            # Streams/callables cannot be replayed. Keep their native behavior.\n            # Old Nox copies os.environ into session.env; newer Nox stores only\n            # overrides. Inherited observer/process variables are not session\n            # policy and differ between preparation, collection and execution.\n            environment = {name: value for name, value in session.env.items()\n                           if name not in os.environ or value != os.environ[name]}\n            call = json.dumps([method, session.name, str(Path.cwd()),\n                               [os.fspath(a) for a in args], kwargs, environment],\n                              sort_keys=True)\n        except (TypeError, ValueError):\n            return native(session, *args, **kwargs)\n        key = hashlib.sha256(call.encode()).hexdigest()\n        if preparing and receipt not in reset:\n            try:\n                receipt.unlink()\n            except FileNotFoundError:\n                pass\n            reset.add(receipt)\n        try:\n            saved = json.loads(receipt.read_text())\n            records = saved[\'calls\'] if saved.get(\'schema_version\') == 2 else {}\n            if not isinstance(records, dict):\n                records = {}\n        except (OSError, ValueError, KeyError, AttributeError):\n            records = {}\n        if preparing:\n            if session._runner.global_config.no_install and session.virtualenv._reused:\n                raise RuntimeError(\'Cannot prepare Nox installer with --no-install: \' + str(location))\n            value = native(session, *args, **kwargs)\n            if value is None or isinstance(value, (str, bool)):\n                # The digest identifies the call without persisting environment\n                # values or command arguments, which may contain credentials.\n                records[key] = {\'result\': value}\n                receipt.write_text(json.dumps({\'schema_version\': 2, \'calls\': records}))\n            return value\n        record = records.get(key)\n        if session.virtualenv._reused and isinstance(record, dict) and \'result\' in record:\n            print(\'[repo-env-setup] Reusing prepared installer in \' + str(location) + \': \' + method,\n                  file=sys.stderr, flush=True)\n            return record.get(\'result\')\n        # Old images, changed commands and missing receipts must still expose\n        # their real setup failures, never manufacture a successful install.\n        return native(session, *args, **kwargs)\n\n    def run(session, *args, **kwargs):\n        if preparing and version_query(args):\n            return original_install(session, *args, **kwargs)\n        if installer(args):\n            native = original_install if preparing else original\n            if \'--dry-run\' in args:\n                return native(session, *args, **kwargs)  # A preview is a fresh query, not a completed install.\n            return prepared_install(\'run\', native, session, args, kwargs)\n        return original(session, *args, **kwargs)\n\n    def run_install(session, *args, **kwargs):\n        if installer(args) and \'--dry-run\' not in args:\n            return prepared_install(\'run_install\', original_install, session, args, kwargs)\n        # run_always/run_install also carry setup queries whose return values\n        # drive Python control flow. Execute them afresh with native semantics.\n        return original_install(session, *args, **kwargs)\n\n    def wrap_install(method, native):\n        def install(session, *args, **kwargs):\n            if \'--dry-run\' in args:\n                return native(session, *args, **kwargs)\n            return prepared_install(method, native, session, args, kwargs)\n        return install\n\n    run._repo_env_setup_adapter = True\n    run._repo_env_verify_preparation = verify_preparation\n    Session.run = run\n    Session.run_install = run_install\n    Session.run_always = run_install\n    for method, native in install_methods.items():\n        setattr(Session, method, wrap_install(method, native))\n    return verify_preparation\n')
REA_NOX_LAUNCH
REPO_ENV_STEP

FROM rea-ci-step-19 AS rea-ci-step-20
RUN printf '%s\n' REPO_ENV_AGENT_STEP:20:9a187a546d4805c7ed0f610ff4e8936e759568db58936051d4fbd003a40dd6f2; test -x /opt/tools/pip/bin/python && /opt/tools/pip/bin/python -m pip --version >/dev/null && test -x /opt/venv/bin/python && /opt/venv/bin/python --version >/dev/null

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

FROM rea-ci-auditor AS rea-ci-audit-18
COPY --from=rea-ci-audit-17 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-18,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 18 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-auditor AS rea-ci-audit-19
COPY --from=rea-ci-audit-18 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-19,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 19 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-auditor AS rea-ci-audit-20
COPY --from=rea-ci-audit-19 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-20,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 20 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-step-20
COPY --from=rea-ci-audit-20 /opt/rea-ci-result.json /opt/env-agent-ci-artifacts.json
CMD ["/opt/venv/bin/python", "--version"]
