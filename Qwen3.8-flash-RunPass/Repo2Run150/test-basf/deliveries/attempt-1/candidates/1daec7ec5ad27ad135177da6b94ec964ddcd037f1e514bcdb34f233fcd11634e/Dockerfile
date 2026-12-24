# syntax=docker/dockerfile:1
FROM python:3.11-slim-bookworm@sha256:239247b4474bd06f64928957080b8b3f0e6b889288c1d1c9cbe77ad489628254 AS rea-ci-base
USER 0:0
LABEL org.opencontainers.image.revision="2f9baee03f82408991362f0719ff22ff9e4e2524"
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
RUN printf '%s\n' REPO_ENV_AGENT_STEP:2:f5fd89e8d74e88bed8ee612089c91b7302db00ba71309f1797ba6f6fb9822765; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export REA_FROZEN_APT_ARCHIVES=c3293618796c14f671a07140e76ef55a64c3dc46fe301a56052e529f44441175; /usr/local/bin/python -I -S /opt/env-agent-inputs/apt-installer.py a0c0ca18d107c7add8da5e0881235cf5616294f984d78a447c38bc537e9634b9 c3293618796c14f671a07140e76ef55a64c3dc46fe301a56052e529f44441175 'mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends git && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends git) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends git))'

FROM rea-ci-step-2 AS rea-ci-step-3
RUN printf '%s\n' REPO_ENV_AGENT_STEP:3:fb9108a4a45d4b6fe37e04410fe682109e119ad6c5abb005bf3113ef6800caff; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export REA_FROZEN_APT_ARCHIVES=03cff399a48bd6e2bf09a5bc4f4c738fd2e829f9f7dba2bcc23062f75c0a8072; /usr/local/bin/python -I -S /opt/env-agent-inputs/apt-installer.py 09c34836ab102875612858167cf827b94108172452f88f22b7b07aaba6590fee 03cff399a48bd6e2bf09a5bc4f4c738fd2e829f9f7dba2bcc23062f75c0a8072 'mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends build-essential patch pkg-config && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential patch pkg-config) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential patch pkg-config))'

FROM rea-ci-step-3 AS rea-ci-step-4
RUN printf '%s\n' REPO_ENV_AGENT_STEP:4:26ecc30cb72c704a7ac4be0df310265ba94a3aa2d73bd561efe6f848cf099d76; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pip && /opt/tools/pip/bin/python -m pip install --no-input pip==26.0.1 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pip/bin/pip /opt/env-agent-tools/bin/pip

FROM rea-ci-step-4 AS rea-ci-step-5
RUN printf '%s\n' REPO_ENV_AGENT_STEP:5:ab16f35e35d09db788bbd10d9d84f94fa88b402b51e182244ea47fe38a827b3b; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python -m venv /opt/venv

FROM rea-ci-step-5 AS rea-ci-step-6
RUN printf '%s\n' REPO_ENV_AGENT_STEP:6:e82c0ead107f5417e049b04a4ceff7812262409efaf64925b07b7a28a345ba58; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export REA_FROZEN_APT_ARCHIVES=cad1bc323cbbfda76b3ba9993e0eff661a537b97af5345ada5b28a974f0a7fef; /usr/local/bin/python -I -S /opt/env-agent-inputs/apt-installer.py 39f86cd2c77057cebc3542e6fa4cb1611b9000926e87251d74a6a50c2311d5f1 cad1bc323cbbfda76b3ba9993e0eff661a537b97af5345ada5b28a974f0a7fef 'apt-get update -y && apt-get install -y --no-install-recommends libx11-6 libxext6 libxrender1'

FROM rea-ci-step-6 AS rea-ci-step-7
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:7:9680c5864c44aa9bf6257b676150b09a1f9d090c9a83357c3b9168410f51221f; REA_FROZEN_WHEEL_BINDINGS=e6c705f63024701a99c0352bc9d96fcbe0b0b329af83be69d543fbe7dfb5cb61 /usr/local/bin/python -I -S /opt/env-agent-inputs/wheel-installer.py --step prepare-cpu-framework 'if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR='"'"''"'"'; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export REA_FROZEN_WHEEL_BINDINGS=e6c705f63024701a99c0352bc9d96fcbe0b0b329af83be69d543fbe7dfb5cb61; # REA_CPU_PROFILE_V1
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

