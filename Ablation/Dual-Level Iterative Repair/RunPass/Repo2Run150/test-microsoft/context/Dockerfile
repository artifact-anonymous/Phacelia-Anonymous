# syntax=docker/dockerfile:1
FROM python:3.10-slim-bookworm@sha256:5be5aaecb962a41567bc8041f1e9e3432cb085b037fe057f9a562630b2e4b370 AS rea-ci-base
USER 0:0
LABEL org.opencontainers.image.revision="8b11659b91d06f87c2d22e541dbcd0092baf2157"
WORKDIR /workspace
COPY source/ /workspace/
COPY inputs/ /opt/env-agent-inputs/
SHELL ["/bin/bash", "-euo", "pipefail", "-c"]

ENV PATH="/opt/venv/bin:/opt/env-agent-tools/bin:/usr/local/bin:/usr/local/sbin:/usr/sbin:/usr/bin:/sbin:/bin" \
    SHELL="/bin/bash" \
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
RUN printf '%s\n' REPO_ENV_AGENT_STEP:2:237616466aa6cb32f305a7ac00f5bad4686c98d0f0a8e181948bb900f8c693d6; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export REA_FROZEN_APT_ARCHIVES=32b063402d671d6279f51dbd3a94881386cf2358eb09cd71c3deff2e95a1192e; /usr/local/bin/python -I -S /opt/env-agent-inputs/apt-installer.py b6387baa31e50418cee0f201644976fe2c86f3fe53b78803f10eaffde8518d94 32b063402d671d6279f51dbd3a94881386cf2358eb09cd71c3deff2e95a1192e 'mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends git make && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends git make) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends git make))'

FROM rea-ci-step-2 AS rea-ci-step-3
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:3:b5d2c3438947281014efe2fdd038a99828f65baceb02e394aff1a724977ad253; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import hashlib, json, os, shutil, subprocess, sys
requirements = {'requires_history': True, 'requires_tags': True, 'tags_complete': True, 'tag_refs_sha256': '3dc1d4be7d19e244d4b26ab46cb93fcc3b3e1047e75e2838753b1619451490d4', 'commit': '8b11659b91d06f87c2d22e541dbcd0092baf2157'}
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
RUN printf '%s\n' REPO_ENV_AGENT_STEP:4:e671535b5d07b97713cf0dfd6811d80ee635853b6b06c553a91e85d7825532d9; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export REA_FROZEN_APT_ARCHIVES=f3134172b07fbdff0ef3509c92a6af0029265c39762c9b4ea928834593dc90af; /usr/local/bin/python -I -S /opt/env-agent-inputs/apt-installer.py 09c34836ab102875612858167cf827b94108172452f88f22b7b07aaba6590fee f3134172b07fbdff0ef3509c92a6af0029265c39762c9b4ea928834593dc90af 'mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends build-essential patch pkg-config && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential patch pkg-config) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential patch pkg-config))'

FROM rea-ci-step-4 AS rea-ci-step-5
RUN printf '%s\n' REPO_ENV_AGENT_STEP:5:26ecc30cb72c704a7ac4be0df310265ba94a3aa2d73bd561efe6f848cf099d76; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pip && /opt/tools/pip/bin/python -m pip install --no-input pip==26.0.1 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pip/bin/pip /opt/env-agent-tools/bin/pip

FROM rea-ci-step-5 AS rea-ci-step-6
RUN printf '%s\n' REPO_ENV_AGENT_STEP:6:ab16f35e35d09db788bbd10d9d84f94fa88b402b51e182244ea47fe38a827b3b; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python -m venv /opt/venv

