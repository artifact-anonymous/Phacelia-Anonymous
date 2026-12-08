# syntax=docker/dockerfile:1
FROM python:3.8-slim-bookworm@sha256:1d52838af602b4b5a831beb13a0e4d073280665ea7be7f69ce2382f29c5a613f
LABEL org.opencontainers.image.revision="6a6c0c273f59036b8605086c43a6a714ea02bd23"
WORKDIR /workspace
COPY source/ /workspace/
COPY inputs/ /opt/env-agent-inputs/
SHELL ["/bin/bash", "-euo", "pipefail", "-c"]

ENV PATH="/opt/env-agent-tools/bin:/opt/venv/bin:/usr/local/bin:/usr/local/sbin:/usr/sbin:/usr/bin:/sbin:/bin" \
    PIP_CACHE_DIR="/opt/env-agent-cache/pip" \
    PIP_DEFAULT_TIMEOUT="120" \
    PIP_DISABLE_PIP_VERSION_CHECK="1" \
    PIP_FIND_LINKS="/opt/env-agent-wheels" \
    PIP_NO_CACHE_DIR="" \
    PIP_NO_INPUT="1" \
    PIP_RETRIES="5" \
    POETRY_CACHE_DIR="/opt/env-agent-cache/poetry" \
    PYTHONUNBUFFERED="1" \
    SHELL="/bin/bash" \
    UV_CACHE_DIR="/opt/env-agent-cache/uv" \
    UV_NO_CACHE="false" \
    VIRTUAL_ENV="/opt/venv"

RUN printf '%s\n' REPO_ENV_AGENT_STEP:0:bd28161506345d5db4fdb0e20031c4cd5fc2b5c049e78daf7e619e47c2bcb8dc; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels

RUN printf '%s\n' REPO_ENV_AGENT_STEP:1:b6647585c45ce878700fa282613f3ffb9521c212ed690fc4ac017165c93d14f5; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pip && /opt/tools/pip/bin/python -m pip install --no-input pip==25.0.1 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pip/bin/pip /opt/env-agent-tools/bin/pip

RUN printf '%s\n' REPO_ENV_AGENT_STEP:2:ab16f35e35d09db788bbd10d9d84f94fa88b402b51e182244ea47fe38a827b3b; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python -m venv /opt/venv

RUN printf '%s\n' REPO_ENV_AGENT_STEP:3:f96cc10064365df0c2a6e96fa6d4fdc72cb045bd4db2e5dfb4b9b9ecab7b8feb; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/poetry && /opt/tools/pip/bin/python -m pip --python /opt/tools/poetry/bin/python install --no-input poetry==1.8.5 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/poetry/bin/poetry /opt/env-agent-tools/bin/poetry

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:4:ec842e815b1bc766594aa2f9cd0d5b6e7f3096f577f96a1d59b8fd870d6a3adf; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/poetry/bin/python -c 'def runtime_tool_probe(tool, modules):
    """Import installed network/installer paths without making network requests."""
    import importlib
    import importlib.metadata as metadata
    import json
    import sys

    dist = metadata.distribution(tool)
    files = {str(p) for p in dist.files or []}
    selected = [name for name in modules if name.replace('"'"'.'"'"', '"'"'/'"'"') + '"'"'.py'"'"' in files
                or name.replace('"'"'.'"'"', '"'"'/'"'"') + '"'"'/__init__.py'"'"' in files]
    record = {'"'"'kind'"'"': '"'"'tool_keypath'"'"', '"'"'tool'"'"': tool, '"'"'version'"'"': dist.version,
              '"'"'python'"'"': sys.executable, '"'"'environment'"'"': sys.prefix, '"'"'modules'"'"': selected,
              '"'"'status'"'"': '"'"'checking'"'"' if selected else '"'"'unsupported_keypath'"'"'}
    print(json.dumps(record), flush=True)
    try:
        for name in selected:
            importlib.import_module(name)
    except Exception:
        # Preserve the real exception and enough installed ownership to tell a
        # removed submodule apart from a missing distribution.
        print(json.dumps({'"'"'kind'"'"': '"'"'tool_dependency_inventory'"'"', '"'"'python'"'"': sys.executable,
            '"'"'environment'"'"': sys.prefix, '"'"'packages'"'"': sorted(
                [{'"'"'name'"'"': d.metadata['"'"'Name'"'"'], '"'"'version'"'"': d.version} for d in metadata.distributions()],
                key=lambda d: d['"'"'name'"'"'].lower())}), flush=True)
        raise
    record['"'"'status'"'"'] = '"'"'passed'"'"' if selected else '"'"'unsupported_keypath'"'"'
    print(json.dumps(record), flush=True)

runtime_tool_probe('"'"'poetry'"'"', ['"'"'poetry.utils.authenticator'"'"', '"'"'poetry.repositories.http_repository'"'"'])'
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:5:7df476beda27a417cbfdee4ea979ce54acaa436eed08a3130e0e4e80de659bd3; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export POETRY_INSTALLER_MAX_WORKERS=4; export POETRY_NO_INTERACTION=1; export POETRY_VIRTUALENVS_CREATE=false; /opt/tools/poetry/bin/poetry install

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:6:35678c045f66bfe3f7fe53152287be4faafca5ccd677c37f78c5d2197b696899; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
from pip._vendor.packaging.specifiers import SpecifierSet
version = subprocess.check_output(['/opt/venv/bin/python', '-c',
    'import platform; print(platform.python_version())'], text=True).strip()
if version.split('.')[:2] != ['3', '8']: raise RuntimeError(('Python version changed', version))
constraints = ['<3.12,>=3.8']
if not any(version in SpecifierSet(spec) for spec in constraints): raise RuntimeError(('requires-python violated', version))
PY
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:7:0eb9510050806740897886ada8086f3f24a8faef33c4c2cba16705fbb6642fb7; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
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

RUN printf '%s\n' REPO_ENV_AGENT_STEP:8:6fe0dd6039f91c09cca59a6ceb5f4ad039e4ef2788b9fa42f93a33ba8ed31dd7; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && /opt/tools/pip/bin/python -m pip wheel --wheel-dir /opt/env-agent-wheels 'poetry-core>=1.1.0'

RUN printf '%s\n' REPO_ENV_AGENT_STEP:9:ccc94309cd4c110db14ea5718d18eacb75330e5771c59e1e10de715d9b691d8b; test -x /opt/tools/poetry/bin/poetry && /opt/tools/poetry/bin/poetry --version >/dev/null && test -x /opt/venv/bin/python && /opt/venv/bin/python --version >/dev/null
CMD ["/opt/venv/bin/python", "--version"]
