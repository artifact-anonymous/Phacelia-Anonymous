# syntax=docker/dockerfile:1
FROM python:3.12-slim-bookworm@sha256:935c3c5b12357a7e10caa9c1e6ca5692344d97cf229832ef584be2cec9fc03df AS rea-ci-base
USER 0:0
LABEL org.opencontainers.image.revision="f2e17887c9f1ec32968fda21fbdcc049164ee70c"
WORKDIR /workspace
COPY source/ /workspace/
COPY inputs/ /opt/env-agent-inputs/
SHELL ["/bin/bash", "-euo", "pipefail", "-c"]

ENV PATH="/opt/venv/bin:/opt/env-agent-tools/bin:/usr/local/bin:/usr/local/sbin:/usr/sbin:/usr/bin:/sbin:/bin" \
    SHELL="/bin/bash" \
    VIRTUAL_ENV="/opt/venv"


FROM rea-ci-base AS rea-ci-step-0
RUN printf '%s\n' REPO_ENV_AGENT_STEP:0:899a56330ed4b47c3a56297c6aa7fe512aef09470c030b71611291b2f1ec0f8b; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && cp -a /opt/env-agent-inputs/wheels/. /opt/env-agent-wheels/ # frozen-wheel-recipe:83c3aad04ab02e98e08504feeffe4db63a54c88170fbc08c9751a2f778d70ceb

FROM rea-ci-step-0 AS rea-ci-step-1
RUN printf '%s\n' REPO_ENV_AGENT_STEP:1:2a68b7d77d02f6a8c47a8760783990f4f1747e05100b03b2070542eea892f279; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends git && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends git) || (sleep 2 && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends git))

FROM rea-ci-step-1 AS rea-ci-step-2
RUN printf '%s\n' REPO_ENV_AGENT_STEP:2:ce1799a101e1d0ab0073c5e77d485eea486eb63ba65327506caea885434cacf8; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends build-essential patch pkg-config && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends build-essential patch pkg-config) || (sleep 2 && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends build-essential patch pkg-config))

FROM rea-ci-step-2 AS rea-ci-step-3
RUN printf '%s\n' REPO_ENV_AGENT_STEP:3:2c616a68be81cf84899b6961a8923c320c8765412a0f852a3c623756a56fc70e; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pip && /opt/tools/pip/bin/python -m pip install --no-input pip==25.1.1 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pip/bin/pip /opt/env-agent-tools/bin/pip

FROM rea-ci-step-3 AS rea-ci-step-4
RUN printf '%s\n' REPO_ENV_AGENT_STEP:4:ab16f35e35d09db788bbd10d9d84f94fa88b402b51e182244ea47fe38a827b3b; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python -m venv /opt/venv