FROM rea-ci-step-6 AS rea-ci-step-7
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:7:3ff5cc5c0c91ac42699955c43527c66c98de5d73139623748e2106e443b2791a; REA_FROZEN_WHEEL_BINDINGS=6d082eee436441f8d9a55002c44f9a237713bfc542e91a9d59e3c0990c8e6096 /usr/local/bin/python -I -S /opt/env-agent-inputs/wheel-installer.py --step prepare-cpu-framework 'if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR='"'"''"'"'; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export REA_FROZEN_WHEEL_BINDINGS=6d082eee436441f8d9a55002c44f9a237713bfc542e91a9d59e3c0990c8e6096; # REA_CPU_PROFILE_V1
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

runtime_cpu_profile({'"'"'mode'"'"': '"'"'pip'"'"', '"'"'packages'"'"': ['"'"'torch'"'"', '"'"'torchvision'"'"'], '"'"'requirements'"'"': ['"'"'torch'"'"', '"'"'torchvision'"'"'], '"'"'index'"'"': '"'"'https://download.pytorch.org/whl/cpu'"'"'}, installer_prefix=['"'"'/usr/local/bin/python'"'"', '"'"'-I'"'"', '"'"'-S'"'"', '"'"'/opt/env-agent-inputs/wheel-installer.py'"'"', '"'"'prepare-cpu-framework'"'"', '"'"'profile'"'"'])
REA_CPU'
REPO_ENV_STEP

FROM rea-ci-step-7 AS rea-ci-step-8
RUN printf '%s\n' REPO_ENV_AGENT_STEP:8:3dcddb3ee37ba5650dda37978a23cef52df96164e76560cf3ab7781255ddcaff; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; make install

FROM rea-ci-step-8 AS rea-ci-step-9
RUN printf '%s\n' REPO_ENV_AGENT_STEP:9:fc71dd030b63613f8f4ef3b8620af4d65cc8df8ca4e90fedbc3e3a1eabfc5990; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PIP_PREFER_BINARY=1; export PIP_UPLOADED_PRIOR_TO=2024-10-11T18:23:18Z; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install -e '.[dev]'

FROM rea-ci-step-9 AS rea-ci-step-10
RUN printf '%s\n' REPO_ENV_AGENT_STEP:10:a9a88f3329667a4aef6872c3925565d1ca8c22861d901c8d1f7ba0e8ca1bb95f; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install --index-url https://download.pytorch.org/whl/cpu --upgrade torch torchvision --constraint /opt/env-agent-inputs/constraints-5e9e782492abe769.txt

FROM rea-ci-step-10 AS rea-ci-step-11
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:11:3cedfbb9cf7a909a85a81b24acf1fdcf068d2d8d0123485554d6783162780a2e; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
from pip._vendor.packaging.specifiers import SpecifierSet
version = subprocess.check_output(['/opt/venv/bin/python', '-c',
    'import platform; print(platform.python_version())'], text=True).strip()
if version.split('.')[:2] != ['3', '10']: raise RuntimeError(('Python version changed', version))
constraints = ['>=3.10']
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
RUN printf '%s\n' REPO_ENV_AGENT_STEP:13:e437e9d1055836e2c69fb6cbc38371dd8eb4d0df9520d69dd313aa8bab810ee8; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && cp -a /opt/env-agent-inputs/wheels/. /opt/env-agent-wheels/ # frozen-wheel-recipe:f397a1267cd40b0238022e1ce3f0c4431b35c26098b9446f560037b6f2958564

