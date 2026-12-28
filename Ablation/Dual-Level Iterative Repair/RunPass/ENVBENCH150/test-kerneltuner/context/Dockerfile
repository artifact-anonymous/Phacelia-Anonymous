# syntax=docker/dockerfile:1
FROM python:3.10-slim-bookworm@sha256:5be5aaecb962a41567bc8041f1e9e3432cb085b037fe057f9a562630b2e4b370 AS rea-ci-base
USER 0:0
LABEL org.opencontainers.image.revision="abd8de05aafa25bc24ea86be3501e8ec3ab6682c"
WORKDIR /workspace
COPY source/ /workspace/
COPY inputs/ /opt/env-agent-inputs/
SHELL ["/bin/bash", "-euo", "pipefail", "-c"]

ENV PATH="/opt/env-agent-tools/bin:/opt/venv/bin:/usr/local/bin:/usr/local/sbin:/usr/sbin:/usr/bin:/sbin:/bin" \
    POETRY_VERSION="2.1.2" \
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
RUN printf '%s\n' REPO_ENV_AGENT_STEP:2:aafe54102f5acf953ff759cfdacbbf718907e90deb0c98ccc6ff66b3e70b886e; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export REA_FROZEN_APT_ARCHIVES=5877705cf9b53f8ff7e05e5ad28584a33dd24f621af28206aefd0b0887972c1a; /usr/local/bin/python -I -S /opt/env-agent-inputs/apt-installer.py a0c0ca18d107c7add8da5e0881235cf5616294f984d78a447c38bc537e9634b9 5877705cf9b53f8ff7e05e5ad28584a33dd24f621af28206aefd0b0887972c1a 'mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends git && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends git) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends git))'

FROM rea-ci-step-2 AS rea-ci-step-3
RUN printf '%s\n' REPO_ENV_AGENT_STEP:3:49efc0517ec49ea40862691f1070d3a505146697d4a54352caa7b0157519a032; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export REA_FROZEN_APT_ARCHIVES=58ebdd1038fbad85a749eb9cb6312200fe9592b6f8733522c056c229380fe958; /usr/local/bin/python -I -S /opt/env-agent-inputs/apt-installer.py 09c34836ab102875612858167cf827b94108172452f88f22b7b07aaba6590fee 58ebdd1038fbad85a749eb9cb6312200fe9592b6f8733522c056c229380fe958 'mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends build-essential patch pkg-config && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential patch pkg-config) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential patch pkg-config))'

FROM rea-ci-step-3 AS rea-ci-step-4
RUN printf '%s\n' REPO_ENV_AGENT_STEP:4:2c616a68be81cf84899b6961a8923c320c8765412a0f852a3c623756a56fc70e; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pip && /opt/tools/pip/bin/python -m pip install --no-input pip==25.1.1 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pip/bin/pip /opt/env-agent-tools/bin/pip

FROM rea-ci-step-4 AS rea-ci-step-5
RUN printf '%s\n' REPO_ENV_AGENT_STEP:5:ab16f35e35d09db788bbd10d9d84f94fa88b402b51e182244ea47fe38a827b3b; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python -m venv /opt/venv

FROM rea-ci-step-5 AS rea-ci-step-6
RUN printf '%s\n' REPO_ENV_AGENT_STEP:6:68e96fe6f8b0c73f99e1767985bea713e772ded87d69c44866c45bfa80167fca; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/nox && /opt/tools/pip/bin/python -m pip --python /opt/tools/nox/bin/python install --no-input nox==2025.2.9 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/nox/bin/nox /opt/env-agent-tools/bin/nox

FROM rea-ci-step-6 AS rea-ci-step-7
RUN printf '%s\n' REPO_ENV_AGENT_STEP:7:954a0e38a4e9b52258c601e945e4c5317b088820db69252f4e9bc2021891d295; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/poetry && /opt/tools/pip/bin/python -m pip --python /opt/tools/poetry/bin/python install --no-input poetry==2.1.2 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/poetry/bin/poetry /opt/env-agent-tools/bin/poetry

FROM rea-ci-step-7 AS rea-ci-step-8
RUN printf '%s\n' REPO_ENV_AGENT_STEP:8:6e43f1f94f31aa090d4ff4bc4497ba17b5177af2e4239bd46bf57207ad4770de; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/pip/bin/python -m pip --python /opt/tools/poetry/bin/python install --no-input filelock==3.24.2

FROM rea-ci-step-8 AS rea-ci-step-9
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:9:fa5c88ca876d6a1420723e79ab4accc47fba45e5b43039c889db5f03ed0c651d; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PYTHONHOME=''; export PYTHONNOUSERSITE=1; export PYTHONPATH=''; /opt/tools/nox/bin/python -I -c 'def runtime_tool_probe(tool, modules, installer_python=None):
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

runtime_tool_probe('"'"'nox'"'"', ['"'"'nox'"'"', '"'"'nox.sessions'"'"', '"'"'nox.virtualenv'"'"'], installer_python="/opt/tools/pip/bin/python")'
REPO_ENV_STEP

FROM rea-ci-step-9 AS rea-ci-step-10
RUN printf '%s\n' REPO_ENV_AGENT_STEP:10:46cf15f9bbb17b27af730abe019ccb07d6d29e9e20ec48d76b9e7b8fa09ea65f; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; nox --version

FROM rea-ci-step-10 AS rea-ci-step-11
RUN printf '%s\n' REPO_ENV_AGENT_STEP:11:c567211f92b489aed5b866a45af079a994775de99f92f16304b458567345d0da; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export REA_FROZEN_APT_ARCHIVES=e0325c4f53c699094e80ece0c8580b8b1ebc8f269e8c912e9ae478114321d1d0; /usr/local/bin/python -I -S /opt/env-agent-inputs/apt-installer.py 6511df1a2557c5600e8cef81f218d7f348cdd91a48baea223c3e32c86dd85a26 e0325c4f53c699094e80ece0c8580b8b1ebc8f269e8c912e9ae478114321d1d0 'apt-get update && apt-get install -y --no-install-recommends ca-certificates curl'

FROM rea-ci-step-11 AS rea-ci-step-12
RUN printf '%s\n' REPO_ENV_AGENT_STEP:12:15637a3126ee8e6b055395a04cb124436b979fb40c4d6b0a59a0326b206a50e0; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; curl --fail --location --silent --show-error https://install.python-poetry.org --output /tmp/install-poetry.py && /usr/local/bin/python /tmp/install-poetry.py --yes && printf '%s\n' 'export PATH="$HOME/.local/bin:$PATH"' >> /opt/env-agent-runtime.env

FROM rea-ci-step-12 AS rea-ci-step-13
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:13:a3a3c45fed2a55263946b47d0a13cbfbc5568972b32bafdf0fcf19dfbe60778c; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PYTHONHOME=''; export PYTHONNOUSERSITE=1; export PYTHONPATH=''; /opt/tools/poetry/bin/python -I -c 'def runtime_tool_probe(tool, modules, installer_python=None):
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

runtime_tool_probe('"'"'poetry'"'"', ['"'"'poetry.utils.authenticator'"'"', '"'"'poetry.repositories.http_repository'"'"'], installer_python="/opt/tools/pip/bin/python")'
REPO_ENV_STEP

FROM rea-ci-step-13 AS rea-ci-step-14
RUN printf '%s\n' REPO_ENV_AGENT_STEP:14:a74683e6f29efa7d146f67eaf14d6c214da3946f2b6f87c20731458791fde35d; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export GITHUB_ACTIONS=true; poetry self add poetry-plugin-export

FROM rea-ci-step-14 AS rea-ci-step-15
RUN printf '%s\n' REPO_ENV_AGENT_STEP:15:1c37bf0768effa34d1fea1345cdc20aedd0dc3b1077c4fafcc1d6a721ec4ac6b; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export GITHUB_ACTIONS=true; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install nox-poetry

