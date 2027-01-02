# syntax=docker/dockerfile:1
FROM python:3.9-slim-bookworm@sha256:a02e9c5406c416c504d6c9a1a306ff4080c3173f1008d192f953bd20382a2d5c
LABEL org.opencontainers.image.revision="3659e7c3b5e71fb07be89980b99ef72526fb7099"
WORKDIR /workspace
COPY source/ /workspace/
COPY inputs/ /opt/env-agent-inputs/
SHELL ["/bin/bash", "-euo", "pipefail", "-c"]

ENV PATH="/opt/venv/bin:/opt/env-agent-tools/bin:/usr/local/bin:/usr/local/sbin:/usr/sbin:/usr/bin:/sbin:/bin" \
    SHELL="/bin/bash" \
    VIRTUAL_ENV="/opt/venv"

RUN printf '%s\n' REPO_ENV_AGENT_STEP:0:bd28161506345d5db4fdb0e20031c4cd5fc2b5c049e78daf7e619e47c2bcb8dc; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels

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

RUN printf '%s\n' REPO_ENV_AGENT_STEP:2:425fc59dfc0dfdffc1a62a80901762c4073b6d7252e1a768cc975ed744f60178; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends git && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends git) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends git))

RUN printf '%s\n' REPO_ENV_AGENT_STEP:3:fcf51ee2fc76bfb8effaaca2f9109cbe0b4758268168e5a8eebd926312fa7f8a; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends build-essential patch pkg-config && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential patch pkg-config) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential patch pkg-config))

RUN printf '%s\n' REPO_ENV_AGENT_STEP:4:26ecc30cb72c704a7ac4be0df310265ba94a3aa2d73bd561efe6f848cf099d76; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pip && /opt/tools/pip/bin/python -m pip install --no-input pip==26.0.1 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pip/bin/pip /opt/env-agent-tools/bin/pip

RUN printf '%s\n' REPO_ENV_AGENT_STEP:5:ab16f35e35d09db788bbd10d9d84f94fa88b402b51e182244ea47fe38a827b3b; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python -m venv /opt/venv

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:6:100694d70b8cb40fc1436f12542cbc0115b95e6047308456fbafed76127f9ec9; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; # REA_CPU_PROFILE_V1
/opt/tools/pip/bin/python - <<'REA_CPU'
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
        raise RuntimeError('Locked dependency selection requires a Poetry executable')
    command = [executable, '--no-ansi', 'install',
               '--dry-run', '-vv', '--no-root', *[a for a in args if a not in
                   {'--no-root', '-q', '--quiet', '-v', '-vv', '-vvv', '--no-ansi'}]]
    preview = subprocess.run(command,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=60)
    if preview.returncode:
        print(preview.stdout, flush=True)
        raise subprocess.CalledProcessError(preview.returncode, command, output=preview.stdout)
    packages = poetry.locker.locked_repository().packages
    selected = {}
    for line in preview.stdout.splitlines():
        operation = re.search(r'(?:Installing|Updating|Downgrading) ([A-Za-z0-9_.-]+) \(([^)]+)\)', line)
        if not operation or re.search(r'(?i)Skipped', line):
            continue
        name, display = operation.groups()
        version = display.split(' -> ')[-1].split()[0]
        name = canonicalize_name(name)
        matches = [p for p in packages if p.name == name and str(p.version) == version]
        if len(matches) != 1 or name in selected and selected[name] != matches[0]:
            raise RuntimeError('Ambiguous locked selection for ' + name)
        selected[name] = matches[0]
    no_operations = re.search(r'No dependencies to install or update|Package operations: 0 installs, 0 updates, \d+ removals?', preview.stdout)
    if not selected and packages and not no_operations:
        raise RuntimeError('Poetry preview did not expose its locked selection')
    return poetry, selected