runtime_cpu_profile({'"'"'mode'"'"': '"'"'pip'"'"', '"'"'packages'"'"': ['"'"'torch'"'"'], '"'"'requirements'"'"': ['"'"'torch'"'"'], '"'"'index'"'"': '"'"'https://download.pytorch.org/whl/cpu'"'"'}, installer_prefix=['"'"'/usr/local/bin/python'"'"', '"'"'-I'"'"', '"'"'-S'"'"', '"'"'/opt/env-agent-inputs/wheel-installer.py'"'"', '"'"'prepare-cpu-framework'"'"', '"'"'profile'"'"'])
REA_CPU'
REPO_ENV_STEP

FROM rea-ci-step-7 AS rea-ci-step-8
RUN printf '%s\n' REPO_ENV_AGENT_STEP:8:29ac22427f81a35e998f260a4886681615612be0dae1e500337ab1c81e6c3ae1; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export GITHUB_ACTIONS=true; export PIP_PREFER_BINARY=1; export PIP_UPLOADED_PRIOR_TO=2024-11-21T12:30:00Z; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install .[notebooks]

FROM rea-ci-step-8 AS rea-ci-step-9
RUN printf '%s\n' REPO_ENV_AGENT_STEP:9:46fb63561a7e5593c2637c31c0cdec1b7d98a7c8e1e4967ca165c8abb37b6664; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export GITHUB_ACTIONS=true; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install coverage

FROM rea-ci-step-9 AS rea-ci-step-10
RUN printf '%s\n' REPO_ENV_AGENT_STEP:10:31ca1ea549ae6a5661d229fc277dbcf1591de56e3dde01bf44782d49ff50dd2c; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export GITHUB_ACTIONS=true; export PIP_PREFER_BINARY=1; export PIP_UPLOADED_PRIOR_TO=2024-11-21T12:30:00Z; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install .

FROM rea-ci-step-10 AS rea-ci-step-11
RUN printf '%s\n' REPO_ENV_AGENT_STEP:11:d469f9d92edf86a556002674cfaa869172c49f8409e3cdcb8300259e9ac234fb; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export GITHUB_ACTIONS=true; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install torch

FROM rea-ci-step-11 AS rea-ci-step-12
RUN printf '%s\n' REPO_ENV_AGENT_STEP:12:0829150ca68008fac95c08db58e34f0e5a142ec399d1120e3759a964520dcc92; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export GITHUB_ACTIONS=true; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install coverage torch

FROM rea-ci-step-12 AS rea-ci-step-13
RUN printf '%s\n' REPO_ENV_AGENT_STEP:13:c931ec68d54d4846d796d2199384d271c659b9e7a1970fb8920eea0cc68bc693; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export GITHUB_ACTIONS=true; export PIP_PREFER_BINARY=1; export PIP_UPLOADED_PRIOR_TO=2024-11-21T12:30:00Z; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install .[chemprop]

FROM rea-ci-step-13 AS rea-ci-step-14
RUN printf '%s\n' REPO_ENV_AGENT_STEP:14:6935822b5c34d4f2bea3c5fb00c84899326ccc2a145b3245e4c387e05247ba36; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export GITHUB_ACTIONS=true; export PIP_PREFER_BINARY=1; export PIP_UPLOADED_PRIOR_TO=2024-11-21T12:30:00Z; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install '.[chemprop,notebooks]'

FROM rea-ci-step-14 AS rea-ci-step-15
RUN printf '%s\n' REPO_ENV_AGENT_STEP:15:0668f0eef2359be7bc082c362cfeba23746fe69af2c30150125770e64e717e70; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PIP_PREFER_BINARY=1; export PIP_UPLOADED_PRIOR_TO=2024-11-21T12:30:00Z; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install -r requirements.txt -e .

