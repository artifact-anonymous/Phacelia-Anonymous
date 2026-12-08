# syntax=docker/dockerfile:1
FROM python:3.11-slim-bookworm@sha256:a36c24f9cbdf4fd0f52d67f0823eeac19c2028c637cecc392d97f980d4fec56b
LABEL org.opencontainers.image.revision="150c039c231785322a0e01cac40cc860b9ab74e5"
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

RUN printf '%s\n' REPO_ENV_AGENT_STEP:3:954a0e38a4e9b52258c601e945e4c5317b088820db69252f4e9bc2021891d295; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/poetry && /opt/tools/pip/bin/python -m pip --python /opt/tools/poetry/bin/python install --no-input poetry==2.1.2 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/poetry/bin/poetry /opt/env-agent-tools/bin/poetry

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:4:2b89a7511b181057d66228f75d22ac5f1309398c6eaceaffa57e270213dc631c; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export GITHUB_ACTION_PATH=/workspace/.github/actions/install-dependencies; /usr/local/bin/python -c 'import json,os,shlex,sys; writes=json.loads(sys.argv[1]); pending={}; paths=[]
for w in writes:
 v='"'"''"'"'.join(value if kind=='"'"'literal'"'"' else os.environ[value] for kind,value in w['"'"'parts'"'"'])
 if any(c in v for c in '"'"'\r\n\0'"'"'): raise ValueError('"'"'Multiline environment values are unsupported'"'"')
 if w['"'"'destination'"'"']=='"'"'GITHUB_PATH'"'"': paths.insert(0,v)
 else: pending[w['"'"'key'"'"']]=v
if paths: pending['"'"'PATH'"'"']='"'"':'"'"'.join(paths+[pending.get('"'"'PATH'"'"',os.environ.get('"'"'PATH'"'"','"'"''"'"'))])
with open('"'"'/opt/env-agent-runtime.env'"'"','"'"'a'"'"') as f:
 for k,v in pending.items(): f.write('"'"'export '"'"'+k+'"'"'='"'"'+shlex.quote(v)+'"'"'\n'"'"')
' '[{"destination": "GITHUB_ENV", "key": "POETRY_HOME", "parts": [["literal", "/opt/tools/poetry"]]}, {"destination": "GITHUB_ENV", "key": "POETRY_VIRTUALENVS_IN_PROJECT", "parts": [["literal", "false"]]}]'
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:5:f38fa6cc89165d834bece2b5e81e2a64c3b2af941b4a2162f7162aaa00d07dda; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export GITHUB_ACTION_PATH=/workspace/.github/actions/install-dependencies; export POETRY_HOME=/opt/tools/poetry; export POETRY_INSTALLER_MAX_WORKERS=4; export POETRY_NO_INTERACTION=1; export POETRY_REQUESTS_MAX_RETRIES=5; export POETRY_VIRTUALENVS_CREATE=false; export POETRY_VIRTUALENVS_IN_PROJECT=false; /opt/tools/poetry/bin/poetry install --with dev

RUN printf '%s\n' REPO_ENV_AGENT_STEP:6:99eabb2f4942630b9b47f01aa4abd1634f8a4c3c6b6c2dd70d1ee8aed88a4897; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && /opt/tools/pip/bin/python -m pip wheel --wheel-dir /opt/env-agent-wheels 'poetry-core>=1.0.0' && /opt/tools/pip/bin/python -m pip wheel --wheel-dir /opt/env-agent-wheels 'setuptools>=40.8.0' && /opt/tools/pip/bin/python -m pip wheel --wheel-dir /opt/env-agent-wheels wheel

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:7:f08d412a8d12ab94f10833597beef0c77d84e663c761a16ab1a53fb15ce3f0dd; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
from pip._vendor.packaging.specifiers import SpecifierSet
version = subprocess.check_output(['/opt/venv/bin/python', '-c',
    'import platform; print(platform.python_version())'], text=True).strip()
if version.split('.')[:2] != ['3', '11']: raise RuntimeError(('Python version changed', version))
constraints = ['<4.0,>=3.8.0']
if not any(version in SpecifierSet(spec) for spec in constraints): raise RuntimeError(('requires-python violated', version))
PY
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:8:b226dfb98a723715d8e2dc85ff5a51ef663e4497d03e44374fe93523ae856980; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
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

RUN printf '%s\n' REPO_ENV_AGENT_STEP:9:ccc94309cd4c110db14ea5718d18eacb75330e5771c59e1e10de715d9b691d8b; test -x /opt/tools/poetry/bin/poetry && /opt/tools/poetry/bin/poetry --version >/dev/null && test -x /opt/venv/bin/python && /opt/venv/bin/python --version >/dev/null
CMD ["/opt/venv/bin/python", "--version"]
