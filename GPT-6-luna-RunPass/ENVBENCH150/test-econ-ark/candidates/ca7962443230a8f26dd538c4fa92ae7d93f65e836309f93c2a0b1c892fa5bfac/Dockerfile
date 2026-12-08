# syntax=docker/dockerfile:1
FROM python:3.10-slim-bookworm@sha256:5be5aaecb962a41567bc8041f1e9e3432cb085b037fe057f9a562630b2e4b370
LABEL org.opencontainers.image.revision="d86eb935e005debb032875a89d5402bd170c9781"
WORKDIR /workspace
COPY source/ /workspace/
COPY inputs/ /opt/env-agent-inputs/
SHELL ["/bin/bash", "-euo", "pipefail", "-c"]

ENV PATH="/opt/venv/bin:/opt/env-agent-tools/bin:/usr/local/bin:/usr/local/sbin:/usr/sbin:/usr/bin:/sbin:/bin" \
    SHELL="/bin/bash" \
    VIRTUAL_ENV="/opt/venv"

RUN printf '%s\n' REPO_ENV_AGENT_STEP:0:899a56330ed4b47c3a56297c6aa7fe512aef09470c030b71611291b2f1ec0f8b; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && cp -a /opt/env-agent-inputs/wheels/. /opt/env-agent-wheels/ # frozen-wheel-recipe:83c3aad04ab02e98e08504feeffe4db63a54c88170fbc08c9751a2f778d70ceb

RUN printf '%s\n' REPO_ENV_AGENT_STEP:1:2a68b7d77d02f6a8c47a8760783990f4f1747e05100b03b2070542eea892f279; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends git && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends git) || (sleep 2 && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends git))

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:2:a68cab5cd8dbcb281340bfce91f56cdb7cdbacd2a3f08153873bbc7720ed29bc; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import hashlib, json, os, shutil, subprocess, sys
requirements = {'requires_history': True, 'requires_tags': True, 'tags_complete': True, 'tag_refs_sha256': 'ccdc8063819e194d1fef45dde9be5c419bd5761166fb31bb1bc6ce066f28e289', 'commit': 'd86eb935e005debb032875a89d5402bd170c9781'}
def fail(message):
    print(json.dumps({'stage': 'version_source_preflight', 'status': 'unavailable', 'error': message}), flush=True)
    raise SystemExit(2)
def git(*args):
    result = subprocess.run(['git', *args], text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if result.returncode:
        fail('Git metadata inspection failed: ' + result.stderr.strip())
    return result.stdout.strip()
if shutil.which('git') is None:
    fail('Git is required by the package version source but is not installed.')
if os.path.realpath(git('rev-parse', '--show-toplevel')) != os.path.realpath(os.getcwd()):
    fail('The package version source must use this checkout, not an enclosing Git repository.')
head = git('rev-parse', 'HEAD')
if requirements.get('commit') and head != requirements['commit']:
    fail('The version-source checkout differs from the pinned commit.')
shallow = git('rev-parse', '--is-shallow-repository')
if requirements['requires_history'] and shallow != 'false':
    fail('The package version source requires complete Git history. Reacquire the pinned source with its history and tags.')
tags = git('for-each-ref', '--format=%(refname) %(objectname)', 'refs/tags')
digest = hashlib.sha256(tags.encode()).hexdigest()
if requirements['requires_tags']:
    if requirements.get('tags_complete') is False:
        fail('Required version tags were not acquired. Reacquire the pinned source with its version metadata.')
    if requirements.get('tag_refs_sha256') and digest != requirements['tag_refs_sha256']:
        fail('Version tags differ from the acquired source snapshot.')
print(json.dumps({'stage': 'version_source_preflight', 'status': 'ready', 'commit': head,
                  'shallow': shallow == 'true', 'tag_count': len(tags.splitlines()), 'tag_refs_sha256': digest}))

PY
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:3:2c616a68be81cf84899b6961a8923c320c8765412a0f852a3c623756a56fc70e; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pip && /opt/tools/pip/bin/python -m pip install --no-input pip==25.1.1 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pip/bin/pip /opt/env-agent-tools/bin/pip

RUN printf '%s\n' REPO_ENV_AGENT_STEP:4:ab16f35e35d09db788bbd10d9d84f94fa88b402b51e182244ea47fe38a827b3b; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python -m venv /opt/venv

RUN printf '%s\n' REPO_ENV_AGENT_STEP:5:c4916c5b06510c5eb702a857e7843429e276670976de049c7d55ef6c8dee98a9; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install '.[dev]' --constraint /opt/env-agent-inputs/constraints-5e9e782492abe769.txt

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:6:3cedfbb9cf7a909a85a81b24acf1fdcf068d2d8d0123485554d6783162780a2e; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
from pip._vendor.packaging.specifiers import SpecifierSet
version = subprocess.check_output(['/opt/venv/bin/python', '-c',
    'import platform; print(platform.python_version())'], text=True).strip()
if version.split('.')[:2] != ['3', '10']: raise RuntimeError(('Python version changed', version))
constraints = ['>=3.10']
if not any(version in SpecifierSet(spec) for spec in constraints): raise RuntimeError(('requires-python violated', version))
PY
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:7:0eb9510050806740897886ada8086f3f24a8faef33c4c2cba16705fbb6642fb7; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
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

RUN printf '%s\n' REPO_ENV_AGENT_STEP:8:9237d12440ac33bd2272014a75e12a4b0011e2666b06baca6e20623c3bd0e20c; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && cp -a /opt/env-agent-inputs/wheels/. /opt/env-agent-wheels/ # frozen-wheel-recipe:742857ecdeaac3cf45c9e75c1f2d1242e6db7813f6ffaa2ed0aa6a7f85a7f996

RUN printf '%s\n' REPO_ENV_AGENT_STEP:9:9a187a546d4805c7ed0f610ff4e8936e759568db58936051d4fbd003a40dd6f2; test -x /opt/tools/pip/bin/python && /opt/tools/pip/bin/python -m pip --version >/dev/null && test -x /opt/venv/bin/python && /opt/venv/bin/python --version >/dev/null
CMD ["/opt/venv/bin/python", "--version"]
