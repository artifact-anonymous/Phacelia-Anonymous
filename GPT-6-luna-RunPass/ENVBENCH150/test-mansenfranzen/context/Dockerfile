# syntax=docker/dockerfile:1
FROM python:3.8-slim-bookworm@sha256:1d52838af602b4b5a831beb13a0e4d073280665ea7be7f69ce2382f29c5a613f
LABEL org.opencontainers.image.revision="98cdeddfeb632c0f68fef4f04ff26ead37ae56cd"
WORKDIR /workspace
COPY source/ /workspace/
COPY inputs/ /opt/env-agent-inputs/
SHELL ["/bin/bash", "-euo", "pipefail", "-c"]

ENV PATH="/opt/env-agent-tools/bin:/opt/venv/bin:/usr/local/bin:/usr/local/sbin:/usr/sbin:/usr/bin:/sbin:/bin" \
    PIP_CACHE_DIR="/opt/env-agent-cache/pip" \
    PIP_DEFAULT_TIMEOUT="120" \
    PIP_DISABLE_PIP_VERSION_CHECK="1" \
    PIP_FIND_LINKS="/opt/env-agent-wheels /opt/env-agent-inputs/wheels" \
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

RUN printf '%s\n' REPO_ENV_AGENT_STEP:1:8597b33cf3932d3253f4d8ef02828c923a801e3b52e2cafe5183dedef48ab62f; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends graphviz graphviz-dev && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends graphviz graphviz-dev) || (sleep 2 && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends graphviz graphviz-dev))

RUN printf '%s\n' REPO_ENV_AGENT_STEP:2:b6647585c45ce878700fa282613f3ffb9521c212ed690fc4ac017165c93d14f5; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pip && /opt/tools/pip/bin/python -m pip install --no-input pip==25.0.1 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pip/bin/pip /opt/env-agent-tools/bin/pip

RUN printf '%s\n' REPO_ENV_AGENT_STEP:3:ab16f35e35d09db788bbd10d9d84f94fa88b402b51e182244ea47fe38a827b3b; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python -m venv /opt/venv

RUN printf '%s\n' REPO_ENV_AGENT_STEP:4:f96cc10064365df0c2a6e96fa6d4fdc72cb045bd4db2e5dfb4b9b9ecab7b8feb; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/poetry && /opt/tools/pip/bin/python -m pip --python /opt/tools/poetry/bin/python install --no-input poetry==1.8.5 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/poetry/bin/poetry /opt/env-agent-tools/bin/poetry

RUN printf '%s\n' REPO_ENV_AGENT_STEP:5:f2d7476b39217862eb747c72634a15e2555aca3d371a74a56fcaea67fec31a81; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export GITHUB_ACTION_PATH=/workspace/.github/actions/invoke-tox; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install tox

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:6:ec842e815b1bc766594aa2f9cd0d5b6e7f3096f577f96a1d59b8fd870d6a3adf; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/poetry/bin/python -c 'def runtime_tool_probe(tool, modules):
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

RUN printf '%s\n' REPO_ENV_AGENT_STEP:7:c9f2f694c66c168bf8725dc98177c5dec08af5d2add6619e70ee4363f0abe354; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export POETRY_INSTALLER_MAX_WORKERS=4; export POETRY_NO_INTERACTION=1; export POETRY_VIRTUALENVS_CREATE=false; /opt/tools/poetry/bin/poetry install --no-interaction --extras test

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:8:8ce454cf814d47ad869fe9358aeafe43065d35a2dfbdc93c5d074b734e847d80; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
from pip._vendor.packaging.specifiers import SpecifierSet
version = subprocess.check_output(['/opt/venv/bin/python', '-c',
    'import platform; print(platform.python_version())'], text=True).strip()
if version.split('.')[:2] != ['3', '8']: raise RuntimeError(('Python version changed', version))
constraints = ['<4.0.0,>=3.8.1']
if not any(version in SpecifierSet(spec) for spec in constraints): raise RuntimeError(('requires-python violated', version))
PY
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:9:0eb9510050806740897886ada8086f3f24a8faef33c4c2cba16705fbb6642fb7; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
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