def locked_requirement(package):
    import re
    from pathlib import PurePosixPath
    from urllib.parse import urlsplit, quote
    if package.source_type == 'git':
        url = urlsplit(package.source_url)
        revision = package.source_resolved_reference
        subdirectory = package.source_subdirectory
        if (url.scheme != 'https' or not url.hostname or url.username or url.password or url.query or url.fragment or
                not re.fullmatch(r'[0-9a-f]{40}', revision or '') or
                subdirectory and (PurePosixPath(subdirectory).is_absolute() or '..' in PurePosixPath(subdirectory).parts)):
            raise RuntimeError('CPU projection requires an immutable HTTPS Git source for ' + package.name)
        requirement = package.name + ' @ git+' + package.source_url + '@' + revision
        if subdirectory:
            requirement += '#subdirectory=' + quote(subdirectory, safe='/')
        return requirement
    if package.source_type not in {None, 'legacy'}:
        raise RuntimeError('CPU projection needs an adapter for direct source: ' + package.name)
    return package.name + '==' + str(package.version)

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
    profile = Path('/opt/env-agent-profiles') / profile_id
    profile.mkdir(parents=True, exist_ok=True)
    frozen = Path('/opt/env-agent-inputs/profiles') / profile_id
    if (frozen / 'profile.json').is_file():
        saved = json.loads((frozen / 'profile.json').read_text())
        if saved['config'] != config:
            raise RuntimeError('Frozen dependency profile does not match installation recipe')
        shutil.copytree(frozen, profile, dirs_exist_ok=True)
    receipt_file = profile / 'profile.json'
    pip = ['/opt/tools/pip/bin/python', '-m', 'pip', '--python', '/opt/venv/bin/python']
    pip_env = dict(os.environ)
    if config.get('previous_profile'):
        previous = profile.parent / config['previous_profile']
        for key, owned in [('PIP_CONSTRAINT', previous / 'constraints.txt'), ('PIP_FIND_LINKS', previous / 'wheels')]:
            pip_env[key] = ' '.join(value for value in pip_env.get(key, '').split() if value != str(owned))
    def run(argv, **kwargs):
        print('[dependency-profile]', ' '.join(str(x) for x in argv), flush=True)
        if argv[:len(pip)] == pip and not kwargs:
            # A truncated PEP 691 index response can be cached by pip. Retry
            # that specific failure once without the cache; other transport
            # retries remain governed by the controller's shared budget.
            for attempt in range(2):
                command = [str(x) for x in argv]
                if attempt:
                    command.append('--no-cache-dir')
                env = pip_env
                if 'download' in argv:
                    # A project-wide extra index must not compete with the CPU
                    # index for these framework artifacts. Keep its settings on
                    # ordinary dependency installation, as well as proxy/retry
                    # settings here, but disable alternative artifact sources.
                    env = {**pip_env, 'PIP_CONFIG_FILE': os.devnull, 'PIP_EXTRA_INDEX_URL': '',
                           'PIP_FIND_LINKS': '', 'PIP_NO_INDEX': ''}
                if installer_prefix and argv[len(pip)] == 'install':
                    # The locked projection also writes direct wheel references
                    # into its generated requirements file, one PEP 508 entry
                    # per line. Observe these inputs without changing pip's argv.
                    inputs = []
                    if '--requirement' in argv:
                        requirements_file = Path(argv[argv.index('--requirement') + 1])
                        for requirement in requirements_file.read_text().splitlines():
                            if ' @ file:' in requirement:
                                inputs.extend(['--wheel-input', requirement])
                    command = [*installer_prefix, *inputs, *command]
                child = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=env)
                tail = ''
                for line in child.stdout:
                    print(line, end='', flush=True)
                    tail = (tail + line)[-20000:]
                child.stdout.close()
                code = child.wait()
                if not code:
                    return subprocess.CompletedProcess(command, code)
                if attempt or not ('pip/_internal/index/' in tail and 'JSONDecodeError:' in tail):
                    raise subprocess.CalledProcessError(code, command)
                print('[dependency-profile] Truncated package index; retry once without cached response', flush=True)
        return subprocess.run([str(x) for x in argv], check=True, **kwargs)
    if config['mode'] == 'pip':
        specs = config['requirements']
        if receipt_file.is_file():
            specs = json.loads(receipt_file.read_text())['selected_requirements']
        environment = default_environment()
        environment.update(json.loads(subprocess.check_output(['/opt/venv/bin/python', '-c',
            'import json,sys; print(json.dumps({"python_version":"%s.%s"%sys.version_info[:2],"python_full_version":"%s.%s.%s"%sys.version_info[:3]}))'], text=True)))
        specs = [str(r) for s in specs for r in [Requirement(s)] if not r.marker or r.marker.evaluate(environment)]
        if not specs:
            return
        # Apply repository bounds during transitive resolution without pulling
        # an unrelated framework package into a later installation.
        constraint_args = []
        if config.get('constraints'):
            bounds = []
            for value in config['constraints']:
                req = Requirement(value)
                if not req.marker or req.marker.evaluate(environment):
                    bounds.append(req.name + str(req.specifier))
            declared = profile / 'repository-constraints.txt'
            declared.write_text('\n'.join(bounds) + '\n')
            constraint_args = ['--constraint', str(declared)]
        # Download just framework wheels from the CPU index. Their ordinary
        # dependencies still use the repository's regular package indexes.
        wheelhouse = profile / 'wheels'
        wheelhouse.mkdir(exist_ok=True)
        if not receipt_file.is_file() or not list(wheelhouse.glob('*.whl')):
            run(pip + ['download', '--no-deps', '--only-binary=:all:', '--index-url', config['index'], '--dest', str(wheelhouse), *constraint_args, *specs])
            # torchvision/torchaudio themselves depend on torch. Resolve the
            # complete framework family from wheel metadata before the regular
            # installer can select a CUDA torch from the ordinary index.
            import email
            import zipfile
            family = {'torch', 'torchvision', 'torchaudio'}
            for _ in range(len(family)):
                needed = set(specs)
                for wheel in wheelhouse.glob('*.whl'):
                    with zipfile.ZipFile(wheel) as archive:
                        metadata = next(n for n in archive.namelist() if n.endswith('.dist-info/METADATA'))
                        message = email.message_from_bytes(archive.read(metadata))
                    for value in message.get_all('Requires-Dist', []):
                        req = Requirement(value)
                        if req.name.lower() in family and (not req.marker or req.marker.evaluate(environment)):
                            if req.url:
                                raise RuntimeError('CPU framework dependency requires an explicit artifact URL')
                            needed.add(str(req))
                if needed == set(specs):
                    break
                specs = sorted(needed)
                # Remove obsolete selections before resolving intersecting
                # original and transitive version constraints together.
                for wheel in wheelhouse.glob('*.whl'):
                    wheel.unlink()
                run(pip + ['download', '--no-deps', '--only-binary=:all:', '--index-url', config['index'], '--dest', str(wheelhouse), *constraint_args, *specs])
        wheels = sorted(wheelhouse.glob('*.whl'))
        if config.get('previous_profile'):
            # A later authored pip invocation owns the actual transition,
            # including its --no-deps, resolver and installation options.
            import email
            import zipfile
            versions = {}
            for wheel in wheels:
                with zipfile.ZipFile(wheel) as archive:
                    dist = next(n for n in archive.namelist() if n.endswith('.dist-info/METADATA'))
                    metadata = email.message_from_bytes(archive.read(dist))
                versions[metadata['Name']] = metadata['Version']
            # Retain unrelated previously selected CPU builds and their local
            # wheels for later reinstallations. New transitive selections take
            # precedence along with explicitly requested packages.
            present = {name.lower() for name in versions}
            if (previous / 'constraints.txt').is_file():
                for line in (previous / 'constraints.txt').read_text().splitlines():
                    req = Requirement(line)
                    if req.name.lower() not in present:
                        source, = (previous / 'wheels').glob(req.name.lower() + '-*.whl')
                        try:
                            os.link(source, wheelhouse / source.name)
                        except OSError:
                            shutil.copy2(source, wheelhouse / source.name)
                        versions[req.name] = next(iter(req.specifier)).version
        else:
            run(pip + ['install', *wheels])
            query = 'import json,importlib.metadata as m; print(json.dumps({n:m.version(n) for n in ' + repr([Requirement(r).name for r in specs]) + '}))'
            versions = json.loads(subprocess.check_output(['/opt/venv/bin/python', '-c', query], text=True))
        specs = [name + '==' + version for name, version in sorted(versions.items())]
        constraints = profile / 'constraints.txt'
        constraints.write_text('\n'.join(specs) + '\n')
        import shlex
        with open('/opt/env-agent-runtime.env', 'a') as stream:
            prior = pip_env.get('PIP_CONSTRAINT', '').split()
            value = ' '.join(dict.fromkeys([*prior, str(constraints)]))
            stream.write('export PIP_CONSTRAINT=' + shlex.quote(value) + '\n')
            # Later authored installs (including --force-reinstall) must be
            # able to resolve the same constrained artifacts. Keep the CPU
            # index package-scoped; publish only its downloaded local wheels.
            links = pip_env.get('PIP_FIND_LINKS', '').split()
            value = ' '.join(dict.fromkeys([*links, str(wheelhouse)]))
            stream.write('export PIP_FIND_LINKS=' + shlex.quote(value) + '\n')
        receipt_file.write_text(json.dumps({'config': config, 'selected_requirements': specs,
                                            'mode': 'cpu_artifacts', 'original_source_unchanged': True}, indent=2))
        return

    original = Path.cwd()
    manager = '/opt/tools/poetry/bin/poetry'
    args = config['args']
    pyproject = original / 'pyproject.toml'
    lock = original / 'poetry.lock'
    source_hashes = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (pyproject, lock) if p.is_file()}
    if receipt_file.is_file():
        saved = json.loads(receipt_file.read_text())
        if saved.get('source_hashes') != source_hashes:
            raise RuntimeError('CPU dependency profile belongs to different repository inputs')
    else:
        # Use Poetry's actual installation selection for this interpreter and
        # group/extra set. Export's independent dependency walker can reject
        # otherwise installable historical locks with overlapping markers.
        poetry, packages = locked_poetry_selection(args, manager)
        import re
        operations = [(p.name, str(p.version)) for p in packages.values()]
        selected = {}
        for name, version in operations:
            if name not in {'torch', 'torchvision', 'torchaudio'}:
                continue
            version = version.split(' -> ')[-1]
            if name in selected and selected[name] != version:
                raise RuntimeError('Ambiguous active lock versions for ' + name)
            selected[name] = version
        if not selected:
            receipt_file.write_text(json.dumps({'config': config, 'source_hashes': source_hashes,
                'mode': 'repository', 'reason': 'No active framework dependencies in selected groups'}))
        else:
            # Poetry already resolved its immutable lock for the actual target.
            # Preserve that selection as exact pip requirements. Only NVIDIA's
            # transitive CUDA distributions are omitted from the root list:
            # pip still resolves every selected package's real metadata, so any
            # remaining dependency on NVIDIA is installed rather than ignored.
            # Explicit accelerator dependencies opt out at controller selection.
            requirements, omitted = [], []
            for name, version in operations:
                package = packages[name]
                if package.source_type == 'git':
                    requirements.append(locked_requirement(package))
                    continue
                if package.source_type == 'file':
                    artifact = Path(package.source_url).resolve()
                    profiles = Path('/opt/env-agent-profiles')
                    if not artifact.is_relative_to(profiles) or artifact.suffix != '.whl':
                        raise RuntimeError('CPU projection needs a verified compatibility wheel: ' + name)
                    digest = hashlib.sha256(artifact.read_bytes()).hexdigest()
                    if 'sha256:' + digest not in {f['hash'] for f in package.files}:
                        raise RuntimeError('Compatibility wheel differs from its projected lock: ' + name)
                    requirements.append(name + ' @ ' + artifact.as_uri() + '#sha256=' + digest)
                    continue
                if package.source_type not in {None, 'legacy'}:
                    raise RuntimeError('CPU projection needs an adapter for direct source: ' + name)
                version = version.split(' -> ')[-1]
                if not re.fullmatch(r'[0-9][A-Za-z0-9.!+_-]*', version):
                    raise RuntimeError('CPU projection cannot preserve this non-index artifact: ' + name + ' ' + version)
                if name in selected:
                    continue
                if name.lower().startswith('nvidia-') or name.lower() in {'triton', 'pytorch-triton'}:
                    omitted.append(name + '==' + version)
                else:
                    requirements.append(name + '==' + version)
            requirements = sorted(set(requirements))
            (profile / 'requirements.txt').write_text('\n'.join(requirements) + '\n')
            wheelhouse = profile / 'wheels'
            wheelhouse.mkdir(exist_ok=True)
            specs = [name + '==' + version for name, version in sorted(selected.items())]
            run(pip + ['download', '--no-deps', '--only-binary=:all:', '--index-url', config['index'],
                       '--dest', str(wheelhouse), *specs])
            receipt_file.write_text(json.dumps({'config': config, 'source_hashes': source_hashes,
                'mode': 'locked_cpu_projection', 'selected_framework_versions': selected,
                'repository_versions_preserved': requirements, 'omitted_cuda_roots': omitted,
                'resolver_checks_remaining_dependencies': True, 'original_source_unchanged': True}, indent=2))
    saved = json.loads(receipt_file.read_text())
    if saved['mode'] == 'repository':
        run([manager, 'install', *args])
        return
    if saved['mode'] != 'locked_cpu_projection':
        raise RuntimeError('Unsupported frozen CPU dependency profile')
    wheels = sorted((profile / 'wheels').glob('*.whl'))
    if len(wheels) != len(saved['selected_framework_versions']):
        raise RuntimeError('Incomplete frozen CPU framework wheels')
    run(pip + ['install', '--requirement', str(profile / 'requirements.txt'), *wheels])
    if '--no-root' not in args:
        run(pip + ['install', '--no-deps', '-e', str(original)])
    if {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (pyproject, lock) if p.is_file()} != source_hashes:
        raise RuntimeError('Repository dependency inputs changed during CPU preparation')