FROM rea-ci-step-13 AS rea-ci-step-14
RUN printf '%s\n' REPO_ENV_AGENT_STEP:14:70d960b2c9b66f8935aaa65212360c124a91b77827cc0d273f537e6d771d0746; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PIP_CONSTRAINT=''; export PIP_EDITABLE=''; export PIP_REQUIREMENT=''; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install --no-input --no-deps anyio===4.16.0 argon2-cffi===25.1.0 argon2-cffi-bindings===26.2.0 arrow===1.4.0 ast-serialize===0.13.1 asttokens===3.0.2 attrs===26.1.0 beautifulsoup4===4.15.0 bleach===6.4.0 build===1.6.1 cffi===2.1.1 cfgv===3.5.0 click===8.5.1 comm===0.2.3 coverage===7.16.2 debugpy===1.8.23 decorator===5.3.2 defusedxml===0.7.1 distlib===0.4.5 einops===0.8.2 exceptiongroup===1.3.2 executing===2.3.0 fastjsonschema===2.22.3 filelock===4.1.0 fqdn===1.6.0 fsspec===2026.9.0 ghp-import===2.1.0 h11===0.16.0 hf-xet===1.8.2 httpcore2===2.14.0 httpx2===2.14.0 huggingface-hub===2.8.0 identify===2.6.20 idna===3.22 iniconfig===2.3.1 ipykernel===7.3.0 ipython===8.39.0 isoduration===20.11.0 jedi===0.20.2 jinja2===3.1.6 jsonpointer===3.13 jsonschema===4.26.0 jsonschema-specifications===2025.9.1 jupyter-book===2.2.0 jupyter-client===8.10.0 jupyter-core===5.9.1 jupyter-events===0.12.1 jupyter-server===2.21.3 jupyter-server-terminals===0.5.4 jupyterlab-pygments===0.3.0 lark===1.3.1 librt===0.17.0 markupsafe===3.0.4 matplotlib-inline===0.2.2 mistune===3.4.0 mpmath===1.3.0 mypy===2.5.0 mypy-extensions===1.2.0 nbclient===0.11.0 nbconvert===7.17.2 nbformat===5.11.1 nest-asyncio2===1.7.4 networkx===3.4.2 nodeenv===1.12.0 numpy===2.2.6 overrides===7.7.0 packaging===26.4 pandocfilters===1.5.1 parso===0.8.8 pathspec===1.1.1 pexpect===4.9.0 pillow===12.3.0 pip===26.3.1 platformdirs===4.12.4 pluggy===1.7.0 pre-commit===4.6.2 prometheus-client===0.27.0 prompt-toolkit===3.0.53 psutil===7.2.2 ptyprocess===0.7.0 pure-eval===0.2.4 pycparser===3.11 pygments===2.21.1 pyproject-hooks===1.3.3 pytest===9.2.0 pytest-cov===7.1.0 python-dateutil===3.0.0 python-discovery===1.9.16 python-json-logger===4.2.0 pyyaml===6.0.5 pyzmq===27.3.0 referencing===0.37.0 rfc3339-validator===0.1.4 rfc3986-validator===0.1.1 rfc3987-syntax===1.1.0 rpds-py===0.30.0 ruff===0.4.1 scipy===1.15.3 send2trash===2.2.0 setuptools===79.0.1 six===1.17.0 soupsieve===2.10 stack-data===0.6.3 sympy===1.14.0 terminado===0.18.1 timm===0.6.13 tinycss2===1.5.1 tomli===2.5.0 tornado===6.5.10 tqdm===4.70.2 traitlets===5.16.1 truststore===0.10.5 typing-extensions===4.16.0 tzdata===2026.6 uri-template===1.3.0 virtualenv===21.19.0 wcwidth===0.9.6 webcolors===25.10.0 webencodings===0.6.1 websocket-client===1.9.2 wheel===0.48.0 && /opt/tools/pip/bin/python -m pip --python /opt/tools/pip/bin/python install --no-input --no-deps pip===26.0.1 setuptools===79.0.1

FROM rea-ci-step-14 AS rea-ci-step-15
RUN printf '%s\n' REPO_ENV_AGENT_STEP:15:9a187a546d4805c7ed0f610ff4e8936e759568db58936051d4fbd003a40dd6f2; test -x /opt/tools/pip/bin/python && /opt/tools/pip/bin/python -m pip --version >/dev/null && test -x /opt/venv/bin/python && /opt/venv/bin/python --version >/dev/null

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

FROM rea-ci-step-15
COPY --from=rea-ci-audit-15 /opt/rea-ci-result.json /opt/env-agent-ci-artifacts.json
CMD ["/opt/venv/bin/python", "--version"]
