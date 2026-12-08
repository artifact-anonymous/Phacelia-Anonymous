# syntax=docker/dockerfile:1
FROM python:3.8-slim-bookworm@sha256:1d52838af602b4b5a831beb13a0e4d073280665ea7be7f69ce2382f29c5a613f
LABEL org.opencontainers.image.revision="b8ddb006f1f49a9bdaf40e45f0bc0b070f460513"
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
    PIP_RETRIES="5" \
    POETRY_CACHE_DIR="/opt/env-agent-cache/poetry" \
    PYTHONUNBUFFERED="1" \
    SHELL="/bin/bash" \
    UV_CACHE_DIR="/opt/env-agent-cache/uv" \
    UV_NO_CACHE="false" \
    VIRTUAL_ENV="/opt/venv"

RUN printf '%s\n' REPO_ENV_AGENT_STEP:0:bd28161506345d5db4fdb0e20031c4cd5fc2b5c049e78daf7e619e47c2bcb8dc; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels

RUN printf '%s\n' REPO_ENV_AGENT_STEP:1:2a68b7d77d02f6a8c47a8760783990f4f1747e05100b03b2070542eea892f279; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends git && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends git) || (sleep 2 && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends git))

RUN printf '%s\n' REPO_ENV_AGENT_STEP:2:f5d0654a21da3b000447feeafa81fe240de9d684d793f293d9a5a1f570c719a8; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; apt-get -o Acquire::Retries=5 -o Acquire::http::Timeout=30 update && apt-get -o Acquire::Retries=5 -o Acquire::http::Timeout=30 install -y --no-install-recommends build-essential

RUN printf '%s\n' REPO_ENV_AGENT_STEP:3:b6647585c45ce878700fa282613f3ffb9521c212ed690fc4ac017165c93d14f5; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pip && /opt/tools/pip/bin/python -m pip install --no-input pip==25.0.1 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pip/bin/pip /opt/env-agent-tools/bin/pip

RUN printf '%s\n' REPO_ENV_AGENT_STEP:4:ab16f35e35d09db788bbd10d9d84f94fa88b402b51e182244ea47fe38a827b3b; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python -m venv /opt/venv

RUN printf '%s\n' REPO_ENV_AGENT_STEP:5:447b424a3b865e847c703bbbbd148146179bc020ee1ca09c60c51fdb0d6f23eb; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI_FORCE_COLORS_PYTEST='--color yes'; git fetch --no-tags origin main:refs/remotes/origin/main

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:6:62feafa9fe7a353ef4739b9288dcb7cdf62f7d4bc0b7e22fba7705037d7f82f2; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI_FORCE_COLORS_PYTEST='--color yes'; python --version
# ci-source-check: 4
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:7:21a409e8fd74cfa9add3adb1ce6971100156d247be9946a4b1fa92d10e952e6d; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI_FORCE_COLORS_PYTEST='--color yes'; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install --upgrade pipx

RUN printf '%s\n' REPO_ENV_AGENT_STEP:8:b0ca452521fcfdd9ca2a9233f83d7b30bc3c2c1f8e9dfd5ce2dc0db33e6c3ce2; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI_FORCE_COLORS_PYTEST='--color yes'; pipx install tox

RUN printf '%s\n' REPO_ENV_AGENT_STEP:9:117a547028d3e964787496f459613ac5a6b62b16e6b962a1d8c8b235aaf1ef0a; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install -e '.[dev,testing]' --constraint /opt/env-agent-inputs/constraints-5e9e782492abe769.txt

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:10:ceece21fae5e21f6b7bddc32742e7fff52640201a469185795dcac74c3a8737c; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
from pip._vendor.packaging.specifiers import SpecifierSet
version = subprocess.check_output(['/opt/venv/bin/python', '-c',
    'import platform; print(platform.python_version())'], text=True).strip()
if version.split('.')[:2] != ['3', '8']: raise RuntimeError(('Python version changed', version))
constraints = ['>=3.8']
if not any(version in SpecifierSet(spec) for spec in constraints): raise RuntimeError(('requires-python violated', version))
PY
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:11:0eb9510050806740897886ada8086f3f24a8faef33c4c2cba16705fbb6642fb7; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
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

