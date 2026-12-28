# syntax=docker/dockerfile:1
FROM python:3.10-slim-bookworm@sha256:5be5aaecb962a41567bc8041f1e9e3432cb085b037fe057f9a562630b2e4b370 AS rea-ci-base
USER 0:0
LABEL org.opencontainers.image.revision="8afb0ff99655d34176fa7dc52ec488e3773103d3"
WORKDIR /workspace
COPY source/ /workspace/
COPY inputs/ /opt/env-agent-inputs/
SHELL ["/bin/bash", "-euo", "pipefail", "-c"]

ENV PATH="/opt/venv/bin:/opt/env-agent-tools/bin:/usr/local/bin:/usr/local/sbin:/usr/sbin:/usr/bin:/sbin:/bin" \
    SHELL="/bin/bash" \
    UV_CONSTRAINT="/opt/env-agent-wheels/runtime-constraints.txt" \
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
RUN printf '%s\n' REPO_ENV_AGENT_STEP:2:0b26ceebcaf101ccaca1248bca77c50b104d5d3666f7f4923fc9f0cf52eea34f; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export REA_FROZEN_APT_ARCHIVES=719fce4ed29f73245591740bf7f3e27e62c5f4a1e5f11a9c802339f3fb185106; /usr/local/bin/python -I -S /opt/env-agent-inputs/apt-installer.py 43977fcb12b9f3fd6213075b399e78ab48264eeb8fd545b188953bdafd041a44 719fce4ed29f73245591740bf7f3e27e62c5f4a1e5f11a9c802339f3fb185106 'mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends git && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends git) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends git))'

FROM rea-ci-step-2 AS rea-ci-step-3
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:3:b99cd3f3b331a3f95c00f76fddbe9f3d81b2d5c969961936a8503fb297c449e9; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import hashlib, json, os, shutil, subprocess, sys
requirements = {'requires_history': True, 'requires_tags': True, 'tags_complete': True, 'tag_refs_sha256': 'f0cd569bcb3bc3c224c716e3a7e0d88815fc7c272b45e8cee53c0c0da7bc3572', 'commit': '8afb0ff99655d34176fa7dc52ec488e3773103d3'}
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
RUN printf '%s\n' REPO_ENV_AGENT_STEP:4:49efc0517ec49ea40862691f1070d3a505146697d4a54352caa7b0157519a032; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export REA_FROZEN_APT_ARCHIVES=58ebdd1038fbad85a749eb9cb6312200fe9592b6f8733522c056c229380fe958; /usr/local/bin/python -I -S /opt/env-agent-inputs/apt-installer.py 09c34836ab102875612858167cf827b94108172452f88f22b7b07aaba6590fee 58ebdd1038fbad85a749eb9cb6312200fe9592b6f8733522c056c229380fe958 'mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends build-essential patch pkg-config && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential patch pkg-config) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential patch pkg-config))'

FROM rea-ci-step-4 AS rea-ci-step-5
RUN printf '%s\n' REPO_ENV_AGENT_STEP:5:6ff7c95332dfee1d451262934b4414c6ac5963cdac9c5c1c7cdf8e0f4e7b093d; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export UV_CONSTRAINT=''; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pip && /opt/tools/pip/bin/python -m pip install --no-input pip==26.0.1 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pip/bin/pip /opt/env-agent-tools/bin/pip

FROM rea-ci-step-5 AS rea-ci-step-6
RUN printf '%s\n' REPO_ENV_AGENT_STEP:6:ab16f35e35d09db788bbd10d9d84f94fa88b402b51e182244ea47fe38a827b3b; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python -m venv /opt/venv

FROM rea-ci-step-6 AS rea-ci-step-7
RUN printf '%s\n' REPO_ENV_AGENT_STEP:7:4082a93ccf3c43b2b41ffe1ffccecab418a9857b1a21fdadf038de2d7cb7f686; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; install -d /opt/env-agent-wheels && printf '%s\n' 'scikit-learn<1.6' > /opt/env-agent-wheels/runtime-constraints.txt

FROM rea-ci-step-7 AS rea-ci-step-8
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:8:36395e101786a3bea8c7a0e89bb8784734cfbf373bbb28c4cd93139c1fd8b0e0; REA_FROZEN_WHEEL_BINDINGS=280e852c917c996826e8b85da952c73e276c6fcfdfadb5e938954f8ae1ba1f65 /usr/local/bin/python -I -S /opt/env-agent-inputs/wheel-installer.py --step prepare-cpu-framework 'if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR='"'"''"'"'; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export REA_FROZEN_WHEEL_BINDINGS=280e852c917c996826e8b85da952c73e276c6fcfdfadb5e938954f8ae1ba1f65; # REA_CPU_PROFILE_V1
/opt/tools/pip/bin/python - <<'"'"'REA_CPU'"'"'
def locked_poetry_selection(args, executable):
    import re
    import subprocess
    from pathlib import Path
    from poetry.factory import Factory
    from packaging.utils import canonicalize_name

    poetry = Factory().create_poetry(Path.cwd())
    if not poetry.locker.is_locked():
        return poetry, None  # A preview without a lock would resolve new versions.
    if not executable:
        raise RuntimeError('"'"'Locked dependency selection requires a Poetry executable'"'"')
    command = [executable, '"'"'--no-ansi'"'"', '"'"'install'"'"',
               '"'"'--dry-run'"'"', '"'"'-vv'"'"', '"'"'--no-root'"'"', *[a for a in args if a not in
                   {'"'"'--no-root'"'"', '"'"'-q'"'"', '"'"'--quiet'"'"', '"'"'-v'"'"', '"'"'-vv'"'"', '"'"'-vvv'"'"', '"'"'--no-ansi'"'"'}]]
    preview = subprocess.run(command,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=60)
    if preview.returncode:
        print(preview.stdout, flush=True)
        raise subprocess.CalledProcessError(preview.returncode, command, output=preview.stdout)
    packages = poetry.locker.locked_repository().packages
    selected = {}
    for line in preview.stdout.splitlines():
        operation = re.search(r'"'"'(?:Installing|Updating|Downgrading) ([A-Za-z0-9_.-]+) \(([^)]+)\)'"'"', line)
        if not operation or re.search(r'"'"'(?i)Skipped'"'"', line):
            continue
        name, display = operation.groups()
        version = display.split('"'"' -> '"'"')[-1].split()[0]
        name = canonicalize_name(name)
        matches = [p for p in packages if p.name == name and str(p.version) == version]
        if len(matches) != 1 or name in selected and selected[name] != matches[0]:
            raise RuntimeError('"'"'Ambiguous locked selection for '"'"' + name)
        selected[name] = matches[0]
    no_operations = re.search(r'"'"'No dependencies to install or update|Package operations: 0 installs, 0 updates, \d+ removals?'"'"', preview.stdout)
    if not selected and packages and not no_operations:
        raise RuntimeError('"'"'Poetry preview did not expose its locked selection'"'"')
    return poetry, selected

def locked_requirement(package):
    import re
    from pathlib import PurePosixPath
    from urllib.parse import urlsplit, quote
    if package.source_type == '"'"'git'"'"':
        url = urlsplit(package.source_url)
        revision = package.source_resolved_reference
        subdirectory = package.source_subdirectory
        if (url.scheme != '"'"'https'"'"' or not url.hostname or url.username or url.password or url.query or url.fragment or
                not re.fullmatch(r'"'"'[0-9a-f]{40}'"'"', revision or '"'"''"'"') or
                subdirectory and (PurePosixPath(subdirectory).is_absolute() or '"'"'..'"'"' in PurePosixPath(subdirectory).parts)):
            raise RuntimeError('"'"'CPU projection requires an immutable HTTPS Git source for '"'"' + package.name)
        requirement = package.name + '"'"' @ git+'"'"' + package.source_url + '"'"'@'"'"' + revision
        if subdirectory:
            requirement += '"'"'#subdirectory='"'"' + quote(subdirectory, safe='"'"'/'"'"')
        return requirement
    if package.source_type not in {None, '"'"'legacy'"'"'}:
        raise RuntimeError('"'"'CPU projection needs an adapter for direct source: '"'"' + package.name)
    return package.name + '"'"'=='"'"' + str(package.version)