FROM rea-ci-step-15 AS rea-ci-step-16
RUN printf '%s\n' REPO_ENV_AGENT_STEP:16:1f3dab545c77030a06bf6087de9cfd6703b4b5a51826b4bbbae0729605b6f530; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export POETRY_INSTALLER_MAX_WORKERS=4; export POETRY_NO_INTERACTION=1; export POETRY_REQUESTS_MAX_RETRIES=5; export POETRY_VIRTUALENVS_CREATE=false; export VIRTUAL_ENV=/opt/venv; /opt/tools/poetry/bin/poetry install --no-interaction --with test

FROM rea-ci-step-16 AS rea-ci-step-17
RUN printf '%s\n' REPO_ENV_AGENT_STEP:17:1f2335ca03adebcdd615d47b02e4b710d88dc26f2faa63ac97ada459f231d13c; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install --no-input filelock==3.24.2

FROM rea-ci-step-17 AS rea-ci-step-18
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:18:9d14d15aa2fe8b7349e80256f5f18b5e8ba457b9595526d2b18e788acae4f45e; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
from pip._vendor.packaging.specifiers import SpecifierSet
version = subprocess.check_output(['/opt/venv/bin/python', '-c',
    'import platform; print(platform.python_version())'], text=True).strip()
if version.split('.')[:2] != ['3', '10']: raise RuntimeError(('Python version changed', version))
constraints = ['<3.13,>=3.9']
if not any(version in SpecifierSet(spec) for spec in constraints): raise RuntimeError(('requires-python violated', version))
PY
REPO_ENV_STEP

FROM rea-ci-step-18 AS rea-ci-step-19
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:19:0eb9510050806740897886ada8086f3f24a8faef33c4c2cba16705fbb6642fb7; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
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

FROM rea-ci-step-19 AS rea-ci-step-20
RUN printf '%s\n' REPO_ENV_AGENT_STEP:20:f086cbad9c5c1957a8e1240a55eec04d9b7320ee0c45a7be83ffdc5c75d87eab; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/uv && /opt/tools/pip/bin/python -m pip --python /opt/tools/uv/bin/python install --no-input uv==0.6.17 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/uv/bin/uv /opt/env-agent-tools/bin/uv

FROM rea-ci-step-20 AS rea-ci-step-21
RUN printf '%s\n' REPO_ENV_AGENT_STEP:21:ff8db29f894537dc626d1d0ba01bf0d6efca9dbab2be83c2aaee694ad673d059; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export GITHUB_ACTIONS=true; ( test -x /opt/tools/nox/bin/nox || ( /usr/local/bin/python -m venv /opt/tools/nox && /opt/tools/pip/bin/python -m pip --python /opt/tools/nox/bin/python install --no-input nox==2025.2.9 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/nox/bin/nox /opt/env-agent-tools/bin/nox ) ) && nox --version

FROM rea-ci-step-21 AS rea-ci-step-22
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:22:513aa3454fbffa70d7055b95aaa209f2d4d1910637645410d4f07bd482a32ec3; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'REA_NOX'
from __future__ import annotations
import ast, json, subprocess, warnings
from pathlib import Path
def parse_source(text: str | bytes, filename: str, diagnostics: list[str] | None = None,
                 *, mode: str = 'exec', type_comments: bool = False) -> ast.AST:
    # Scope this policy to static analysis. Repository execution and its warning
    # filters are untouched; syntax errors still propagate to the caller.
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter('always', SyntaxWarning)
        warnings.simplefilter('always', DeprecationWarning)
        try:
            return ast.parse(text, filename=filename, mode=mode, type_comments=type_comments)
        finally:
            if diagnostics is not None:
                for warning in caught:
                    item = f'{filename}:{warning.lineno}: {warning.category.__name__}: {warning.message}'
                    if len(diagnostics) < 200 and item not in diagnostics:
                        diagnostics.append(item)

tree = parse_source(Path('noxfile.py').read_text(), 'noxfile.py')
names = sorted({name for node in tree.body for name in
    ([a.name.split('.')[0] for a in node.names] if isinstance(node, ast.Import) else
     [node.module.split('.')[0]] if isinstance(node, ast.ImportFrom) and node.module and not node.level else [])})
target = '/opt/tools/nox/bin/python'
# Only fill imports absent from the tool owner. An existing CI tool cohort is
# authoritative even when the project installs different versions of it.
probe = """import importlib.util, json
try:
    from importlib import metadata as m
except ImportError:
    import importlib_metadata as m
names = NAMES
print(json.dumps({'missing': [n for n in names if importlib.util.find_spec(n) is None],
                  'nox': m.version('nox')}))
""".replace('NAMES', repr(names))
observed = json.loads(subprocess.check_output([target, '-c', probe], text=True))
query = 'def installed_script_requirements(names):\n    """Resolve imports from installed metadata, including wheels without top_level.txt."""\n    import json\n    from pathlib import PurePosixPath\n    try:\n        from importlib import metadata\n    except ImportError:\n        try:\n            import importlib_metadata as metadata\n        except ImportError:\n            metadata = None\n\n    def records():\n        if metadata is not None:\n            for distribution in metadata.distributions():\n                yield (distribution.metadata, distribution.read_text(\'top_level.txt\') or \'\',\n                       distribution.files or (), distribution.read_text(\'direct_url.json\') or \'{}\')\n            return\n        # A Python 3.7 project need not install the metadata backport. Read the\n        # same declared wheel metadata rather than guessing distribution names.\n        import csv\n        from email.parser import Parser\n        from pathlib import Path\n        import sys\n        for entry in sys.path:\n            for pattern in (\'*.dist-info\', \'*.egg-info\'):\n                for directory in Path(entry or \'.\').glob(pattern):\n                    if not directory.is_dir():\n                        continue\n                    def read(name):\n                        path = directory / name\n                        return path.read_text() if path.is_file() else \'\'\n                    headers = Parser().parsestr(read(\'METADATA\') or read(\'PKG-INFO\'), headersonly=True)\n                    files = [row[0] for row in csv.reader(read(\'RECORD\').splitlines()) if row]\n                    yield headers, read(\'top_level.txt\'), files, read(\'direct_url.json\') or \'{}\'\n\n    requirements = set()\n    for headers, top_level, files, direct_url in records():\n        if json.loads(direct_url):\n            continue  # Do not replace local/VCS/archive inputs by a registry name.\n        modules = set(top_level.split())\n        for file in files:\n            parts = PurePosixPath(str(file)).parts\n            if not parts or parts[0] in {\'.\', \'..\'}:\n                continue\n            if len(parts) > 1 and parts[0].isidentifier():\n                modules.add(parts[0])\n            elif len(parts) == 1 and parts[0].endswith(\'.py\'):\n                modules.add(parts[0][:-3])\n        name, version = headers.get(\'Name\'), headers.get(\'Version\')\n        if name and version and name.lower() not in {\'nox\', \'pip\', \'setuptools\', \'wheel\'} and modules & set(names):\n            requirements.add(name + \'==\' + version)\n    return sorted(requirements)\n' + "\nimport json\nprint(json.dumps(installed_script_requirements(" + repr(observed['missing']) + ")))"
requirements = json.loads(subprocess.check_output(['/opt/venv/bin/python', '-c', query], text=True))
if requirements:
    subprocess.run(['/opt/tools/pip/bin/python', '-m', 'pip', '--python', target,
                    'install', 'nox==' + observed['nox'], *requirements], check=True)
REA_NOX
REPO_ENV_STEP

FROM rea-ci-step-22 AS rea-ci-step-23
RUN printf '%s\n' REPO_ENV_AGENT_STEP:23:3442aa2888f67cc95469fe574430e30a01781a564ac5e486668649919004e556; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/pip/bin/python -m pip --python /opt/tools/nox/bin/python install --no-input virtualenv==20.29.3 filelock==3.24.2

FROM rea-ci-step-23 AS rea-ci-step-24
RUN printf '%s\n' REPO_ENV_AGENT_STEP:24:49d57a5cf6c4bf3b1bcb4d7ec23b10de7cb29de972373fd17ee3f4ebcfc311d4; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && cp -a /opt/env-agent-inputs/wheels/. /opt/env-agent-wheels/ # frozen-wheel-recipe:136d45394226c5d2d66c305b677b377529fb19f62f1de2eabd8332c6861fa354