FROM rea-ci-step-15 AS rea-ci-step-16
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:16:f7c06491a575963acb4c156f397b70861e61792be8eaaa0f6eb13773342dbb7e; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
from pip._vendor.packaging.specifiers import SpecifierSet
version = subprocess.check_output(['/opt/venv/bin/python', '-c',
    'import platform; print(platform.python_version())'], text=True).strip()
if version.split('.')[:2] != ['3', '11']: raise RuntimeError(('Python version changed', version))
constraints = ['']
if not any(version in SpecifierSet(spec) for spec in constraints): raise RuntimeError(('requires-python violated', version))
PY
REPO_ENV_STEP

FROM rea-ci-step-16 AS rea-ci-step-17
RUN printf '%s\n' REPO_ENV_AGENT_STEP:17:d9b18a69b59ec34ee7f24f6c8f045729d7242b8d94931b25f43bdc87ae3c9107; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && cp -a /opt/env-agent-inputs/wheels/. /opt/env-agent-wheels/ # frozen-wheel-recipe:0bf7b3683ceb09936d271b1b023e94623223751a75319aa9163c0df51e3fdbef

FROM rea-ci-step-17 AS rea-ci-step-18
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:18:0eb9510050806740897886ada8086f3f24a8faef33c4c2cba16705fbb6642fb7; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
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

FROM rea-ci-step-18 AS rea-ci-step-19
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:19:7d6ebddd2b7bf8ec6a9675ca5742dbd31552e10c610a04044793f9574eec4216; REA_FROZEN_WHEEL_BINDINGS=e6c705f63024701a99c0352bc9d96fcbe0b0b329af83be69d543fbe7dfb5cb61 /usr/local/bin/python -I -S /opt/env-agent-inputs/wheel-installer.py --step controller-pyzmq-poll 'if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR='"'"''"'"'; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export REA_FROZEN_WHEEL_BINDINGS=e6c705f63024701a99c0352bc9d96fcbe0b0b329af83be69d543fbe7dfb5cb61; # confirmed pyzmq poll repair {"binding":"742ac14f93c5ea475d1c4af232f40879daa17fd6c9817a74bfd869cb0b4521cc","command":{"argv":["python","test_extras/test_notebooks/test_notebooks.py","--continue-on-failure"],"ci_stage":"step-4","cwd":"/workspace","python_executable":"/opt/venv/bin/python"},"installed":{"libzmq":"4.3.5","prefix":"/opt/venv","python":"/opt/venv/bin/python","python_version":"3.11.18","pyzmq":"26.2.0"},"layer":"run","script":{"commands_sha256":"b61e4954222fe31861d9227322c29fab2b48313bfa30bb3df776056cc8642dd6","count":5,"stage":"step-4","workflow_sha256":"10a7259e5fbb07c3433141b1859d03588c153fff8d951940eca6d8f341d9bab7"}}
set -eu
helper=$(mktemp)
trap '"'"'rm -f "$helper"'"'"' EXIT
cat > "$helper" <<'"'"'REPO_ENV_PYZMQ'"'"'
"""Run interpreter-local ZeroMQ controls and provision one confirmed virtual environment."""
import json
import os
from pathlib import Path
import platform
import re
import shutil
import signal
import subprocess
import sys
import tempfile


PROBE = r'"'"''"'"''"'"'
import json, os, platform, signal, subprocess, sys, time

