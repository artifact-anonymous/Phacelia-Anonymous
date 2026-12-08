# syntax=docker/dockerfile:1
FROM python:3.11-slim-bookworm@sha256:a36c24f9cbdf4fd0f52d67f0823eeac19c2028c637cecc392d97f980d4fec56b
LABEL org.opencontainers.image.revision="5c181ff3af1de04d4bd70fb0ee287aa81d1fe198"
WORKDIR /workspace
COPY source/ /workspace/
COPY inputs/ /opt/env-agent-inputs/
SHELL ["/bin/bash", "-euo", "pipefail", "-c"]

ENV PATH="/opt/venv/bin:/opt/env-agent-tools/bin:/usr/local/bin:/usr/local/sbin:/usr/sbin:/usr/bin:/sbin:/bin" \
    PIP_CACHE_DIR="/opt/env-agent-cache/pip" \
    PIP_DEFAULT_TIMEOUT="120" \
    PIP_DISABLE_PIP_VERSION_CHECK="1" \
    PIP_FIND_LINKS="/opt/env-agent-wheels" \
    PIP_NO_CACHE_DIR="" \
    PIP_NO_INPUT="1" \
    PIP_RESUME_RETRIES="10" \
    PIP_RETRIES="5" \
    PYTHONUNBUFFERED="1" \
    SHELL="/bin/bash" \
    UV_CACHE_DIR="/opt/env-agent-cache/uv" \
    UV_NO_CACHE="false" \
    VIRTUAL_ENV="/opt/venv"

RUN printf '%s\n' REPO_ENV_AGENT_STEP:0:bd28161506345d5db4fdb0e20031c4cd5fc2b5c049e78daf7e619e47c2bcb8dc; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels

RUN printf '%s\n' REPO_ENV_AGENT_STEP:1:2c616a68be81cf84899b6961a8923c320c8765412a0f852a3c623756a56fc70e; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pip && /opt/tools/pip/bin/python -m pip install --no-input pip==25.1.1 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pip/bin/pip /opt/env-agent-tools/bin/pip

RUN printf '%s\n' REPO_ENV_AGENT_STEP:2:ab16f35e35d09db788bbd10d9d84f94fa88b402b51e182244ea47fe38a827b3b; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python -m venv /opt/venv

RUN printf '%s\n' REPO_ENV_AGENT_STEP:3:c8455ac987e19cc91286e55a812b1216d6f9ef68cc2db63262021d9f1e84cad8; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; printf 'Types: deb\nURIs: https://deb.debian.org/debian\nSuites: bookworm bookworm-updates\nComponents: main\nSigned-By: /usr/share/keyrings/debian-archive-keyring.gpg\n\nTypes: deb\nURIs: https://deb.debian.org/debian-security\nSuites: bookworm-security\nComponents: main\nSigned-By: /usr/share/keyrings/debian-archive-keyring.gpg\n' >/etc/apt/sources.list.d/debian-https.sources && apt-get update -o Dir::Etc::sourcelist=/etc/apt/sources.list.d/debian-https.sources -o Dir::Etc::sourceparts=/dev/null && apt-get -o Dir::Etc::sourcelist=/etc/apt/sources.list.d/debian-https.sources -o Dir::Etc::sourceparts=/dev/null -o Acquire::Retries=5 -o Acquire::http::Timeout=30 -o Acquire::https::Timeout=30 install -y --no-install-recommends binutils build-essential cmake llvm-14 llvm-14-dev

RUN printf '%s\n' REPO_ENV_AGENT_STEP:4:68fd60dddd2fc8cb7a072cbd2af4a999f70e7347a4e35e09ac759fdfc74b593b; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install 'setuptools<70' wheel && LLVM_CONFIG=/usr/bin/llvm-config-14 CMAKE_PREFIX_PATH=/usr/lib/llvm-14 PATH=/usr/lib/llvm-14/bin:/opt/venv/bin:/opt/env-agent-tools/bin:/usr/local/bin:/usr/local/sbin:/usr/sbin:/usr/bin:/sbin:/bin /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install --no-build-isolation .

RUN printf '%s\n' REPO_ENV_AGENT_STEP:5:a85f24258b73218d65d8d7e64b0bd0eee3165d7c27a653a59690adc4e3be5b8e; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && /opt/tools/pip/bin/python -m pip wheel --wheel-dir /opt/env-agent-wheels 'setuptools>=40.8.0' && /opt/tools/pip/bin/python -m pip wheel --wheel-dir /opt/env-agent-wheels wheel

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:6:f7c06491a575963acb4c156f397b70861e61792be8eaaa0f6eb13773342dbb7e; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
from pip._vendor.packaging.specifiers import SpecifierSet
version = subprocess.check_output(['/opt/venv/bin/python', '-c',
    'import platform; print(platform.python_version())'], text=True).strip()
if version.split('.')[:2] != ['3', '11']: raise RuntimeError(('Python version changed', version))
constraints = ['']
if not any(version in SpecifierSet(spec) for spec in constraints): raise RuntimeError(('requires-python violated', version))
PY
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:7:9a187a546d4805c7ed0f610ff4e8936e759568db58936051d4fbd003a40dd6f2; test -x /opt/tools/pip/bin/python && /opt/tools/pip/bin/python -m pip --version >/dev/null && test -x /opt/venv/bin/python && /opt/venv/bin/python --version >/dev/null
CMD ["/opt/venv/bin/python", "--version"]