FROM rea-ci-step-24 AS rea-ci-step-25
RUN printf '%s\n' REPO_ENV_AGENT_STEP:25:09068c7c6b9fa68780ef3917bb1fe00d0e00bff4c376db6f6ee783e3ab438fbf; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/pip/bin/python -m pip --python /opt/tools/nox/bin/python install --no-input filelock==3.24.2

FROM rea-ci-step-25 AS rea-ci-step-26
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:26:fa5c88ca876d6a1420723e79ab4accc47fba45e5b43039c889db5f03ed0c651d; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PYTHONHOME=''; export PYTHONNOUSERSITE=1; export PYTHONPATH=''; /opt/tools/nox/bin/python -I -c 'def runtime_tool_probe(tool, modules, installer_python=None):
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

runtime_tool_probe('"'"'nox'"'"', ['"'"'nox'"'"', '"'"'nox.sessions'"'"', '"'"'nox.virtualenv'"'"'], installer_python="/opt/tools/pip/bin/python")'
REPO_ENV_STEP

FROM rea-ci-step-26 AS rea-ci-step-27
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:27:247ce8c6da789e54c1f20b9c6ad75c04366e6d9a3ac254b5e693b591755b840f; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export GITHUB_ACTIONS=true; /usr/local/bin/python - <<'REA_NOX_LAUNCH'
# argv: ["nox", "--install-only", "--reuse-existing-virtualenvs", "--", "skip-gpu", "github-action"]
import re
from pathlib import PurePosixPath
def python_invocation(argv):
    """Parse CPython's interface boundary without changing execution argv.

    Short options can be clustered; -W/-X consume the rest of a cluster or
    the next word, and -m/-c end interpreter option parsing. Unknown options
    stay unknown. In particular, module-looking operands are never scanned
    as commands. Kept here so the standalone target probe shares this parser.
    """
    if not argv or not all(isinstance(word, str) for word in argv) or not re.fullmatch(r'python(?:[23](?:\.\d+)?)?', PurePosixPath(argv[0]).name):
        return None
    options, flags = [], []

    def result(kind, target, end):
        return {'kind': kind, 'target': target, 'end': end, 'args': list(argv[end:]),
                'options': list(options), 'flags': list(flags)}

    index = 1
    while index < len(argv):
        word = argv[index]
        if word == '--':
            if index + 1 >= len(argv):
                return None
            target = argv[index + 1]
            return result('stdin' if target == '-' else 'script', target, index + 2)
        if word == '-':
            return result('stdin', '-', index + 1)
        if not word.startswith('-'):
            return result('script', word, index + 1)
        if word in {'--help', '--help-env', '--help-xoptions', '--help-all', '--version'}:
            return result('inspect', word, index + 1)
        if word == '--check-hash-based-pycs':
            if index + 1 >= len(argv) or argv[index + 1] not in {'default', 'always', 'never'}:
                return None
            options.extend(argv[index:index + 2])
            index += 2
            continue
        if word.startswith('--'):
            return None
        position = 1
        while position < len(word):
            flag = word[position]
            if flag in 'mcWX':
                value = word[position + 1:]
                if not value:
                    index += 1
                    if index >= len(argv):
                        return None
                    value = argv[index]
                if flag in 'mc':
                    return result('module' if flag == 'm' else 'command', value, index + 1)
                options.extend(['-' + flag, value])
                break
            if flag in 'hV?':
                return result('inspect', '-' + flag, index + 1)
            if flag not in 'bBdEiIOPqRsSuvx':
                return None
            flags.append(flag)
            options.append('-' + flag)
            position += 1
        index += 1
    return None

def run_nox_preparation(command, adapter_source):
    """Resolve a Python console script or an explicit python -m nox launch.

    Self-contained for embedding in container recipes (Python 3.7+). Do not
    realpath the Python executable: venv symlinks carry interpreter ownership.
    Unknown launchers fail visibly instead of borrowing another installation.
    """
    import json
    import os
    from pathlib import Path
    import re
    import shlex
    import shutil
    import subprocess

    args = list(command)
    env = dict(os.environ)
    if args[:1] == ['env']:
        args.pop(0)
        while args and re.fullmatch(r'[A-Za-z_]\w*=.*', args[0], re.S):
            key, value = args.pop(0).split('=', 1)
            env[key] = value
    if not args:
        raise ValueError('Missing Nox launcher')
    launcher = shutil.which(args[0], path=env.get('PATH'))
    if not launcher:
        raise FileNotFoundError('Nox preparation launcher is not executable on PATH: ' + args[0])
    launcher = os.path.abspath(launcher)
    invocation = python_invocation(args)
    module = bool(invocation and invocation['kind'] == 'module' and invocation['target'] == 'nox')
    if module:
        interpreter, options, tail = launcher, invocation['options'], invocation['args']
    else:
        with open(launcher, 'rb') as stream:
            header = stream.readline(4096)
        if not header.startswith(b'#!') or not header.endswith(b'\n'):
            raise ValueError('Nox launcher has no supported Python shebang: ' + launcher)
        words = shlex.split(header[2:].decode('utf-8').strip())
        split_env = words[:2] == ['/usr/bin/env', '-S']
        if len(words) > 2 and not split_env:
            raise ValueError('Unsupported multi-argument Nox shebang: ' + launcher)
        if words[:1] == ['/usr/bin/env']:
            words.pop(0)
            if words[:1] == ['-S']:
                words.pop(0)
        if (not words or not re.fullmatch(r'python(?:\d+(?:\.\d+)*)?', Path(words[0]).name)
                or any(option not in {'-s', '-E', '-I', '-B', '-u'} for option in words[1:])):
            raise ValueError('Nox preparation requires an evidenced Python launcher: ' + launcher)
        interpreter = shutil.which(words[0], path=env.get('PATH'))
        if not interpreter:
            raise FileNotFoundError('Nox launcher interpreter is unavailable: ' + words[0])
        options, tail = words[1:], args[1:]
    # Run the actual console script, preserving custom entrypoint behavior.
    # Module invocations keep their explicitly selected Python and cwd imports.
    source = ('import runpy, sys\n'
              + ('' if module or '-I' in options else 'sys.path[0] = ' + repr(str(Path(launcher).resolve().parent)) + '\n')
              + adapter_source + '\n'
              + 'sys.argv = ' + repr(['nox' if module else launcher, *tail]) + '\n'
              + '_verify = _install_nox_setup_adapter(preparing=True)\n'
              + 'try:\n    ' + ('runpy.run_module("nox", run_name="__main__")' if module else
                                 'runpy.run_path(' + repr(launcher) + ', run_name="__main__")') + '\n'
              + 'except SystemExit as exc:\n    if exc.code not in (None, 0):\n        raise\n'
              + '_verify()\n')
    print('[repo-env-setup] Nox launcher: ' + json.dumps(
        {'launcher': launcher, 'python': interpreter, 'module': module}), flush=True)
    result = subprocess.run([interpreter, *options, '-c', source], env=env)
    if result.returncode:
        raise SystemExit(result.returncode if result.returncode > 0 else 128 - result.returncode)

