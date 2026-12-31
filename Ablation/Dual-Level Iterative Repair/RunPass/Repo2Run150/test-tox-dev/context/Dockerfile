# syntax=docker/dockerfile:1
FROM python:3.11-slim-bookworm@sha256:239247b4474bd06f64928957080b8b3f0e6b889288c1d1c9cbe77ad489628254 AS rea-ci-base
USER 0:0
LABEL org.opencontainers.image.revision="d7405a6ed4f35d0ae525009cc1cd298fe2bc4bf4"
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
RUN printf '%s\n' REPO_ENV_AGENT_STEP:2:170dd5795d96bdfb0ba36303bad9aff0c6eaf665a8fa297162f20fd768377829; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export REA_FROZEN_APT_ARCHIVES=87f8bb117e9ec331e03d9db6e87015a15eb1daff473b2a03fa0ac96f59e03cef; /usr/local/bin/python -I -S /opt/env-agent-inputs/apt-installer.py 43977fcb12b9f3fd6213075b399e78ab48264eeb8fd545b188953bdafd041a44 87f8bb117e9ec331e03d9db6e87015a15eb1daff473b2a03fa0ac96f59e03cef 'mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends git && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends git) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends git))'

FROM rea-ci-step-2 AS rea-ci-step-3
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:3:a8a7a49c4565e08b0b5d9a67e25dd0e091788d7de9de701c8374018eaa679998; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import hashlib, json, os, shutil, subprocess, sys
requirements = {'requires_history': True, 'requires_tags': True, 'tags_complete': True, 'tag_refs_sha256': '167f5b4d71c85f7dabd335752cc7f09526c5a6eda9195f18baee83e301825938', 'commit': 'd7405a6ed4f35d0ae525009cc1cd298fe2bc4bf4'}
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

FROM rea-ci-step-3 AS rea-ci-step-4
RUN printf '%s\n' REPO_ENV_AGENT_STEP:4:fb9108a4a45d4b6fe37e04410fe682109e119ad6c5abb005bf3113ef6800caff; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export REA_FROZEN_APT_ARCHIVES=03cff399a48bd6e2bf09a5bc4f4c738fd2e829f9f7dba2bcc23062f75c0a8072; /usr/local/bin/python -I -S /opt/env-agent-inputs/apt-installer.py 09c34836ab102875612858167cf827b94108172452f88f22b7b07aaba6590fee 03cff399a48bd6e2bf09a5bc4f4c738fd2e829f9f7dba2bcc23062f75c0a8072 'mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends build-essential patch pkg-config && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential patch pkg-config) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential patch pkg-config))'

FROM rea-ci-step-4 AS rea-ci-step-5
RUN printf '%s\n' REPO_ENV_AGENT_STEP:5:2c616a68be81cf84899b6961a8923c320c8765412a0f852a3c623756a56fc70e; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pip && /opt/tools/pip/bin/python -m pip install --no-input pip==25.1.1 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pip/bin/pip /opt/env-agent-tools/bin/pip

FROM rea-ci-step-5 AS rea-ci-step-6
RUN printf '%s\n' REPO_ENV_AGENT_STEP:6:ab16f35e35d09db788bbd10d9d84f94fa88b402b51e182244ea47fe38a827b3b; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python -m venv /opt/venv

FROM rea-ci-step-6 AS rea-ci-step-7
RUN printf '%s\n' REPO_ENV_AGENT_STEP:7:f086cbad9c5c1957a8e1240a55eec04d9b7320ee0c45a7be83ffdc5c75d87eab; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/uv && /opt/tools/pip/bin/python -m pip --python /opt/tools/uv/bin/python install --no-input uv==0.6.17 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/uv/bin/uv /opt/env-agent-tools/bin/uv

FROM rea-ci-step-7 AS rea-ci-step-8
RUN printf '%s\n' REPO_ENV_AGENT_STEP:8:582c552861db404d075979a496a7e265395bdd9f3bf2290dd05e794c3d70903d; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export UV_PYTHON_DOWNLOADS=manual; /opt/tools/uv/bin/uv python install 3.13

FROM rea-ci-step-8 AS rea-ci-step-9
RUN printf '%s\n' REPO_ENV_AGENT_STEP:9:43c26b3e6a9d70180d23cf04b903710f4491e2d717fd0fae64c6f001e88e534e; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export GITHUB_ACTIONS=true; uv tool install --python-preference only-managed --python 3.13 tox --with tox-uv

FROM rea-ci-step-9 AS rea-ci-step-10
RUN printf '%s\n' REPO_ENV_AGENT_STEP:10:cd50db5f38c71ac725f12679c87a78882478b5c54b2a73a2958840e15d000f50; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export GITHUB_ACTIONS=true; export UV_PYTHON_DOWNLOADS=manual; uv python install --python-preference only-managed 3.11

FROM rea-ci-step-10 AS rea-ci-step-11
RUN printf '%s\n' REPO_ENV_AGENT_STEP:11:1e15aa6c6848868ba49b5eeeb08be6df40ceddb4a9e574dcb8e634cbdc8d0be9; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export UV_PROJECT_ENVIRONMENT=/opt/venv; export UV_PYTHON=/usr/local/bin/python; export UV_PYTHON_DOWNLOADS=never; /opt/tools/uv/bin/uv sync --python /usr/local/bin/python --group dev --group test --exclude-newer=2024-12-10T01:41:30Z

FROM rea-ci-step-11 AS rea-ci-step-12
RUN printf '%s\n' REPO_ENV_AGENT_STEP:12:060a288e41804f822e931c67b94bdc41f313f1d8556ed5aec9c6d7cdcc343520; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/tox && /opt/tools/pip/bin/python -m pip --python /opt/tools/tox/bin/python install --no-input tox==4.25.0 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/tox/bin/tox /opt/env-agent-tools/bin/tox

FROM rea-ci-step-12 AS rea-ci-step-13
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:13:7ff95b036a61137a8d20d5a47acc6ab4806b143f0cf17f34a0bda5a9c5c8e278; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PYTHONHOME=''; export PYTHONNOUSERSITE=1; export PYTHONPATH=''; /opt/tools/tox/bin/python -I -c 'def runtime_tool_probe(tool, modules, installer_python=None):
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

runtime_tool_probe('"'"'tox'"'"', ['"'"'tox.tox_env.python.pip.pip_install'"'"', '"'"'tox.session.run'"'"'], installer_python="/opt/tools/pip/bin/python")'
REPO_ENV_STEP

FROM rea-ci-step-13 AS rea-ci-step-14
RUN printf '%s\n' REPO_ENV_AGENT_STEP:14:ef453e1721942c13725ecb8cfcba82648147bd54e83b68e8cf90df6714c42f39; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_EXCLUDE_NEWER+set}" != set ]; then export UV_EXCLUDE_NEWER=2024-12-10T01:41:30Z; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export GITHUB_ACTIONS=true; tox run -vv --notest --skip-missing-interpreters false -e 3.11

FROM rea-ci-step-14 AS rea-ci-step-15
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:15:3282bb7f3b32822d5dca97da76824fc3d9da245dbdfc051b6fa3dc55a789959c; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
from pip._vendor.packaging.specifiers import SpecifierSet
version = subprocess.check_output(['/opt/venv/bin/python', '-c',
    'import platform; print(platform.python_version())'], text=True).strip()
if version.split('.')[:2] != ['3', '11']: raise RuntimeError(('Python version changed', version))
constraints = ['>=3.9']
if not any(version in SpecifierSet(spec) for spec in constraints): raise RuntimeError(('requires-python violated', version))
PY
REPO_ENV_STEP

FROM rea-ci-step-15 AS rea-ci-step-16
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:16:0eb9510050806740897886ada8086f3f24a8faef33c4c2cba16705fbb6642fb7; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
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