threaded = """
import os, select, signal, threading, time
ready = threading.Event()
def wait():
    if MASK:
        signal.pthread_sigmask(signal.SIG_BLOCK, {signal.SIGTRAP})
    waiter = select.epoll() if BACKEND == '"'"'epoll'"'"' else select.poll()
    ready.set()
    waiter.poll()
threading.Thread(target=wait, daemon=True).start()
assert ready.wait(2), '"'"'thread did not start'"'"'
time.sleep(0.2)
print('"'"'before_fork'"'"', flush=True)
pid = os.fork()
if pid == 0:
    os._exit(0)
assert os.waitpid(pid, 0)[1] == 0
print('"'"'fork_completed'"'"', flush=True)
"""
zmq = """
import subprocess, sys, zmq
print('"'"'pyzmq='"'"' + zmq.__version__ + '"'"'; libzmq='"'"' + zmq.zmq_version(), flush=True)
context = zmq.Context()
socket = context.socket(zmq.REP)
print('"'"'before_fork'"'"', flush=True)
subprocess.run([sys.executable, '"'"'-I'"'"', '"'"'-c'"'"', '"'"'pass'"'"'], check=True, timeout=2)
print('"'"'fork_completed'"'"', flush=True)
socket.close(linger=0)
context.term()
"""
cases = [('"'"'epoll_unmasked'"'"', "MASK=False; BACKEND='"'"'epoll'"'"'\n" + threaded),
         ('"'"'epoll_sigtrap'"'"', "MASK=True; BACKEND='"'"'epoll'"'"'\n" + threaded),
         ('"'"'poll_sigtrap'"'"', "MASK=True; BACKEND='"'"'poll'"'"'\n" + threaded),
         ('"'"'fork_after_zmq'"'"', zmq)]
records = []
for name, source in cases:
    started = time.monotonic()
    process = subprocess.Popen([sys.executable, '"'"'-I'"'"', '"'"'-c'"'"', source],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, start_new_session=True)
    timed_out = False
    try:
        stdout, stderr = process.communicate(timeout=5)
    except subprocess.TimeoutExpired:
        timed_out = True
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        stdout, stderr = process.communicate()
    records.append({'"'"'case'"'"': name, '"'"'returncode'"'"': process.returncode, '"'"'timed_out'"'"': timed_out,
        '"'"'duration_seconds'"'"': round(time.monotonic() - started, 3),
        '"'"'stdout'"'"': stdout[:2000], '"'"'stderr'"'"': stderr[:2000],
        '"'"'output_truncated'"'"': len(stdout) > 2000 or len(stderr) > 2000})
print(json.dumps({'"'"'kind'"'"': '"'"'process_compatibility'"'"', '"'"'python'"'"': sys.executable,
    '"'"'python_version'"'"': platform.python_version(), '"'"'machine'"'"': platform.machine(),
    '"'"'scope'"'"': '"'"'isolated_same_image_controls_not_failed_process'"'"', '"'"'cases'"'"': records}))
'"'"''"'"''"'"'


def controls_match(cases, *, repaired=False):
    if not isinstance(cases, list) or not all(isinstance(case, dict) for case in cases):
        return False
    by_name = {case.get('"'"'case'"'"'): case for case in cases if isinstance(case.get('"'"'case'"'"'), str)}

    def outcome(name, stalled):
        case = by_name.get(name, {})
        lines = str(case.get('"'"'stdout'"'"', '"'"''"'"')).splitlines()
        return (case.get('"'"'output_truncated'"'"') is False and '"'"'before_fork'"'"' in lines
                and case.get('"'"'timed_out'"'"') is stalled and ('"'"'fork_completed'"'"' in lines) != stalled
                and case.get('"'"'returncode'"'"') == (-signal.SIGKILL if stalled else 0))
    return (len(cases) == len(by_name) == 4 and outcome('"'"'epoll_unmasked'"'"', False)
            and outcome('"'"'epoll_sigtrap'"'"', True) and outcome('"'"'poll_sigtrap'"'"', False)
            and outcome('"'"'fork_after_zmq'"'"', not repaired))