run_nox_preparation(['nox', '--install-only', '--reuse-existing-virtualenvs', '--', 'skip-gpu', 'github-action'], 'import re\nfrom pathlib import PurePosixPath\ndef python_invocation(argv):\n    """Parse CPython\'s interface boundary without changing execution argv.\n\n    Short options can be clustered; -W/-X consume the rest of a cluster or\n    the next word, and -m/-c end interpreter option parsing. Unknown options\n    stay unknown. In particular, module-looking operands are never scanned\n    as commands. Kept here so the standalone target probe shares this parser.\n    """\n    if not argv or not all(isinstance(word, str) for word in argv) or not re.fullmatch(r\'python(?:[23](?:\\.\\d+)?)?\', PurePosixPath(argv[0]).name):\n        return None\n    options, flags = [], []\n\n    def result(kind, target, end):\n        return {\'kind\': kind, \'target\': target, \'end\': end, \'args\': list(argv[end:]),\n                \'options\': list(options), \'flags\': list(flags)}\n\n    index = 1\n    while index < len(argv):\n        word = argv[index]\n        if word == \'--\':\n            if index + 1 >= len(argv):\n                return None\n            target = argv[index + 1]\n            return result(\'stdin\' if target == \'-\' else \'script\', target, index + 2)\n        if word == \'-\':\n            return result(\'stdin\', \'-\', index + 1)\n        if not word.startswith(\'-\'):\n            return result(\'script\', word, index + 1)\n        if word in {\'--help\', \'--help-env\', \'--help-xoptions\', \'--help-all\', \'--version\'}:\n            return result(\'inspect\', word, index + 1)\n        if word == \'--check-hash-based-pycs\':\n            if index + 1 >= len(argv) or argv[index + 1] not in {\'default\', \'always\', \'never\'}:\n                return None\n            options.extend(argv[index:index + 2])\n            index += 2\n            continue\n        if word.startswith(\'--\'):\n            return None\n        position = 1\n        while position < len(word):\n            flag = word[position]\n            if flag in \'mcWX\':\n                value = word[position + 1:]\n                if not value:\n                    index += 1\n                    if index >= len(argv):\n                        return None\n                    value = argv[index]\n                if flag in \'mc\':\n                    return result(\'module\' if flag == \'m\' else \'command\', value, index + 1)\n                options.extend([\'-\' + flag, value])\n                break\n            if flag in \'hV?\':\n                return result(\'inspect\', \'-\' + flag, index + 1)\n            if flag not in \'bBdEiIOPqRsSuvx\':\n                return None\n            flags.append(flag)\n            options.append(\'-\' + flag)\n            position += 1\n        index += 1\n    return None\n\ndef _prepare_missing_nox_python(runner, *, uv=\'/opt/tools/uv/bin/uv\',\n                                directory=\'/opt/env-agent-python\', bin_directory=\'/opt/env-agent-tools/bin\'):\n    """Supply an exact CPython requested by a selected Nox session during setup.\n\n    Called only after Nox\'s own resolver reports a missing interpreter. Keep\n    custom paths, implementations and backend policies under native control.\n    Self-contained because online preparation embeds this source in its owner.\n    """\n    import json\n    import os\n    from pathlib import Path\n    import re\n    import shlex\n    import subprocess\n    import sys\n\n    requested = getattr(runner.func, \'python\', None)\n    if not isinstance(requested, str):\n        return False\n    match = re.fullmatch(r\'(?:python)?(3\\.\\d+(?:\\.\\d+)?)\', requested)\n    backend = (getattr(runner.global_config, \'force_venv_backend\', None)\n               or getattr(runner.func, \'venv_backend\', None)\n               or getattr(runner.global_config, \'default_venv_backend\', \'virtualenv\'))\n    if (not match or not isinstance(backend, str)\n            or not set(backend.split(\'|\')) <= {\'virtualenv\', \'venv\', \'uv\'}):\n        return False\n    # A custom executable PATH remains authoritative. Never replace a project\n    # interpreter or change the unversioned python/python3 defaults.\n    if bin_directory not in os.environ.get(\'PATH\', \'\').split(os.pathsep) or not os.access(uv, os.X_OK):\n        return False\n    version = match[1]\n    alias = Path(bin_directory) / (\'python\' + version)\n    if os.path.lexists(alias):\n        return False\n    env = dict(os.environ, UV_PYTHON_INSTALL_DIR=directory, UV_PYTHON_DOWNLOADS=\'automatic\',\n               UV_NATIVE_TLS=\'true\', UV_NO_CONFIG=\'true\', UV_NO_CACHE=\'true\')\n    # Compatible with pinned uv 0.6.17: --default is preview-only and cannot\n    # accept multiple targets. Neither default aliases nor preview are needed.\n    print(\'[repo-env-setup] Preparing Nox interpreter: \' + json.dumps(\n        {\'session\': str(runner.name), \'python\': requested, \'backend\': backend}), file=sys.stderr, flush=True)\n    subprocess.run([uv, \'python\', \'install\', version], env=env, check=True)\n    found = subprocess.check_output([uv, \'python\', \'find\', \'--managed-python\', \'--no-python-downloads\', version],\n                                    env=env, universal_newlines=True).strip()\n    executable = Path(found).resolve()\n    if not executable.is_file() or Path(directory).resolve() not in executable.parents:\n        raise RuntimeError(\'Nox Python installation resolved outside its managed environment: \' + found)\n    identity = json.loads(subprocess.check_output([str(executable), \'-c\',\n        \'import json, sys; print(json.dumps([sys.implementation.name, list(sys.version_info[:3])]))\'],\n        env=env, universal_newlines=True))\n    expected = [int(part) for part in version.split(\'.\')]\n    if identity[0] != \'cpython\' or identity[1][:len(expected)] != expected:\n        raise RuntimeError(\'Nox Python installation does not match the requested CPython \' + version)\n    alias.parent.mkdir(parents=True, exist_ok=True)\n    # Exec wrappers preserve the real executable/home for relocatable Python\n    # and venv creation. A cross-directory symlink can record the wrong home.\n    with alias.open(\'x\') as stream:\n        stream.write(\'#!/bin/sh\\nexec \' + shlex.quote(str(executable)) + \' "$@"\\n\')\n    alias.chmod(0o755)\n    print(\'[repo-env-setup] Nox interpreter prepared: \' + json.dumps(\n        {\'session\': str(runner.name), \'python\': requested, \'executable\': str(executable), \'alias\': str(alias)}),\n        file=sys.stderr, flush=True)\n    return True\n\n"""Task-scoped snapshots of isolated Nox environments during exploration."""\n\n\ndef checkpointable_noxfile(filename):\n    """Keep sessions with opaque Python setup or shared side effects together."""\n    import ast\n    from pathlib import Path\n\n    try:\n        tree = ast.parse(Path(filename).read_text())\n    except (OSError, ValueError, SyntaxError):\n        return False\n    functions = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}\n    for node in ast.walk(tree):\n        if isinstance(node, (ast.Global, ast.Nonlocal, ast.With, ast.Try, ast.Delete)):\n            return False\n        if isinstance(node, ast.Import) and any(alias.name != \'nox\' for alias in node.names):\n            return False\n        if isinstance(node, ast.ImportFrom) and node.module not in {\'__future__\', \'typing\', \'nox.sessions\'}:\n            return False\n        if (isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name)\n                and node.value.id == \'session\' and node.attr not in {\'install\', \'run\', \'python\', \'posargs\', \'name\'}):\n            return False\n        if isinstance(node, ast.Call):\n            fn = node.func\n            if isinstance(fn, ast.Name) and fn.id in functions | {\'str\', \'int\', \'float\', \'len\', \'range\'}:\n                continue\n            if isinstance(fn, ast.Attribute) and isinstance(fn.value, ast.Name):\n                if fn.value.id == \'nox\' and fn.attr in {\'session\', \'parametrize\', \'param\'}:\n                    continue\n                if fn.value.id == \'session\' and fn.attr in {\'install\', \'run\'}:\n                    continue\n            return False\n    return True\n\n\nclass NoxSessionCheckpoints:\n    """Embedded in Nox. Publish an isolated venv only after native SUCCESS."""\n\n    def __init__(self, directory):\n        import hashlib\n        from pathlib import Path\n        self.directory = Path(directory)\n        status = Path(\'/var/lib/dpkg/status\')\n        self.system_packages = hashlib.sha256(status.read_bytes()).hexdigest() if status.is_file() else None\n        self.restored = set()\n        self.entries = {}\n\n    def attempt(self, operation, runner):\n        import subprocess\n        try:\n            operation(runner)\n        except (OSError, RuntimeError, subprocess.SubprocessError) as exc:\n            self.entries.pop(id(runner), None)\n            self.restored.discard(id(runner))\n            print(\'[repo-env-setup] Nox checkpoint unavailable for \' + runner.friendly_name\n                  + \': \' + str(exc), flush=True)\n\n    def allow_install(self, runner, method, args, env):\n        # Installs targeting shared paths cannot be replayed from a venv copy.\n        flags = {\'--target\', \'--prefix\', \'--root\', \'--user\', \'--system\', \'--python\', \'--path\', \'-t\'}\n        local_targets = {str(runner.venv.location), str(runner.venv.location) + \'/bin/python\'}\n        redirected = (any(env.get(key) for key in (\'PIP_TARGET\', \'PIP_PREFIX\', \'PIP_USER\', \'PIP_ROOT\',\n                                                   \'UV_TARGET\', \'UV_SYSTEM_PYTHON\'))\n                      or any(env.get(key) and env[key] not in local_targets\n                             for key in (\'PIP_PYTHON\', \'UV_PYTHON\', \'UV_PROJECT_ENVIRONMENT\')))\n        argv = [str(arg) for arg in args]\n        local = (method == \'install\' or method == \'run\' and\n                 (argv[:2] in ([\'pip\', \'install\'], [\'pip3\', \'install\']) or argv[:3] == [\'uv\', \'pip\', \'install\']\n                  or argv[:4] in ([\'python\', \'-m\', \'pip\', \'install\'], [\'python3\', \'-m\', \'pip\', \'install\'])))\n        if not local or redirected or any(a.split(\'=\')[0] in flags or a.startswith(\'-t\') for a in argv):\n            self.entries.pop(id(runner), None)\n            self.restored.discard(id(runner))\n\n    def restore(self, runner):\n        import hashlib\n        import json\n        from pathlib import Path\n        import shutil\n        import subprocess\n        import tempfile\n\n        venv = runner.venv\n        if not getattr(venv, \'is_sandboxed\', False) or not runner.reuse_existing_venv():\n            return\n        path = Path(venv.location)\n        config = path / \'pyvenv.cfg\'\n        if path.is_symlink() or not path.is_absolute() or not config.is_file():\n            return\n        settings = config.read_bytes()\n        if b\'include-system-site-packages=true\' in settings.lower().replace(b\' \', b\'\'):\n            return\n        # Resolve the real interpreter with the selected backend before reuse.\n        identity = subprocess.check_output([str(path / \'bin/python\'), \'-c\',\n            \'import sys,os; print(sys.version, os.path.realpath(getattr(sys,"_base_executable",sys.executable)))\'])\n        signature = json.dumps([runner.friendly_name, str(path), type(venv).__name__,\n                                runner.posargs, self.system_packages], sort_keys=True).encode()\n        key = hashlib.sha256(signature + settings + identity).hexdigest()\n        snapshot = self.directory / key\n        self.entries[id(runner)] = path, snapshot\n        if not (snapshot / \'.repo-env-setup.json\').is_file():\n            return\n        with tempfile.TemporaryDirectory(dir=str(path.parent)) as temp:\n            staged = Path(temp) / \'restored\'\n            shutil.copytree(str(snapshot), str(staged), symlinks=True)\n            original = Path(temp) / \'original\'\n            path.rename(original)\n            try:\n                staged.rename(path)\n            except BaseException:\n                original.rename(path)\n                raise\n        self.restored.add(id(runner))\n        print(\'[repo-env-setup] Restored Nox session: \' + runner.friendly_name, flush=True)\n\n    def publish(self, runner):\n        import errno\n        from pathlib import Path\n        import shutil\n        import tempfile\n\n        entry = self.entries.get(id(runner))\n        if not entry:\n            return\n        path, snapshot = entry\n        if snapshot.is_dir() or not (path / \'.repo-env-setup.json\').is_file():\n            return\n        # uv can link installed files into a download cache which is absent\n        # from the next container. Only the venv interpreter may live outside.\n        interpreter = (path / \'bin/python\').resolve()\n        for link in path.rglob(\'*\'):\n            if link.is_symlink():\n                target = link.resolve()\n                if path not in target.parents and target != path and target != interpreter:\n                    return\n        self.directory.mkdir(parents=True, exist_ok=True)\n        with tempfile.TemporaryDirectory(dir=str(self.directory)) as temp:\n            staged = Path(temp) / \'completed\'\n            shutil.copytree(str(path), str(staged), symlinks=True)\n            try:\n                staged.rename(snapshot)\n            except OSError as exc:\n                if exc.errno not in {errno.EEXIST, errno.ENOTEMPTY}:\n                    raise\n        print(\'[repo-env-setup] Saved Nox session: \' + runner.friendly_name, flush=True)\n\n"""Bind literal pip VCS dependencies to the repository\'s own refs during preparation."""\n\n\ndef nox_git_environment(args, environment, cache, inputs):\n    """Keep installer argv intact and scope bundle mappings to this installer."""\n    import errno\n    import hashlib\n    import json\n    import os\n    from pathlib import Path\n    import re\n    import shutil\n    import subprocess\n    import tempfile\n\n    requests = {}\n    for argument in args:\n        match = re.fullmatch(r\'(?:[\\w.\\[\\],-]+\\s*@\\s*)?git\\+(https://[A-Za-z0-9.-]+(?::[0-9]+)?/\'\n                             r\'[A-Za-z0-9_./~-]+)(?:@([\\w./-]+))?(?:#[^\\s]*)?\', str(argument))\n        if match and not {\'\', \'.\', \'..\'}.intersection(match[1].split(\'/\', 3)[-1].split(\'/\')):\n            requests.setdefault(match[1], []).append(match[2] or \'HEAD\')\n    if not requests:\n        return {}\n    inputs = Path(inputs)\n    env = {k: v for k, v in {**os.environ, **environment}.items() if v is not None}\n    count = int(env.get(\'GIT_CONFIG_COUNT\', \'0\'))\n    mapping = {}\n    bundles = {}\n\n    def git(args, cwd, env):\n        return subprocess.check_output([\'git\', \'-c\', \'core.hooksPath=/dev/null\', *args], cwd=cwd,\n                                       env=env, universal_newlines=True).strip()\n\n    for url, refs in requests.items():\n        name = hashlib.sha256(url.encode()).hexdigest()\n        declared = json.loads(os.environ.get(\'REPO_ENV_AGENT_NOX_GIT_SNAPSHOTS\', \'[]\'))\n        operator_url = next((u for u in declared if u == url or u == url + \'.git\'), None)\n        if operator_url:\n            digest = hashlib.sha256(operator_url.encode()).hexdigest()\n            bundle = \'/opt/env-agent-inputs/git-snapshots/\' + digest + \'.bundle\'\n            mapping[\'GIT_CONFIG_KEY_\' + str(count)] = \'url.\' + bundle + \'.insteadOf\'\n            mapping[\'GIT_CONFIG_VALUE_\' + str(count)] = url\n            bundles[url] = bundle\n            count += 1\n            continue\n        published = inputs / name\n        if not published.is_dir() and not cache:\n            continue  # Ordinary clean preparation without a saved Git input.\n        if not published.is_dir():\n            root = Path(cache)\n            root.mkdir(parents=True, exist_ok=True)\n            saved = root / name\n            if not saved.is_dir():\n                effective = git([\'ls-remote\', \'--get-url\', url], None, env)\n                if effective != url:\n                    raise RuntimeError(\'Git dependency source has an undeclared URL rewrite: \' + url)\n                with tempfile.TemporaryDirectory(dir=str(root)) as tmp:\n                    stage = Path(tmp)\n                    bare = stage / \'source\'\n                    dest = stage / \'snapshot\'\n                    dest.mkdir()\n                    acquire = {k: v for k, v in env.items() if not k.startswith(\'GIT_CONFIG\')\n                               and k not in {\'GIT_DIR\', \'GIT_WORK_TREE\', \'GIT_COMMON_DIR\', \'GIT_OBJECT_DIRECTORY\',\n                                             \'GIT_ALTERNATE_OBJECT_DIRECTORIES\'}}\n                    acquire.update(GIT_CONFIG_NOSYSTEM=\'1\', GIT_CONFIG_GLOBAL=os.devnull,\n                                   GIT_ALLOW_PROTOCOL=\'https\', GIT_TERMINAL_PROMPT=\'0\')\n                    git([\'clone\', \'--bare\', \'--no-local\', \'--\', url, str(bare)], stage, acquire)\n                    bundle = dest / \'source.bundle\'\n                    git([\'bundle\', \'create\', str(bundle), \'--branches\', \'--tags\', \'HEAD\'], bare, acquire)\n                    # Test the same filtered clone transport used by pip, in a\n                    # fresh repository with only local object access permitted.\n                    offline = dict(acquire, GIT_ALLOW_PROTOCOL=\'file\')\n                    probe = stage / \'verify\'\n                    git([\'clone\', \'--quiet\', \'--filter=blob:none\', \'--no-checkout\', str(bundle), str(probe)], stage, offline)\n                    head = git([\'rev-parse\', \'HEAD\'], bare, offline)\n                    if git([\'rev-parse\', \'HEAD\'], probe, offline) != head:\n                        raise ValueError(\'Offline Git clone selected a different HEAD from \' + url)\n                    revisions = {}\n                    for ref in refs:\n                        commit = git([\'rev-parse\', \'--verify\', \'--end-of-options\', ref + \'^{commit}\'], bare, offline)\n                        git([\'checkout\', \'--quiet\', \'--detach\', commit], probe, offline)\n                        revisions[ref] = commit\n                    (dest / \'source.json\').write_text(json.dumps({\'url\': url, \'head\': head, \'refs\': revisions}))\n                    try:\n                        dest.rename(saved)\n                    except OSError as exc:\n                        if exc.errno not in {errno.EEXIST, errno.ENOTEMPTY}:\n                            raise\n            inputs.mkdir(parents=True, exist_ok=True)\n            with tempfile.TemporaryDirectory(dir=str(inputs)) as tmp:\n                staged = Path(tmp) / \'snapshot\'\n                shutil.copytree(str(saved), str(staged))\n                try:\n                    staged.rename(published)\n                except OSError as exc:\n                    if exc.errno not in {errno.EEXIST, errno.ENOTEMPTY}:\n                        raise\n        metadata = json.loads((published / \'source.json\').read_text())\n        if metadata[\'url\'] != url or not re.fullmatch(\'[a-f0-9]{40,64}\', metadata[\'head\']):\n            raise ValueError(\'Git source snapshot identity mismatch\')\n        print(\'[repo-env-setup] Git source \' + url + \' HEAD=\' + metadata[\'head\'], flush=True)\n        bundles[url] = str(published / \'source.bundle\')\n        mapping[\'GIT_CONFIG_KEY_\' + str(count)] = \'url.\' + bundles[url] + \'.insteadOf\'\n        mapping[\'GIT_CONFIG_VALUE_\' + str(count)] = url\n        count += 1\n    if mapping:\n        mapping[\'GIT_CONFIG_COUNT\'] = str(count)\n        for url, bundle in bundles.items():\n            if git([\'ls-remote\', \'--get-url\', url], None, dict(env, **mapping)) != bundle:\n                raise RuntimeError(\'Another Git URL rewrite overrides the verified bundle for \' + url)\n    return mapping\n\ndef _install_nox_setup_adapter(*, preparing=False):\n    """Prepare literal installer runs in their Nox venv; reuse only recorded runs.\n\n    This self-contained function is also embedded in the online preparation\n    command. Repository files and test commands are never rewritten.\n    """\n    import hashlib\n    import json\n    import os\n    from pathlib import Path\n    import re\n    import sys\n    from nox.sessions import Session\n\n    if getattr(Session.run, \'_repo_env_setup_adapter\', False):\n        return getattr(Session.run, \'_repo_env_verify_preparation\', None)\n    original = Session.run\n    original_install = getattr(Session, \'run_install\', Session.run_always)\n    install_methods = {name: getattr(Session, name) for name in (\'install\', \'conda_install\')\n                       if hasattr(Session, name)}\n    reset = set()\n\n    checkpoints = None\n    verify_preparation = None\n    if preparing:\n        from nox import tasks\n        from nox.sessions import SessionRunner\n        from nox.virtualenv import InterpreterNotFound\n        original_create_venv = SessionRunner._create_venv\n\n        def create_venv(runner):\n            try:\n                result = original_create_venv(runner)\n            except InterpreterNotFound:\n                if not _prepare_missing_nox_python(runner):\n                    raise\n                result = original_create_venv(runner)\n            if checkpoints is not None:\n                checkpoints.attempt(checkpoints.restore, runner)\n            return result\n\n        SessionRunner._create_venv = create_venv\n        original_manifest = tasks.run_manifest\n        observed = {\'complete\': False, \'sessions\': [], \'problem\': \'No Nox session manifest was executed.\'}\n\n        def run_manifest(manifest, global_config):\n            nonlocal checkpoints\n            # Snapshot the selected sessions before Nox consumes its iterator.\n            # Notifications/dependencies may add more, but cannot replace any\n            # originally selected session. Skips are not completed preparation.\n            sessions = [session for session, enabled in manifest.list_all_sessions() if enabled]\n            selected = {id(session) for session in sessions}\n            directory = os.environ.get(\'REPO_ENV_AGENT_NOX_CHECKPOINT_DIR\')\n            if (directory and len(selected) > 1 and (getattr(global_config, \'parallel\', 1) or 1) == 1\n                    and checkpointable_noxfile(global_config.noxfile)\n                    and len({s.envdir for s in sessions}) == len(sessions)):\n                checkpoints = NoxSessionCheckpoints(directory)\n                for session in sessions:\n                    execute = session.execute\n                    def prepare_one(session=session, execute=execute):\n                        result = execute()\n                        if getattr(result.status, \'name\', \'\') == \'SUCCESS\':\n                            checkpoints.attempt(checkpoints.publish, session)\n                        return result\n                    session.execute = prepare_one\n            observed[\'problem\'] = \'Nox stopped before the selected session preparation completed.\'\n            results = original_manifest(manifest, global_config)\n            finished = set()\n            for result in results:\n                status = getattr(getattr(result, \'status\', None), \'name\', \'\')\n                session = getattr(result, \'session\', None)\n                observed[\'sessions\'].append({\'name\': str(getattr(session, \'name\', \'?\')), \'status\': status})\n                if status == \'SUCCESS\':\n                    finished.add(id(session))\n            observed[\'complete\'] = (bool(selected) and selected <= finished and bool(results)\n                                    and all(item[\'status\'] == \'SUCCESS\' for item in observed[\'sessions\']))\n            observed[\'problem\'] = \'One or more selected Nox sessions were absent, skipped or unsuccessful.\'\n            return results\n\n        def verify_preparation():\n            if not observed[\'complete\']:\n                raise RuntimeError(\'[repo-env-setup] Nox preparation incomplete: \' + observed[\'problem\']\n                                   + \' Sessions: \' + json.dumps(observed[\'sessions\'], sort_keys=True)\n                                   + \' Inspect the original output, entry guards and runtime prerequisites.\')\n            print(\'[repo-env-setup] Nox preparation verified: \' + json.dumps(observed[\'sessions\'], sort_keys=True),\n                  file=sys.stderr, flush=True)\n\n        tasks.run_manifest = run_manifest\n\n    def installer(args):\n        if not args or not all(isinstance(arg, (str, os.PathLike)) for arg in args):\n            return False\n        argv = [os.fspath(arg) for arg in args]\n        parsed = python_invocation(argv)\n        if parsed:\n            if parsed[\'kind\'] != \'module\':\n                return False\n            argv = [parsed[\'target\'], *parsed[\'args\']]\n        if not argv:\n            return False\n        tool, tail = Path(argv[0]).name, argv[1:]\n        return (tool in {\'poetry\', \'pdm\'} and tail[:1] in ([\'install\'], [\'sync\']) or\n                tool in {\'pip\', \'pip3\'} and tail[:1] == [\'install\'] or\n                tool == \'uv\' and (tail[:1] == [\'sync\'] or tail[:2] == [\'pip\', \'install\']))\n\n    def version_query(args):\n        # A literal version query is setup input even when its output is used\n        # by Python control flow. Never infer this from silent=True: tests and\n        # arbitrary scripts may also capture output. Module/-c/script operands\n        # must not be mistaken for interpreter options.\n        if not args or not all(isinstance(arg, (str, os.PathLike)) for arg in args):\n            return False\n        argv = [os.fspath(arg) for arg in args]\n        parsed = python_invocation(argv)\n        if parsed:\n            return ((parsed[\'kind\'] == \'inspect\' and parsed[\'target\'] in {\'--version\', \'-V\'}\n                     and not parsed[\'args\']) or\n                    (parsed[\'kind\'] == \'module\' and parsed[\'args\'] == [\'--version\']))\n        return len(argv) == 2 and argv[1] == \'--version\'\n\n    def prepared_install(method, native, session, args, kwargs):\n        if not getattr(session.virtualenv, \'is_sandboxed\', False):\n            return native(session, *args, **kwargs)\n        location = getattr(session.virtualenv, \'location\', None)\n        if not location:\n            return native(session, *args, **kwargs)\n        receipt = Path(location) / \'.repo-env-setup.json\'\n        try:\n            # Streams/callables cannot be replayed. Keep their native behavior.\n            # Old Nox copies os.environ into session.env; newer Nox stores only\n            # overrides. Inherited observer/process variables are not session\n            # policy and differ between preparation, collection and execution.\n            environment = {name: value for name, value in session.env.items()\n                           if name not in os.environ or value != os.environ[name]}\n            call = json.dumps([method, session.name, str(Path.cwd()),\n                               [os.fspath(a) for a in args], kwargs, environment],\n                              sort_keys=True)\n        except (TypeError, ValueError):\n            return native(session, *args, **kwargs)\n        key = hashlib.sha256(call.encode()).hexdigest()\n        if checkpoints is not None:\n            checkpoints.allow_install(session._runner, method, args,\n                                      {**os.environ, **session.env, **(kwargs.get(\'env\') or {})})\n        restored = checkpoints is not None and id(session._runner) in checkpoints.restored\n        if preparing and not restored and receipt not in reset:\n            try:\n                receipt.unlink()\n            except FileNotFoundError:\n                pass\n            reset.add(receipt)\n        try:\n            saved = json.loads(receipt.read_text())\n            records = saved[\'calls\'] if saved.get(\'schema_version\') == 2 else {}\n            if not isinstance(records, dict):\n                records = {}\n        except (OSError, ValueError, KeyError, AttributeError):\n            records = {}\n        if preparing:\n            if session._runner.global_config.no_install and session.virtualenv._reused:\n                raise RuntimeError(\'Cannot prepare Nox installer with --no-install: \' + str(location))\n            if any(\'git+https://\' in str(arg) for arg in args):\n                effective = {**session.env, **(kwargs.get(\'env\') or {})}\n                mapping = nox_git_environment(args, effective, os.environ.get(\'REPO_ENV_AGENT_NOX_GIT_CACHE\'),\n                                              \'/opt/env-agent-inputs/nox-git\')\n                if mapping:\n                    kwargs = {**kwargs, \'env\': {**(kwargs.get(\'env\') or {}), **mapping}}\n            if restored and isinstance(records.get(key), dict) and \'result\' in records[key]:\n                return records[key][\'result\']\n            value = native(session, *args, **kwargs)\n            if value is None or isinstance(value, (str, bool)):\n                # The digest identifies the call without persisting environment\n                # values or command arguments, which may contain credentials.\n                records[key] = {\'result\': value}\n                receipt.write_text(json.dumps({\'schema_version\': 2, \'calls\': records}))\n            return value\n        record = records.get(key)\n        if session.virtualenv._reused and isinstance(record, dict) and \'result\' in record:\n            print(\'[repo-env-setup] Reusing prepared installer in \' + str(location) + \': \' + method,\n                  file=sys.stderr, flush=True)\n            return record.get(\'result\')\n        # Old images, changed commands and missing receipts must still expose\n        # their real setup failures, never manufacture a successful install.\n        return native(session, *args, **kwargs)\n\n    def run(session, *args, **kwargs):\n        if preparing and version_query(args):\n            return original_install(session, *args, **kwargs)\n        if installer(args):\n            native = original_install if preparing else original\n            if \'--dry-run\' in args:\n                return native(session, *args, **kwargs)  # A preview is a fresh query, not a completed install.\n            return prepared_install(\'run\', native, session, args, kwargs)\n        return original(session, *args, **kwargs)\n\n    def run_install(session, *args, **kwargs):\n        if installer(args) and \'--dry-run\' not in args:\n            return prepared_install(\'run_install\', original_install, session, args, kwargs)\n        # run_always/run_install also carry setup queries whose return values\n        # drive Python control flow. Execute them afresh with native semantics.\n        return original_install(session, *args, **kwargs)\n\n    def wrap_install(method, native):\n        def install(session, *args, **kwargs):\n            if \'--dry-run\' in args:\n                return native(session, *args, **kwargs)\n            return prepared_install(method, native, session, args, kwargs)\n        return install\n\n    run._repo_env_setup_adapter = True\n    run._repo_env_verify_preparation = verify_preparation\n    Session.run = run\n    Session.run_install = run_install\n    Session.run_always = run_install\n    for method, native in install_methods.items():\n        setattr(Session, method, wrap_install(method, native))\n    return verify_preparation\n')
REA_NOX_LAUNCH
REPO_ENV_STEP