def runtime_cpu_profile(config, installer_prefix=()):
    # This function is embedded verbatim in the installation recipe.
    import hashlib
    import importlib.metadata
    import json
    import os
    from pathlib import Path
    import shutil
    import subprocess
    import sys
    try:
        from packaging.requirements import Requirement
        from packaging.markers import default_environment
    except ImportError:
        from pip._vendor.packaging.requirements import Requirement
        from pip._vendor.packaging.markers import default_environment
    profile_id = hashlib.sha256(json.dumps(config, sort_keys=True).encode()).hexdigest()[:16]
    profile = Path('"'"'/opt/env-agent-profiles'"'"') / profile_id
    profile.mkdir(parents=True, exist_ok=True)
    frozen = Path('"'"'/opt/env-agent-inputs/profiles'"'"') / profile_id
    if (frozen / '"'"'profile.json'"'"').is_file():
        saved = json.loads((frozen / '"'"'profile.json'"'"').read_text())
        if saved['"'"'config'"'"'] != config:
            raise RuntimeError('"'"'Frozen dependency profile does not match installation recipe'"'"')
        shutil.copytree(frozen, profile, dirs_exist_ok=True)
    receipt_file = profile / '"'"'profile.json'"'"'
    pip = ['"'"'/opt/tools/pip/bin/python'"'"', '"'"'-m'"'"', '"'"'pip'"'"', '"'"'--python'"'"', '"'"'/opt/venv/bin/python'"'"']
    pip_env = dict(os.environ)
    if config.get('"'"'previous_profile'"'"'):
        previous = profile.parent / config['"'"'previous_profile'"'"']
        for key, owned in [('"'"'PIP_CONSTRAINT'"'"', previous / '"'"'constraints.txt'"'"'), ('"'"'PIP_FIND_LINKS'"'"', previous / '"'"'wheels'"'"')]:
            pip_env[key] = '"'"' '"'"'.join(value for value in pip_env.get(key, '"'"''"'"').split() if value != str(owned))
    def run(argv, **kwargs):
        print('"'"'[dependency-profile]'"'"', '"'"' '"'"'.join(str(x) for x in argv), flush=True)
        if argv[:len(pip)] == pip and not kwargs:
            # A truncated PEP 691 index response can be cached by pip. Retry
            # that specific failure once without the cache; other transport
            # retries remain governed by the controller'"'"'s shared budget.
            for attempt in range(2):
                command = [str(x) for x in argv]
                if attempt:
                    command.append('"'"'--no-cache-dir'"'"')
                env = pip_env
                if '"'"'download'"'"' in argv:
                    # A project-wide extra index must not compete with the CPU
                    # index for these framework artifacts. Keep its settings on
                    # ordinary dependency installation, as well as proxy/retry
                    # settings here, but disable alternative artifact sources.
                    env = {**pip_env, '"'"'PIP_CONFIG_FILE'"'"': os.devnull, '"'"'PIP_EXTRA_INDEX_URL'"'"': '"'"''"'"',
                           '"'"'PIP_FIND_LINKS'"'"': '"'"''"'"', '"'"'PIP_NO_INDEX'"'"': '"'"''"'"'}
                if installer_prefix and argv[len(pip)] == '"'"'install'"'"':
                    # The locked projection also writes direct wheel references
                    # into its generated requirements file, one PEP 508 entry
                    # per line. Observe these inputs without changing pip'"'"'s argv.
                    inputs = []
                    if '"'"'--requirement'"'"' in argv:
                        requirements_file = Path(argv[argv.index('"'"'--requirement'"'"') + 1])
                        for requirement in requirements_file.read_text().splitlines():
                            if '"'"' @ file:'"'"' in requirement:
                                inputs.extend(['"'"'--wheel-input'"'"', requirement])
                    command = [*installer_prefix, *inputs, *command]
                child = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=env)
                tail = '"'"''"'"'
                for line in child.stdout:
                    print(line, end='"'"''"'"', flush=True)
                    tail = (tail + line)[-20000:]
                child.stdout.close()
                code = child.wait()
                if not code:
                    return subprocess.CompletedProcess(command, code)
                if attempt or not ('"'"'pip/_internal/index/'"'"' in tail and '"'"'JSONDecodeError:'"'"' in tail):
                    raise subprocess.CalledProcessError(code, command)
                print('"'"'[dependency-profile] Truncated package index; retry once without cached response'"'"', flush=True)
        return subprocess.run([str(x) for x in argv], check=True, **kwargs)
    if config['"'"'mode'"'"'] == '"'"'pip'"'"':
        specs = config['"'"'requirements'"'"']
        if receipt_file.is_file():
            specs = json.loads(receipt_file.read_text())['"'"'selected_requirements'"'"']
        environment = default_environment()
        environment.update(json.loads(subprocess.check_output(['"'"'/opt/venv/bin/python'"'"', '"'"'-c'"'"',
            '"'"'import json,sys; print(json.dumps({"python_version":"%s.%s"%sys.version_info[:2],"python_full_version":"%s.%s.%s"%sys.version_info[:3]}))'"'"'], text=True)))
        specs = [str(r) for s in specs for r in [Requirement(s)] if not r.marker or r.marker.evaluate(environment)]
        if not specs:
            return
        # Apply repository bounds during transitive resolution without pulling
        # an unrelated framework package into a later installation.
        constraint_args = []
        if config.get('"'"'constraints'"'"'):
            bounds = []
            for value in config['"'"'constraints'"'"']:
                req = Requirement(value)
                if not req.marker or req.marker.evaluate(environment):
                    bounds.append(req.name + str(req.specifier))
            declared = profile / '"'"'repository-constraints.txt'"'"'
            declared.write_text('"'"'\n'"'"'.join(bounds) + '"'"'\n'"'"')
            constraint_args = ['"'"'--constraint'"'"', str(declared)]
        # Download just framework wheels from the CPU index. Their ordinary
        # dependencies still use the repository'"'"'s regular package indexes.
        wheelhouse = profile / '"'"'wheels'"'"'
        wheelhouse.mkdir(exist_ok=True)
        if not receipt_file.is_file() or not list(wheelhouse.glob('"'"'*.whl'"'"')):
            run(pip + ['"'"'download'"'"', '"'"'--no-deps'"'"', '"'"'--only-binary=:all:'"'"', '"'"'--index-url'"'"', config['"'"'index'"'"'], '"'"'--dest'"'"', str(wheelhouse), *constraint_args, *specs])
            # torchvision/torchaudio themselves depend on torch. Resolve the
            # complete framework family from wheel metadata before the regular
            # installer can select a CUDA torch from the ordinary index.
            import email
            import zipfile
            family = {'"'"'torch'"'"', '"'"'torchvision'"'"', '"'"'torchaudio'"'"'}
            for _ in range(len(family)):
                needed = set(specs)
                for wheel in wheelhouse.glob('"'"'*.whl'"'"'):
                    with zipfile.ZipFile(wheel) as archive:
                        metadata = next(n for n in archive.namelist() if n.endswith('"'"'.dist-info/METADATA'"'"'))
                        message = email.message_from_bytes(archive.read(metadata))
                    for value in message.get_all('"'"'Requires-Dist'"'"', []):
                        req = Requirement(value)
                        if req.name.lower() in family and (not req.marker or req.marker.evaluate(environment)):
                            if req.url:
                                raise RuntimeError('"'"'CPU framework dependency requires an explicit artifact URL'"'"')
                            needed.add(str(req))
                if needed == set(specs):
                    break
                specs = sorted(needed)
                # Remove obsolete selections before resolving intersecting
                # original and transitive version constraints together.
                for wheel in wheelhouse.glob('"'"'*.whl'"'"'):
                    wheel.unlink()
                run(pip + ['"'"'download'"'"', '"'"'--no-deps'"'"', '"'"'--only-binary=:all:'"'"', '"'"'--index-url'"'"', config['"'"'index'"'"'], '"'"'--dest'"'"', str(wheelhouse), *constraint_args, *specs])
        wheels = sorted(wheelhouse.glob('"'"'*.whl'"'"'))
        if config.get('"'"'previous_profile'"'"'):
            # A later authored pip invocation owns the actual transition,
            # including its --no-deps, resolver and installation options.
            import email
            import zipfile
            versions = {}
            for wheel in wheels:
                with zipfile.ZipFile(wheel) as archive:
                    dist = next(n for n in archive.namelist() if n.endswith('"'"'.dist-info/METADATA'"'"'))
                    metadata = email.message_from_bytes(archive.read(dist))
                versions[metadata['"'"'Name'"'"']] = metadata['"'"'Version'"'"']
            # Retain unrelated previously selected CPU builds and their local
            # wheels for later reinstallations. New transitive selections take
            # precedence along with explicitly requested packages.
            present = {name.lower() for name in versions}
            if (previous / '"'"'constraints.txt'"'"').is_file():
                for line in (previous / '"'"'constraints.txt'"'"').read_text().splitlines():
                    req = Requirement(line)
                    if req.name.lower() not in present:
                        source, = (previous / '"'"'wheels'"'"').glob(req.name.lower() + '"'"'-*.whl'"'"')
                        try:
                            os.link(source, wheelhouse / source.name)
                        except OSError:
                            shutil.copy2(source, wheelhouse / source.name)
                        versions[req.name] = next(iter(req.specifier)).version
        else:
            run(pip + ['"'"'install'"'"', *wheels])
            query = '"'"'import json,importlib.metadata as m; print(json.dumps({n:m.version(n) for n in '"'"' + repr([Requirement(r).name for r in specs]) + '"'"'}))'"'"'
            versions = json.loads(subprocess.check_output(['"'"'/opt/venv/bin/python'"'"', '"'"'-c'"'"', query], text=True))
        specs = [name + '"'"'=='"'"' + version for name, version in sorted(versions.items())]
        constraints = profile / '"'"'constraints.txt'"'"'
        constraints.write_text('"'"'\n'"'"'.join(specs) + '"'"'\n'"'"')
        import shlex
        with open('"'"'/opt/env-agent-runtime.env'"'"', '"'"'a'"'"') as stream:
            prior = pip_env.get('"'"'PIP_CONSTRAINT'"'"', '"'"''"'"').split()
            value = '"'"' '"'"'.join(dict.fromkeys([*prior, str(constraints)]))
            stream.write('"'"'export PIP_CONSTRAINT='"'"' + shlex.quote(value) + '"'"'\n'"'"')
            # Later authored installs (including --force-reinstall) must be
            # able to resolve the same constrained artifacts. Keep the CPU
            # index package-scoped; publish only its downloaded local wheels.
            links = pip_env.get('"'"'PIP_FIND_LINKS'"'"', '"'"''"'"').split()
            value = '"'"' '"'"'.join(dict.fromkeys([*links, str(wheelhouse)]))
            stream.write('"'"'export PIP_FIND_LINKS='"'"' + shlex.quote(value) + '"'"'\n'"'"')
        receipt_file.write_text(json.dumps({'"'"'config'"'"': config, '"'"'selected_requirements'"'"': specs,
                                            '"'"'mode'"'"': '"'"'cpu_artifacts'"'"', '"'"'original_source_unchanged'"'"': True}, indent=2))
        return

    original = Path.cwd()
    manager = '"'"'/opt/tools/poetry/bin/poetry'"'"'
    args = config['"'"'args'"'"']
    pyproject = original / '"'"'pyproject.toml'"'"'
    lock = original / '"'"'poetry.lock'"'"'
    source_hashes = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (pyproject, lock) if p.is_file()}
    if receipt_file.is_file():
        saved = json.loads(receipt_file.read_text())
        if saved.get('"'"'source_hashes'"'"') != source_hashes:
            raise RuntimeError('"'"'CPU dependency profile belongs to different repository inputs'"'"')
    else:
        # Use Poetry'"'"'s actual installation selection for this interpreter and
        # group/extra set. Export'"'"'s independent dependency walker can reject
        # otherwise installable historical locks with overlapping markers.
        poetry, packages = locked_poetry_selection(args, manager)
        import re
        operations = [(p.name, str(p.version)) for p in packages.values()]
        selected = {}
        for name, version in operations:
            if name not in {'"'"'torch'"'"', '"'"'torchvision'"'"', '"'"'torchaudio'"'"'}:
                continue
            version = version.split('"'"' -> '"'"')[-1]
            if name in selected and selected[name] != version:
                raise RuntimeError('"'"'Ambiguous active lock versions for '"'"' + name)
            selected[name] = version
        if not selected:
            receipt_file.write_text(json.dumps({'"'"'config'"'"': config, '"'"'source_hashes'"'"': source_hashes,
                '"'"'mode'"'"': '"'"'repository'"'"', '"'"'reason'"'"': '"'"'No active framework dependencies in selected groups'"'"'}))
        else:
            # Poetry already resolved its immutable lock for the actual target.
            # Preserve that selection as exact pip requirements. Only NVIDIA'"'"'s
            # transitive CUDA distributions are omitted from the root list:
            # pip still resolves every selected package'"'"'s real metadata, so any
            # remaining dependency on NVIDIA is installed rather than ignored.
            # Explicit accelerator dependencies opt out at controller selection.
            requirements, omitted = [], []
            for name, version in operations:
                package = packages[name]
                if package.source_type == '"'"'git'"'"':
                    requirements.append(locked_requirement(package))
                    continue
                if package.source_type == '"'"'file'"'"':
                    artifact = Path(package.source_url).resolve()
                    profiles = Path('"'"'/opt/env-agent-profiles'"'"')
                    if not artifact.is_relative_to(profiles) or artifact.suffix != '"'"'.whl'"'"':
                        raise RuntimeError('"'"'CPU projection needs a verified compatibility wheel: '"'"' + name)
                    digest = hashlib.sha256(artifact.read_bytes()).hexdigest()
                    if '"'"'sha256:'"'"' + digest not in {f['"'"'hash'"'"'] for f in package.files}:
                        raise RuntimeError('"'"'Compatibility wheel differs from its projected lock: '"'"' + name)
                    requirements.append(name + '"'"' @ '"'"' + artifact.as_uri() + '"'"'#sha256='"'"' + digest)
                    continue
                if package.source_type not in {None, '"'"'legacy'"'"'}:
                    raise RuntimeError('"'"'CPU projection needs an adapter for direct source: '"'"' + name)
                version = version.split('"'"' -> '"'"')[-1]
                if not re.fullmatch(r'"'"'[0-9][A-Za-z0-9.!+_-]*'"'"', version):
                    raise RuntimeError('"'"'CPU projection cannot preserve this non-index artifact: '"'"' + name + '"'"' '"'"' + version)
                if name in selected:
                    continue
                if name.lower().startswith('"'"'nvidia-'"'"') or name.lower() in {'"'"'triton'"'"', '"'"'pytorch-triton'"'"'}:
                    omitted.append(name + '"'"'=='"'"' + version)
                else:
                    requirements.append(name + '"'"'=='"'"' + version)
            requirements = sorted(set(requirements))
            (profile / '"'"'requirements.txt'"'"').write_text('"'"'\n'"'"'.join(requirements) + '"'"'\n'"'"')
            wheelhouse = profile / '"'"'wheels'"'"'
            wheelhouse.mkdir(exist_ok=True)
            specs = [name + '"'"'=='"'"' + version for name, version in sorted(selected.items())]
            run(pip + ['"'"'download'"'"', '"'"'--no-deps'"'"', '"'"'--only-binary=:all:'"'"', '"'"'--index-url'"'"', config['"'"'index'"'"'],
                       '"'"'--dest'"'"', str(wheelhouse), *specs])
            receipt_file.write_text(json.dumps({'"'"'config'"'"': config, '"'"'source_hashes'"'"': source_hashes,
                '"'"'mode'"'"': '"'"'locked_cpu_projection'"'"', '"'"'selected_framework_versions'"'"': selected,
                '"'"'repository_versions_preserved'"'"': requirements, '"'"'omitted_cuda_roots'"'"': omitted,
                '"'"'resolver_checks_remaining_dependencies'"'"': True, '"'"'original_source_unchanged'"'"': True}, indent=2))
    saved = json.loads(receipt_file.read_text())
    if saved['"'"'mode'"'"'] == '"'"'repository'"'"':
        run([manager, '"'"'install'"'"', *args])
        return
    if saved['"'"'mode'"'"'] != '"'"'locked_cpu_projection'"'"':
        raise RuntimeError('"'"'Unsupported frozen CPU dependency profile'"'"')
    wheels = sorted((profile / '"'"'wheels'"'"').glob('"'"'*.whl'"'"'))
    if len(wheels) != len(saved['"'"'selected_framework_versions'"'"']):
        raise RuntimeError('"'"'Incomplete frozen CPU framework wheels'"'"')
    run(pip + ['"'"'install'"'"', '"'"'--requirement'"'"', str(profile / '"'"'requirements.txt'"'"'), *wheels])
    if '"'"'--no-root'"'"' not in args:
        run(pip + ['"'"'install'"'"', '"'"'--no-deps'"'"', '"'"'-e'"'"', str(original)])
    if {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (pyproject, lock) if p.is_file()} != source_hashes:
        raise RuntimeError('"'"'Repository dependency inputs changed during CPU preparation'"'"')