FROM rea-ci-step-4 AS rea-ci-step-5
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:5:286c53e7b3418d0aeae906c03705b1f1069736346e5352ffcc9850c8fbe15062; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; # REA_CPU_PROFILE_V1
/opt/tools/pip/bin/python - <<'REA_CPU'
def locked_poetry_selection(args):
    import os
    import re
    import subprocess
    from pathlib import Path
    from poetry.factory import Factory
    from packaging.utils import canonicalize_name

    poetry = Factory().create_poetry(Path.cwd())
    if not poetry.locker.is_locked():
        return poetry, None  # A preview without a lock would resolve new versions.
    command = [os.environ['REA_PREFLIGHT_POETRY_EXECUTABLE'], '--no-ansi', 'install',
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

def runtime_cpu_profile(config):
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
                env = None
                if 'download' in argv:
                    # A project-wide extra index must not compete with the CPU
                    # index for these framework artifacts. Keep its settings on
                    # ordinary dependency installation, as well as proxy/retry
                    # settings here, but disable alternative artifact sources.
                    env = {**os.environ, 'PIP_CONFIG_FILE': os.devnull, 'PIP_EXTRA_INDEX_URL': '',
                           'PIP_FIND_LINKS': '', 'PIP_NO_INDEX': ''}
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
        # Download just framework wheels from the CPU index. Their ordinary
        # dependencies still use the repository's regular package indexes.
        wheelhouse = profile / 'wheels'
        wheelhouse.mkdir(exist_ok=True)
        if not receipt_file.is_file() or not list(wheelhouse.glob('*.whl')):
            run(pip + ['download', '--no-deps', '--only-binary=:all:', '--index-url', config['index'], '--dest', str(wheelhouse), *specs])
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
                run(pip + ['download', '--no-deps', '--only-binary=:all:', '--index-url', config['index'], '--dest', str(wheelhouse), *specs])
        wheels = sorted(wheelhouse.glob('*.whl'))
        run(pip + ['install', *wheels])
        query = 'import json,importlib.metadata as m; print(json.dumps({n:m.version(n) for n in ' + repr([Requirement(r).name for r in specs]) + '}))'
        versions = json.loads(subprocess.check_output(['/opt/venv/bin/python', '-c', query], text=True))
        specs = [name + '==' + version for name, version in sorted(versions.items())]
        constraints = profile / 'constraints.txt'
        constraints.write_text('\n'.join(specs) + '\n')
        import shlex
        with open('/opt/env-agent-runtime.env', 'a') as stream:
            prior = os.environ.get('PIP_CONSTRAINT', '').split()
            value = ' '.join(dict.fromkeys([*prior, str(constraints)]))
            stream.write('export PIP_CONSTRAINT=' + shlex.quote(value) + '\n')
            # Later authored installs (including --force-reinstall) must be
            # able to resolve the same constrained artifacts. Keep the CPU
            # index package-scoped; publish only its downloaded local wheels.
            links = os.environ.get('PIP_FIND_LINKS', '').split()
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
        poetry, packages = locked_poetry_selection(args)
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

runtime_cpu_profile({'mode': 'pip', 'packages': ['torch', 'torchvision'], 'requirements': ['torch==2.3.1', 'torch>=1.13', 'torchvision==0.18.1', 'torchvision>=0.14'], 'index': 'https://download.pytorch.org/whl/cpu'})
REA_CPU
REPO_ENV_STEP

FROM rea-ci-step-5 AS rea-ci-step-6
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:6:a16c3aa5899e9ccc2b7e5296c480e0ccffde6c07773747b4c20115a3ed6c79a1; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export GITHUB_ACTIONS=true; export MPLBACKEND=Agg; /usr/local/bin/python -c 'import json,os,sys
p=json.loads(sys.argv[1])
os.execv('"'"'/bin/bash'"'"', ['"'"'/bin/bash'"'"','"'"'--noprofile'"'"','"'"'--norc'"'"','"'"'-euo'"'"','"'"'pipefail'"'"','"'"'-c'"'"',p['"'"'script'"'"']])' '{"command": "pip install -r requirements/required.txt -r requirements/tests.txt\npip cache purge\n", "python": "/opt/venv/bin/python", "version": "3.12", "script": "/opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install -r requirements/required.txt -r requirements/tests.txt\npip cache purge\n"}'
REPO_ENV_STEP

FROM rea-ci-step-6 AS rea-ci-step-7
RUN printf '%s\n' REPO_ENV_AGENT_STEP:7:42883716eaa6193f8fe897c1b7625d2d2da91eda6c10b7734a09cb24ce99c662; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install -r requirements/tests.txt -e '.[tests]'

FROM rea-ci-step-7 AS rea-ci-step-8
RUN printf '%s\n' REPO_ENV_AGENT_STEP:8:cfd4ac3e22a06d87722ea885a97782d52d54ecd73c9f9947ee0358b3326d8513; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install --no-deps --force-reinstall 'Rtree==1.4.1' --constraint /opt/env-agent-inputs/constraints-5e9e782492abe769.txt

FROM rea-ci-step-8 AS rea-ci-step-9
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:9:7c2f95037dca460a067772d596b47c4f92ede9f5365032c5674c8bea9a384db4; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
from pip._vendor.packaging.specifiers import SpecifierSet
version = subprocess.check_output(['/opt/venv/bin/python', '-c',
    'import platform; print(platform.python_version())'], text=True).strip()
if version.split('.')[:2] != ['3', '12']: raise RuntimeError(('Python version changed', version))
constraints = ['>=3.10']
if not any(version in SpecifierSet(spec) for spec in constraints): raise RuntimeError(('requires-python violated', version))
PY
REPO_ENV_STEP

FROM rea-ci-step-9 AS rea-ci-step-10
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:10:0eb9510050806740897886ada8086f3f24a8faef33c4c2cba16705fbb6642fb7; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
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

FROM rea-ci-step-10 AS rea-ci-step-11
RUN printf '%s\n' REPO_ENV_AGENT_STEP:11:bdc43c275b670fb5aaf7d38d779dc87ea04ddf8e6d7fc42872030d5710b0715b; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && cp -a /opt/env-agent-inputs/wheels/. /opt/env-agent-wheels/ # frozen-wheel-recipe:4e431987d10b5e74baab0913da4ec3ab49283709aa8a75018e91c7c3161195da

FROM rea-ci-step-11 AS rea-ci-step-12
RUN printf '%s\n' REPO_ENV_AGENT_STEP:12:ec9035bf846827a3d9452d5d4ae07a239e641659e4b2a9c4ee92c4325fabefa4; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PIP_CONSTRAINT=''; export PIP_EDITABLE=''; export PIP_REQUIREMENT=''; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install --no-input --no-deps aenum===3.1.17 affine===3.0.1 aiohappyeyeballs===2.7.1 aiohttp===3.14.5 aiosignal===1.4.0 antlr4-python3-runtime===4.9.3 anyio===4.16.0 asttokens===3.0.2 attrs===26.1.0 bitsandbytes===0.41.0 certifi===2026.10.23 charset-normalizer===3.5.2 click===8.5.1 click-plugins===1.1.1.2 cligj===0.7.2 comm===0.2.3 contourpy===1.3.3 coverage===7.17.3 cycler===0.12.1 debugpy===1.8.22 docstring-parser===0.18.0 efficientnet-pytorch===0.7.1 einops===0.8.0 executing===2.3.0 fastjsonschema===2.22.3 filelock===4.2.11 fiona===1.9.6 fonttools===4.68.0 frozenlist===1.8.0 fsspec===2024.12.0 h11===0.16.0 hf-xet===1.8.0 httpcore2===2.16.2 httpx2===2.16.2 huggingface-hub===2.4.0 hydra-core===1.3.8 idna===3.20 iniconfig===2.3.1 ipykernel===7.4.0 ipython===9.18.1 ipython-pygments-lexers===1.1.1 jedi===0.20.1 jinja2===3.1.6 jsonargparse===4.53.0 jsonschema===4.26.0 jsonschema-specifications===2025.9.1 jupyter-client===8.10.0 jupyter-core===5.9.1 kiwisolver===1.5.1 kornia===0.7.2 kornia-rs===0.2.0 lightly===1.5.7 lightly-utils===0.0.2 lightning===2.2.5 lightning-utilities===0.15.3 markdown-it-py===4.3.0 markupsafe===3.0.4 matplotlib===3.9.0 matplotlib-inline===0.2.2 mdurl===0.1.2 mpmath===1.3.0 multidict===7.2.1 munch===4.0.0 nbclient===0.6.8 nbformat===5.11.1 nbmake===1.5.4 nest-asyncio===1.6.0 nest-asyncio2===1.7.4 networkx===3.7 numpy===1.26.4 omegaconf===2.3.1 packaging===24.2 pandas===2.2.2 parso===0.8.7 pexpect===4.9.0 pillow===10.3.0 pip===25.0.1 platformdirs===4.14.5 pluggy===1.7.0 pretrainedmodels===0.7.4 prompt-toolkit===3.0.53 propcache===0.5.4 protobuf===7.36.2 psutil===7.2.2 ptyprocess===0.7.0 pure-eval===0.2.4 pydantic===1.10.27 pygments===2.21.0 pyparsing===3.3.3 pyproj===3.6.1 pytest===8.2.2 pytest-cov===5.0.0 python-dateutil===4.0.0 pytorch-lightning===2.6.6 pytz===2026.6 pyyaml===6.0.3 pyzmq===27.3.0 rasterio===1.3.10 referencing===0.37.0 requests===2.34.2 rich===13.9.4 rpds-py===2026.9.1 rtree===1.4.1 safetensors===0.8.0 segmentation-models-pytorch===0.3.3 setuptools===70.1.0 shapely===2.0.4 six===1.17.0 snuggs===1.4.7 stack-data===0.6.3 sympy===1.14.0 tensorboardx===2.6.5 timm===0.9.2 torchmetrics===1.4.0.post0 tornado===6.6.1 tqdm===4.70.1 traitlets===5.16.1 truststore===0.10.5 typeshed-client===2.15.0 typing-extensions===4.16.0 tzdata===2026.6 urllib3===2.8.0 wcwidth===0.9.4 yarl===1.25.1 && /opt/tools/pip/bin/python -m pip --python /opt/tools/pip/bin/python install --no-input --no-deps pip===25.1.1

FROM rea-ci-step-12 AS rea-ci-step-13
RUN printf '%s\n' REPO_ENV_AGENT_STEP:13:9a187a546d4805c7ed0f610ff4e8936e759568db58936051d4fbd003a40dd6f2; test -x /opt/tools/pip/bin/python && /opt/tools/pip/bin/python -m pip --version >/dev/null && test -x /opt/venv/bin/python && /opt/venv/bin/python --version >/dev/null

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

FROM rea-ci-step-13
COPY --from=rea-ci-audit-13 /opt/rea-ci-result.json /opt/env-agent-ci-artifacts.json
CMD ["/opt/venv/bin/python", "--version"]