FROM rea-ci-step-16 AS rea-ci-step-17
RUN printf '%s\n' REPO_ENV_AGENT_STEP:17:edc211682e0e6ca4357c6690b625682633cd54b141df942ad37bb818817e4b85; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export DIFF_AGAINST=HEAD; export GITHUB_ACTIONS=true; export PYTEST_ADDOPTS='-vv --durations=20'; export UV_NO_SYNC=1; command -v tox >/dev/null 2>&1 || ( /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install --no-input tox==4.25.0 )

FROM rea-ci-step-17 AS rea-ci-step-18
RUN printf '%s\n' REPO_ENV_AGENT_STEP:18:4b80a65f5a6b0ffc67694d2e10c0c73fd52e4b93d5850c9dbabc1c032711b6c5; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && cp -a /opt/env-agent-inputs/wheels/. /opt/env-agent-wheels/ # frozen-wheel-recipe:36f0cb4e33b915051f7614985f11fa1fae895c1216808373160e5b406639637e

FROM rea-ci-step-18 AS rea-ci-step-19
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:19:1a621c2456766a48038a437c38361e65c5c202f6f3889a1921372efd53855bc9; REA_FROZEN_WHEEL_BINDINGS=83d947c760076f1c202d37085f8e5d3066d03465cb5b488ba17fbb835103d72c /usr/local/bin/python -I -S /opt/env-agent-inputs/wheel-installer.py --step prepare-native-tests-1 'if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR='"'"''"'"'; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_EXCLUDE_NEWER+set}" != set ]; then export UV_EXCLUDE_NEWER=2024-12-10T01:41:30Z; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export DIFF_AGAINST=HEAD; export GITHUB_ACTIONS=true; export PYTEST_ADDOPTS='"'"'-vv --durations=20'"'"'; export REA_FROZEN_WHEEL_BINDINGS=83d947c760076f1c202d37085f8e5d3066d03465cb5b488ba17fbb835103d72c; export UV_NO_SYNC=1; /usr/local/bin/python - <<'"'"'REA_TOX_PREPARE'"'"'
# argv: ["tox", "run", "-e", "3.11"]
def check_tox_preparation(folder):
    """Missing/failed receipts cannot turn a successful wrapper into a checkpoint."""
    import json
    from pathlib import Path

    try:
        paths = list(Path(folder).glob('"'"'*.json'"'"'))
        if not 1 <= len(paths) <= 1024:
            raise ValueError('"'"'no bounded tox environment completion receipts'"'"')
        values = []
        selected = set()
        for path in paths:
            if path.stat().st_size > 256_000:
                raise ValueError('"'"'oversized tox preparation receipt'"'"')
            record = json.loads(path.read_text())
            environments = record.get('"'"'environments'"'"')
            names = record.get('"'"'selected'"'"')
            if (record.get('"'"'schema_version'"'"') != 2 or not isinstance(names, list) or not 1 <= len(names) <= 1024
                    or not all(isinstance(name, str) and name for name in names) or not isinstance(environments, list)
                    or not 1 <= len(environments) <= 1024):
                raise ValueError('"'"'invalid tox preparation receipt'"'"')
            requested = set(names)
            selected.update(requested)
            for item in environments:
                if (not isinstance(item, dict) or not isinstance(item.get('"'"'name'"'"'), str)
                        or item['"'"'name'"'"'] not in requested or type(item.get('"'"'platform_excluded'"'"', False)) is not bool
                        or type(item.get('"'"'prepared'"'"')) is not bool or type(item.get('"'"'failed'"'"')) is not bool):
                    raise ValueError('"'"'invalid tox environment completion'"'"')
            values.extend(environments)
        prepared = {item['"'"'name'"'"'] for item in values if item['"'"'prepared'"'"']}
        excluded = {item['"'"'name'"'"'] for item in values if item.get('"'"'platform_excluded'"'"') is True}
        unprepared = {item['"'"'name'"'"'] for item in values if not item['"'"'prepared'"'"'] and not item.get('"'"'platform_excluded'"'"')}
        missing = (selected - prepared - excluded) | (selected & unprepared)
        if missing:
            raise ValueError('"'"'required tox environments not prepared: '"'"' + '"'"', '"'"'.join(sorted(missing)))
        if any(item['"'"'failed'"'"'] for item in values) or not prepared:
            raise ValueError('"'"'tox did not prepare a nonempty set of environments successfully'"'"')
    except (OSError, ValueError, TypeError, AttributeError) as exc:
        print('"'"'[repo-env-prepare] Unverified tox preparation: '"'"' + str(exc), flush=True)
        return 86
    print('"'"'[repo-env-prepare] Verified tox environment preparation: '"'"' +
          '"'"', '"'"'.join(sorted(prepared)), flush=True)
    return 0

def missing_tox_pythons(folder):
    """Only repair concrete CPython discovery failures in the native selection."""
    import json
    import re
    from pathlib import Path

    versions = set()
    selected, observed = set(), set()
    paths = list(Path(folder).glob('"'"'*.json'"'"'))
    if not 1 <= len(paths) <= 1024:
        return []
    for path in paths:
        if path.stat().st_size > 256_000:
            return []
        record = json.loads(path.read_text())
        if record.get('"'"'schema_version'"'"') != 2:
            return []
        selected.update(record['"'"'selected'"'"'])
        for item in record['"'"'environments'"'"']:
            observed.add(item['"'"'name'"'"'])
            if item.get('"'"'platform_excluded'"'"') or item['"'"'prepared'"'"'] and not item['"'"'failed'"'"']:
                continue
            specs = item.get('"'"'missing_python'"'"')
            if not isinstance(specs, list) or len(specs) != 1 or not isinstance(specs[0], str):
                return []
            # tox 4 uses py310; tox 3 and explicit base_python commonly use python3.10.
            match = re.fullmatch(r'"'"'py(3)([0-9]+)|(?:python|cpython)?(3\.[0-9]+(?:\.[0-9]+)?)'"'"', specs[0])
            if not match:
                return []
            versions.add(match[3] or (match[1] + '"'"'.'"'"' + match[2]))
    return sorted(versions) if selected == observed else []

def provision_tox_python(version, *, uv='"'"'/opt/tools/uv/bin/uv'"'"', directory='"'"'/opt/env-agent-python'"'"',
                         bin_directory='"'"'/opt/env-agent-tools/bin'"'"'):
    """Publish only a verified, version-qualified CPython, without replacing any executable."""
    import json
    import os
    from pathlib import Path
    import re
    import shlex
    import subprocess
    import tempfile

    if not re.fullmatch(r'"'"'3\.[0-9]+(?:\.[0-9]+)?'"'"', version):
        raise ValueError('"'"'Expected a concrete CPython version'"'"')
    alias = Path(bin_directory) / ('"'"'python'"'"' + version)
    if bin_directory not in os.environ.get('"'"'PATH'"'"', '"'"''"'"').split(os.pathsep) or not os.access(uv, os.X_OK):
        return False
    if os.path.lexists(alias):
        return False  # Native discovery already tried this PATH. Never replace an existing launcher.
    store = Path(directory).resolve()
    env = dict(os.environ, UV_PYTHON_INSTALL_DIR=str(store), UV_PYTHON_BIN_DIR=str(store / '"'"'.bin'"'"'),
               UV_NO_CONFIG='"'"'true'"'"', UV_NATIVE_TLS='"'"'true'"'"', UV_PYTHON_DOWNLOADS='"'"'manual'"'"')
    subprocess.run([uv, '"'"'python'"'"', '"'"'install'"'"', version], env=env, check=True)
    found = subprocess.check_output([uv, '"'"'python'"'"', '"'"'find'"'"', '"'"'--managed-python'"'"', '"'"'--no-python-downloads'"'"', version],
                                   env=env, universal_newlines=True).strip()
    executable = Path(found).resolve()
    if store not in executable.parents or not executable.is_file():
        raise RuntimeError('"'"'Managed Python resolved outside its installation directory: '"'"' + found)
    identity = json.loads(subprocess.check_output([str(executable), '"'"'-I'"'"', '"'"'-S'"'"', '"'"'-c'"'"',
        '"'"'import json, sys; print(json.dumps([sys.implementation.name, list(sys.version_info[:3])]))'"'"'],
        env=env, universal_newlines=True))
    expected = list(map(int, version.split('"'"'.'"'"')))
    if identity[0] != '"'"'cpython'"'"' or identity[1][:len(expected)] != expected:
        raise RuntimeError('"'"'Managed interpreter does not satisfy CPython '"'"' + version)
    # Execute the real binary so venv resolves its home correctly. Publish an
    # already-complete file atomically, including when native setups overlap.
    alias.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode='"'"'w'"'"', dir=str(alias.parent)) as temporary:
        temporary.write('"'"'#!/bin/sh\nexec '"'"' + shlex.quote(str(executable)) + '"'"' "$@"\n'"'"')
        temporary.flush()
        os.fchmod(temporary.fileno(), 0o755)
        try:
            os.link(temporary.name, str(alias))
        except FileExistsError:
            pass  # A concurrent publisher won. Native tox must still verify it.
    print('"'"'[repo-env-prepare] CPython {} available as {} ({})'"'"'.format(version, alias, executable), flush=True)
    return True