runtime_cpu_profile({'"'"'mode'"'"': '"'"'pip'"'"', '"'"'packages'"'"': ['"'"'torch'"'"'], '"'"'requirements'"'"': ['"'"'torch<3,>=1.13.1'"'"'], '"'"'index'"'"': '"'"'https://download.pytorch.org/whl/cpu'"'"'}, installer_prefix=['"'"'/usr/local/bin/python'"'"', '"'"'-I'"'"', '"'"'-S'"'"', '"'"'/opt/env-agent-inputs/wheel-installer.py'"'"', '"'"'prepare-cpu-framework'"'"', '"'"'profile'"'"'])
REA_CPU'
REPO_ENV_STEP

FROM rea-ci-step-8 AS rea-ci-step-9
RUN printf '%s\n' REPO_ENV_AGENT_STEP:9:c60ce4d4844c5d6f24f1432d96eea912d6072d126398b7d2de0b415c2b28eb33; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export COVERAGE_INDIVIDUAL_THRESH=45; export COVERAGE_OVERALL_THRESH=70; export GITHUB_ACTIONS=true; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install tox-uv

FROM rea-ci-step-9 AS rea-ci-step-10
RUN printf '%s\n' REPO_ENV_AGENT_STEP:10:3d39bb0d2701a63eb7775940609564200606f00d0f0849e46def8043c9b5957b; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PIP_PREFER_BINARY=1; export PIP_UPLOADED_PRIOR_TO=2024-06-20T09:17:02Z; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install -e '.[dev,test]'

FROM rea-ci-step-10 AS rea-ci-step-11
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:11:291707c5a05e4b54ce4449265ec7407dd0de5b34c37677573391ef7bb59a0ea2; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
from pip._vendor.packaging.specifiers import SpecifierSet
version = subprocess.check_output(['/opt/venv/bin/python', '-c',
    'import platform; print(platform.python_version())'], text=True).strip()
if version.split('.')[:2] != ['3', '10']: raise RuntimeError(('Python version changed', version))
constraints = ['<3.13,>=3.10']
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
RUN printf '%s\n' REPO_ENV_AGENT_STEP:13:36a4a4bc436c660eb900394fcc7684865ffdc3cd508593d5075dde4b7db7fc79; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export UV_CONSTRAINT=''; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/uv && /opt/tools/pip/bin/python -m pip --python /opt/tools/uv/bin/python install --no-input uv==0.6.17 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/uv/bin/uv /opt/env-agent-tools/bin/uv

FROM rea-ci-step-13 AS rea-ci-step-14
RUN printf '%s\n' REPO_ENV_AGENT_STEP:14:5dd6173cc12244566db8a1e0c99fbeb68ab04fc97bf0219c6f04ab38d92aeff3; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export COVERAGE_INDIVIDUAL_THRESH=45; export COVERAGE_OVERALL_THRESH=70; export GITHUB_ACTIONS=true; command -v tox >/dev/null 2>&1 || ( /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install --no-input tox==4.25.0 )

FROM rea-ci-step-14 AS rea-ci-step-15
RUN printf '%s\n' REPO_ENV_AGENT_STEP:15:32113c0cb6a8377b12d278e13951f0b34b2445d387726bc9d60352f1688d46b3; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && cp -a /opt/env-agent-inputs/wheels/. /opt/env-agent-wheels/ # frozen-wheel-recipe:3e26d3e7c767ae951165259251a752f77f215cb824205d468a64acc4956d7ced

FROM rea-ci-step-15 AS rea-ci-step-16
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:16:aff8da4ebf07e1be2fb7e8b75e0b03041c33e4a003e856481e45d6d1037951cc; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export COVERAGE_INDIVIDUAL_THRESH=45; export COVERAGE_OVERALL_THRESH=70; export GITHUB_ACTIONS=true; /usr/local/bin/python - <<'REA_TOX_PREPARE'
# argv: ["tox", "-e", "fulltest-py310"]
def check_tox_preparation(folder):
    """Missing/failed receipts cannot turn a successful wrapper into a checkpoint."""
    import json
    from pathlib import Path

    try:
        paths = list(Path(folder).glob('*.json'))
        if not 1 <= len(paths) <= 1024:
            raise ValueError('no bounded tox environment completion receipts')
        values = []
        selected = set()
        for path in paths:
            if path.stat().st_size > 256_000:
                raise ValueError('oversized tox preparation receipt')
            record = json.loads(path.read_text())
            environments = record.get('environments')
            names = record.get('selected')
            if (record.get('schema_version') != 2 or not isinstance(names, list) or not 1 <= len(names) <= 1024
                    or not all(isinstance(name, str) and name for name in names) or not isinstance(environments, list)
                    or not 1 <= len(environments) <= 1024):
                raise ValueError('invalid tox preparation receipt')
            requested = set(names)
            selected.update(requested)
            for item in environments:
                if (not isinstance(item, dict) or not isinstance(item.get('name'), str)
                        or item['name'] not in requested or type(item.get('platform_excluded', False)) is not bool
                        or type(item.get('prepared')) is not bool or type(item.get('failed')) is not bool):
                    raise ValueError('invalid tox environment completion')
            values.extend(environments)
        prepared = {item['name'] for item in values if item['prepared']}
        excluded = {item['name'] for item in values if item.get('platform_excluded') is True}
        unprepared = {item['name'] for item in values if not item['prepared'] and not item.get('platform_excluded')}
        missing = (selected - prepared - excluded) | (selected & unprepared)
        if missing:
            raise ValueError('required tox environments not prepared: ' + ', '.join(sorted(missing)))
        if any(item['failed'] for item in values) or not prepared:
            raise ValueError('tox did not prepare a nonempty set of environments successfully')
    except (OSError, ValueError, TypeError, AttributeError) as exc:
        print('[repo-env-prepare] Unverified tox preparation: ' + str(exc), flush=True)
        return 86
    print('[repo-env-prepare] Verified tox environment preparation: ' +
          ', '.join(sorted(prepared)), flush=True)
    return 0

