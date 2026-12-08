# syntax=docker/dockerfile:1
FROM python:3.10-slim-bookworm@sha256:2559be987fd64d61badbdafd303ea58a9ccab36d6c3c08bce219e762177d2eca
LABEL org.opencontainers.image.revision="31ab9f1d08d9eed566ad9bef2a7a39a37f39b125"
WORKDIR /workspace
COPY source/ /workspace/
COPY inputs/ /opt/env-agent-inputs/
SHELL ["/bin/bash", "-euo", "pipefail", "-c"]

ENV CARGO_HOME="/opt/cargo" \
    PATH="/opt/cargo/bin:/opt/venv/bin:/opt/env-agent-tools/bin:/usr/local/bin:/usr/local/sbin:/usr/sbin:/usr/bin:/sbin:/bin" \
    PIP_CACHE_DIR="/opt/env-agent-cache/pip" \
    PIP_DEFAULT_TIMEOUT="120" \
    PIP_DISABLE_PIP_VERSION_CHECK="1" \
    PIP_FIND_LINKS="/opt/env-agent-wheels /opt/env-agent-inputs/wheels" \
    PIP_NO_CACHE_DIR="" \
    PIP_NO_INPUT="1" \
    PIP_RESUME_RETRIES="10" \
    PIP_RETRIES="5" \
    PYTHONUNBUFFERED="1" \
    RUSTUP_HOME="/opt/rustup" \
    SHELL="/bin/bash" \
    UV_CACHE_DIR="/opt/env-agent-cache/uv" \
    UV_NO_CACHE="false" \
    VIRTUAL_ENV="/opt/venv"

RUN printf '%s\n' REPO_ENV_AGENT_STEP:0:bd28161506345d5db4fdb0e20031c4cd5fc2b5c049e78daf7e619e47c2bcb8dc; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels

RUN printf '%s\n' REPO_ENV_AGENT_STEP:1:2a68b7d77d02f6a8c47a8760783990f4f1747e05100b03b2070542eea892f279; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends git && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends git) || (sleep 2 && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends git))

RUN printf '%s\n' REPO_ENV_AGENT_STEP:2:2c616a68be81cf84899b6961a8923c320c8765412a0f852a3c623756a56fc70e; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pip && /opt/tools/pip/bin/python -m pip install --no-input pip==25.1.1 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pip/bin/pip /opt/env-agent-tools/bin/pip

RUN printf '%s\n' REPO_ENV_AGENT_STEP:3:dc8a28a2babb745255bfbeab4865038fd46eced12c7de9254f6cc269cc0c54a2; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -c 'import io,os,platform,tarfile,urllib.request; arch={'"'"'x86_64'"'"':'"'"'linux-64'"'"','"'"'aarch64'"'"':'"'"'linux-aarch64'"'"'}.get(platform.machine()); assert arch, '"'"'Micromamba adapter supports Linux amd64/arm64 only'"'"'; url='"'"'https://micro.mamba.pm/api/micromamba/'"'"'+arch+'"'"'/2.0.5'"'"'; response=urllib.request.urlopen(url,timeout=120); raw=response.read(32000001); assert len(raw)<=32000000, '"'"'Micromamba archive exceeds limit'"'"'; expected=response.headers.get('"'"'Content-Length'"'"'); response.close(); assert expected is None or len(raw)==int(expected), '"'"'incomplete-download: Micromamba Content-Length mismatch'"'"'; archive=tarfile.open(fileobj=io.BytesIO(raw),mode='"'"'r:bz2'"'"'); member=archive.getmember('"'"'bin/micromamba'"'"'); assert member.isfile() and member.size<32000000, '"'"'Invalid binary'"'"'; os.makedirs('"'"'/opt/tools/micromamba'"'"',exist_ok=True); open('"'"'/opt/tools/micromamba/micromamba'"'"','"'"'wb'"'"').write(archive.extractfile(member).read()); os.chmod('"'"'/opt/tools/micromamba/micromamba'"'"',0o755)'

RUN printf '%s\n' REPO_ENV_AGENT_STEP:4:c6950243ea309fdda0a23dc565e0eb1a9b25ad16a09895c58ec73fae649529f1; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-cache/apt/archives/partial && apt-get -o Acquire::Retries=5 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update && ((apt-get -o Acquire::Retries=5 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends build-essential ca-certificates curl pkg-config) || (sleep 5 && apt-get -o Acquire::Retries=5 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && dpkg --configure -a && apt-get -o Acquire::Retries=5 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends build-essential ca-certificates curl pkg-config))

