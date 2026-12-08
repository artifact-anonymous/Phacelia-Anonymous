# syntax=docker/dockerfile:1
FROM python:3.10-slim-bookworm@sha256:5be5aaecb962a41567bc8041f1e9e3432cb085b037fe057f9a562630b2e4b370
LABEL org.opencontainers.image.revision="8afb0ff99655d34176fa7dc52ec488e3773103d3"
WORKDIR /workspace
COPY source/ /workspace/
COPY inputs/ /opt/env-agent-inputs/
SHELL ["/bin/bash", "-euo", "pipefail", "-c"]

ENV PATH="/opt/venv/bin:/opt/env-agent-tools/bin:/usr/local/bin:/usr/local/sbin:/usr/sbin:/usr/bin:/sbin:/bin" \
    SHELL="/bin/bash" \
    VIRTUAL_ENV="/opt/venv"

RUN printf '%s\n' REPO_ENV_AGENT_STEP:0:bd28161506345d5db4fdb0e20031c4cd5fc2b5c049e78daf7e619e47c2bcb8dc; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels

RUN printf '%s\n' REPO_ENV_AGENT_STEP:1:2a68b7d77d02f6a8c47a8760783990f4f1747e05100b03b2070542eea892f279; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends git && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends git) || (sleep 2 && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends git))

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:2:0902fb1e9e9a9ea795bbb474446675f2c64a07244daf5129124c464150f102e8; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import hashlib, json, os, shutil, subprocess, sys
requirements = {'requires_history': True, 'requires_tags': True, 'tags_complete': True, 'tag_refs_sha256': 'bdc6ea04866790d9a1c11e5eeeac328d9ba712045b3a6d5645cd2cd571278979', 'commit': '8afb0ff99655d34176fa7dc52ec488e3773103d3'}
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

RUN printf '%s\n' REPO_ENV_AGENT_STEP:3:ce1799a101e1d0ab0073c5e77d485eea486eb63ba65327506caea885434cacf8; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends build-essential patch pkg-config && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends build-essential patch pkg-config) || (sleep 2 && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends build-essential patch pkg-config))

RUN printf '%s\n' REPO_ENV_AGENT_STEP:4:2c616a68be81cf84899b6961a8923c320c8765412a0f852a3c623756a56fc70e; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pip && /opt/tools/pip/bin/python -m pip install --no-input pip==25.1.1 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pip/bin/pip /opt/env-agent-tools/bin/pip

RUN printf '%s\n' REPO_ENV_AGENT_STEP:5:ab16f35e35d09db788bbd10d9d84f94fa88b402b51e182244ea47fe38a827b3b; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python -m venv /opt/venv

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:6:eea3b4d247d14671cb28e9ad2749754430ecbc63ef95f0ae49b67ec58c31c9f4; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; # REA_CPU_PROFILE_V1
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

runtime_cpu_profile({'mode': 'pip', 'packages': ['torch'], 'requirements': ['torch<3,>=1.13.1'], 'index': 'https://download.pytorch.org/whl/cpu'})
REA_CPU
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:7:c60ce4d4844c5d6f24f1432d96eea912d6072d126398b7d2de0b415c2b28eb33; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export COVERAGE_INDIVIDUAL_THRESH=45; export COVERAGE_OVERALL_THRESH=70; export GITHUB_ACTIONS=true; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install tox-uv

RUN printf '%s\n' REPO_ENV_AGENT_STEP:8:e7b480f11d8ae5feb342ad24deeb38626c5fe30100b55606ccdbd1b1bdc04701; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install -e '.[dev,test]'

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:9:291707c5a05e4b54ce4449265ec7407dd0de5b34c37677573391ef7bb59a0ea2; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
from pip._vendor.packaging.specifiers import SpecifierSet
version = subprocess.check_output(['/opt/venv/bin/python', '-c',
    'import platform; print(platform.python_version())'], text=True).strip()
if version.split('.')[:2] != ['3', '10']: raise RuntimeError(('Python version changed', version))
constraints = ['<3.13,>=3.10']
if not any(version in SpecifierSet(spec) for spec in constraints): raise RuntimeError(('requires-python violated', version))
PY
REPO_ENV_STEP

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