RUN printf '%s\n' REPO_ENV_AGENT_STEP:12:0c8ea794ead20a5a3829f7da5ec4e6a9fe05973dc0ba1bf68cdba1c99964378b; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && cp -a /opt/env-agent-inputs/wheels/. /opt/env-agent-wheels/ # frozen-wheel-recipe:df199241d451213c58fcb38a966cb0cc26b3333cea8853551a26be292e84dba8

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:13:3ef346ce667f4a94406920878d1c7a8194a07078d7c5fbc61c70be3ed470018c; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI_FORCE_COLORS_PYTEST='--color yes'; major=$(python -c "import sys;print(sys.version_info[0])")
minor=$(python -c "import sys;print(sys.version_info[1])")
tox -m py${major}.${minor} --notest
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:14:bdaeca172aaf16e69f0263223f18d278044fbfd67771889877923e7ee1126d9a; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import hashlib, pathlib, shutil, subprocess
records = [{'path': '/workspace/.tox/.tmp/package/1/rstcheck-6.2.1.dev97+gb8ddb006f.tar.gz', 'sha256': '61d7d6854d11dfba86b137b580add194a0ff2cfb3e98670b9f37f6332dabea17', 'asset': 'local-archives/61d7d6854d11dfba86b137b580add194a0ff2cfb3e98670b9f37f6332dabea17/rstcheck-6.2.1.dev97+gb8ddb006f.tar.gz', 'interpreters': ['/workspace/.tox/py38/bin/python'], 'export_source': '/workspace/.tox/.pkg/dist/rstcheck-6.2.1.dev97+gb8ddb006f.tar.gz'}, {'path': '/workspace/.tox/.tmp/package/2/rstcheck-6.2.1.dev97+gb8ddb006f.tar.gz', 'sha256': '61d7d6854d11dfba86b137b580add194a0ff2cfb3e98670b9f37f6332dabea17', 'asset': 'local-archives/61d7d6854d11dfba86b137b580add194a0ff2cfb3e98670b9f37f6332dabea17/rstcheck-6.2.1.dev97+gb8ddb006f.tar.gz', 'interpreters': ['/workspace/.tox/py38-with-sphinx5/bin/python'], 'export_source': '/workspace/.tox/.pkg/dist/rstcheck-6.2.1.dev97+gb8ddb006f.tar.gz'}, {'path': '/workspace/.tox/.tmp/package/3/rstcheck-6.2.1.dev97+gb8ddb006f.tar.gz', 'sha256': '61d7d6854d11dfba86b137b580add194a0ff2cfb3e98670b9f37f6332dabea17', 'asset': 'local-archives/61d7d6854d11dfba86b137b580add194a0ff2cfb3e98670b9f37f6332dabea17/rstcheck-6.2.1.dev97+gb8ddb006f.tar.gz', 'interpreters': ['/workspace/.tox/py38-with-sphinx6/bin/python'], 'export_source': '/workspace/.tox/.pkg/dist/rstcheck-6.2.1.dev97+gb8ddb006f.tar.gz'}, {'path': '/workspace/.tox/.tmp/package/4/rstcheck-6.2.1.dev97+gb8ddb006f.tar.gz', 'sha256': '61d7d6854d11dfba86b137b580add194a0ff2cfb3e98670b9f37f6332dabea17', 'asset': 'local-archives/61d7d6854d11dfba86b137b580add194a0ff2cfb3e98670b9f37f6332dabea17/rstcheck-6.2.1.dev97+gb8ddb006f.tar.gz', 'interpreters': ['/workspace/.tox/py38-with-sphinx7/bin/python'], 'export_source': '/workspace/.tox/.pkg/dist/rstcheck-6.2.1.dev97+gb8ddb006f.tar.gz'}, {'path': '/workspace/.tox/.tmp/package/5/rstcheck-6.2.1.dev97+gb8ddb006f.tar.gz', 'sha256': '61d7d6854d11dfba86b137b580add194a0ff2cfb3e98670b9f37f6332dabea17', 'asset': 'local-archives/61d7d6854d11dfba86b137b580add194a0ff2cfb3e98670b9f37f6332dabea17/rstcheck-6.2.1.dev97+gb8ddb006f.tar.gz', 'interpreters': ['/workspace/.tox/py38-with-tomli/bin/python'], 'export_source': '/workspace/.tox/.pkg/dist/rstcheck-6.2.1.dev97+gb8ddb006f.tar.gz'}]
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

RUN printf '%s\n' REPO_ENV_AGENT_STEP:15:9a187a546d4805c7ed0f610ff4e8936e759568db58936051d4fbd003a40dd6f2; test -x /opt/tools/pip/bin/python && /opt/tools/pip/bin/python -m pip --version >/dev/null && test -x /opt/venv/bin/python && /opt/venv/bin/python --version >/dev/null
CMD ["/opt/venv/bin/python", "--version"]