def missing_tox_pythons(folder):
    """Only repair concrete CPython discovery failures in the native selection."""
    import json
    import re
    from pathlib import Path

    versions = set()
    selected, observed = set(), set()
    paths = list(Path(folder).glob('*.json'))
    if not 1 <= len(paths) <= 1024:
        return []
    for path in paths:
        if path.stat().st_size > 256_000:
            return []
        record = json.loads(path.read_text())
        if record.get('schema_version') != 2:
            return []
        selected.update(record['selected'])
        for item in record['environments']:
            observed.add(item['name'])
            if item.get('platform_excluded') or item['prepared'] and not item['failed']:
                continue
            specs = item.get('missing_python')
            if not isinstance(specs, list) or len(specs) != 1 or not isinstance(specs[0], str):
                return []
            # tox 4 uses py310; tox 3 and explicit base_python commonly use python3.10.
            match = re.fullmatch(r'py(3)([0-9]+)|(?:python|cpython)?(3\.[0-9]+(?:\.[0-9]+)?)', specs[0])
            if not match:
                return []
            versions.add(match[3] or (match[1] + '.' + match[2]))
    return sorted(versions) if selected == observed else []

def provision_tox_python(version, *, uv='/opt/tools/uv/bin/uv', directory='/opt/env-agent-python',
                         bin_directory='/opt/env-agent-tools/bin'):
    """Publish only a verified, version-qualified CPython, without replacing any executable."""
    import json
    import os
    from pathlib import Path
    import re
    import shlex
    import subprocess
    import tempfile

    if not re.fullmatch(r'3\.[0-9]+(?:\.[0-9]+)?', version):
        raise ValueError('Expected a concrete CPython version')
    alias = Path(bin_directory) / ('python' + version)
    if bin_directory not in os.environ.get('PATH', '').split(os.pathsep) or not os.access(uv, os.X_OK):
        return False
    if os.path.lexists(alias):
        return False  # Native discovery already tried this PATH. Never replace an existing launcher.
    store = Path(directory).resolve()
    env = dict(os.environ, UV_PYTHON_INSTALL_DIR=str(store), UV_PYTHON_BIN_DIR=str(store / '.bin'),
               UV_NO_CONFIG='true', UV_NATIVE_TLS='true', UV_PYTHON_DOWNLOADS='manual')
    subprocess.run([uv, 'python', 'install', version], env=env, check=True)
    found = subprocess.check_output([uv, 'python', 'find', '--managed-python', '--no-python-downloads', version],
                                   env=env, universal_newlines=True).strip()
    executable = Path(found).resolve()
    if store not in executable.parents or not executable.is_file():
        raise RuntimeError('Managed Python resolved outside its installation directory: ' + found)
    identity = json.loads(subprocess.check_output([str(executable), '-I', '-S', '-c',
        'import json, sys; print(json.dumps([sys.implementation.name, list(sys.version_info[:3])]))'],
        env=env, universal_newlines=True))
    expected = list(map(int, version.split('.')))
    if identity[0] != 'cpython' or identity[1][:len(expected)] != expected:
        raise RuntimeError('Managed interpreter does not satisfy CPython ' + version)
    # Execute the real binary so venv resolves its home correctly. Publish an
    # already-complete file atomically, including when native setups overlap.
    alias.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode='w', dir=str(alias.parent)) as temporary:
        temporary.write('#!/bin/sh\nexec ' + shlex.quote(str(executable)) + ' "$@"\n')
        temporary.flush()
        os.fchmod(temporary.fileno(), 0o755)
        try:
            os.link(temporary.name, str(alias))
        except FileExistsError:
            pass  # A concurrent publisher won. Native tox must still verify it.
    print('[repo-env-prepare] CPython {} available as {} ({})'.format(version, alias, executable), flush=True)
    return True

def run_tox_preparation(args, env, receipts):
    """Retry unchanged --notest once after repairing observed interpreter discovery."""
    import subprocess

    code = subprocess.call(args, env=env)
    versions = missing_tox_pythons(receipts)
    if versions and all(provision_tox_python(version) for version in versions):
        # Discard the first process's discovery caches and keep its failed
        # receipts separate from the second process's complete selection.
        receipts = receipts.parent / 'retry-receipts'
        receipts.mkdir()
        code = subprocess.call(args, env=dict(env, REPO_ENV_TOX_PREPARATION_RECEIPTS=str(receipts)))
    return code if code else check_tox_preparation(receipts)