# Launch the exact observed interpreter before opening client-side ZeroMQ sockets.
# A separate process group bounds a deadlocked kernel or client during cleanup.
KERNEL = r"""
from jupyter_client import KernelManager
import json, re, sys
manager = KernelManager(kernel_name='"'"'python3'"'"')
manager.kernel_spec.argv = [sys.executable, '"'"'-m'"'"', '"'"'ipykernel_launcher'"'"', '"'"'-f'"'"', '"'"'{connection_file}'"'"']
manager.start_kernel()
try:
    client = manager.client()
    client.start_channels()
    try:
        client.wait_for_ready(timeout=15)
        reply = client.execute_interactive('"'"'pass'"'"', timeout=10)
        state = '"'"'ready'"'"' if reply['"'"'content'"'"']['"'"'status'"'"'] == '"'"'ok'"'"' else '"'"'cell_failed'"'"'
    except RuntimeError as exc:
        if not re.fullmatch(r"Kernel didn'"'"'t respond in 15 seconds", str(exc)) or not manager.is_alive():
            raise
        state = '"'"'handshake_timeout'"'"'
    finally:
        client.stop_channels()
finally:
    manager.shutdown_kernel(now=True)
print(json.dumps(state))
"""


def kernel_state():
    process = subprocess.Popen([sys.executable, '"'"'-I'"'"', '"'"'-c'"'"', KERNEL], stdout=subprocess.PIPE,
                               text=True, start_new_session=True)
    try:
        stdout, _ = process.communicate(timeout=40)
    except subprocess.TimeoutExpired:
        os.killpg(process.pid, signal.SIGKILL)
        process.communicate()
        return '"'"'inconclusive'"'"'
    return json.loads(stdout) if process.returncode == 0 else '"'"'inconclusive'"'"'


def identity():
    from importlib import import_module
    zmq = import_module('"'"'zmq'"'"')
    try:
        from importlib import metadata
    except ImportError:
        import importlib_metadata as metadata
    prefix = Path(sys.prefix).resolve()
    dist = metadata.distribution('"'"'pyzmq'"'"')
    if (prefix == Path(sys.base_prefix).resolve() or Path(sys.prefix) != prefix
            or Path(sys.executable).parent.parent != prefix
            or prefix not in Path(dist.locate_file('"'"''"'"')).resolve().parents
            or prefix not in Path(zmq.__file__).resolve().parents
            or zmq.__version__ != dist.version):
        raise ValueError('"'"'PyZMQ must belong to the observed virtual environment'"'"')
    return dict(python=sys.executable, prefix=sys.prefix, python_version=platform.python_version(),
                pyzmq=dist.version, libzmq=zmq.zmq_version())


def diagnose(*, repaired=False):
    result = json.loads(subprocess.check_output([sys.executable, '"'"'-I'"'"', '"'"'-c'"'"', PROBE], text=True))
    result['"'"'rosetta'"'"'] = any(line.split()[-1].endswith('"'"'/rosetta/rosetta'"'"')
                            for line in Path('"'"'/proc/self/maps'"'"').read_text().splitlines())
    if result['"'"'rosetta'"'"'] and controls_match(result['"'"'cases'"'"'], repaired=repaired):
        result['"'"'installed'"'"'] = identity()
        result['"'"'kernel'"'"'] = kernel_state()
    return result


def require_signature(expected, *, repaired=False):
    observed = diagnose(repaired=repaired)
    if (observed.get('"'"'installed'"'"') != expected
            or observed.get('"'"'kernel'"'"') != ('"'"'ready'"'"' if repaired else '"'"'handshake_timeout'"'"')):
        raise RuntimeError('"'"'Owner, ZeroMQ controls or kernel handshake differ: '"'"' + json.dumps(observed))
    print(json.dumps({'"'"'installed'"'"': expected, '"'"'kernel'"'"': observed['"'"'kernel'"'"']}), flush=True)