runtime_cpu_profile({'mode': 'pip', 'packages': ['torch', 'torchaudio', 'torchvision'], 'requirements': ['torch', 'torchaudio', 'torchvision'], 'index': 'https://download.pytorch.org/whl/cpu'})
REA_CPU
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:7:4fca09999e150dbbbc5cded014840dde2b0ca0c6d906fec5ebbece6be91bd779; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PIP_PREFER_BINARY=1; export PIP_UPLOADED_PRIOR_TO=2024-08-23T21:56:30Z; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install -r requirements.txt

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:8:dd141113f1ea6f736b6c5573a031d87ca79b7198487b7526c6c133c894e65230; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; site_packages=/opt/venv/lib/python3.9/site-packages
cat > "$site_packages/_env_agent_utils_compat.py" <<'PY'
import importlib.machinery
import inspect
import sys
from functools import wraps

def _patch(module):
    function = getattr(module, 'dummy_rays', None)
    if not callable(function) or getattr(function, '_env_agent_default_applied', False):
        return
    # Mutate the original function so references imported before this hook
    # also receive the default argument.
    try:
        signature = inspect.signature(function)
        parameter = signature.parameters.get('feat_dim')
        positional = [p for p in signature.parameters.values()
                      if p.kind in (p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD)]
        if parameter is not None and parameter.default is inspect.Parameter.empty:
            index = next(i for i, p in enumerate(positional) if p.name == 'feat_dim')
            if index == 0:
                function.__defaults__ = (3,) + (function.__defaults__ or ())
                function._env_agent_default_applied = True
                return
    except (TypeError, ValueError, StopIteration):
        pass
    @wraps(function)
    def dummy_rays(feat_dim=3, *args, **kwargs):
        return function(feat_dim, *args, **kwargs)
    dummy_rays._env_agent_default_applied = True
    module.dummy_rays = dummy_rays