import os, pathlib, subprocess, tempfile
with tempfile.TemporaryDirectory(prefix="rea-tox-prepare-") as folder:
    pathlib.Path(folder, "sitecustomize.py").write_text('import importlib.machinery, importlib.util, os, sys\npaths = [p for p in sys.path if os.path.realpath(p) != os.path.realpath(os.path.dirname(__file__))]\nspec = importlib.machinery.PathFinder.find_spec("sitecustomize", paths)\nif spec is not None:\n    spec.loader.exec_module(importlib.util.module_from_spec(spec))\ndef local_archive_size_limit(path):\n    # A binary wheel may occupy the entire existing 512 MiB retention budget.\n    return (512 if str(path).endswith(\'.whl\') else 128) * 1024 * 1024\n\ndef retain_local_archive(path, store=\'/opt/env-agent-local-archives\', workspace=\'/workspace\'):\n    """Copy a local archive into a bounded, content-addressed store atomically."""\n    import fcntl\n    import hashlib\n    import os\n    from pathlib import Path\n    import stat\n    import time\n    import uuid\n\n    path, workspace, store = Path(path), Path(workspace), Path(store)\n    if not path.is_absolute() or not str(path).endswith((\'.tar.gz\', \'.zip\', \'.whl\')):\n        return None\n    try:\n        relative = path.relative_to(workspace)\n    except ValueError:\n        return None\n    if \'..\' in relative.parts or not relative.parts:\n        raise ValueError(\'Local archive path escaped workspace\')\n    flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK\n\n    def directory(path, create=False):\n        if not path.is_absolute() or \'..\' in path.parts:\n            raise ValueError(\'Archive store requires an absolute, confined path\')\n        fd = os.open(\'/\', flags | os.O_DIRECTORY)\n        try:\n            for part in path.parts[1:]:\n                if create:\n                    try:\n                        os.mkdir(part, 0o755, dir_fd=fd)\n                    except FileExistsError:\n                        pass\n                child = os.open(part, flags | os.O_DIRECTORY, dir_fd=fd)\n                os.close(fd)\n                fd = child\n            return fd\n        except BaseException:\n            os.close(fd)\n            raise\n\n    source_dir = directory(path.parent)\n    try:\n        source_fd = os.open(path.name, flags, dir_fd=source_dir)\n    finally:\n        os.close(source_dir)\n    with os.fdopen(source_fd, \'rb\') as source:\n        before = os.fstat(source.fileno())\n        limit = local_archive_size_limit(path)\n        if not stat.S_ISREG(before.st_mode) or before.st_size > limit:\n            raise ValueError(\'Local archive must be a regular file of at most %d MiB\' % (limit >> 20))\n        root_fd = directory(store, create=True)\n        lock_fd, temp_name = None, None\n        try:\n            # Create once, then open the existing lock without O_CREAT. Some\n            # filesystems return ENOENT for simultaneous non-exclusive creates.\n            lock_flags = os.O_WRONLY | os.O_NOFOLLOW | os.O_NONBLOCK\n            try:\n                lock_fd = os.open(\'.lock\', lock_flags | os.O_CREAT | os.O_EXCL, 0o600, dir_fd=root_fd)\n            except FileExistsError:\n                lock_fd = os.open(\'.lock\', lock_flags, dir_fd=root_fd)\n            if not stat.S_ISREG(os.fstat(lock_fd).st_mode):\n                raise ValueError(\'Invalid archive store lock\')\n            deadline = time.monotonic() + 5\n            while True:\n                try:\n                    fcntl.flock(lock_fd, fcntl.LOCK_EX | fcntl.LOCK_NB)\n                    break\n                except BlockingIOError:\n                    if time.monotonic() >= deadline:\n                        raise ValueError(\'Local archive store lock timed out\')\n                    time.sleep(0.02)\n            temporary = \'.capture-\' + uuid.uuid4().hex\n            target_fd = os.open(temporary, os.O_CREAT | os.O_EXCL | os.O_WRONLY | os.O_NOFOLLOW,\n                                0o644, dir_fd=root_fd)\n            temp_name = temporary  # Only remove files created by this invocation.\n            checksum, size = hashlib.sha256(), 0\n            with os.fdopen(target_fd, \'wb\') as target:\n                for block in iter(lambda: source.read(1024 * 1024), b\'\'):\n                    size += len(block)\n                    if size > limit:\n                        raise ValueError(\'Local archive exceeded its size limit during capture\')\n                    checksum.update(block)\n                    target.write(block)\n            after = os.fstat(source.fileno())\n            identity = lambda s: (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns)\n            if identity(before) != identity(after) or size != before.st_size:\n                raise ValueError(\'Local archive changed during capture\')\n            digest = checksum.hexdigest()\n            entries = os.listdir(root_fd)\n            retained_bytes, retained_count = 0, 0\n            for name in entries:\n                if name.startswith(\'.\'):\n                    continue\n                stored_fd = os.open(name, flags | os.O_DIRECTORY, dir_fd=root_fd)\n                try:\n                    for filename in os.listdir(stored_fd):\n                        info = os.stat(filename, dir_fd=stored_fd, follow_symlinks=False)\n                        if not stat.S_ISREG(info.st_mode):\n                            raise ValueError(\'Invalid object in local archive store\')\n                        retained_bytes += info.st_size\n                        retained_count += 1\n                finally:\n                    os.close(stored_fd)\n            # Account filenames too: equal bytes under new names cannot bypass limits.\n            existing_asset = False\n            if digest in entries:\n                stored_fd = os.open(digest, flags | os.O_DIRECTORY, dir_fd=root_fd)\n                try:\n                    existing_asset = path.name in os.listdir(stored_fd)\n                finally:\n                    os.close(stored_fd)\n            if not existing_asset and (retained_count >= 256 or retained_bytes + size > 512 * 1024 * 1024):\n                raise ValueError(\'Local archive store exceeds 256 files or 512 MiB\')\n            if digest not in entries:\n                # Bound disk use across intermediate builds as well as final inputs.\n                if len([name for name in entries if not name.startswith(\'.\')]) >= 128:\n                    raise ValueError(\'Local archive store exceeds 128 content identities\')\n                os.mkdir(digest, 0o755, dir_fd=root_fd)\n            content_fd = os.open(digest, flags | os.O_DIRECTORY, dir_fd=root_fd)\n            try:\n                # link is atomic and never replaces an existing asset or follows a link.\n                try:\n                    os.link(temp_name, path.name, src_dir_fd=root_fd, dst_dir_fd=content_fd)\n                except FileExistsError:\n                    existing_fd = os.open(path.name, flags, dir_fd=content_fd)\n                    with os.fdopen(existing_fd, \'rb\') as existing:\n                        info = os.fstat(existing.fileno())\n                        if not stat.S_ISREG(info.st_mode) or info.st_size != size:\n                            raise ValueError(\'Retained local archive is corrupt\')\n                        observed = hashlib.sha256()\n                        for block in iter(lambda: existing.read(1024 * 1024), b\'\'):\n                            observed.update(block)\n                        if observed.hexdigest() != digest:\n                            raise ValueError(\'Retained local archive is corrupt\')\n            finally:\n                os.close(content_fd)\n            return {\'sha256\': digest, \'path\': str(path), \'bytes\': size,\n                    \'retained\': str(store / digest / path.name)}\n        finally:\n            if temp_name is not None:\n                os.unlink(temp_name, dir_fd=root_fd)\n            if lock_fd is not None:\n                os.close(lock_fd)\n            os.close(root_fd)\n\ndef _physical_environment_sites(sites, *, issues=None, alias_evidence=None):\n    """Collapse only proven site aliases within one prefix, before scanning distributions.\n\n    Also embedded in the standalone wheel and tox installers. Keep unproven\n    directories separate even if their direct URL files have identical bytes.\n    """\n    import os\n    import stat\n\n    sites = sorted(sites)\n    issues = issues if issues is not None else []\n    aliases, physical = {}, {}\n    alias_evidence = alias_evidence if alias_evidence is not None else {}\n    for site in sites:\n        prefix = site.parent.parent.parent\n        try:\n            info = site.stat()\n            if not info.st_ino:\n                continue  # No usable physical identity; retain the observation.\n            physical.setdefault((prefix, info.st_dev, info.st_ino), []).append(site)\n        except OSError as exc:\n            issues.append({\'path\': str(site), \'error\': type(exc).__name__,\n                           \'operation\': \'directory_identity\'})\n    for (prefix, device, inode), group in physical.items():\n        if len(group) < 2:\n            continue\n        try:\n            # Prefer the physical target within this prefix, not a shortened\n            # version alias. Fall back deterministically for bind-mounted sites.\n            resolved_prefix = prefix.resolve(strict=True)\n            def preference(site):\n                native = resolved_prefix / site.relative_to(prefix)\n                return (site.resolve(strict=True) != native,\n                        site.parent.parent.name != \'lib\', str(site))\n            primary = min(group, key=preference)\n            for site in group:\n                if site == primary:\n                    continue\n                alias_stat, primary_stat = site.stat(), primary.stat()\n                if (not stat.S_ISDIR(alias_stat.st_mode) or not stat.S_ISDIR(primary_stat.st_mode)\n                        or (alias_stat.st_dev, alias_stat.st_ino) != (device, inode)\n                        or not os.path.samestat(alias_stat, primary_stat) or not site.samefile(primary)):\n                    raise ValueError(\'Directory identity changed during observation\')\n                aliases[str(site)] = str(primary)\n                alias_evidence[str(site)] = {\n                    \'primary\': str(primary), \'method\': \'samefile\',\n                    \'alias_stat\': {\'device\': alias_stat.st_dev, \'inode\': alias_stat.st_ino},\n                    \'primary_stat\': {\'device\': primary_stat.st_dev, \'inode\': primary_stat.st_ino},\n                    \'alias_realpath\': str(site.resolve(strict=True)),\n                    \'primary_realpath\': str(primary.resolve(strict=True))}\n        except (OSError, ValueError, RuntimeError) as exc:\n            # Partial alias proof must not suppress any member of this group.\n            for site in group:\n                aliases.pop(str(site), None)\n                alias_evidence.pop(str(site), None)\n            issues.append({\'paths\': [str(site) for site in group],\n                           \'operation\': \'directory_alias\', \'error\': type(exc).__name__,\n                           \'message\': str(exc)[:500]})\n    return [site for site in sites if str(site) not in aliases], aliases\n\ndef local_archive_installation_receipt(metadata, *, capture=None, interpreter=None,\n                                       store=\'/opt/env-agent-local-archives\'):\n    """Bind a successful native install to bytes observed before AND after it.\n\n    The sidecar never edits installer metadata. Readers authenticate it against\n    the current METADATA, RECORD and direct_url files; stale installs cannot\n    borrow another environment\'s receipt. This function is also embedded in\n    native preparation launchers, including Python 3.7 launchers.\n    """\n    import hashlib\n    import json\n    import os\n    from pathlib import Path\n    import re\n    import stat\n    import uuid\n    from email.parser import BytesParser\n    from urllib.parse import unquote, urlsplit\n\n    metadata = Path(metadata).resolve()\n    match = re.fullmatch(r\'(.+)/lib/python[^/]+/site-packages/[^/]+\\.dist-info\', str(metadata))\n    if not match:\n        return None\n    owner = match[1] + \'/bin/python\'\n    if interpreter is not None and str(Path(interpreter).parent / \'python\') != owner:\n        raise ValueError(\'Archive installation interpreter mismatch\')\n\n    def read(path, limit):\n        with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), \'rb\') as stream:\n            info = os.fstat(stream.fileno())\n            if not stat.S_ISREG(info.st_mode) or info.st_size > limit:\n                raise ValueError(\'Invalid archive installation evidence file\')\n            data = stream.read(limit + 1)\n            after = os.fstat(stream.fileno())\n            if len(data) > limit or (info.st_size, info.st_mtime_ns, info.st_ctime_ns) != (\n                    after.st_size, after.st_mtime_ns, after.st_ctime_ns):\n                raise ValueError(\'Archive installation evidence changed during observation\')\n            return data, {\'sha256\': hashlib.sha256(data).hexdigest(),\n                          \'bytes\': len(data), \'mtime_ns\': info.st_mtime_ns}\n\n    store = Path(store)\n    receipts = store / \'.installations\'\n    key = hashlib.sha256(str(metadata).encode()).hexdigest() + \'.json\'\n    target = receipts / key\n    if capture is None and not target.exists():\n        return None\n    for parent in (store, receipts):\n        if parent.is_symlink():\n            raise ValueError(\'Archive receipt directory is a symlink\')\n    files, content = {}, {}\n    for filename in (\'METADATA\', \'RECORD\', \'direct_url.json\'):\n        content[filename], files[filename] = read(metadata / filename, 8 * 1024 * 1024)\n    origin = json.loads(content[\'direct_url.json\'])\n    if (not isinstance(origin, dict) or not isinstance(origin.get(\'url\'), str)\n            or not isinstance(origin.get(\'archive_info\'), dict)):\n        raise ValueError(\'Invalid local archive installation metadata\')\n    url = urlsplit(origin.get(\'url\', \'\'))\n    path = unquote(url.path)\n    if (url.scheme != \'file\' or url.netloc or url.query or url.fragment\n            or \'archive_info\' not in origin or \'..\' in Path(path).parts):\n        raise ValueError(\'Archive installation origin is not a local archive\')\n    parsed = BytesParser().parsebytes(content[\'METADATA\'], headersonly=True)\n    binding = {\'interpreter\': owner, \'metadata_path\': str(metadata / \'METADATA\'),\n               \'name\': str(parsed.get(\'Name\', \'\')), \'version\': str(parsed.get(\'Version\', \'\')),\n               \'path\': path}\n    if capture is not None:\n        if (capture.get(\'path\') != path or not re.fullmatch(\'[a-f0-9]{64}\', capture.get(\'sha256\', \'\'))\n                or not binding[\'name\'] or not binding[\'version\']):\n            raise ValueError(\'Installed archive does not match the captured input\')\n        receipt = {\'schema_version\': 1, **binding, \'sha256\': capture[\'sha256\'], \'files\': files}\n        declared = origin[\'archive_info\'].get(\'hashes\', {}).get(\'sha256\')\n        legacy = origin[\'archive_info\'].get(\'hash\', \'\')\n        if not declared and legacy.startswith(\'sha256=\'):\n            declared = legacy.split(\'=\', 1)[1]\n        if declared and declared != receipt[\'sha256\']:\n            raise ValueError(\'Installer hash conflicts with captured archive\')\n        receipts.mkdir(parents=True, exist_ok=True)\n        temporary = receipts / (\'.pending-\' + uuid.uuid4().hex)\n        try:\n            with temporary.open(\'x\') as stream:\n                json.dump(receipt, stream, sort_keys=True)\n            os.replace(temporary, target)\n        finally:\n            if temporary.exists():\n                temporary.unlink()\n    else:\n        receipt = json.loads(read(target, 16384)[0])\n        def same_files(expected):\n            if not isinstance(expected, dict) or expected.keys() != files.keys():\n                return False\n            for name, actual in files.items():\n                before = expected[name]\n                if not isinstance(before, dict) or any(before.get(k) != actual[k] for k in (\'sha256\', \'bytes\')):\n                    return False\n                stamp = before.get(\'mtime_ns\')\n                # OCI/Docker layer export truncates subsecond mtimes. Accept\n                # only that exact precision loss, never different content or a\n                # changed second. Hashes and installation ownership stay exact.\n                if not isinstance(stamp, int) or actual[\'mtime_ns\'] not in (stamp, stamp // 1000000000 * 1000000000):\n                    return False\n            return True\n        if (not isinstance(receipt, dict) or receipt.get(\'schema_version\') != 1 or not same_files(receipt.get(\'files\'))\n                or any(receipt.get(k) != v for k, v in binding.items())\n                or not re.fullmatch(\'[a-f0-9]{64}\', receipt.get(\'sha256\', \'\'))):\n            raise ValueError(\'Stale or mismatched archive installation receipt\')\n    declared = origin[\'archive_info\'].get(\'hashes\', {}).get(\'sha256\')\n    legacy = origin[\'archive_info\'].get(\'hash\', \'\')\n    if not declared and legacy.startswith(\'sha256=\'):\n        declared = legacy.split(\'=\', 1)[1]\n    if declared and declared != receipt[\'sha256\']:\n        raise ValueError(\'Installer hash conflicts with captured archive\')\n    return {\'schema_version\': 1, \'status\': \'verified\', **binding, \'sha256\': receipt[\'sha256\']}\n\ndef record_archive_installation(captures, interpreter):\n    """Seal receipts only after the native installer returned successfully."""\n    import json\n    from pathlib import Path\n    from urllib.parse import unquote, urlsplit\n    root = Path(interpreter).parent.parent\n    sites, _ = _physical_environment_sites(root.glob(\'lib/python*/site-packages\'))\n    for capture in captures:\n        after = retain_local_archive(capture[\'path\'])\n        if not after or after[\'sha256\'] != capture[\'sha256\']:\n            raise ValueError(\'Local archive changed while the native installer consumed it\')\n        found = []\n        for site in sites:\n            for metadata in site.glob(\'*.dist-info\'):\n                direct = metadata / \'direct_url.json\'\n                if not direct.is_file() or direct.is_symlink() or direct.stat().st_size > 8192:\n                    continue\n                origin = json.loads(direct.read_text())\n                url = urlsplit(origin.get(\'url\', \'\'))\n                if url.scheme == \'file\' and not url.netloc and unquote(url.path) == capture[\'path\']:\n                    found.append(metadata)\n        if len(found) != 1:\n            raise ValueError(\'Native installation has no unique observed distribution for the captured archive\')\n        local_archive_installation_receipt(found[0], capture=capture, interpreter=str(interpreter))\n\ndef install_tox_archive_capture():\n    """Observe tox 3/4 package inputs before installation and native cleanup.\n\n    Applies to every environment, package environment and installer, including\n    multiple environments in one tox invocation. Native arguments, return values,\n    exceptions, package bytes and installation metadata are left intact.\n    """\n    import functools\n    import sys\n    try:\n        from tox.tox_env.python.runner import PythonRun\n    except ImportError:\n        try:\n            from importlib import import_module\n            VirtualEnv = import_module(\'tox.venv\').VirtualEnv\n        except ImportError:\n            return  # Unknown runners retain ordinary file/hash verification.\n        original = getattr(VirtualEnv, \'install_pkg\', None)\n        if not callable(original) or getattr(original, \'_repo_env_archive_capture\', False):\n            return\n\n        @functools.wraps(original)\n        def install_pkg(self, path, *args, **kwargs):\n            capture = None\n            try:\n                capture = retain_local_archive(path)\n            except (OSError, ValueError, TypeError) as exc:\n                print(\'[repo-env-archive] Could not retain local package: \' + str(exc)[:500],\n                      file=sys.stderr, flush=True)\n            result = original(self, path, *args, **kwargs)\n            if capture is not None and result is not False:\n                try:\n                    record_archive_installation([capture], self.envconfig.envpython)\n                except (OSError, ValueError, TypeError) as exc:\n                    print(\'[repo-env-archive] Could not bind local installation: \' + str(exc)[:500],\n                          file=sys.stderr, flush=True)\n            return result\n\n        install_pkg._repo_env_archive_capture = True\n        VirtualEnv.install_pkg = install_pkg\n        return\n    # Observe the actual installer boundary, including tox plugins (e.g. uv).\n    # Packaging alone does not prove which environment consumed those bytes.\n    from tox.tox_env.api import ToxEnv\n    install = getattr(ToxEnv, \'_install\', None)\n    if callable(install) and not getattr(install, \'_repo_env_archive_capture\', False):\n        @functools.wraps(install)\n        def install_packages(self, arguments, *args, **kwargs):\n            captures = []\n            if isinstance(arguments, (list, tuple)):\n                for package in arguments:\n                    path = getattr(package, \'path\', None)\n                    if path is not None:\n                        try:\n                            capture = retain_local_archive(path)\n                            if capture is not None:\n                                captures.append(capture)\n                        except (OSError, ValueError, TypeError) as exc:\n                            print(\'[repo-env-archive] Could not retain install input: \' + str(exc)[:500],\n                                  file=sys.stderr, flush=True)\n            result = install(self, arguments, *args, **kwargs)\n            if captures:\n                try:\n                    record_archive_installation(captures, self.env_python())\n                except (OSError, ValueError, TypeError) as exc:\n                    print(\'[repo-env-archive] Could not bind local installation: \' + str(exc)[:500],\n                          file=sys.stderr, flush=True)\n            return result\n        install_packages._repo_env_archive_capture = True\n        ToxEnv._install = install_packages\n    original = getattr(PythonRun, \'_build_packages\', None)\n    if not callable(original) or getattr(original, \'_repo_env_archive_capture\', False):\n        return\n\n    @functools.wraps(original)\n    def build_packages(self, *args, **kwargs):\n        packages = original(self, *args, **kwargs)\n        if isinstance(packages, (list, tuple)):\n            for package in packages:\n                path = getattr(package, \'path\', None)\n                if path is not None:\n                    try:\n                        retain_local_archive(path)\n                    except (OSError, ValueError, TypeError) as exc:\n                        # Missing capture must not change native test/setup semantics.\n                        # Export will require the exact installed bytes and report a\n                        # structured blocker if none of its verified sources survives.\n                        print(\'[repo-env-archive] Could not retain local package: \' + str(exc)[:500],\n                              file=sys.stderr, flush=True)\n        return packages\n\n    build_packages._repo_env_archive_capture = True\n    PythonRun._build_packages = build_packages\n\ndef _install_tox_setup_adapter(*, preparing=False):\n    """Reuse only a successful, unchanged tox-pdm dependency installation.\n\n    Embedded in preparation and loaded by the validation sitecustomize. Test\n    commands and tox environment/package setup retain their native behavior.\n    """\n    import hashlib\n    try:\n        from importlib import metadata as _metadata\n    except ImportError:\n        try:\n            import importlib_metadata as _metadata\n        except ImportError:\n            return  # Optional tox-pdm cache; native setup still runs normally.\n    import json\n    import os\n    from pathlib import Path\n    import sys\n    import time\n\n    argv = getattr(sys, \'orig_argv\', [])\n    if not (Path(sys.argv[0]).name in {\'tox\', \'tox.exe\'} or\n            any(argv[i:i + 2] == [\'-m\', \'tox\'] for i in range(len(argv) - 1))):\n        return\n    try:\n        from tox_pdm.plugin import PdmRunner\n        from tox.execute.api import Outcome\n        from tox.execute.request import ExecuteRequest\n    except ImportError:\n        return\n    if getattr(PdmRunner.execute, \'_repo_env_setup_adapter\', False):\n        return\n    original = PdmRunner.execute\n\n    def execute(self, cmd, stdin, show=None, cwd=None, run_id=\'\', executor=None, **kwargs):\n        def native():\n            return original(self, cmd, stdin, show, cwd, run_id, executor, **kwargs)\n        # Only tox-pdm\'s own dependency phase qualifies. Commands, commands_pre\n        # and custom executors must always execute, even if they invoke PDM.\n        # Extra native options are not covered by the preparation receipt.\n        if (run_id != \'install_deps\' or executor is not None or kwargs or len(cmd) < 3\n                or str(cmd[0]) != self.options.pdm or list(cmd[1:3]) != [\'sync\', \'--no-self\']):\n            return native()\n        receipt = Path(self.env_dir) / \'.repo-env-pdm-setup.json\'\n        try:\n            root = Path(self.core[\'tox_root\'])\n            inputs = {}\n            for name in (\'pyproject.toml\', \'pdm.lock\', \'pdm.toml\', \'.pdm.toml\', \'tox.ini\', \'setup.cfg\', \'.pdm-python\'):\n                path = root / name\n                if path.exists():\n                    if path.stat().st_size > 8_000_000:\n                        return native()\n                    inputs[name] = hashlib.sha256(path.read_bytes()).hexdigest()\n            if \'pdm.lock\' not in inputs:\n                return native()\n            environment = self.environment_variables\n            policy = {k: v for k, v in environment.items()\n                      if k.startswith((\'PDM_\', \'PIP_\', \'UV_\')) or k == \'VIRTUAL_ENV\'}\n            for key in (\'PIP_CONSTRAINT\', \'PIP_BUILD_CONSTRAINT\', \'PIP_REQUIREMENT\',\n                        \'UV_CONSTRAINT\', \'UV_BUILD_CONSTRAINT\'):\n                for name in policy.get(key, \'\').split():\n                    path = Path(cwd or root) / name\n                    if not path.is_file() or path.stat().st_size > 8_000_000:\n                        return native()\n                    inputs[str(path)] = hashlib.sha256(path.read_bytes()).hexdigest()\n            identity = {\'command\': [str(arg) for arg in cmd], \'cwd\': str(cwd or root),\n                \'environment\': str(self.env_dir), \'policy\': policy, \'inputs\': inputs,\n                \'venv\': (Path(self.env_dir) / \'pyvenv.cfg\').read_text(),\n                \'tools\': {name: _metadata.version(name) for name in (\'tox\', \'tox-pdm\')}}\n            key = hashlib.sha256(json.dumps(identity, sort_keys=True).encode()).hexdigest()\n            saved = json.loads(receipt.read_text()) if receipt.is_file() and receipt.stat().st_size < 4096 else {}\n        except (OSError, ValueError, KeyError, AttributeError, _metadata.PackageNotFoundError):\n            return native()\n        if not preparing and saved == {\'schema_version\': 1, \'key\': key, \'exit_code\': 0}:\n            notice = \'[repo-env-setup] Reusing prepared PDM dependencies in \' + str(self.env_dir)\n            print(notice, file=sys.stderr, flush=True)\n            now = time.monotonic()\n            return Outcome(ExecuteRequest(cmd, Path(cwd or root), environment, stdin, run_id),\n                False, 0, \'\', notice + \'\\n\', now, now, [str(arg) for arg in cmd],\n                {\'repo_env_setup\': \'reused_preparation\', \'receipt_sha256\': key})\n        # Never retain an earlier success if a new preparation fails.\n        try:\n            receipt.unlink()\n        except FileNotFoundError:\n            pass\n        outcome = native()\n        if preparing and outcome.exit_code == 0:\n            receipt.write_text(json.dumps({\'schema_version\': 1, \'key\': key, \'exit_code\': 0}))\n        return outcome\n\n    execute._repo_env_setup_adapter = True\n    PdmRunner.execute = execute\n\ndef install_tox_preparation_observer():\n    """Embedded only in preparation; observe tox 3/4\'s actual environment results.\n\n    Do not infer success from output text, a directory left by an earlier run,\n    or the auto-provisioning parent\'s exit status. No test command is executed\n    by this observer, and repository result-json/no-capture options are intact.\n    """\n    import functools\n    import json\n    import os\n    import re\n    from pathlib import Path\n    import uuid\n\n    folder = os.environ.get(\'REPO_ENV_TOX_PREPARATION_RECEIPTS\')\n    if not folder:\n        return\n\n    def record(values, selected):\n        path = Path(folder) / (str(os.getpid()) + \'-\' + uuid.uuid4().hex + \'.json\')\n        temporary = path.with_suffix(\'.tmp\')\n        temporary.write_text(json.dumps({\'schema_version\': 2, \'environments\': values, \'selected\': selected}))\n        temporary.replace(path)\n\n    try:\n        from tox.session.cmd.run import common\n    except ImportError:\n        # Only tox 3 provides these modules. The controller can use tox 4.\n        from importlib import import_module\n        try:\n            InterpreterNotFound = import_module(\'tox.exception\').InterpreterNotFound\n            Session = import_module(\'tox.session\').Session\n        except (ImportError, AttributeError):\n            return\n        original = getattr(Session, \'_summary\', None)\n        if not callable(original) or getattr(original, \'_repo_env_preparation\', False):\n            return\n\n        @functools.wraps(original)\n        def summary(self, *args, **kwargs):\n            result = original(self, *args, **kwargs)\n            values = []\n            for name, env in self.venv_dict.items():\n                status = getattr(env, \'status\', \'undefined\')\n                prepared = (status in (None, \'skipped tests\')\n                            and os.path.isfile(str(env.envconfig.envpython)))\n                values.append({\'name\': name, \'prepared\': prepared,\n                               \'failed\': result != 0 and not prepared, \'status\': str(status),\n                               \'missing_python\': [env.envconfig.basepython] if isinstance(status, InterpreterNotFound) else [],\n                               \'platform_excluded\': status == \'platform mismatch\'})\n            record(values, list(self.venv_dict))\n            return result\n\n        summary._repo_env_preparation = True\n        Session._summary = summary\n        return\n    original = getattr(common, \'_handle_one_run_done\', None)\n    if not callable(original) or getattr(original, \'_repo_env_preparation\', False):\n        return\n\n    @functools.wraps(original)\n    def finished(result, spinner, state, *args, **kwargs):\n        value = original(result, spinner, state, *args, **kwargs)\n        # Use tox\'s own resolved selection (including labels, factors and CLI\n        # filters). A callback for one successful env cannot certify its peers.\n        selector = state.envs\n        selected = list(selector.iter() if hasattr(selector, \'iter\') else selector())\n        platform_excluded = False\n        missing_python = []\n        if result.skipped or result.code != 0:\n            env = state.envs[result.name] if hasattr(selector, \'iter\') else state.tox_env(result.name)\n            pattern = env.conf[\'platform\']\n            platform_excluded = bool(result.skipped and pattern and not re.fullmatch(pattern, env.runs_on_platform))\n            if (not platform_excluded and getattr(env, \'_base_python_searched\', False) is True\n                    and getattr(env, \'_base_python\', False) is None):\n                missing_python = list(env.conf[\'base_python\'])\n        record([{\'name\': result.name, \'prepared\': result.code == 0 and not result.skipped,\n                 \'failed\': result.code != 0 and not result.skipped,\n                 \'exit_code\': result.code, \'skipped\': result.skipped,\n                 \'platform_excluded\': platform_excluded, \'missing_python\': missing_python}], selected)\n        return value\n\n    finished._repo_env_preparation = True\n    common._handle_one_run_done = finished\n\ninstall_tox_archive_capture()\n_install_tox_setup_adapter(preparing=True)\ninstall_tox_preparation_observer()\n')
    env = dict(os.environ)
    receipts = pathlib.Path(folder, "receipts")
    receipts.mkdir()
    env["REPO_ENV_TOX_PREPARATION_RECEIPTS"] = str(receipts)
    env["PYTHONPATH"] = os.pathsep.join([folder, env.get("PYTHONPATH", "")]).rstrip(os.pathsep)
    raise SystemExit(run_tox_preparation(['tox', '-e', 'fulltest-py310', '--notest'], env, receipts))