def rebuild(expected, binding):
    if identity() != expected or not re.fullmatch(r'"'"'[a-f0-9]{64}'"'"', binding):
        raise ValueError('"'"'Stale candidate or installed package identity'"'"')
    require_signature(expected)
    # Keep pip, CMake and PEP 517 caches out of shared mounts. Save the finished
    # wheel privately so a sealed replay consumes the same bytes and origin.
    private = Path('"'"'/opt/env-agent-private/pyzmq'"'"') / binding
    with tempfile.TemporaryDirectory(dir='"'"'/tmp'"'"') as tmp:
        env = dict(os.environ, PIP_NO_CACHE_DIR='"'"'1'"'"', XDG_CACHE_HOME=tmp,
                   PIP_CACHE_DIR=tmp, CMAKE_ARGS=(os.environ.get('"'"'CMAKE_ARGS'"'"', '"'"''"'"') + '"'"' -DPOLLER=poll'"'"').strip(),
                   ZMQ_PREFIX='"'"'bundled'"'"')
        if ('"'"'ZMQ_PREFIX'"'"' in os.environ or re.search(r'"'"'(?:-D|\b)POLLER\b'"'"', os.environ.get('"'"'CMAKE_ARGS'"'"', '"'"''"'"'))):
            raise ValueError('"'"'Existing ZeroMQ build policy must be preserved'"'"')
        tool = Path('"'"'/opt/tools/pip/bin/python'"'"')
        pip = ([str(tool), '"'"'-I'"'"', '"'"'-m'"'"', '"'"'pip'"'"', '"'"'--python'"'"', sys.executable] if tool.is_file()
               else [sys.executable, '"'"'-I'"'"', '"'"'-m'"'"', '"'"'pip'"'"'])
        pip.extend(['"'"'--disable-pip-version-check'"'"', '"'"'--no-cache-dir'"'"'])
        private.mkdir(parents=True, exist_ok=True)
        frozen = Path('"'"'/opt/env-agent-inputs/pyzmq-private'"'"') / binding
        if frozen.is_dir():
            wheel, = frozen.glob('"'"'*.whl'"'"')
            shutil.copy2(wheel, private / wheel.name)
        else:
            if not all(shutil.which(tool) for tool in ('"'"'cc'"'"', '"'"'c++'"'"', '"'"'make'"'"')):
                subprocess.run(['"'"'apt-get'"'"', '"'"'update'"'"'], check=True)
                subprocess.run(['"'"'apt-get'"'"', '"'"'install'"'"', '"'"'-y'"'"', '"'"'--no-install-recommends'"'"', '"'"'build-essential'"'"'],
                               check=True, env=dict(env, DEBIAN_FRONTEND='"'"'noninteractive'"'"'))
            build = [*pip, '"'"'wheel'"'"', '"'"'-v'"'"', '"'"'--no-deps'"'"', '"'"'--no-binary=pyzmq'"'"',
                     '"'"'--wheel-dir'"'"', tmp, '"'"'pyzmq=='"'"' + expected['"'"'pyzmq'"'"']]
            def build_wheel(build_env):
                return subprocess.run(build, env=build_env, stdout=subprocess.PIPE,
                                      stderr=subprocess.STDOUT, text=True)
            result = build_wheel(env)
            if (result.returncode and '"'"'Use build.targets instead of cmake.targets for scikit-build-core >= 0.10'"'"'
                    in result.stdout and '"'"'SKBUILD_MINIMUM_VERSION'"'"' not in env):
                # The sdist used the pre-0.10 name. Request the backend'"'"'s own
                # backwards-compatible defaults only for this PEP 517 build.
                env['"'"'SKBUILD_MINIMUM_VERSION'"'"'] = '"'"'0.9'"'"'
                result = build_wheel(env)
            if (result.returncode and '"'"'Compatibility with CMake < 3.5 has been removed'"'"' in result.stdout
                    and '"'"'-DCMAKE_POLICY_VERSION_MINIMUM=3.5'"'"' in result.stdout
                    and '"'"'CMAKE_POLICY_VERSION_MINIMUM'"'"' not in env['"'"'CMAKE_ARGS'"'"']):
                env['"'"'CMAKE_ARGS'"'"'] += '"'"' -DCMAKE_POLICY_VERSION_MINIMUM=3.5'"'"'
                result = build_wheel(env)
            if result.returncode or not re.search(r'"'"'Using polling method in I/O threads:\s*poll\s*$'"'"',
                                                  result.stdout, re.MULTILINE):
                raise RuntimeError('"'"'Source build did not confirm libzmq POLLER=poll\n'"'"' + result.stdout[-6000:])
            print('"'"'Verified libzmq build output: Using polling method in I/O threads: poll'"'"', flush=True)
            wheel, = Path(tmp).glob('"'"'pyzmq-*.whl'"'"')
            shutil.copy2(wheel, private / wheel.name)
        wheel, = private.glob('"'"'*.whl'"'"')
        subprocess.run([*['"'"'/usr/local/bin/python'"'"', '"'"'-I'"'"', '"'"'-S'"'"', '"'"'/opt/env-agent-inputs/wheel-installer.py'"'"', '"'"'controller-pyzmq-poll'"'"', '"'"'controller'"'"'], *pip, '"'"'--isolated'"'"', '"'"'install'"'"', '"'"'--no-index'"'"', '"'"'--no-deps'"'"', '"'"'--force-reinstall'"'"',
                        '"'"'--prefix'"'"', expected['"'"'prefix'"'"'], '"'"'--root'"'"', '"'"'/'"'"', str(wheel)],
                       env=env, check=True)