def run_tox_preparation(args, env, receipts):
    """Retry unchanged --notest once after repairing observed interpreter discovery."""
    import subprocess

    code = subprocess.call(args, env=env)
    versions = missing_tox_pythons(receipts)
    if versions and all(provision_tox_python(version) for version in versions):
        # Discard the first process'"'"'s discovery caches and keep its failed
        # receipts separate from the second process'"'"'s complete selection.
        receipts = receipts.parent / '"'"'retry-receipts'"'"'
        receipts.mkdir()
        code = subprocess.call(args, env=dict(env, REPO_ENV_TOX_PREPARATION_RECEIPTS=str(receipts)))
    return code if code else check_tox_preparation(receipts)

import os, pathlib, subprocess, tempfile
with tempfile.TemporaryDirectory(prefix="rea-tox-prepare-") as folder:
    pathlib.Path(folder, "sitecustomize.py").write_text('"'"'import importlib.machinery, importlib.util, os, sys\npaths = [p for p in sys.path if os.path.realpath(p) != os.path.realpath(os.path.dirname(__file__))]\nspec = importlib.machinery.PathFinder.find_spec("sitecustomize", paths)\nif spec is not None:\n    spec.loader.exec_module(importlib.util.module_from_spec(spec))\ndef local_archive_size_limit(path):\n    # A binary wheel may occupy the entire existing 512 MiB retention budget.\n    return (512 if str(path).endswith(\'"'"'.whl\'"'"') else 128) * 1024 * 1024\n\ndef retain_local_archive(path, store=\'"'"'/opt/env-agent-local-archives\'"'"', workspace=\'"'"'/workspace\'"'"'):\n    """Copy a local archive into a bounded, content-addressed store atomically."""\n    import fcntl\n    import hashlib\n    import os\n    from pathlib import Path\n    import stat\n    import time\n    import uuid\n\n    path, workspace, store = Path(path), Path(workspace), Path(store)\n    if not path.is_absolute() or not str(path).endswith((\'"'"'.tar.gz\'"'"', \'"'"'.zip\'"'"', \'"'"'.whl\'"'"')):\n        return None\n    try:\n        relative = path.relative_to(workspace)\n    except ValueError:\n        return None\n    if \'"'"'..\'"'"' in relative.parts or not relative.parts:\n        raise ValueError(\'"'"'Local archive path escaped workspace\'"'"')\n    flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK\n\n    def directory(path, create=False):\n        if not path.is_absolute() or \'"'"'..\'"'"' in path.parts:\n            raise ValueError(\'"'"'Archive store requires an absolute, confined path\'"'"')\n        fd = os.open(\'"'"'/\'"'"', flags | os.O_DIRECTORY)\n        try:\n            for part in path.parts[1:]:\n                if create:\n                    try:\n                        os.mkdir(part, 0o755, dir_fd=fd)\n                    except FileExistsError:\n                        pass\n                child = os.open(part, flags | os.O_DIRECTORY, dir_fd=fd)\n                os.close(fd)\n                fd = child\n            return fd\n        except BaseException:\n            os.close(fd)\n            raise\n\n    source_dir = directory(path.parent)\n    try:\n        source_fd = os.open(path.name, flags, dir_fd=source_dir)\n    finally:\n        os.close(source_dir)\n    with os.fdopen(source_fd, \'"'"'rb\'"'"') as source:\n        before = os.fstat(source.fileno())\n        limit = local_archive_size_limit(path)\n        if not stat.S_ISREG(before.st_mode) or before.st_size > limit:\n            raise ValueError(\'"'"'Local archive must be a regular file of at most %d MiB\'"'"' % (limit >> 20))\n        root_fd = directory(store, create=True)\n        lock_fd, temp_name = None, None\n        try:\n            # Create once, then open the existing lock without O_CREAT. Some\n            # filesystems return ENOENT for simultaneous non-exclusive creates.\n            lock_flags = os.O_WRONLY | os.O_NOFOLLOW | os.O_NONBLOCK\n            try:\n                lock_fd = os.open(\'"'"'.lock\'"'"', lock_flags | os.O_CREAT | os.O_EXCL, 0o600, dir_fd=root_fd)\n            except FileExistsError:\n                lock_fd = os.open(\'"'"'.lock\'"'"', lock_flags, dir_fd=root_fd)\n            if not stat.S_ISREG(os.fstat(lock_fd).st_mode):\n                raise ValueError(\'"'"'Invalid archive store lock\'"'"')\n            deadline = time.monotonic() + 5\n            while True:\n                try:\n                    fcntl.flock(lock_fd, fcntl.LOCK_EX | fcntl.LOCK_NB)\n                    break\n                except BlockingIOError:\n                    if time.monotonic() >= deadline:\n                        raise ValueError(\'"'"'Local archive store lock timed out\'"'"')\n                    time.sleep(0.02)\n            temporary = \'"'"'.capture-\'"'"' + uuid.uuid4().hex\n            target_fd = os.open(temporary, os.O_CREAT | os.O_EXCL | os.O_WRONLY | os.O_NOFOLLOW,\n                                0o644, dir_fd=root_fd)\n            temp_name = temporary  # Only remove files created by this invocation.\n            checksum, size = hashlib.sha256(), 0\n            with os.fdopen(target_fd, \'"'"'wb\'"'"') as target:\n                for block in iter(lambda: source.read(1024 * 1024), b\'"'"'\'"'"'):\n                    size += len(block)\n                    if size > limit:\n                        raise ValueError(\'"'"'Local archive exceeded its size limit during capture\'"'"')\n                    checksum.update(block)\n                    target.write(block)\n            after = os.fstat(source.fileno())\n            identity = lambda s: (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns)\n            if identity(before) != identity(after) or size != before.st_size:\n                raise ValueError(\'"'"'Local archive changed during capture\'"'"')\n            digest = checksum.hexdigest()\n            entries = os.listdir(root_fd)\n            retained_bytes, retained_count = 0, 0\n            for name in entries:\n                if name.startswith(\'"'"'.\'"'"'):\n                    continue\n                stored_fd = os.open(name, flags | os.O_DIRECTORY, dir_fd=root_fd)\n                try:\n                    for filename in os.listdir(stored_fd):\n                        info = os.stat(filename, dir_fd=stored_fd, follow_symlinks=False)\n                        if not stat.S_ISREG(info.st_mode):\n                            raise ValueError(\'"'"'Invalid object in local archive store\'"'"')\n                        retained_bytes += info.st_size\n                        retained_count += 1\n                finally:\n                    os.close(stored_fd)\n            # Account filenames too: equal bytes under new names cannot bypass limits.\n            existing_asset = False\n            if digest in entries:\n                stored_fd = os.open(digest, flags | os.O_DIRECTORY, dir_fd=root_fd)\n                try:\n                    existing_asset = path.name in os.listdir(stored_fd)\n                finally:\n                    os.close(stored_fd)\n            if not existing_asset and (retained_count >= 256 or retained_bytes + size > 512 * 1024 * 1024):\n                raise ValueError(\'"'"'Local archive store exceeds 256 files or 512 MiB\'"'"')\n            if digest not in entries:\n                # Bound disk use across intermediate builds as well as final inputs.\n                if len([name for name in entries if not name.startswith(\'"'"'.\'"'"')]) >= 128:\n                    raise ValueError(\'"'"'Local archive store exceeds 128 content identities\'"'"')\n                os.mkdir(digest, 0o755, dir_fd=root_fd)\n            content_fd = os.open(digest, flags | os.O_DIRECTORY, dir_fd=root_fd)\n            try:\n                # link is atomic and never replaces an existing asset or follows a link.\n                try:\n                    os.link(temp_name, path.name, src_dir_fd=root_fd, dst_dir_fd=content_fd)\n                except FileExistsError:\n                    existing_fd = os.open(path.name, flags, dir_fd=content_fd)\n                    with os.fdopen(existing_fd, \'"'"'rb\'"'"') as existing:\n                        info = os.fstat(existing.fileno())\n                        if not stat.S_ISREG(info.st_mode) or info.st_size != size:\n                            raise ValueError(\'"'"'Retained local archive is corrupt\'"'"')\n                        observed = hashlib.sha256()\n                        for block in iter(lambda: existing.read(1024 * 1024), b\'"'"'\'"'"'):\n                            observed.update(block)\n                        if observed.hexdigest() != digest:\n                            raise ValueError(\'"'"'Retained local archive is corrupt\'"'"')\n            finally:\n                os.close(content_fd)\n            return {\'"'"'sha256\'"'"': digest, \'"'"'path\'"'"': str(path), \'"'"'bytes\'"'"': size,\n                    \'"'"'retained\'"'"': str(store / digest / path.name)}\n        finally:\n            if temp_name is not None:\n                os.unlink(temp_name, dir_fd=root_fd)\n            if lock_fd is not None:\n                os.close(lock_fd)\n            os.close(root_fd)\n\ndef _physical_environment_sites(sites, *, issues=None, alias_evidence=None):\n    """Collapse only proven site aliases within one prefix, before scanning distributions.\n\n    Also embedded in the standalone wheel and tox installers. Keep unproven\n    directories separate even if their direct URL files have identical bytes.\n    """\n    import os\n    import stat\n\n    sites = sorted(sites)\n    issues = issues if issues is not None else []\n    aliases, physical = {}, {}\n    alias_evidence = alias_evidence if alias_evidence is not None else {}\n    for site in sites:\n        prefix = site.parent.parent.parent\n        try:\n            info = site.stat()\n            if not info.st_ino:\n                continue  # No usable physical identity; retain the observation.\n            physical.setdefault((prefix, info.st_dev, info.st_ino), []).append(site)\n        except OSError as exc:\n            issues.append({\'"'"'path\'"'"': str(site), \'"'"'error\'"'"': type(exc).__name__,\n                           \'"'"'operation\'"'"': \'"'"'directory_identity\'"'"'})\n    for (prefix, device, inode), group in physical.items():\n        if len(group) < 2:\n            continue\n        try:\n            # Prefer the physical target within this prefix, not a shortened\n            # version alias. Fall back deterministically for bind-mounted sites.\n            resolved_prefix = prefix.resolve(strict=True)\n            def preference(site):\n                native = resolved_prefix / site.relative_to(prefix)\n                return (site.resolve(strict=True) != native,\n                        site.parent.parent.name != \'"'"'lib\'"'"', str(site))\n            primary = min(group, key=preference)\n            for site in group:\n                if site == primary:\n                    continue\n                alias_stat, primary_stat = site.stat(), primary.stat()\n                if (not stat.S_ISDIR(alias_stat.st_mode) or not stat.S_ISDIR(primary_stat.st_mode)\n                        or (alias_stat.st_dev, alias_stat.st_ino) != (device, inode)\n                        or not os.path.samestat(alias_stat, primary_stat) or not site.samefile(primary)):\n                    raise ValueError(\'"'"'Directory identity changed during observation\'"'"')\n                aliases[str(site)] = str(primary)\n                alias_evidence[str(site)] = {\n                    \'"'"'primary\'"'"': str(primary), \'"'"'method\'"'"': \'"'"'samefile\'"'"',\n                    \'"'"'alias_stat\'"'"': {\'"'"'device\'"'"': alias_stat.st_dev, \'"'"'inode\'"'"': alias_stat.st_ino},\n                    \'"'"'primary_stat\'"'"': {\'"'"'device\'"'"': primary_stat.st_dev, \'"'"'inode\'"'"': primary_stat.st_ino},\n                    \'"'"'alias_realpath\'"'"': str(site.resolve(strict=True)),\n                    \'"'"'primary_realpath\'"'"': str(primary.resolve(strict=True))}\n        except (OSError, ValueError, RuntimeError) as exc:\n            # Partial alias proof must not suppress any member of this group.\n            for site in group:\n                aliases.pop(str(site), None)\n                alias_evidence.pop(str(site), None)\n            issues.append({\'"'"'paths\'"'"': [str(site) for site in group],\n                           \'"'"'operation\'"'"': \'"'"'directory_alias\'"'"', \'"'"'error\'"'"': type(exc).__name__,\n                           \'"'"'message\'"'"': str(exc)[:500]})\n    return [site for site in sites if str(site) not in aliases], aliases\n\ndef local_archive_installation_receipt(metadata, *, capture=None, interpreter=None,\n                                       store=\'"'"'/opt/env-agent-local-archives\'"'"'):\n    """Bind a successful native install to bytes observed before AND after it.\n\n    The sidecar never edits installer metadata. Readers authenticate it against\n    the current METADATA, RECORD and direct_url files; stale installs cannot\n    borrow another environment\'"'"'s receipt. This function is also embedded in\n    native preparation launchers, including Python 3.7 launchers.\n    """\n    import hashlib\n    import json\n    import os\n    from pathlib import Path\n    import re\n    import stat\n    import uuid\n    from email.parser import BytesParser\n    from urllib.parse import unquote, urlsplit\n\n    metadata = Path(metadata).resolve()\n    match = re.fullmatch(r\'"'"'(.+)/lib/python[^/]+/site-packages/[^/]+\\.dist-info\'"'"', str(metadata))\n    if not match:\n        return None\n    owner = match[1] + \'"'"'/bin/python\'"'"'\n    if interpreter is not None and str(Path(interpreter).parent / \'"'"'python\'"'"') != owner:\n        raise ValueError(\'"'"'Archive installation interpreter mismatch\'"'"')\n\n    def read(path, limit):\n        with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), \'"'"'rb\'"'"') as stream:\n            info = os.fstat(stream.fileno())\n            if not stat.S_ISREG(info.st_mode) or info.st_size > limit:\n                raise ValueError(\'"'"'Invalid archive installation evidence file\'"'"')\n            data = stream.read(limit + 1)\n            after = os.fstat(stream.fileno())\n            if len(data) > limit or (info.st_size, info.st_mtime_ns, info.st_ctime_ns) != (\n                    after.st_size, after.st_mtime_ns, after.st_ctime_ns):\n                raise ValueError(\'"'"'Archive installation evidence changed during observation\'"'"')\n            return data, {\'"'"'sha256\'"'"': hashlib.sha256(data).hexdigest(),\n                          \'"'"'bytes\'"'"': len(data), \'"'"'mtime_ns\'"'"': info.st_mtime_ns}\n\n    store = Path(store)\n    receipts = store / \'"'"'.installations\'"'"'\n    key = hashlib.sha256(str(metadata).encode()).hexdigest() + \'"'"'.json\'"'"'\n    target = receipts / key\n    if capture is None and not target.exists():\n        return None\n    for parent in (store, receipts):\n        if parent.is_symlink():\n            raise ValueError(\'"'"'Archive receipt directory is a symlink\'"'"')\n    files, content = {}, {}\n    for filename in (\'"'"'METADATA\'"'"', \'"'"'RECORD\'"'"', \'"'"'direct_url.json\'"'"'):\n        content[filename], files[filename] = read(metadata / filename, 8 * 1024 * 1024)\n    origin = json.loads(content[\'"'"'direct_url.json\'"'"'])\n    if (not isinstance(origin, dict) or not isinstance(origin.get(\'"'"'url\'"'"'), str)\n            or not isinstance(origin.get(\'"'"'archive_info\'"'"'), dict)):\n        raise ValueError(\'"'"'Invalid local archive installation metadata\'"'"')\n    url = urlsplit(origin.get(\'"'"'url\'"'"', \'"'"'\'"'"'))\n    path = unquote(url.path)\n    if (url.scheme != \'"'"'file\'"'"' or url.netloc or url.query or url.fragment\n            or \'"'"'archive_info\'"'"' not in origin or \'"'"'..\'"'"' in Path(path).parts):\n        raise ValueError(\'"'"'Archive installation origin is not a local archive\'"'"')\n    parsed = BytesParser().parsebytes(content[\'"'"'METADATA\'"'"'], headersonly=True)\n    binding = {\'"'"'interpreter\'"'"': owner, \'"'"'metadata_path\'"'"': str(metadata / \'"'"'METADATA\'"'"'),\n               \'"'"'name\'"'"': str(parsed.get(\'"'"'Name\'"'"', \'"'"'\'"'"')), \'"'"'version\'"'"': str(parsed.get(\'"'"'Version\'"'"', \'"'"'\'"'"')),\n               \'"'"'path\'"'"': path}\n    if capture is not None:\n        if (capture.get(\'"'"'path\'"'"') != path or not re.fullmatch(\'"'"'[a-f0-9]{64}\'"'"', capture.get(\'"'"'sha256\'"'"', \'"'"'\'"'"'))\n                or not binding[\'"'"'name\'"'"'] or not binding[\'"'"'version\'"'"']):\n            raise ValueError(\'"'"'Installed archive does not match the captured input\'"'"')\n        receipt = {\'"'"'schema_version\'"'"': 1, **binding, \'"'"'sha256\'"'"': capture[\'"'"'sha256\'"'"'], \'"'"'files\'"'"': files}\n        declared = origin[\'"'"'archive_info\'"'"'].get(\'"'"'hashes\'"'"', {}).get(\'"'"'sha256\'"'"')\n        legacy = origin[\'"'"'archive_info\'"'"'].get(\'"'"'hash\'"'"', \'"'"'\'"'"')\n        if not declared and legacy.startswith(\'"'"'sha256=\'"'"'):\n            declared = legacy.split(\'"'"'=\'"'"', 1)[1]\n        if declared and declared != receipt[\'"'"'sha256\'"'"']:\n            raise ValueError(\'"'"'Installer hash conflicts with captured archive\'"'"')\n        receipts.mkdir(parents=True, exist_ok=True)\n        temporary = receipts / (\'"'"'.pending-\'"'"' + uuid.uuid4().hex)\n        try:\n            with temporary.open(\'"'"'x\'"'"') as stream:\n                json.dump(receipt, stream, sort_keys=True)\n            os.replace(temporary, target)\n        finally:\n            if temporary.exists():\n                temporary.unlink()\n    else:\n        receipt = json.loads(read(target, 16384)[0])\n        def same_files(expected):\n            if not isinstance(expected, dict) or expected.keys() != files.keys():\n                return False\n            for name, actual in files.items():\n                before = expected[name]\n                if not isinstance(before, dict) or any(before.get(k) != actual[k] for k in (\'"'"'sha256\'"'"', \'"'"'bytes\'"'"')):\n                    return False\n                stamp = before.get(\'"'"'mtime_ns\'"'"')\n                # OCI/Docker layer export truncates subsecond mtimes. Accept\n                # only that exact precision loss, never different content or a\n                # changed second. Hashes and installation ownership stay exact.\n                if not isinstance(stamp, int) or actual[\'"'"'mtime_ns\'"'"'] not in (stamp, stamp // 1000000000 * 1000000000):\n                    return False\n            return True\n        if (not isinstance(receipt, dict) or receipt.get(\'"'"'schema_version\'"'"') != 1 or not same_files(receipt.get(\'"'"'files\'"'"'))\n                or any(receipt.get(k) != v for k, v in binding.items())\n                or not re.fullmatch(\'"'"'[a-f0-9]{64}\'"'"', receipt.get(\'"'"'sha256\'"'"', \'"'"'\'"'"'))):\n            raise ValueError(\'"'"'Stale or mismatched archive installation receipt\'"'"')\n    declared = origin[\'"'"'archive_info\'"'"'].get(\'"'"'hashes\'"'"', {}).get(\'"'"'sha256\'"'"')\n    legacy = origin[\'"'"'archive_info\'"'"'].get(\'"'"'hash\'"'"', \'"'"'\'"'"')\n    if not declared and legacy.startswith(\'"'"'sha256=\'"'"'):\n        declared = legacy.split(\'"'"'=\'"'"', 1)[1]\n    if declared and declared != receipt[\'"'"'sha256\'"'"']:\n        raise ValueError(\'"'"'Installer hash conflicts with captured archive\'"'"')\n    return {\'"'"'schema_version\'"'"': 1, \'"'"'status\'"'"': \'"'"'verified\'"'"', **binding, \'"'"'sha256\'"'"': receipt[\'"'"'sha256\'"'"']}\n\ndef record_archive_installation(captures, interpreter):\n    """Seal receipts only after the native installer returned successfully."""\n    import json\n    from pathlib import Path\n    from urllib.parse import unquote, urlsplit\n    root = Path(interpreter).parent.parent\n    sites, _ = _physical_environment_sites(root.glob(\'"'"'lib/python*/site-packages\'"'"'))\n    for capture in captures:\n        after = retain_local_archive(capture[\'"'"'path\'"'"'])\n        if not after or after[\'"'"'sha256\'"'"'] != capture[\'"'"'sha256\'"'"']:\n            raise ValueError(\'"'"'Local archive changed while the native installer consumed it\'"'"')\n        found = []\n        for site in sites:\n            for metadata in site.glob(\'"'"'*.dist-info\'"'"'):\n                direct = metadata / \'"'"'direct_url.json\'"'"'\n                if not direct.is_file() or direct.is_symlink() or direct.stat().st_size > 8192:\n                    continue\n                origin = json.loads(direct.read_text())\n                url = urlsplit(origin.get(\'"'"'url\'"'"', \'"'"'\'"'"'))\n                if url.scheme == \'"'"'file\'"'"' and not url.netloc and unquote(url.path) == capture[\'"'"'path\'"'"']:\n                    found.append(metadata)\n        if len(found) != 1:\n            raise ValueError(\'"'"'Native installation has no unique observed distribution for the captured archive\'"'"')\n        local_archive_installation_receipt(found[0], capture=capture, interpreter=str(interpreter))\n\ndef install_tox_archive_capture():\n    """Observe tox 3/4 package inputs before installation and native cleanup.\n\n    Applies to every environment, package environment and installer, including\n    multiple environments in one tox invocation. Native arguments, return values,\n    exceptions, package bytes and installation metadata are left intact.\n    """\n    import functools\n    import sys\n    try:\n        from tox.tox_env.python.runner import PythonRun\n    except ImportError:\n        try:\n            from importlib import import_module\n            VirtualEnv = import_module(\'"'"'tox.venv\'"'"').VirtualEnv\n        except ImportError:\n            return  # Unknown runners retain ordinary file/hash verification.\n        original = getattr(VirtualEnv, \'"'"'install_pkg\'"'"', None)\n        if not callable(original) or getattr(original, \'"'"'_repo_env_archive_capture\'"'"', False):\n            return\n\n        @functools.wraps(original)\n        def install_pkg(self, path, *args, **kwargs):\n            capture = None\n            try:\n                capture = retain_local_archive(path)\n            except (OSError, ValueError, TypeError) as exc:\n                print(\'"'"'[repo-env-archive] Could not retain local package: \'"'"' + str(exc)[:500],\n                      file=sys.stderr, flush=True)\n            result = original(self, path, *args, **kwargs)\n            if capture is not None and result is not False:\n                try:\n                    record_archive_installation([capture], self.envconfig.envpython)\n                except (OSError, ValueError, TypeError) as exc:\n                    print(\'"'"'[repo-env-archive] Could not bind local installation: \'"'"' + str(exc)[:500],\n                          file=sys.stderr, flush=True)\n            return result\n\n        install_pkg._repo_env_archive_capture = True\n        VirtualEnv.install_pkg = install_pkg\n        return\n    # Observe the actual installer boundary, including tox plugins (e.g. uv).\n    # Packaging alone does not prove which environment consumed those bytes.\n    from tox.tox_env.api import ToxEnv\n    install = getattr(ToxEnv, \'"'"'_install\'"'"', None)\n    if callable(install) and not getattr(install, \'"'"'_repo_env_archive_capture\'"'"', False):\n        @functools.wraps(install)\n        def install_packages(self, arguments, *args, **kwargs):\n            captures = []\n            if isinstance(arguments, (list, tuple)):\n                for package in arguments:\n                    path = getattr(package, \'"'"'path\'"'"', None)\n                    if path is not None:\n                        try:\n                            capture = retain_local_archive(path)\n                            if capture is not None:\n                                captures.append(capture)\n                        except (OSError, ValueError, TypeError) as exc:\n                            print(\'"'"'[repo-env-archive] Could not retain install input: \'"'"' + str(exc)[:500],\n                                  file=sys.stderr, flush=True)\n            result = install(self, arguments, *args, **kwargs)\n            if captures:\n                try:\n                    record_archive_installation(captures, self.env_python())\n                except (OSError, ValueError, TypeError) as exc:\n                    print(\'"'"'[repo-env-archive] Could not bind local installation: \'"'"' + str(exc)[:500],\n                          file=sys.stderr, flush=True)\n            return result\n        install_packages._repo_env_archive_capture = True\n        ToxEnv._install = install_packages\n    original = getattr(PythonRun, \'"'"'_build_packages\'"'"', None)\n    if not callable(original) or getattr(original, \'"'"'_repo_env_archive_capture\'"'"', False):\n        return\n\n    @functools.wraps(original)\n    def build_packages(self, *args, **kwargs):\n        packages = original(self, *args, **kwargs)\n        if isinstance(packages, (list, tuple)):\n            for package in packages:\n                path = getattr(package, \'"'"'path\'"'"', None)\n                if path is not None:\n                    try:\n                        retain_local_archive(path)\n                    except (OSError, ValueError, TypeError) as exc:\n                        # Missing capture must not change native test/setup semantics.\n                        # Export will require the exact installed bytes and report a\n                        # structured blocker if none of its verified sources survives.\n                        print(\'"'"'[repo-env-archive] Could not retain local package: \'"'"' + str(exc)[:500],\n                              file=sys.stderr, flush=True)\n        return packages\n\n    build_packages._repo_env_archive_capture = True\n    PythonRun._build_packages = build_packages\n\ndef _install_tox_setup_adapter(*, preparing=False):\n    """Reuse only a successful, unchanged tox-pdm dependency installation.\n\n    Embedded in preparation and loaded by the validation sitecustomize. Test\n    commands and tox environment/package setup retain their native behavior.\n    """\n    import hashlib\n    try:\n        from importlib import metadata as _metadata\n    except ImportError:\n        try:\n            import importlib_metadata as _metadata\n        except ImportError:\n            return  # Optional tox-pdm cache; native setup still runs normally.\n    import json\n    import os\n    from pathlib import Path\n    import sys\n    import time\n\n    argv = getattr(sys, \'"'"'orig_argv\'"'"', [])\n    if not (Path(sys.argv[0]).name in {\'"'"'tox\'"'"', \'"'"'tox.exe\'"'"'} or\n            any(argv[i:i + 2] == [\'"'"'-m\'"'"', \'"'"'tox\'"'"'] for i in range(len(argv) - 1))):\n        return\n    try:\n        from tox_pdm.plugin import PdmRunner\n        from tox.execute.api import Outcome\n        from tox.execute.request import ExecuteRequest\n    except ImportError:\n        return\n    if getattr(PdmRunner.execute, \'"'"'_repo_env_setup_adapter\'"'"', False):\n        return\n    original = PdmRunner.execute\n\n    def execute(self, cmd, stdin, show=None, cwd=None, run_id=\'"'"'\'"'"', executor=None, **kwargs):\n        def native():\n            return original(self, cmd, stdin, show, cwd, run_id, executor, **kwargs)\n        # Only tox-pdm\'"'"'s own dependency phase qualifies. Commands, commands_pre\n        # and custom executors must always execute, even if they invoke PDM.\n        # Extra native options are not covered by the preparation receipt.\n        if (run_id != \'"'"'install_deps\'"'"' or executor is not None or kwargs or len(cmd) < 3\n                or str(cmd[0]) != self.options.pdm or list(cmd[1:3]) != [\'"'"'sync\'"'"', \'"'"'--no-self\'"'"']):\n            return native()\n        receipt = Path(self.env_dir) / \'"'"'.repo-env-pdm-setup.json\'"'"'\n        try:\n            root = Path(self.core[\'"'"'tox_root\'"'"'])\n            inputs = {}\n            for name in (\'"'"'pyproject.toml\'"'"', \'"'"'pdm.lock\'"'"', \'"'"'pdm.toml\'"'"', \'"'"'.pdm.toml\'"'"', \'"'"'tox.ini\'"'"', \'"'"'setup.cfg\'"'"', \'"'"'.pdm-python\'"'"'):\n                path = root / name\n                if path.exists():\n                    if path.stat().st_size > 8_000_000:\n                        return native()\n                    inputs[name] = hashlib.sha256(path.read_bytes()).hexdigest()\n            if \'"'"'pdm.lock\'"'"' not in inputs:\n                return native()\n            environment = self.environment_variables\n            policy = {k: v for k, v in environment.items()\n                      if k.startswith((\'"'"'PDM_\'"'"', \'"'"'PIP_\'"'"', \'"'"'UV_\'"'"')) or k == \'"'"'VIRTUAL_ENV\'"'"'}\n            for key in (\'"'"'PIP_CONSTRAINT\'"'"', \'"'"'PIP_BUILD_CONSTRAINT\'"'"', \'"'"'PIP_REQUIREMENT\'"'"',\n                        \'"'"'UV_CONSTRAINT\'"'"', \'"'"'UV_BUILD_CONSTRAINT\'"'"'):\n                for name in policy.get(key, \'"'"'\'"'"').split():\n                    path = Path(cwd or root) / name\n                    if not path.is_file() or path.stat().st_size > 8_000_000:\n                        return native()\n                    inputs[str(path)] = hashlib.sha256(path.read_bytes()).hexdigest()\n            identity = {\'"'"'command\'"'"': [str(arg) for arg in cmd], \'"'"'cwd\'"'"': str(cwd or root),\n                \'"'"'environment\'"'"': str(self.env_dir), \'"'"'policy\'"'"': policy, \'"'"'inputs\'"'"': inputs,\n                \'"'"'venv\'"'"': (Path(self.env_dir) / \'"'"'pyvenv.cfg\'"'"').read_text(),\n                \'"'"'tools\'"'"': {name: _metadata.version(name) for name in (\'"'"'tox\'"'"', \'"'"'tox-pdm\'"'"')}}\n            key = hashlib.sha256(json.dumps(identity, sort_keys=True).encode()).hexdigest()\n            saved = json.loads(receipt.read_text()) if receipt.is_file() and receipt.stat().st_size < 4096 else {}\n        except (OSError, ValueError, KeyError, AttributeError, _metadata.PackageNotFoundError):\n            return native()\n        if not preparing and saved == {\'"'"'schema_version\'"'"': 1, \'"'"'key\'"'"': key, \'"'"'exit_code\'"'"': 0}:\n            notice = \'"'"'[repo-env-setup] Reusing prepared PDM dependencies in \'"'"' + str(self.env_dir)\n            print(notice, file=sys.stderr, flush=True)\n            now = time.monotonic()\n            return Outcome(ExecuteRequest(cmd, Path(cwd or root), environment, stdin, run_id),\n                False, 0, \'"'"'\'"'"', notice + \'"'"'\\n\'"'"', now, now, [str(arg) for arg in cmd],\n                {\'"'"'repo_env_setup\'"'"': \'"'"'reused_preparation\'"'"', \'"'"'receipt_sha256\'"'"': key})\n        # Never retain an earlier success if a new preparation fails.\n        try:\n            receipt.unlink()\n        except FileNotFoundError:\n            pass\n        outcome = native()\n        if preparing and outcome.exit_code == 0:\n            receipt.write_text(json.dumps({\'"'"'schema_version\'"'"': 1, \'"'"'key\'"'"': key, \'"'"'exit_code\'"'"': 0}))\n        return outcome\n\n    execute._repo_env_setup_adapter = True\n    PdmRunner.execute = execute\n\ndef install_tox_preparation_observer():\n    """Embedded only in preparation; observe tox 3/4\'"'"'s actual environment results.\n\n    Do not infer success from output text, a directory left by an earlier run,\n    or the auto-provisioning parent\'"'"'s exit status. No test command is executed\n    by this observer, and repository result-json/no-capture options are intact.\n    """\n    import functools\n    import json\n    import os\n    import re\n    from pathlib import Path\n    import uuid\n\n    folder = os.environ.get(\'"'"'REPO_ENV_TOX_PREPARATION_RECEIPTS\'"'"')\n    if not folder:\n        return\n\n    def record(values, selected):\n        path = Path(folder) / (str(os.getpid()) + \'"'"'-\'"'"' + uuid.uuid4().hex + \'"'"'.json\'"'"')\n        temporary = path.with_suffix(\'"'"'.tmp\'"'"')\n        temporary.write_text(json.dumps({\'"'"'schema_version\'"'"': 2, \'"'"'environments\'"'"': values, \'"'"'selected\'"'"': selected}))\n        temporary.replace(path)\n\n    try:\n        from tox.session.cmd.run import common\n    except ImportError:\n        # Only tox 3 provides these modules. The controller can use tox 4.\n        from importlib import import_module\n        try:\n            InterpreterNotFound = import_module(\'"'"'tox.exception\'"'"').InterpreterNotFound\n            Session = import_module(\'"'"'tox.session\'"'"').Session\n        except (ImportError, AttributeError):\n            return\n        original = getattr(Session, \'"'"'_summary\'"'"', None)\n        if not callable(original) or getattr(original, \'"'"'_repo_env_preparation\'"'"', False):\n            return\n\n        @functools.wraps(original)\n        def summary(self, *args, **kwargs):\n            result = original(self, *args, **kwargs)\n            values = []\n            for name, env in self.venv_dict.items():\n                status = getattr(env, \'"'"'status\'"'"', \'"'"'undefined\'"'"')\n                prepared = (status in (None, \'"'"'skipped tests\'"'"')\n                            and os.path.isfile(str(env.envconfig.envpython)))\n                values.append({\'"'"'name\'"'"': name, \'"'"'prepared\'"'"': prepared,\n                               \'"'"'failed\'"'"': result != 0 and not prepared, \'"'"'status\'"'"': str(status),\n                               \'"'"'missing_python\'"'"': [env.envconfig.basepython] if isinstance(status, InterpreterNotFound) else [],\n                               \'"'"'platform_excluded\'"'"': status == \'"'"'platform mismatch\'"'"'})\n            record(values, list(self.venv_dict))\n            return result\n\n        summary._repo_env_preparation = True\n        Session._summary = summary\n        return\n    original = getattr(common, \'"'"'_handle_one_run_done\'"'"', None)\n    if not callable(original) or getattr(original, \'"'"'_repo_env_preparation\'"'"', False):\n        return\n\n    @functools.wraps(original)\n    def finished(result, spinner, state, *args, **kwargs):\n        value = original(result, spinner, state, *args, **kwargs)\n        # Use tox\'"'"'s own resolved selection (including labels, factors and CLI\n        # filters). A callback for one successful env cannot certify its peers.\n        selector = state.envs\n        selected = list(selector.iter() if hasattr(selector, \'"'"'iter\'"'"') else selector())\n        platform_excluded = False\n        missing_python = []\n        if result.skipped or result.code != 0:\n            env = state.envs[result.name] if hasattr(selector, \'"'"'iter\'"'"') else state.tox_env(result.name)\n            pattern = env.conf[\'"'"'platform\'"'"']\n            platform_excluded = bool(result.skipped and pattern and not re.fullmatch(pattern, env.runs_on_platform))\n            if (not platform_excluded and getattr(env, \'"'"'_base_python_searched\'"'"', False) is True\n                    and getattr(env, \'"'"'_base_python\'"'"', False) is None):\n                missing_python = list(env.conf[\'"'"'base_python\'"'"'])\n        record([{\'"'"'name\'"'"': result.name, \'"'"'prepared\'"'"': result.code == 0 and not result.skipped,\n                 \'"'"'failed\'"'"': result.code != 0 and not result.skipped,\n                 \'"'"'exit_code\'"'"': result.code, \'"'"'skipped\'"'"': result.skipped,\n                 \'"'"'platform_excluded\'"'"': platform_excluded, \'"'"'missing_python\'"'"': missing_python}], selected)\n        return value\n\n    finished._repo_env_preparation = True\n    common._handle_one_run_done = finished\n\ninstall_tox_archive_capture()\n_install_tox_setup_adapter(preparing=True)\ninstall_tox_preparation_observer()\nimport runpy\nif __import__(\'"'"'importlib.util\'"'"').util.find_spec(\'"'"'tox\'"'"') is not None:\n    runpy.run_path(\'"'"'/opt/env-agent-inputs/wheel-installer.py\'"'"')[\'"'"'tox_install\'"'"'](\'"'"'prepare-native-tests-1\'"'"')\n'"'"')
    env = dict(os.environ)
    receipts = pathlib.Path(folder, "receipts")
    receipts.mkdir()
    env["REPO_ENV_TOX_PREPARATION_RECEIPTS"] = str(receipts)
    env["PYTHONPATH"] = os.pathsep.join([folder, env.get("PYTHONPATH", "")]).rstrip(os.pathsep)
    raise SystemExit(run_tox_preparation(['"'"'tox'"'"', '"'"'run'"'"', '"'"'-e'"'"', '"'"'3.11'"'"', '"'"'--notest'"'"'], env, receipts))