RUN printf '%s\n' REPO_ENV_AGENT_STEP:10:28f5caaf53b8ff241edfcae7780457f56503c3d643653269b276c9b0fc04185a; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && cp -a /opt/env-agent-inputs/wheels/. /opt/env-agent-wheels/ # frozen-wheel-recipe:941a9a6e580396889b224c0791e9a1a05f28dc9e25361195f361f83e9faf7059

RUN printf '%s\n' REPO_ENV_AGENT_STEP:11:485012d2fd39fd50faab5ecb0825cba73dcf4b8af3509a1ba60438b7043fd762; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; apt-get install -y --no-install-recommends build-essential libc6-dev

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:12:7995473de6c3bf72973192b72bb1d4196017a0fb0da35c6562c2b36a7ba517da; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export GITHUB_ACTION_PATH=/workspace/.github/actions/invoke-tox; TOX_ENV_WITHOUT_DOTS=$(echo py3.8-pydantic20-sphinx45 | sed 's/\.//g')
tox -e "$TOX_ENV_WITHOUT_DOTS" --notest
/opt/tools/pip/bin/python -m pip --python /workspace/.tox/py38-pydantic20-sphinx45/bin/python install --no-input 'sphinx-rtd-theme==1.2.2' 'sphinx-tabs==3.4.7' 'sphinx-copybutton==0.5.2' 'sphinxcontrib-mermaid==0.9.0' 'myst-parser==0.18.1' 'eval-type-backport'
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:13:915c0555dc25fa9d98441b6096fd2588e14cd6ea7b7f777565ecac2560253325; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/pip/bin/python -m pip --python /workspace/.tox/py38-pydantic20-sphinx45/bin/python install --no-input pydantic-core==2.18.4 pydantic==2.7.4 --constraint /opt/env-agent-inputs/constraints-674fe82ed95c83dc.txt && /opt/tools/pip/bin/python -m pip --python /workspace/.tox/py38-pydantic20-sphinx45/bin/python check

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:14:b4b520a02124ca2231356074e5984331fe68e77b53162090428155497c6d38b9; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import hashlib, pathlib, shutil, subprocess
records = [{'path': '/workspace/.tox/.tmp/package/1/autodoc_pydantic-2.2.0.tar.gz', 'sha256': 'a445dc6b748c20e693694d96c5b80cc7fd5428444a8a4ef1cff4c520225ecf2a', 'asset': 'local-archives/a445dc6b748c20e693694d96c5b80cc7fd5428444a8a4ef1cff4c520225ecf2a/autodoc_pydantic-2.2.0.tar.gz', 'interpreters': ['/workspace/.tox/py38-pydantic20-sphinx45/bin/python'], 'export_source': '/workspace/.tox/.pkg/dist/autodoc_pydantic-2.2.0.tar.gz'}]
for record in records:
    source = pathlib.Path('/opt/env-agent-inputs') / record['asset']
    target = pathlib.Path(record['path'])
    try:
        target.resolve().relative_to(pathlib.Path('/workspace'))
    except ValueError:
        raise RuntimeError('Local archive destination escaped workspace')
    if hashlib.sha256(source.read_bytes()).hexdigest() != record['sha256']:
        raise RuntimeError('Frozen local archive hash mismatch')
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    for python in record['interpreters']:
        subprocess.run(['/opt/tools/pip/bin/python', '-m', 'pip', '--python', python,
                        'install', '--no-input', '--no-deps', '--force-reinstall', str(target)], check=True)
PY
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:15:ccc94309cd4c110db14ea5718d18eacb75330e5771c59e1e10de715d9b691d8b; test -x /opt/tools/poetry/bin/poetry && /opt/tools/poetry/bin/poetry --version >/dev/null && test -x /opt/venv/bin/python && /opt/venv/bin/python --version >/dev/null
CMD ["/opt/venv/bin/python", "--version"]