contract = json.loads(sys.argv[2])
if sys.argv[1] == '"'"'build'"'"':
    rebuild(contract['"'"'installed'"'"'], contract['"'"'binding'"'"'])
else:
    require_signature(contract['"'"'installed'"'"'], repaired=True)
REPO_ENV_PYZMQ
/opt/venv/bin/python -I "$helper" build '"'"'{"binding":"742ac14f93c5ea475d1c4af232f40879daa17fd6c9817a74bfd869cb0b4521cc","command":{"argv":["python","test_extras/test_notebooks/test_notebooks.py","--continue-on-failure"],"ci_stage":"step-4","cwd":"/workspace","python_executable":"/opt/venv/bin/python"},"installed":{"libzmq":"4.3.5","prefix":"/opt/venv","python":"/opt/venv/bin/python","python_version":"3.11.18","pyzmq":"26.2.0"},"layer":"run","script":{"commands_sha256":"b61e4954222fe31861d9227322c29fab2b48313bfa30bb3df776056cc8642dd6","count":5,"stage":"step-4","workflow_sha256":"10a7259e5fbb07c3433141b1859d03588c153fff8d951940eca6d8f341d9bab7"}}'"'"'
/opt/venv/bin/python -I "$helper" verify '"'"'{"binding":"742ac14f93c5ea475d1c4af232f40879daa17fd6c9817a74bfd869cb0b4521cc","command":{"argv":["python","test_extras/test_notebooks/test_notebooks.py","--continue-on-failure"],"ci_stage":"step-4","cwd":"/workspace","python_executable":"/opt/venv/bin/python"},"installed":{"libzmq":"4.3.5","prefix":"/opt/venv","python":"/opt/venv/bin/python","python_version":"3.11.18","pyzmq":"26.2.0"},"layer":"run","script":{"commands_sha256":"b61e4954222fe31861d9227322c29fab2b48313bfa30bb3df776056cc8642dd6","count":5,"stage":"step-4","workflow_sha256":"10a7259e5fbb07c3433141b1859d03588c153fff8d951940eca6d8f341d9bab7"}}'"'"''
REPO_ENV_STEP