RUN printf '%s\n' REPO_ENV_AGENT_STEP:5:0751cf37b5b64ef17b8d9c7862354b678e6f52b929cae590eb90f37912079035; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends build-essential ca-certificates curl pkg-config && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends build-essential ca-certificates curl pkg-config) || (sleep 2 && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends build-essential ca-certificates curl pkg-config)) && curl --fail --show-error --location --retry 3 https://sh.rustup.rs --output /opt/rustup-init.sh && sh /opt/rustup-init.sh -y --no-modify-path --profile minimal --default-toolchain 1.94.1 && /opt/cargo/bin/rustc --version && /opt/cargo/bin/cargo --version

RUN printf '%s\n' REPO_ENV_AGENT_STEP:6:8f1f712788cd065aa077363236d9cd70440ea4e6ad8558fe9739aa96d5582e4b; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export MAMBA_ROOT_PREFIX=/opt/mamba; export VIRTUAL_ENV=''; /opt/tools/micromamba/micromamba create --yes --prefix /opt/venv python=3.10 pip

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:7:722674e053d1e50500ce40d41541ac7b243160932b0fc1a05e7ebabaa3bc4367; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PIP_CONSTRAINT=/opt/env-agent-inputs/project-constraints.txt; export UV_CONSTRAINT=/opt/env-agent-inputs/project-constraints.txt; # REA_CPU_PROFILE_V1
/opt/tools/pip/bin/python - <<'REA_CPU'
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
        preview = run([manager, '--no-ansi', 'install', '--dry-run', '-vv', '--no-root',
                       *[a for a in args if a != '--no-root']], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        (profile / 'repository-selection.txt').write_text(preview.stdout)
        import re
        operations = []
        for line in preview.stdout.splitlines():
            operation = re.search(r"(?:Installing|Updating) ([A-Za-z0-9_.-]+) \(([^)]+)\)", line)
            if operation is None or re.search(r'(?i)Skipped.*Not required', line):
                continue
            operations.append(operation.groups())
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

runtime_cpu_profile({'mode': 'pip', 'packages': ['torch'], 'requirements': ['torch'], 'index': 'https://download.pytorch.org/whl/cpu'})
REA_CPU
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:8:f57c564d7470456fd1e99f3dcf0948ec5690eb23f7a2913ccd71755faff51fb7; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-cache/apt/archives/partial && apt-get -o Acquire::Retries=5 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update && ((apt-get -o Acquire::Retries=5 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends libssl-dev) || (sleep 5 && apt-get -o Acquire::Retries=5 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && dpkg --configure -a && apt-get -o Acquire::Retries=5 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends libssl-dev))

RUN printf '%s\n' REPO_ENV_AGENT_STEP:9:ce555dbaac6a8cd0f9e784603d4d0fcd96e9fc3cd5c5b9fcc6ee83b35f25ea0e; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PIP_CONSTRAINT=/opt/env-agent-inputs/project-constraints.txt; export UV_CONSTRAINT=/opt/env-agent-inputs/project-constraints.txt; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install -e '.[test]'

RUN printf '%s\n' REPO_ENV_AGENT_STEP:10:3b32593058f14ccb561297c6309b45f111c04462843e9c993100e3c176cda9c2; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && cp -a /opt/env-agent-inputs/wheels/. /opt/env-agent-wheels/

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:11:2fb103229da26a955995481388ca48dbeb0e39fe08bde1bcff2911e17855d15a; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
from pip._vendor.packaging.specifiers import SpecifierSet
version = subprocess.check_output(['/opt/venv/bin/python', '-c',
    'import platform; print(platform.python_version())'], text=True).strip()
if version.split('.')[:2] != ['3', '10']: raise RuntimeError(('Python version changed', version))
constraints = ['>=3.8']
if not any(version in SpecifierSet(spec) for spec in constraints): raise RuntimeError(('requires-python violated', version))
PY
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:12:f049c240ddd434055850297dc0f9c3f44272ec76f441b8094ad70c10892f0a9f; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PIP_CONSTRAINT=/opt/env-agent-inputs/project-constraints.txt; export UV_CONSTRAINT=/opt/env-agent-inputs/project-constraints.txt; /usr/local/bin/python - <<'PY'
import subprocess
import sys
probe = """
from importlib.metadata import version, PackageNotFoundError
try:
    version('pytest')
except PackageNotFoundError:
    raise SystemExit(42)
"""
result = subprocess.run(['/opt/venv/bin/python', '-c', probe])
if result.returncode == 42:
    raise SystemExit(subprocess.call(['/opt/tools/pip/bin/python', '-m', 'pip', '--python', '/opt/venv/bin/python', 'install', 'pytest==8.3.5']))
raise SystemExit(result.returncode)
PY
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:13:dc00f5c8cbbbc6eb18e8a5988c01ffaaa6ee577626583f23ab46aa458a44a2ff; test -x /opt/tools/micromamba/micromamba && /opt/tools/micromamba/micromamba --version >/dev/null && test -x /opt/venv/bin/python && /opt/venv/bin/python --version >/dev/null
CMD ["/opt/venv/bin/python", "--version"]