RUN printf '%s\n' REPO_ENV_AGENT_STEP:11:5dd6173cc12244566db8a1e0c99fbeb68ab04fc97bf0219c6f04ab38d92aeff3; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export COVERAGE_INDIVIDUAL_THRESH=45; export COVERAGE_OVERALL_THRESH=70; export GITHUB_ACTIONS=true; command -v tox >/dev/null 2>&1 || ( /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install --no-input tox==4.25.0 )

RUN printf '%s\n' REPO_ENV_AGENT_STEP:12:6328eb7366db2de80dd7ce7776bfb1afe6d75c384107871c18606933df977662; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && /opt/tools/pip/bin/python -m pip wheel --wheel-dir /opt/env-agent-wheels 'setuptools>=45' && /opt/tools/pip/bin/python -m pip wheel --wheel-dir /opt/env-agent-wheels 'setuptools_scm[toml]>=6.2'

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:13:b7ed86d99cd4fb94c5fab2705748570bce8e08d7afc51d4b623c7fe2a5109826; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export COVERAGE_INDIVIDUAL_THRESH=45; export COVERAGE_OVERALL_THRESH=70; export GITHUB_ACTIONS=true; /usr/local/bin/python - <<'REA_TOX_PREPARE'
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
        for path in paths:
            if path.stat().st_size > 256_000:
                raise ValueError('oversized tox preparation receipt')
            record = json.loads(path.read_text())
            environments = record.get('environments')
            if (record.get('schema_version') != 1 or not isinstance(environments, list)
                    or not 1 <= len(environments) <= 1024):
                raise ValueError('invalid tox preparation receipt')
            for item in environments:
                if (not isinstance(item, dict) or not isinstance(item.get('name'), str)
                        or type(item.get('prepared')) is not bool or type(item.get('failed')) is not bool):
                    raise ValueError('invalid tox environment completion')
            values.extend(environments)
        if any(item['failed'] for item in values) or not any(item['prepared'] for item in values):
            raise ValueError('tox did not prepare a nonempty set of environments successfully')
    except (OSError, ValueError, TypeError, AttributeError) as exc:
        print('[repo-env-prepare] Unverified tox preparation: ' + str(exc), flush=True)
        return 86
    print('[repo-env-prepare] Verified tox environment preparation: ' +
          ', '.join(sorted({item['name'] for item in values if item['prepared']})), flush=True)
    return 0