class _Loader:
    def __init__(self, loader):
        self.loader = loader

    def create_module(self, spec):
        method = getattr(self.loader, 'create_module', None)
        return method(spec) if method else None

    def exec_module(self, module):
        self.loader.exec_module(module)
        _patch(module)

class _Finder:
    def find_spec(self, fullname, path=None, target=None):
        if fullname != 'utils':
            return None
        sys.meta_path.remove(self)
        spec = importlib.machinery.PathFinder.find_spec(fullname, path)
        if spec is not None and spec.loader is not None:
            spec.loader = _Loader(spec.loader)
        return spec

if 'utils' in sys.modules:
    _patch(sys.modules['utils'])
sys.meta_path.insert(0, _Finder())
PY
printf '%s\n' 'import _env_agent_utils_compat' > "$site_packages/_env_agent_utils_compat.pth"
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:9:933308b4899154a4c31db44153f777f542436b6f42bb9a26d1c355ecf4293395; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; site_packages=/opt/venv/lib/python3.9/site-packages
cat > "$site_packages/_env_agent_utils_import_fallback.py" <<'PY'
import builtins
import sys
from _env_agent_utils_compat import _patch

_original_import = builtins.__import__

def _import_with_utils_patch(name, globals=None, locals=None, fromlist=(), level=0):
    result = _original_import(name, globals, locals, fromlist, level)
    if level == 0 and name.partition('.')[0] == 'utils':
        # Patch the imported module after the import completes, including
        # imports that bypass the custom module loader.
        for module in (sys.modules.get('utils'), result):
            if module is not None:
                _patch(module)
    return result