FROM rea-ci-step-19 AS rea-ci-step-20
RUN printf '%s\n' REPO_ENV_AGENT_STEP:20:d42e58ea79d8e8c2cbc32e8e274df98daa9eb4d7eb3d961e1fee47963e11f361; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PIP_CONSTRAINT=''; export PIP_EDITABLE=''; export PIP_REQUIREMENT=''; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install --no-input --no-deps aimsim-core===2.2.2 aiohappyeyeballs===2.4.3 aiohttp===3.11.6 aiosignal===1.3.1 anyio===4.6.2.post1 argon2-cffi===23.1.0 argon2-cffi-bindings===21.2.0 arrow===1.3.0 astartes===1.3.0 asttokens===2.4.1 async-lru===2.0.4 attrs===24.2.0 babel===2.16.0 beautifulsoup4===4.12.3 bleach===6.2.0 certifi===2024.8.30 cffi===1.17.1 charset-normalizer===3.4.0 chemprop===2.0.4 comm===0.2.2 configargparse===1.5.3 contourpy===1.3.1 coverage===7.18.0 cycler===0.12.1 debugpy===1.8.8 decorator===5.1.1 defusedxml===0.7.1 dill===0.3.9 executing===2.1.0 fastjsonschema===2.20.0 filelock===4.7.0 fonttools===4.55.0 fqdn===1.5.1 frozenlist===1.5.0 fsspec===2024.10.0 h11===0.14.0 httpcore===1.0.7 httpx===0.27.2 idna===3.10 iniconfig===2.3.1 ipykernel===6.29.5 ipython===8.29.0 isoduration===20.11.0 jedi===0.19.2 jinja2===3.1.6 joblib===1.4.2 json5===0.9.28 jsonpointer===3.0.0 jsonschema===4.23.0 jsonschema-specifications===2024.10.1 jupyter-client===8.6.3 jupyter-core===5.7.2 jupyter-events===0.10.0 jupyter-lsp===2.2.5 jupyter-server===2.14.2 jupyter-server-terminals===0.5.3 jupyterlab===4.3.1 jupyterlab-pygments===0.3.0 jupyterlab-server===2.27.3 kiwisolver===1.4.7 lightning===2.4.0 lightning-utilities===0.11.9 loguru===0.7.2 markupsafe===3.0.4 matplotlib===3.9.2 matplotlib-inline===0.1.7 mhfp===1.9.6 mistune===3.0.2 mordredcommunity===2.0.6 mpmath===1.3.0 multidict===6.1.0 multiprocess===0.70.17 nbclient===0.10.0 nbconvert===7.16.4 nbformat===5.10.4 nest-asyncio===1.6.0 networkx===3.6.1 notebook-shim===0.2.4 numpy===1.26.4 overrides===7.7.0 packaging===24.2 padelpy===0.1.16 pandas===2.2.3 pandocfilters===1.5.1 parso===0.8.4 pexpect===4.9.0 pillow===11.0.0 pip===24.0 platformdirs===4.3.6 pluggy===1.7.0 prometheus-client===0.21.0 prompt-toolkit===3.0.48 propcache===0.2.0 psutil===6.1.0 ptyprocess===0.7.0 pure-eval===0.2.3 pycparser===2.22 pygments===2.18.0 pyparsing===3.2.0 pytest===8.3.5 python-dateutil===2.9.0.post0 python-json-logger===2.0.7 pytorch-lightning===2.4.0 pytz===2024.2 pyyaml===6.0.2 rdkit===2024.3.6 referencing===0.35.1 requests===2.32.3 rfc3339-validator===0.1.4 rfc3986-validator===0.1.1 rpds-py===0.21.0 scikit-learn===1.5.2 scipy===1.14.1 seaborn===0.13.2 send2trash===1.8.3 setuptools===79.0.1 six===1.16.0 sniffio===1.3.1 soupsieve===2.6 stack-data===0.6.3 sympy===1.14.0 tabulate===0.9.0 terminado===0.18.1 threadpoolctl===3.5.0 tinycss2===1.4.0 torchmetrics===1.6.0 tornado===6.4.1 tqdm===4.67.0 traitlets===5.14.3 types-python-dateutil===2.9.0.20241003 typing-extensions===4.16.0 tzdata===2024.2 uri-template===1.3.0 urllib3===2.2.3 wcwidth===0.2.13 webcolors===24.11.1 webencodings===0.5.1 websocket-client===1.8.0 yarl===1.17.2 && /opt/tools/pip/bin/python -m pip --python /opt/tools/pip/bin/python install --no-input --no-deps pip===26.0.1 setuptools===79.0.1

FROM rea-ci-step-20 AS rea-ci-step-21
RUN printf '%s\n' REPO_ENV_AGENT_STEP:21:9a187a546d4805c7ed0f610ff4e8936e759568db58936051d4fbd003a40dd6f2; test -x /opt/tools/pip/bin/python && /opt/tools/pip/bin/python -m pip --version >/dev/null && test -x /opt/venv/bin/python && /opt/venv/bin/python --version >/dev/null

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