import os, pathlib, subprocess, tempfile
with tempfile.TemporaryDirectory(prefix="rea-tox-prepare-") as folder:
    pathlib.Path(folder, "sitecustomize.py").write_text('import importlib.machinery, importlib.util, os, sys\npaths = [p for p in sys.path if os.path.realpath(p) != os.path.realpath(os.path.dirname(__file__))]\nspec = importlib.machinery.PathFinder.find_spec("sitecustomize", paths)\nif spec is not None:\n    spec.loader.exec_module(importlib.util.module_from_spec(spec))\ndef retain_local_archive(path, store=\'/opt/env-agent-local-archives\', workspace=\'/workspace\'):\n    """Copy a local archive into a bounded, content-addressed store atomically."""\n    import fcntl\n    import hashlib\n    import os\n    from pathlib import Path\n    import stat\n    import time\n    import uuid\n\n    path, workspace, store = Path(path), Path(workspace), Path(store)\n    if not path.is_absolute() or not str(path).endswith((\'.tar.gz\', \'.zip\', \'.whl\')):\n        return None\n    try:\n        relative = path.relative_to(workspace)\n    except ValueError:\n        return None\n    if \'..\' in relative.parts or not relative.parts:\n        raise ValueError(\'Local archive path escaped workspace\')\n    flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK\n\n    def directory(path, create=False):\n        if not path.is_absolute() or \'..\' in path.parts:\n            raise ValueError(\'Archive store requires an absolute, confined path\')\n        fd = os.open(\'/\', flags | os.O_DIRECTORY)\n        try:\n            for part in path.parts[1:]:\n                if create:\n                    try:\n                        os.mkdir(part, 0o755, dir_fd=fd)\n                    except FileExistsError:\n                        pass\n                child = os.open(part, flags | os.O_DIRECTORY, dir_fd=fd)\n                os.close(fd)\n                fd = child\n            return fd\n        except BaseException:\n            os.close(fd)\n            raise\n\n    source_dir = directory(path.parent)\n    try:\n        source_fd = os.open(path.name, flags, dir_fd=source_dir)\n    finally:\n        os.close(source_dir)\n    with os.fdopen(source_fd, \'rb\') as source:\n        before = os.fstat(source.fileno())\n        if not stat.S_ISREG(before.st_mode) or before.st_size > 128 * 1024 * 1024:\n            raise ValueError(\'Local archive must be a regular file of at most 128 MiB\')\n        root_fd = directory(store, create=True)\n        lock_fd, temp_name = None, None\n        try:\n            # Create once, then open the existing lock without O_CREAT. Some\n            # filesystems return ENOENT for simultaneous non-exclusive creates.\n            lock_flags = os.O_WRONLY | os.O_NOFOLLOW | os.O_NONBLOCK\n            try:\n                lock_fd = os.open(\'.lock\', lock_flags | os.O_CREAT | os.O_EXCL, 0o600, dir_fd=root_fd)\n            except FileExistsError:\n                lock_fd = os.open(\'.lock\', lock_flags, dir_fd=root_fd)\n            if not stat.S_ISREG(os.fstat(lock_fd).st_mode):\n                raise ValueError(\'Invalid archive store lock\')\n            deadline = time.monotonic() + 5\n            while True:\n                try:\n                    fcntl.flock(lock_fd, fcntl.LOCK_EX | fcntl.LOCK_NB)\n                    break\n                except BlockingIOError:\n                    if time.monotonic() >= deadline:\n                        raise ValueError(\'Local archive store lock timed out\')\n                    time.sleep(0.02)\n            temporary = \'.capture-\' + uuid.uuid4().hex\n            target_fd = os.open(temporary, os.O_CREAT | os.O_EXCL | os.O_WRONLY | os.O_NOFOLLOW,\n                                0o644, dir_fd=root_fd)\n            temp_name = temporary  # Only remove files created by this invocation.\n            checksum, size = hashlib.sha256(), 0\n            with os.fdopen(target_fd, \'wb\') as target:\n                for block in iter(lambda: source.read(1024 * 1024), b\'\'):\n                    size += len(block)\n                    if size > 128 * 1024 * 1024:\n                        raise ValueError(\'Local archive exceeded 128 MiB during capture\')\n                    checksum.update(block)\n                    target.write(block)\n            after = os.fstat(source.fileno())\n            identity = lambda s: (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns)\n            if identity(before) != identity(after) or size != before.st_size:\n                raise ValueError(\'Local archive changed during capture\')\n            digest = checksum.hexdigest()\n            entries = os.listdir(root_fd)\n            retained_bytes, retained_count = 0, 0\n            for name in entries:\n                if name.startswith(\'.\'):\n                    continue\n                stored_fd = os.open(name, flags | os.O_DIRECTORY, dir_fd=root_fd)\n                try:\n                    for filename in os.listdir(stored_fd):\n                        info = os.stat(filename, dir_fd=stored_fd, follow_symlinks=False)\n                        if not stat.S_ISREG(info.st_mode):\n                            raise ValueError(\'Invalid object in local archive store\')\n                        retained_bytes += info.st_size\n                        retained_count += 1\n                finally:\n                    os.close(stored_fd)\n            # Account filenames too: equal bytes under new names cannot bypass limits.\n            existing_asset = False\n            if digest in entries:\n                stored_fd = os.open(digest, flags | os.O_DIRECTORY, dir_fd=root_fd)\n                try:\n                    existing_asset = path.name in os.listdir(stored_fd)\n                finally:\n                    os.close(stored_fd)\n            if not existing_asset and (retained_count >= 256 or retained_bytes + size > 512 * 1024 * 1024):\n                raise ValueError(\'Local archive store exceeds 256 files or 512 MiB\')\n            if digest not in entries:\n                # Bound disk use across intermediate builds as well as final inputs.\n                if len([name for name in entries if not name.startswith(\'.\')]) >= 128:\n                    raise ValueError(\'Local archive store exceeds 128 content identities\')\n                os.mkdir(digest, 0o755, dir_fd=root_fd)\n            content_fd = os.open(digest, flags | os.O_DIRECTORY, dir_fd=root_fd)\n            try:\n                # link is atomic and never replaces an existing asset or follows a link.\n                try:\n                    os.link(temp_name, path.name, src_dir_fd=root_fd, dst_dir_fd=content_fd)\n                except FileExistsError:\n                    existing_fd = os.open(path.name, flags, dir_fd=content_fd)\n                    with os.fdopen(existing_fd, \'rb\') as existing:\n                        info = os.fstat(existing.fileno())\n                        if not stat.S_ISREG(info.st_mode) or info.st_size != size:\n                            raise ValueError(\'Retained local archive is corrupt\')\n                        observed = hashlib.sha256()\n                        for block in iter(lambda: existing.read(1024 * 1024), b\'\'):\n                            observed.update(block)\n                        if observed.hexdigest() != digest:\n                            raise ValueError(\'Retained local archive is corrupt\')\n            finally:\n                os.close(content_fd)\n            return {\'sha256\': digest, \'path\': str(path), \'bytes\': size,\n                    \'retained\': str(store / digest / path.name)}\n        finally:\n            if temp_name is not None:\n                os.unlink(temp_name, dir_fd=root_fd)\n            if lock_fd is not None:\n                os.close(lock_fd)\n            os.close(root_fd)\n\ndef local_archive_installation_receipt(metadata, *, capture=None, interpreter=None,\n                                       store=\'/opt/env-agent-local-archives\'):\n    """Bind a successful native install to bytes observed before AND after it.\n\n    The sidecar never edits installer metadata. Readers authenticate it against\n    the current METADATA, RECORD and direct_url files; stale installs cannot\n    borrow another environment\'s receipt. This function is also embedded in\n    native preparation launchers, including Python 3.7 launchers.\n    """\n    import hashlib\n    import json\n    import os\n    from pathlib import Path\n    import re\n    import stat\n    import uuid\n    from email.parser import BytesParser\n    from urllib.parse import unquote, urlsplit\n\n    metadata = Path(metadata).resolve()\n    match = re.fullmatch(r\'(.+)/lib/python[^/]+/site-packages/[^/]+\\.dist-info\', str(metadata))\n    if not match:\n        return None\n    owner = match[1] + \'/bin/python\'\n    if interpreter is not None and str(Path(interpreter).parent / \'python\') != owner:\n        raise ValueError(\'Archive installation interpreter mismatch\')\n\n    def read(path, limit):\n        with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), \'rb\') as stream:\n            info = os.fstat(stream.fileno())\n            if not stat.S_ISREG(info.st_mode) or info.st_size > limit:\n                raise ValueError(\'Invalid archive installation evidence file\')\n            data = stream.read(limit + 1)\n            after = os.fstat(stream.fileno())\n            if len(data) > limit or (info.st_size, info.st_mtime_ns, info.st_ctime_ns) != (\n                    after.st_size, after.st_mtime_ns, after.st_ctime_ns):\n                raise ValueError(\'Archive installation evidence changed during observation\')\n            return data, {\'sha256\': hashlib.sha256(data).hexdigest(),\n                          \'bytes\': len(data), \'mtime_ns\': info.st_mtime_ns}\n\n    store = Path(store)\n    receipts = store / \'.installations\'\n    key = hashlib.sha256(str(metadata).encode()).hexdigest() + \'.json\'\n    target = receipts / key\n    if capture is None and not target.exists():\n        return None\n    for parent in (store, receipts):\n        if parent.is_symlink():\n            raise ValueError(\'Archive receipt directory is a symlink\')\n    files, content = {}, {}\n    for filename in (\'METADATA\', \'RECORD\', \'direct_url.json\'):\n        content[filename], files[filename] = read(metadata / filename, 8 * 1024 * 1024)\n    origin = json.loads(content[\'direct_url.json\'])\n    if (not isinstance(origin, dict) or not isinstance(origin.get(\'url\'), str)\n            or not isinstance(origin.get(\'archive_info\'), dict)):\n        raise ValueError(\'Invalid local archive installation metadata\')\n    url = urlsplit(origin.get(\'url\', \'\'))\n    path = unquote(url.path)\n    if (url.scheme != \'file\' or url.netloc or url.query or url.fragment\n            or \'archive_info\' not in origin or \'..\' in Path(path).parts):\n        raise ValueError(\'Archive installation origin is not a local archive\')\n    parsed = BytesParser().parsebytes(content[\'METADATA\'], headersonly=True)\n    binding = {\'interpreter\': owner, \'metadata_path\': str(metadata / \'METADATA\'),\n               \'name\': str(parsed.get(\'Name\', \'\')), \'version\': str(parsed.get(\'Version\', \'\')),\n               \'path\': path}\n    if capture is not None:\n        if (capture.get(\'path\') != path or not re.fullmatch(\'[a-f0-9]{64}\', capture.get(\'sha256\', \'\'))\n                or not binding[\'name\'] or not binding[\'version\']):\n            raise ValueError(\'Installed archive does not match the captured input\')\n        receipt = {\'schema_version\': 1, **binding, \'sha256\': capture[\'sha256\'], \'files\': files}\n        declared = origin[\'archive_info\'].get(\'hashes\', {}).get(\'sha256\')\n        legacy = origin[\'archive_info\'].get(\'hash\', \'\')\n        if not declared and legacy.startswith(\'sha256=\'):\n            declared = legacy.split(\'=\', 1)[1]\n        if declared and declared != receipt[\'sha256\']:\n            raise ValueError(\'Installer hash conflicts with captured archive\')\n        receipts.mkdir(parents=True, exist_ok=True)\n        temporary = receipts / (\'.pending-\' + uuid.uuid4().hex)\n        try:\n            with temporary.open(\'x\') as stream:\n                json.dump(receipt, stream, sort_keys=True)\n            os.replace(temporary, target)\n        finally:\n            if temporary.exists():\n                temporary.unlink()\n    else:\n        receipt = json.loads(read(target, 16384)[0])\n        def same_files(expected):\n            if not isinstance(expected, dict) or expected.keys() != files.keys():\n                return False\n            for name, actual in files.items():\n                before = expected[name]\n                if not isinstance(before, dict) or any(before.get(k) != actual[k] for k in (\'sha256\', \'bytes\')):\n                    return False\n                stamp = before.get(\'mtime_ns\')\n                # OCI/Docker layer export truncates subsecond mtimes. Accept\n                # only that exact precision loss, never different content or a\n                # changed second. Hashes and installation ownership stay exact.\n                if not isinstance(stamp, int) or actual[\'mtime_ns\'] not in (stamp, stamp // 1000000000 * 1000000000):\n                    return False\n            return True\n        if (not isinstance(receipt, dict) or receipt.get(\'schema_version\') != 1 or not same_files(receipt.get(\'files\'))\n                or any(receipt.get(k) != v for k, v in binding.items())\n                or not re.fullmatch(\'[a-f0-9]{64}\', receipt.get(\'sha256\', \'\'))):\n            raise ValueError(\'Stale or mismatched archive installation receipt\')\n    declared = origin[\'archive_info\'].get(\'hashes\', {}).get(\'sha256\')\n    legacy = origin[\'archive_info\'].get(\'hash\', \'\')\n    if not declared and legacy.startswith(\'sha256=\'):\n        declared = legacy.split(\'=\', 1)[1]\n    if declared and declared != receipt[\'sha256\']:\n        raise ValueError(\'Installer hash conflicts with captured archive\')\n    return {\'schema_version\': 1, \'status\': \'verified\', **binding, \'sha256\': receipt[\'sha256\']}\n\ndef record_archive_installation(captures, interpreter):\n    """Seal receipts only after the native installer returned successfully."""\n    import json\n    from pathlib import Path\n    from urllib.parse import unquote, urlsplit\n    root = Path(interpreter).parent.parent\n    for capture in captures:\n        after = retain_local_archive(capture[\'path\'])\n        if not after or after[\'sha256\'] != capture[\'sha256\']:\n            raise ValueError(\'Local archive changed while the native installer consumed it\')\n        found = []\n        for site in root.glob(\'lib/python*/site-packages\'):\n            for metadata in site.glob(\'*.dist-info\'):\n                direct = metadata / \'direct_url.json\'\n                if not direct.is_file() or direct.is_symlink() or direct.stat().st_size > 8192:\n                    continue\n                origin = json.loads(direct.read_text())\n                url = urlsplit(origin.get(\'url\', \'\'))\n                if url.scheme == \'file\' and not url.netloc and unquote(url.path) == capture[\'path\']:\n                    found.append(metadata)\n        if len(found) != 1:\n            raise ValueError(\'Native installation has no unique observed distribution for the captured archive\')\n        local_archive_installation_receipt(found[0], capture=capture, interpreter=str(interpreter))\n\ndef install_tox_archive_capture():\n    """Observe tox 3/4 package inputs before installation and native cleanup.\n\n    Applies to every environment, package environment and installer, including\n    multiple environments in one tox invocation. Native arguments, return values,\n    exceptions, package bytes and installation metadata are left intact.\n    """\n    import functools\n    import sys\n    try:\n        from tox.tox_env.python.runner import PythonRun\n    except ImportError:\n        try:\n            from importlib import import_module\n            VirtualEnv = import_module(\'tox.venv\').VirtualEnv\n        except ImportError:\n            return  # Unknown runners retain ordinary file/hash verification.\n        original = getattr(VirtualEnv, \'install_pkg\', None)\n        if not callable(original) or getattr(original, \'_repo_env_archive_capture\', False):\n            return\n\n        @functools.wraps(original)\n        def install_pkg(self, path, *args, **kwargs):\n            capture = None\n            try:\n                capture = retain_local_archive(path)\n            except (OSError, ValueError, TypeError) as exc:\n                print(\'[repo-env-archive] Could not retain local package: \' + str(exc)[:500],\n                      file=sys.stderr, flush=True)\n            result = original(self, path, *args, **kwargs)\n            if capture is not None and result is not False:\n                try:\n                    record_archive_installation([capture], self.envconfig.envpython)\n                except (OSError, ValueError, TypeError) as exc:\n                    print(\'[repo-env-archive] Could not bind local installation: \' + str(exc)[:500],\n                          file=sys.stderr, flush=True)\n            return result\n\n        install_pkg._repo_env_archive_capture = True\n        VirtualEnv.install_pkg = install_pkg\n        return\n    # Observe the actual installer boundary, including tox plugins (e.g. uv).\n    # Packaging alone does not prove which environment consumed those bytes.\n    from tox.tox_env.api import ToxEnv\n    install = getattr(ToxEnv, \'_install\', None)\n    if callable(install) and not getattr(install, \'_repo_env_archive_capture\', False):\n        @functools.wraps(install)\n        def install_packages(self, arguments, *args, **kwargs):\n            captures = []\n            if isinstance(arguments, (list, tuple)):\n                for package in arguments:\n                    path = getattr(package, \'path\', None)\n                    if path is not None:\n                        try:\n                            capture = retain_local_archive(path)\n                            if capture is not None:\n                                captures.append(capture)\n                        except (OSError, ValueError, TypeError) as exc:\n                            print(\'[repo-env-archive] Could not retain install input: \' + str(exc)[:500],\n                                  file=sys.stderr, flush=True)\n            result = install(self, arguments, *args, **kwargs)\n            if captures:\n                try:\n                    record_archive_installation(captures, self.env_python())\n                except (OSError, ValueError, TypeError) as exc:\n                    print(\'[repo-env-archive] Could not bind local installation: \' + str(exc)[:500],\n                          file=sys.stderr, flush=True)\n            return result\n        install_packages._repo_env_archive_capture = True\n        ToxEnv._install = install_packages\n    original = getattr(PythonRun, \'_build_packages\', None)\n    if not callable(original) or getattr(original, \'_repo_env_archive_capture\', False):\n        return\n\n    @functools.wraps(original)\n    def build_packages(self, *args, **kwargs):\n        packages = original(self, *args, **kwargs)\n        if isinstance(packages, (list, tuple)):\n            for package in packages:\n                path = getattr(package, \'path\', None)\n                if path is not None:\n                    try:\n                        retain_local_archive(path)\n                    except (OSError, ValueError, TypeError) as exc:\n                        # Missing capture must not change native test/setup semantics.\n                        # Export will require the exact installed bytes and report a\n                        # structured blocker if none of its verified sources survives.\n                        print(\'[repo-env-archive] Could not retain local package: \' + str(exc)[:500],\n                              file=sys.stderr, flush=True)\n        return packages\n\n    build_packages._repo_env_archive_capture = True\n    PythonRun._build_packages = build_packages\n\ndef _install_tox_setup_adapter(*, preparing=False):\n    """Reuse only a successful, unchanged tox-pdm dependency installation.\n\n    Embedded in preparation and loaded by the validation sitecustomize. Test\n    commands and tox environment/package setup retain their native behavior.\n    """\n    import hashlib\n    try:\n        from importlib import metadata as _metadata\n    except ImportError:\n        try:\n            import importlib_metadata as _metadata\n        except ImportError:\n            return  # Optional tox-pdm cache; native setup still runs normally.\n    import json\n    import os\n    from pathlib import Path\n    import sys\n    import time\n\n    argv = getattr(sys, \'orig_argv\', [])\n    if not (Path(sys.argv[0]).name in {\'tox\', \'tox.exe\'} or\n            any(argv[i:i + 2] == [\'-m\', \'tox\'] for i in range(len(argv) - 1))):\n        return\n    try:\n        from tox_pdm.plugin import PdmRunner\n        from tox.execute.api import Outcome\n        from tox.execute.request import ExecuteRequest\n    except ImportError:\n        return\n    if getattr(PdmRunner.execute, \'_repo_env_setup_adapter\', False):\n        return\n    original = PdmRunner.execute\n\n    def execute(self, cmd, stdin, show=None, cwd=None, run_id=\'\', executor=None):\n        def native():\n            return original(self, cmd, stdin, show, cwd, run_id, executor)\n        # Only tox-pdm\'s own dependency phase qualifies. Commands, commands_pre\n        # and custom executors must always execute, even if they invoke PDM.\n        if (run_id != \'install_deps\' or executor is not None or len(cmd) < 3\n                or str(cmd[0]) != self.options.pdm or list(cmd[1:3]) != [\'sync\', \'--no-self\']):\n            return native()\n        receipt = Path(self.env_dir) / \'.repo-env-pdm-setup.json\'\n        try:\n            root = Path(self.core[\'tox_root\'])\n            inputs = {}\n            for name in (\'pyproject.toml\', \'pdm.lock\', \'pdm.toml\', \'.pdm.toml\', \'tox.ini\', \'setup.cfg\', \'.pdm-python\'):\n                path = root / name\n                if path.exists():\n                    if path.stat().st_size > 8_000_000:\n                        return native()\n                    inputs[name] = hashlib.sha256(path.read_bytes()).hexdigest()\n            if \'pdm.lock\' not in inputs:\n                return native()\n            environment = self.environment_variables\n            policy = {k: v for k, v in environment.items()\n                      if k.startswith((\'PDM_\', \'PIP_\', \'UV_\')) or k == \'VIRTUAL_ENV\'}\n            for key in (\'PIP_CONSTRAINT\', \'PIP_BUILD_CONSTRAINT\', \'PIP_REQUIREMENT\',\n                        \'UV_CONSTRAINT\', \'UV_BUILD_CONSTRAINT\'):\n                for name in policy.get(key, \'\').split():\n                    path = Path(cwd or root) / name\n                    if not path.is_file() or path.stat().st_size > 8_000_000:\n                        return native()\n                    inputs[str(path)] = hashlib.sha256(path.read_bytes()).hexdigest()\n            identity = {\'command\': [str(arg) for arg in cmd], \'cwd\': str(cwd or root),\n                \'environment\': str(self.env_dir), \'policy\': policy, \'inputs\': inputs,\n                \'venv\': (Path(self.env_dir) / \'pyvenv.cfg\').read_text(),\n                \'tools\': {name: _metadata.version(name) for name in (\'tox\', \'tox-pdm\')}}\n            key = hashlib.sha256(json.dumps(identity, sort_keys=True).encode()).hexdigest()\n            saved = json.loads(receipt.read_text()) if receipt.is_file() and receipt.stat().st_size < 4096 else {}\n        except (OSError, ValueError, KeyError, AttributeError, _metadata.PackageNotFoundError):\n            return native()\n        if not preparing and saved == {\'schema_version\': 1, \'key\': key, \'exit_code\': 0}:\n            notice = \'[repo-env-setup] Reusing prepared PDM dependencies in \' + str(self.env_dir)\n            print(notice, file=sys.stderr, flush=True)\n            now = time.monotonic()\n            return Outcome(ExecuteRequest(cmd, Path(cwd or root), environment, stdin, run_id),\n                False, 0, \'\', notice + \'\\n\', now, now, [str(arg) for arg in cmd],\n                {\'repo_env_setup\': \'reused_preparation\', \'receipt_sha256\': key})\n        # Never retain an earlier success if a new preparation fails.\n        try:\n            receipt.unlink()\n        except FileNotFoundError:\n            pass\n        outcome = native()\n        if preparing and outcome.exit_code == 0:\n            receipt.write_text(json.dumps({\'schema_version\': 1, \'key\': key, \'exit_code\': 0}))\n        return outcome\n\n    execute._repo_env_setup_adapter = True\n    PdmRunner.execute = execute\n\ndef install_tox_preparation_observer():\n    """Embedded only in preparation; observe tox 3/4\'s actual environment results.\n\n    Do not infer success from output text, a directory left by an earlier run,\n    or the auto-provisioning parent\'s exit status. No test command is executed\n    by this observer, and repository result-json/no-capture options are intact.\n    """\n    import functools\n    import json\n    import os\n    from pathlib import Path\n    import uuid\n\n    folder = os.environ.get(\'REPO_ENV_TOX_PREPARATION_RECEIPTS\')\n    if not folder:\n        return\n\n    def record(values):\n        path = Path(folder) / (str(os.getpid()) + \'-\' + uuid.uuid4().hex + \'.json\')\n        temporary = path.with_suffix(\'.tmp\')\n        temporary.write_text(json.dumps({\'schema_version\': 1, \'environments\': values}))\n        temporary.replace(path)\n\n    try:\n        from tox.session.cmd.run import common\n    except ImportError:\n        try:\n            from tox.session import Session\n        except ImportError:\n            return\n        original = getattr(Session, \'_summary\', None)\n        if not callable(original) or getattr(original, \'_repo_env_preparation\', False):\n            return\n\n        @functools.wraps(original)\n        def summary(self, *args, **kwargs):\n            result = original(self, *args, **kwargs)\n            values = []\n            for name, env in self.venv_dict.items():\n                status = getattr(env, \'status\', \'undefined\')\n                prepared = (status in (None, \'skipped tests\')\n                            and os.path.isfile(str(env.envconfig.envpython)))\n                values.append({\'name\': name, \'prepared\': prepared,\n                               \'failed\': result != 0, \'status\': str(status)})\n            record(values)\n            return result\n\n        summary._repo_env_preparation = True\n        Session._summary = summary\n        return\n    original = getattr(common, \'_handle_one_run_done\', None)\n    if not callable(original) or getattr(original, \'_repo_env_preparation\', False):\n        return\n\n    @functools.wraps(original)\n    def finished(result, *args, **kwargs):\n        value = original(result, *args, **kwargs)\n        record([{\'name\': result.name, \'prepared\': result.code == 0 and not result.skipped,\n                 \'failed\': result.code != 0 and not result.skipped,\n                 \'exit_code\': result.code, \'skipped\': result.skipped}])\n        return value\n\n    finished._repo_env_preparation = True\n    common._handle_one_run_done = finished\n\ninstall_tox_archive_capture()\n_install_tox_setup_adapter(preparing=True)\ninstall_tox_preparation_observer()\n')
    env = dict(os.environ)
    receipts = pathlib.Path(folder, "receipts")
    receipts.mkdir()
    env["REPO_ENV_TOX_PREPARATION_RECEIPTS"] = str(receipts)
    env["PYTHONPATH"] = os.pathsep.join([folder, env.get("PYTHONPATH", "")]).rstrip(os.pathsep)
    code = subprocess.call(['tox', '-e', 'fulltest-py310', '--notest'], env=env)
    raise SystemExit(code if code else check_tox_preparation(receipts))
REA_TOX_PREPARE
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:14:9a187a546d4805c7ed0f610ff4e8936e759568db58936051d4fbd003a40dd6f2; test -x /opt/tools/pip/bin/python && /opt/tools/pip/bin/python -m pip --version >/dev/null && test -x /opt/venv/bin/python && /opt/venv/bin/python --version >/dev/null
CMD ["/opt/venv/bin/python", "--version"]