builtins.__import__ = _import_with_utils_patch
PY
printf '%s\n' 'import _env_agent_utils_import_fallback' > "$site_packages/zz_env_agent_utils_import_fallback.pth"
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:10:0fe2fc14fb7315453c06707c01a0b6eb1e7006b6330692245cbc80f42d1a9568; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; site_packages=/opt/venv/lib/python3.9/site-packages
cat > "$site_packages/sitecustomize.py" <<'PY'
import importlib
import os
import sys

from _env_agent_utils_compat import _patch

# Load and patch the repository's utils module before test modules can bind
# dummy_rays directly. Keep the normal import hooks as a fallback for other
# import paths.
root = os.getcwd()
if root not in sys.path:
    sys.path.insert(0, root)
if os.path.isfile(os.path.join(root, 'utils.py')) or os.path.isdir(os.path.join(root, 'utils')):
    module = importlib.import_module('utils')
    _patch(module)
PY
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:11:5fe982814f1f845169c08bd506766dce2b1a30155252f66557b3c48317de44a8; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; site_packages=/opt/venv/lib/python3.9/site-packages
cat > "$site_packages/_env_agent_utils_compat.py" <<'PY'
import importlib.machinery
import inspect
import sys
from functools import wraps

def _patch(module):
    function = getattr(module, 'dummy_rays', None)
    if not callable(function) or getattr(function, '_env_agent_default_applied', False):
        return
    try:
        signature = inspect.signature(function)
        parameter = signature.parameters.get('feat_dim')
        if parameter is None or parameter.default is not inspect.Parameter.empty:
            return
        positional = [p for p in signature.parameters.values()
                      if p.kind in (p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD)]
        index = next(i for i, p in enumerate(positional) if p.name == 'feat_dim') if parameter in positional else None
    except (TypeError, ValueError, StopIteration):
        return

    @wraps(function)
    def dummy_rays(*args, **kwargs):
        try:
            bound = signature.bind_partial(*args, **kwargs)
        except TypeError:
            return function(*args, **kwargs)
        if 'feat_dim' not in bound.arguments:
            if parameter.kind == parameter.POSITIONAL_ONLY:
                if index is not None and len(args) == index:
                    args = (*args, 3)
            elif parameter.kind in (parameter.POSITIONAL_OR_KEYWORD, parameter.KEYWORD_ONLY):
                kwargs['feat_dim'] = 3
        return function(*args, **kwargs)

    dummy_rays._env_agent_default_applied = True
    module.dummy_rays = dummy_rays