FROM rea-ci-step-27 AS rea-ci-step-28
RUN printf '%s\n' REPO_ENV_AGENT_STEP:28:b93cf5d1992e650614a733c66dfa1b965b07cf2f230e778b9363dd3f5927ff5a; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PIP_CONSTRAINT=''; export PIP_EDITABLE=''; export PIP_REQUIREMENT=''; /opt/tools/pip/bin/python -m pip --python /opt/tools/nox/bin/python install --no-input --no-deps argcomplete===3.9.3 attrs===26.1.0 colorlog===6.12.0 dependency-groups===1.3.2 distlib===0.4.5 filelock===3.24.2 nox===2025.2.9 nox-poetry===1.0.3 packaging===26.4 pip===23.0.1 platformdirs===4.12.4 python-discovery===1.9.16 setuptools===79.0.1 tomli===2.5.0 tomlkit===0.15.3 typing-extensions===4.16.0 virtualenv===20.29.3 && /opt/tools/pip/bin/python -m pip --python /opt/tools/poetry/bin/python install --no-input --no-deps anyio===4.16.0 backports-tarfile===1.2.0 build===1.6.1 cachecontrol===0.14.4 certifi===2026.11.20 cffi===2.1.1 charset-normalizer===3.5.3 cleo===2.1.0 crashtest===0.4.1 cryptography===51.0.1 distlib===0.4.5 dulwich===0.22.8 exceptiongroup===1.3.2 fastjsonschema===2.22.3 filelock===3.24.2 findpython===0.6.3 h11===0.16.0 httpcore===1.0.9 httpx===0.29.0 idna===3.22 importlib-metadata===9.0.1 installer===0.7.0 jaraco-classes===3.4.0 jaraco-context===6.1.2 jaraco-functools===4.6.0 jeepney===0.9.0 keyring===25.7.0 more-itertools===11.1.0 msgpack===1.2.4 packaging===26.4 pbs-installer===2025.12.17 pip===23.0.1 pkginfo===1.13.3 platformdirs===4.12.4 poetry===2.1.2 poetry-core===2.1.2 pycparser===3.11 pyproject-hooks===1.3.3 rapidfuzz===3.14.5 requests===2.34.2 requests-toolbelt===1.0.0 secretstorage===3.5.0 setuptools===79.0.1 shellingham===1.5.4 tomli===2.5.0 tomlkit===0.15.3 trove-classifiers===2026.9.21.13 typing-extensions===4.16.0 urllib3===2.8.1 virtualenv===20.39.1 zipp===4.1.2 zstandard===0.25.0 && /opt/tools/pip/bin/python -m pip --python /opt/tools/uv/bin/python install --no-input --no-deps pip===23.0.1 setuptools===79.0.1 uv===0.6.17 && /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install --no-input --no-deps argcomplete===3.3.0 attrs===23.2.0 build===1.6.1 colorlog===6.8.2 coverage===7.5.3 dependency-groups===1.3.2 distlib===0.3.8 exceptiongroup===1.2.1 filelock===3.24.2 humanize===4.16.0 iniconfig===2.0.0 joblib===1.4.2 jsonschema===4.22.0 jsonschema-specifications===2023.12.1 mock===5.1.0 nox===2024.4.15 nox-poetry===1.0.3 numpy===1.26.4 packaging===24.1 pandas===2.2.2 pep440===0.1.2 pip===23.0.1 platformdirs===4.2.2 pluggy===1.5.0 pyproject-hooks===1.3.3 pytest===8.2.2 pytest-cov===5.0.0 python-constraint2===2.0.0b5 python-dateutil===2.9.0.post0 python-discovery===1.9.16 pytz===2024.1 referencing===0.35.1 rpds-py===0.18.1 ruff===0.4.8 scikit-learn===1.5.0 scipy===1.13.1 setuptools===79.0.1 six===1.16.0 threadpoolctl===3.5.0 tomli===2.0.1 tomlkit===0.12.5 typing-extensions===4.16.0 tzdata===2024.1 virtualenv===20.26.2 xmltodict===0.13.0 && /opt/tools/pip/bin/python -m pip --python /workspace/.nox/check_development_environment/bin/python install --no-input --no-deps pip===25.0.1 setuptools===75.8.0 wheel===0.45.1 && /opt/tools/pip/bin/python -m pip --python /workspace/.nox/check_poetry/bin/python install --no-input --no-deps pip===25.0.1 setuptools===75.8.0 wheel===0.45.1 && /opt/tools/pip/bin/python -m pip --python /workspace/.nox/create_settings/bin/python install --no-input --no-deps pip===25.0.1 setuptools===75.8.0 wheel===0.45.1 && /opt/tools/pip/bin/python -m pip --python /workspace/.nox/tests-3-10/bin/python install --no-input --no-deps argcomplete===3.3.0 attrs===23.2.0 colorlog===6.8.2 coverage===7.5.3 distlib===0.3.8 exceptiongroup===1.2.1 filelock===3.14.0 iniconfig===2.0.0 joblib===1.4.2 jsonschema===4.22.0 jsonschema-specifications===2023.12.1 mock===5.1.0 nox===2024.4.15 nox-poetry===1.0.3 numpy===1.26.4 packaging===24.1 pandas===2.2.2 pep440===0.1.2 pip===25.0.1 platformdirs===4.2.2 pluggy===1.5.0 pytest===8.2.2 pytest-cov===5.0.0 python-constraint2===2.0.0b5 python-dateutil===2.9.0.post0 pytz===2024.1 referencing===0.35.1 rpds-py===0.18.1 ruff===0.4.8 scikit-learn===1.5.0 scipy===1.13.1 setuptools===75.8.0 six===1.16.0 threadpoolctl===3.5.0 tomli===2.0.1 tomlkit===0.12.5 tzdata===2024.1 virtualenv===20.26.2 wheel===0.45.1 xmltodict===0.13.0 && /opt/tools/pip/bin/python -m pip --python /workspace/.nox/tests-3-11/bin/python install --no-input --no-deps argcomplete===3.3.0 attrs===23.2.0 colorlog===6.8.2 coverage===7.5.3 distlib===0.3.8 filelock===3.14.0 iniconfig===2.0.0 joblib===1.4.2 jsonschema===4.22.0 jsonschema-specifications===2023.12.1 mock===5.1.0 nox===2024.4.15 nox-poetry===1.0.3 numpy===1.26.4 packaging===24.1 pandas===2.2.2 pep440===0.1.2 pip===25.0.1 platformdirs===4.2.2 pluggy===1.5.0 pytest===8.2.2 pytest-cov===5.0.0 python-constraint2===2.0.0b5 python-dateutil===2.9.0.post0 pytz===2024.1 referencing===0.35.1 rpds-py===0.18.1 ruff===0.4.8 scikit-learn===1.5.0 scipy===1.13.1 setuptools===75.8.0 six===1.16.0 threadpoolctl===3.5.0 tomli===2.0.1 tomlkit===0.12.5 tzdata===2024.1 virtualenv===20.26.2 wheel===0.45.1 xmltodict===0.13.0 && /opt/tools/pip/bin/python -m pip --python /workspace/.nox/tests-3-12/bin/python install --no-input --no-deps argcomplete===3.3.0 attrs===23.2.0 colorlog===6.8.2 coverage===7.5.3 distlib===0.3.8 filelock===3.14.0 iniconfig===2.0.0 joblib===1.4.2 jsonschema===4.22.0 jsonschema-specifications===2023.12.1 mock===5.1.0 nox===2024.4.15 nox-poetry===1.0.3 numpy===1.26.4 packaging===24.1 pandas===2.2.2 pep440===0.1.2 pip===25.0.1 platformdirs===4.2.2 pluggy===1.5.0 pytest===8.2.2 pytest-cov===5.0.0 python-constraint2===2.0.0b5 python-dateutil===2.9.0.post0 pytz===2024.1 referencing===0.35.1 rpds-py===0.18.1 ruff===0.4.8 scikit-learn===1.5.0 scipy===1.13.1 six===1.16.0 threadpoolctl===3.5.0 tomli===2.0.1 tomlkit===0.12.5 tzdata===2024.1 virtualenv===20.26.2 xmltodict===0.13.0 && /opt/tools/pip/bin/python -m pip --python /workspace/.nox/tests-3-9/bin/python install --no-input --no-deps argcomplete===3.3.0 attrs===23.2.0 colorlog===6.8.2 coverage===7.5.3 distlib===0.3.8 exceptiongroup===1.2.1 filelock===3.14.0 iniconfig===2.0.0 joblib===1.4.2 jsonschema===4.22.0 jsonschema-specifications===2023.12.1 mock===5.1.0 nox===2024.4.15 nox-poetry===1.0.3 numpy===1.26.4 packaging===24.1 pandas===2.2.2 pep440===0.1.2 pip===25.0.1 platformdirs===4.2.2 pluggy===1.5.0 pytest===8.2.2 pytest-cov===5.0.0 python-constraint2===2.0.0b5 python-dateutil===2.9.0.post0 pytz===2024.1 referencing===0.35.1 rpds-py===0.18.1 ruff===0.4.8 scikit-learn===1.5.0 scipy===1.13.1 setuptools===75.8.0 six===1.16.0 threadpoolctl===3.5.0 tomli===2.0.1 tomlkit===0.12.5 tzdata===2024.1 virtualenv===20.26.2 wheel===0.45.1 xmltodict===0.13.0 && /opt/tools/pip/bin/python -m pip --python /opt/tools/pip/bin/python install --no-input --no-deps pip===25.1.1 setuptools===79.0.1

