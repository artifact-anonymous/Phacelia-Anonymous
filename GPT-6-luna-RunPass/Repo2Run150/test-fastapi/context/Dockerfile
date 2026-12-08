# syntax=docker/dockerfile:1
FROM python:3.10-slim-bookworm@sha256:2559be987fd64d61badbdafd303ea58a9ccab36d6c3c08bce219e762177d2eca
LABEL org.opencontainers.image.revision="bc08401cf9c030dff0070dd9b944bf9f13bfd225"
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

RUN if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pip && /opt/tools/pip/bin/python -m pip install --no-input pip==25.1.1 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pip/bin/pip /opt/env-agent-tools/bin/pip

RUN if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python -m venv /opt/venv

RUN if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PIP_CONSTRAINT=/opt/env-agent-inputs/project-constraints.txt; export UV_CONSTRAINT=/opt/env-agent-inputs/project-constraints.txt; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install --no-input -r requirements.txt

RUN if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PIP_CONSTRAINT=/opt/env-agent-inputs/project-constraints.txt; export UV_CONSTRAINT=/opt/env-agent-inputs/project-constraints.txt; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install --no-input pdm-backend

RUN if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PIP_CONSTRAINT=/opt/env-agent-inputs/project-constraints.txt; export UV_CONSTRAINT=/opt/env-agent-inputs/project-constraints.txt; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install --no-input -e .

RUN if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PIP_CONSTRAINT=/opt/env-agent-inputs/project-constraints.txt; export UV_CONSTRAINT=/opt/env-agent-inputs/project-constraints.txt; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install --no-input pytest==8.3.5

RUN <<'REPO_ENV_STEP'
if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
from pip._vendor.packaging.specifiers import SpecifierSet
version = subprocess.check_output(['/opt/venv/bin/python', '-c',
    'import platform; print(platform.python_version())'], text=True).strip()
if version.split('.')[:2] != ['3', '10']: raise RuntimeError(('Python version changed', version))
constraints = ['>=3.8']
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

RUN if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && cp -a /opt/env-agent-inputs/wheels/. /opt/env-agent-wheels/

RUN test -x /opt/tools/pip/bin/python && /opt/tools/pip/bin/python -m pip --version >/dev/null && test -x /opt/venv/bin/python && /opt/venv/bin/python --version >/dev/null
CMD ["/opt/venv/bin/python", "--version"]