REA_TOX_PREPARE
REPO_ENV_STEP

FROM rea-ci-step-16 AS rea-ci-step-17
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:17:d66e89b9b53272a5e7a2560da5d5557b510cf5cf7a3ac98aaeae8775ba54b3d7; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import hashlib, pathlib, shutil, subprocess
records = [{'path': '/workspace/.tox/.tmp/package/1/baybe-0.9.1.post192.tar.gz', 'sha256': '1fc828dbd24c1356f5e1796ecfdb170f7a4bd62323de929029beb20060771022', 'asset': 'local-archives/1fc828dbd24c1356f5e1796ecfdb170f7a4bd62323de929029beb20060771022/baybe-0.9.1.post192.tar.gz', 'interpreters': ['/workspace/.tox/fulltest-py310/bin/python'], 'export_source': '/opt/env-agent-local-archives/1fc828dbd24c1356f5e1796ecfdb170f7a4bd62323de929029beb20060771022/baybe-0.9.1.post192.tar.gz'}]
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

FROM rea-ci-step-17 AS rea-ci-step-18
RUN printf '%s\n' REPO_ENV_AGENT_STEP:18:d8b6ada7e19478df38de0915338171c78c48ec84bd8ef88e5b1cb2a21ec2c335; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PIP_CONSTRAINT=''; export PIP_EDITABLE=''; export PIP_REQUIREMENT=''; /opt/tools/pip/bin/python -m pip --python /opt/tools/uv/bin/python install --no-input --no-deps pip===23.0.1 setuptools===79.0.1 uv===0.6.17 && /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install --no-input --no-deps alabaster===0.7.16 altair===4.2.2 anyio===4.4.0 argon2-cffi===23.1.0 argon2-cffi-bindings===21.2.0 arrow===1.3.0 asttokens===2.4.1 async-lru===2.0.4 attrs===23.2.0 autograd===1.6.2 autograd-gamma===0.4.2 babel===2.15.0 beautifulsoup4===4.12.3 bleach===6.1.0 blinker===1.8.2 boolean-py===4.0 botorch===0.11.1 cachecontrol===0.14.0 cachetools===7.3.6 cattrs===23.2.3 certifi===2024.6.2 cffi===1.16.0 cfgv===3.4.0 charset-normalizer===3.3.2 click===8.1.7 cloudpickle===3.0.0 colorama===0.4.6 coloredlogs===15.0.1 comm===0.2.2 contourpy===1.2.1 coverage===7.5.3 cycler===0.12.1 cyclonedx-python-lib===7.4.1 dask===2024.6.1 debugpy===1.8.1 decorator===5.1.1 defusedxml===0.7.1 deprecated===1.2.14 distlib===0.4.5 docstring-parser-fork===0.0.5 docutils===0.21.2 entrypoints===0.4 et-xmlfile===1.1.0 exceptiongroup===1.2.1 executing===2.0.1 fastjsonschema===2.20.0 filelock===4.1.0 flake8===7.0.0 flatbuffers===24.3.25 fonttools===4.53.0 formulaic===1.0.1 fqdn===1.5.1 fsspec===2026.9.0 funcy===1.17 funcy-stubs===0.1.1 furo===2024.5.6 future===1.0.0 gitdb===4.0.11 gitpython===3.1.43 googleapis-common-protos===1.63.1 gpytorch===1.11 grpcio===1.64.1 h11===0.14.0 h5netcdf===1.3.0 h5py===3.11.0 html5lib===1.1 httpcore===1.0.5 httpx===0.27.0 humanfriendly===10.0 hypothesis===6.103.2 identify===2.5.36 idna===3.7 imagesize===1.4.1 importlib-metadata===7.1.0 iniconfig===2.0.0 interface-meta===1.3.0 ipykernel===6.29.4 ipython===8.25.0 ipywidgets===8.1.3 isoduration===20.11.0 jaxtyping===0.2.30 jedi===0.19.1 jinja2===3.1.6 joblib===1.4.2 json5===0.9.25 jsonpointer===3.0.0 jsonschema===4.22.0 jsonschema-specifications===2023.12.1 jupyter===1.0.0 jupyter-client===8.6.2 jupyter-console===6.6.3 jupyter-core===5.7.2 jupyter-events===0.10.0 jupyter-lsp===2.2.5 jupyter-server===2.14.1 jupyter-server-terminals===0.5.3 jupyterlab===4.2.2 jupyterlab-pygments===0.3.0 jupyterlab-server===2.27.2 jupyterlab-widgets===3.0.11 jupytext===1.16.2 kiwisolver===1.4.5 license-expression===30.3.0 lifelines===0.28.0 linear-operator===0.5.1 locket===1.0.0 markdown-it-py===3.0.0 markupsafe===3.0.4 matplotlib===3.9.0 matplotlib-inline===0.1.7 mccabe===0.7.0 mdit-py-plugins===0.4.1 mdurl===0.1.2 mistune===3.0.2 mordredcommunity===2.0.5 mpmath===1.3.0 msgpack===1.0.8 multipledispatch===1.0.0 mypy===1.10.0 mypy-extensions===1.0.0 myst-parser===3.0.1 nbclient===0.10.0 nbconvert===7.16.4 nbformat===5.10.4 nest-asyncio===1.6.0 networkx===3.4.2 ngboost===0.5.1 nodeenv===1.9.1 notebook===7.2.1 notebook-shim===0.2.4 numpy===1.26.4 numpydoc===1.7.0 onnx===1.16.1 onnxconverter-common===1.14.0 onnxruntime===1.18.0 openpyxl===3.1.4 opentelemetry-api===1.25.0 opentelemetry-exporter-otlp===1.25.0 opentelemetry-exporter-otlp-proto-common===1.25.0 opentelemetry-exporter-otlp-proto-grpc===1.25.0 opentelemetry-exporter-otlp-proto-http===1.25.0 opentelemetry-propagator-aws-xray===1.0.1 opentelemetry-proto===1.25.0 opentelemetry-sdk===1.25.0 opentelemetry-sdk-extension-aws===2.0.1 opentelemetry-semantic-conventions===0.46b0 opt-einsum===3.3.0 overrides===7.7.0 packageurl-python===0.15.1 packaging===26.4 pandas===2.2.2 pandas-stubs===2.2.2.240603 pandocfilters===1.5.1 parso===0.8.4 partd===1.4.2 pexpect===4.9.0 pillow===10.3.0 pip===23.0.1 pip-api===0.0.33 pip-audit===2.7.3 pip-requirements-parser===32.0.1 platformdirs===4.12.4 plotly===5.22.0 pluggy===1.7.0 pre-commit===2.19.0 prometheus-client===0.20.0 prompt-toolkit===3.0.47 protobuf===3.20.2 psutil===6.0.0 ptyprocess===0.7.0 pure-eval===0.2.2 py-serializable===1.0.3 pyarrow===16.1.0 pycodestyle===2.11.1 pycparser===2.22 pydeck===0.9.1 pydoclint===0.2.1 pyflakes===3.2.0 pygments===2.18.0 pympler===1.0.1 pyparsing===3.1.2 pyproject-api===1.11.4 pyro-api===0.1.2 pyro-ppl===1.9.1 pytest===8.2.2 pytest-cov===5.0.0 pytest-error-for-skips===2.0.2 python-dateutil===2.9.0.post0 python-discovery===1.9.16 python-json-logger===2.0.7 pytz===2024.1 pyyaml===6.0.1 pyzmq===26.0.3 qtconsole===5.5.2 qtpy===2.4.1 rdkit===2023.9.6 referencing===0.35.1 requests===2.32.3 rfc3339-validator===0.1.4 rfc3986-validator===0.1.1 rich===13.7.1 rpds-py===0.18.1 ruff===0.1.6 scikit-learn===1.5.0 scikit-learn-extra===0.3.0 scipy===1.13.1 seaborn===0.13.2 send2trash===1.8.3 setuptools===79.0.1 setuptools-scm===8.1.0 six===1.16.0 skl2onnx===1.17.0 smmap===5.0.1 sniffio===1.3.1 snowballstemmer===2.2.0 sortedcontainers===2.4.0 soupsieve===2.5 sphinx===7.3.7 sphinx-autodoc-typehints===2.2.0 sphinx-basic-ng===1.0.0b2 sphinx-copybutton===0.5.2 sphinxcontrib-applehelp===1.0.8 sphinxcontrib-devhelp===1.0.6 sphinxcontrib-htmlhelp===2.0.5 sphinxcontrib-jsmath===1.0.1 sphinxcontrib-qthelp===1.0.7 sphinxcontrib-serializinghtml===1.1.10 stack-data===0.6.3 streamlit===1.22.0 sympy===1.14.0 tabulate===0.9.0 tenacity===8.4.1 terminado===0.18.1 threadpoolctl===3.5.0 tinycss2===1.3.0 toml===0.10.2 tomli===2.5.0 tomli-w===1.2.0 toolz===0.12.1 tornado===6.4.1 tox===4.65.0 tox-uv===1.36.1 tox-uv-bare===1.36.1 tqdm===4.66.4 traitlets===5.14.3 typeguard===2.13.3 types-python-dateutil===2.9.0.20240316 types-pytz===2024.1.0.20240417 types-seaborn===0.13.2.20240618 typing-extensions===4.16.0 typos===1.16.23 tzdata===2024.1 tzlocal===5.2 uri-template===1.3.0 urllib3===2.2.2 uv===0.14.0 validators===0.28.3 virtualenv===21.19.0 watchdog===4.0.1 wcwidth===0.2.13 webcolors===24.6.0 webencodings===0.5.1 websocket-client===1.8.0 widgetsnbextension===4.0.11 wrapt===1.16.0 xarray===2024.6.0 xyzpy===1.2.1 zipp===3.19.2 && /opt/tools/pip/bin/python -m pip --python /workspace/.tox/.pkg/bin/python install --no-input --no-deps packaging===26.4 setuptools===84.2.1 setuptools-scm===10.3.4 tomli===2.5.0 typing-extensions===4.16.0 vcs-versioning===2.6.0 && /opt/tools/pip/bin/python -m pip --python /workspace/.tox/fulltest-py310/bin/python install --no-input --no-deps alabaster===1.0.0 altair===6.2.2 anyio===4.16.0 attrs===26.1.0 autograd===1.9.1 autograd-gamma===0.5.0 babel===2.19.0 blinker===1.9.0 botorch===0.16.1 cattrs===26.2.1 certifi===2026.11.20 cfgv===3.5.0 charset-normalizer===3.5.3 click===8.5.1 cloudpickle===3.1.3 coloredlogs===15.0.1 contourpy===1.3.2 coverage===7.16.2 cuda-bindings===13.4.4 cuda-pathfinder===1.8.3 cuda-toolkit===13.0.3.0 cycler===0.12.1 deprecated===1.3.1 distlib===0.4.5 docstring-parser-fork===0.0.16 docutils===0.21.2 et-xmlfile===2.0.0 exceptiongroup===1.3.2 filelock===4.1.0 flake8===7.0.0 flatbuffers===26.12.11 fonttools===4.65.0 formulaic===1.2.2 fsspec===2026.9.0 funcy===2.1 gitdb===4.0.12 gitpython===3.2.1 googleapis-common-protos===1.73.0 gpytorch===1.15.2 grpcio===1.86.1 h11===0.16.0 h5netcdf===1.9.0 h5py===3.16.0 httptools===0.9.0 humanfriendly===10.1 hypothesis===6.168.5 identify===2.6.20 idna===3.22 imagesize===2.0.1 importlib-metadata===8.4.0 iniconfig===2.3.1 interface-meta===2.0.1 itsdangerous===2.2.0 jinja2===3.1.6 joblib===1.6.0 jsonschema===4.26.0 jsonschema-specifications===2025.9.1 kiwisolver===1.5.1 lifelines===0.30.0 linear-operator===0.6.2 markupsafe===3.0.4 matplotlib===3.10.9 mccabe===0.7.0 mordredcommunity===2.1.0 mpmath===1.3.0 multipledispatch===1.0.0 mypy-extensions===1.2.0 narwhals===2.30.0 networkx===3.4.2 ngboost===0.5.4 nodeenv===1.12.0 numpy===1.26.4 numpydoc===1.11.0 nvidia-cublas===13.1.1.3 nvidia-cuda-cupti===13.0.85 nvidia-cuda-nvrtc===13.0.88 nvidia-cuda-runtime===13.0.96 nvidia-cudnn-cu13===9.24.0.43 nvidia-cufft===12.0.0.61 nvidia-cufile===1.15.1.6 nvidia-curand===10.4.0.35 nvidia-cusolver===12.0.4.66 nvidia-cusparse===12.6.3.3 nvidia-cusparselt-cu13===0.8.1 nvidia-nccl-cu13===2.30.7 nvidia-nvjitlink===13.5.79 nvidia-nvshmem-cu13===3.4.5 nvidia-nvtx===13.0.85 onnx===1.17.0 onnxruntime===1.23.2 openpyxl===3.1.5 opentelemetry-api===1.27.0 opentelemetry-exporter-otlp===1.27.0 opentelemetry-exporter-otlp-proto-common===1.27.0 opentelemetry-exporter-otlp-proto-grpc===1.27.0 opentelemetry-exporter-otlp-proto-http===1.27.0 opentelemetry-propagator-aws-xray===1.0.2 opentelemetry-proto===1.27.0 opentelemetry-sdk===1.27.0 opentelemetry-sdk-extension-aws===2.1.0 opentelemetry-semantic-conventions===0.48b0 opt-einsum===3.4.0 packaging===26.4 pandas===2.3.3 pillow===12.3.0 platformdirs===4.12.4 plotly===7.3.0 pluggy===1.7.0 pre-commit===2.19.0 protobuf===3.20.3 pyarrow===24.0.0 pycodestyle===2.11.1 pydeck===0.9.4 pydoclint===0.2.1 pyflakes===3.2.0 pygments===2.21.1 pyparsing===3.3.4 pyre-extensions===0.0.32 pyro-api===0.1.2 pyro-ppl===1.9.3 pytest===9.2.0 pytest-cov===7.1.0 pytest-error-for-skips===2.0.2 python-dateutil===3.0.0 python-discovery===1.9.16 python-multipart===0.0.32 pytz===2026.6 pyyaml===6.0.5 rdkit===2026.9.2 referencing===0.37.0 requests===2.34.2 rpds-py===0.30.0 ruff===0.1.6 scikit-learn===1.5.2 scikit-learn-extra===0.3.1 scipy===1.15.3 seaborn===0.13.2 setuptools===84.2.1 setuptools-scm===10.3.4 six===1.17.0 skl2onnx===1.21.0 smmap===5.0.3 snowballstemmer===3.2.1 sortedcontainers===2.4.0 sphinx===8.1.3 sphinxcontrib-applehelp===2.0.0 sphinxcontrib-devhelp===2.0.0 sphinxcontrib-htmlhelp===2.1.0 sphinxcontrib-jsmath===2.0.0 sphinxcontrib-qthelp===2.0.0 sphinxcontrib-serializinghtml===2.0.0 starlette===1.7.0 streamlit===1.60.0 sympy===1.14.0 tenacity===9.2.1 threadpoolctl===3.8.0 toml===0.10.2 tomli===2.5.0 torch===2.14.1 tornado===6.5.10 tqdm===4.70.2 triton===3.8.0 typing-extensions===4.16.0 typing-inspect===0.9.0 typos===1.16.23 tzdata===2026.6 urllib3===2.8.1 uvicorn===0.54.0 vcs-versioning===2.6.0 virtualenv===21.19.0 watchdog===6.0.0 websockets===16.1.1 wrapt===2.5.2 xarray===2025.6.1 xyzpy===1.3.5 zipp===4.1.2 && /opt/tools/pip/bin/python -m pip --python /opt/tools/pip/bin/python install --no-input --no-deps pip===26.0.1 setuptools===79.0.1

FROM rea-ci-step-18 AS rea-ci-step-19
RUN printf '%s\n' REPO_ENV_AGENT_STEP:19:9a187a546d4805c7ed0f610ff4e8936e759568db58936051d4fbd003a40dd6f2; test -x /opt/tools/pip/bin/python && /opt/tools/pip/bin/python -m pip --version >/dev/null && test -x /opt/venv/bin/python && /opt/venv/bin/python --version >/dev/null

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

FROM rea-ci-step-19
COPY --from=rea-ci-audit-19 /opt/rea-ci-result.json /opt/env-agent-ci-artifacts.json
CMD ["/opt/venv/bin/python", "--version"]