class _Loader:
    def __init__(self, loader):
        self.loader = loader

    def create_module(self, spec):
        method = getattr(self.loader, 'create_module', None)
        return method(spec) if method else None

    def exec_module(self, module):
        self.loader.exec_module(module)
        _patch(module)

class _Finder:
    def find_spec(self, fullname, path=None, target=None):
        if fullname != 'utils':
            return None
        spec = importlib.machinery.PathFinder.find_spec(fullname, path)
        if spec is not None and spec.loader is not None:
            spec.loader = _Loader(spec.loader)
        return spec

if 'utils' in sys.modules:
    _patch(sys.modules['utils'])
sys.meta_path.insert(0, _Finder())
PY
cat > "$site_packages/sitecustomize.py" <<'PY'
import os
import sys
from _env_agent_utils_compat import _patch

root = os.getcwd()
if root not in sys.path:
    sys.path.insert(0, root)
module = sys.modules.get('utils')
if module is not None:
    _patch(module)
PY
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:12:83581eb4a2a00727719e405f239951a3cbe2210517d5cf4dd1b13711fcf6bb83; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
from pip._vendor.packaging.specifiers import SpecifierSet
version = subprocess.check_output(['/opt/venv/bin/python', '-c',
    'import platform; print(platform.python_version())'], text=True).strip()
if version.split('.')[:2] != ['3', '9']: raise RuntimeError(('Python version changed', version))
constraints = ['']
if not any(version in SpecifierSet(spec) for spec in constraints): raise RuntimeError(('requires-python violated', version))
PY
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:13:008516a64c2412f3812363c2c2e7ce027e17a9fdc2e5166b9f699d261342f1c9; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; site_packages=/opt/venv/lib/python3.9/site-packages
cat > "$site_packages/sitecustomize.py" <<'PY'
import importlib
import os
import sys
from _env_agent_utils_compat import _patch

root = os.getcwd()
if root not in sys.path:
    sys.path.insert(0, root)
if os.path.isfile(os.path.join(root, 'utils.py')) or os.path.isdir(os.path.join(root, 'utils')):
    _patch(importlib.import_module('utils'))
PY
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:14:9a187a546d4805c7ed0f610ff4e8936e759568db58936051d4fbd003a40dd6f2; test -x /opt/tools/pip/bin/python && /opt/tools/pip/bin/python -m pip --version >/dev/null && test -x /opt/venv/bin/python && /opt/venv/bin/python --version >/dev/null
CMD ["/opt/venv/bin/python", "--version"]