REA_TOX_PREPARE'
REPO_ENV_STEP

FROM rea-ci-step-19 AS rea-ci-step-20
RUN printf '%s\n' REPO_ENV_AGENT_STEP:20:6a288acc65336097a7ca0f7fb55ec560b414de6ef32d9ab4f0fc7ea328bc2d57; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PIP_CONSTRAINT=''; export PIP_EDITABLE=''; export PIP_REQUIREMENT=''; /opt/tools/pip/bin/python -m pip --python /opt/tools/tox/bin/python install --no-input --no-deps cachetools===8.0.5 chardet===7.8.0 colorama===0.4.6 distlib===0.4.5 filelock===4.7.0 packaging===26.4 pip===24.0 platformdirs===4.16.0 pluggy===1.7.0 pyproject-api===1.14.2 python-discovery===1.9.16 setuptools===79.0.1 tox===4.25.0 virtualenv===21.19.0 && /opt/tools/pip/bin/python -m pip --python /opt/tools/uv/bin/python install --no-input --no-deps pip===24.0 setuptools===79.0.1 uv===0.6.17 && /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install --no-input --no-deps annotated-types===0.7.0 anyio===4.7.0 argon2-cffi===23.1.0 argon2-cffi-bindings===21.2.0 attrs===24.2.0 backports-tarfile===1.2.0 build===1.2.2.post1 cachetools===5.5.0 certifi===2024.8.30 cffi===1.17.1 cfgv===3.4.0 chardet===5.2.0 charset-normalizer===3.4.0 check-manifest===0.50 check-wheel-contents===0.6.1 click===8.1.7 colorama===0.4.6 covdefaults===2.3.0 coverage===7.6.9 cryptography===44.0.0 defusedxml===0.7.1 devpi-client===7.2.0 devpi-common===4.0.4 devpi-process===1.0.2 devpi-server===6.14.0 diff-cover===9.2.0 distlib===0.3.9 docutils===0.21.2 filelock===3.16.1 h11===0.14.0 httpcore===1.0.7 httpx===0.28.1 hupper===1.12.1 identify===2.6.3 idna===3.10 importlib-metadata===8.5.0 iniconfig===2.0.0 itsdangerous===2.2.0 jaraco-classes===3.4.0 jaraco-context===6.0.1 jaraco-functools===4.1.0 jeepney===0.8.0 jinja2===3.1.4 keyring===25.5.0 lazy===1.6 markdown-it-py===3.0.0 markupsafe===3.0.2 mdurl===0.1.2 more-itertools===10.5.0 mypy===1.11.2 mypy-extensions===1.0.0 nh3===0.2.19 nodeenv===1.9.1 packaging===24.2 packaging-legacy===23.0.post0 passlib===1.7.4 pastedeploy===3.1.0 pip===24.0 pkginfo===1.12.0 plaster===1.1.2 plaster-pastedeploy===1.0.1 platformdirs===4.3.6 pluggy===1.5.0 pre-commit===4.0.1 pre-commit-uv===4.1.4 py===1.11.0 pycparser===2.22 pydantic===2.10.3 pydantic-core===2.27.1 pygments===2.18.0 pyproject-api===1.8.0 pyproject-hooks===1.2.0 pyramid===2.0.2 pytest===8.3.4 pytest-cov===6.0.0 pytest-mock===3.14.0 python-dateutil===2.9.0.post0 pyyaml===6.0.2 readme-renderer===44.0 repoze-lru===0.7 requests===2.32.3 requests-toolbelt===1.0.0 rfc3986===2.0.0 rich===13.9.4 ruamel-yaml===0.18.6 ruamel-yaml-clib===0.2.12 secretstorage===3.3.3 setuptools===75.6.0 six===1.17.0 sniffio===1.3.1 strictyaml===1.7.3 tox===4.23.2 translationstring===1.4 twine===6.0.1 typing-extensions===4.12.2 urllib3===2.2.3 uv===0.5.7 venusian===3.1.1 virtualenv===20.28.0 waitress===3.0.2 webob===1.8.9 wheel-filename===1.4.2 zipp===3.21.0 zope-deprecation===5.0 zope-interface===7.2 && /opt/tools/pip/bin/python -m pip --python /workspace/.tox/.pkg/bin/python install --no-input --no-deps editables===0.5 hatch-vcs===0.4.0 hatchling===1.26.3 packaging===24.2 pathspec===0.12.1 pluggy===1.5.0 setuptools===75.6.0 setuptools-scm===8.1.0 trove-classifiers===2024.10.21.16 && /opt/tools/pip/bin/python -m pip --python /workspace/.tox/.tox/bin/python install --no-input --no-deps cachetools===8.0.5 colorama===0.4.6 distlib===0.4.5 filelock===4.7.0 packaging===26.4 pip===26.3.1 platformdirs===4.16.0 pluggy===1.7.0 pyproject-api===1.14.2 python-discovery===1.9.16 setuptools===84.2.1 tomli-w===1.2.0 tox===4.71.1 tox-uv===1.40.1 tox-uv-bare===1.40.1 typing-extensions===4.16.0 uv===0.14.0 virtualenv===21.19.0 && /opt/tools/pip/bin/python -m pip --python /workspace/.tox/3.11/bin/python install --no-input --no-deps anyio===4.7.0 argon2-cffi===23.1.0 argon2-cffi-bindings===21.2.0 attrs===24.2.0 build===1.2.2.post1 cachetools===5.5.0 certifi===2024.8.30 cffi===1.17.1 chardet===5.2.0 charset-normalizer===3.4.0 check-manifest===0.50 colorama===0.4.6 covdefaults===2.3.0 coverage===7.6.9 defusedxml===0.7.1 devpi-client===7.2.0 devpi-common===4.0.4 devpi-process===1.0.2 devpi-server===6.14.0 diff-cover===9.2.0 distlib===0.3.9 filelock===3.16.1 h11===0.14.0 httpcore===1.0.7 httpx===0.28.1 hupper===1.12.1 idna===3.10 iniconfig===2.0.0 itsdangerous===2.2.0 jinja2===3.1.4 lazy===1.6 markupsafe===3.0.2 packaging===24.2 packaging-legacy===23.0.post0 passlib===1.7.4 pastedeploy===3.1.0 pkginfo===1.12.0 plaster===1.1.2 plaster-pastedeploy===1.0.1 platformdirs===4.3.6 pluggy===1.5.0 py===1.11.0 pycparser===2.22 pygments===2.18.0 pyproject-api===1.8.0 pyproject-hooks===1.2.0 pyramid===2.0.2 pytest===8.3.4 pytest-cov===6.0.0 pytest-mock===3.14.0 python-dateutil===2.9.0.post0 repoze-lru===0.7 requests===2.32.3 ruamel-yaml===0.18.6 ruamel-yaml-clib===0.2.12 setuptools===75.6.0 six===1.17.0 sniffio===1.3.1 strictyaml===1.7.3 tox===4.23.2 translationstring===1.4 typing-extensions===4.12.2 urllib3===2.2.3 uv===0.5.7 venusian===3.1.1 virtualenv===20.28.0 waitress===3.0.2 webob===1.8.9 zope-deprecation===5.0 zope-interface===7.2 && /opt/tools/pip/bin/python -m pip --python /opt/tools/pip/bin/python install --no-input --no-deps pip===25.1.1 setuptools===79.0.1

FROM rea-ci-step-20 AS rea-ci-step-21
RUN printf '%s\n' REPO_ENV_AGENT_STEP:21:0220067403ca0d6b476f14163f25b12dc4eb7baeb2d55f7bb19f2003027fbd86; test -x /opt/tools/uv/bin/uv && /opt/tools/uv/bin/uv --version >/dev/null && test -x /opt/venv/bin/python && /opt/venv/bin/python --version >/dev/null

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

FROM rea-ci-auditor AS rea-ci-audit-21
COPY --from=rea-ci-audit-20 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-21,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 21 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-step-21
COPY --from=rea-ci-audit-21 /opt/rea-ci-result.json /opt/env-agent-ci-artifacts.json
CMD ["/opt/venv/bin/python", "--version"]