FROM rea-ci-step-28 AS rea-ci-step-29
RUN printf '%s\n' REPO_ENV_AGENT_STEP:29:ccc94309cd4c110db14ea5718d18eacb75330e5771c59e1e10de715d9b691d8b; test -x /opt/tools/poetry/bin/poetry && /opt/tools/poetry/bin/poetry --version >/dev/null && test -x /opt/venv/bin/python && /opt/venv/bin/python --version >/dev/null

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

FROM rea-ci-auditor AS rea-ci-audit-22
COPY --from=rea-ci-audit-21 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-22,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 22 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-auditor AS rea-ci-audit-23
COPY --from=rea-ci-audit-22 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-23,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 23 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-auditor AS rea-ci-audit-24
COPY --from=rea-ci-audit-23 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-24,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 24 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-auditor AS rea-ci-audit-25
COPY --from=rea-ci-audit-24 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-25,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 25 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-auditor AS rea-ci-audit-26
COPY --from=rea-ci-audit-25 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-26,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 26 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-auditor AS rea-ci-audit-27
COPY --from=rea-ci-audit-26 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-27,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 27 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-auditor AS rea-ci-audit-28
COPY --from=rea-ci-audit-27 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-28,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 28 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-auditor AS rea-ci-audit-29
COPY --from=rea-ci-audit-28 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-29,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 29 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-step-29
COPY --from=rea-ci-audit-29 /opt/rea-ci-result.json /opt/env-agent-ci-artifacts.json
CMD ["/opt/venv/bin/python", "--version"]
