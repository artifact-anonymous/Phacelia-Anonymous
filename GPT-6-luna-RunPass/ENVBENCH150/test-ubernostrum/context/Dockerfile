# syntax=docker/dockerfile:1
FROM python:3.8-slim-bookworm@sha256:1d52838af602b4b5a831beb13a0e4d073280665ea7be7f69ce2382f29c5a613f AS rea-ci-base
USER 0:0
LABEL org.opencontainers.image.revision="dc80d4e3f90d64d12c35a6c494aa1ec9b36a1705"
WORKDIR /workspace
COPY source/ /workspace/
COPY inputs/ /opt/env-agent-inputs/
SHELL ["/bin/bash", "-euo", "pipefail", "-c"]

ENV PATH="/opt/venv/bin:/opt/env-agent-tools/bin:/usr/local/bin:/usr/local/sbin:/usr/sbin:/usr/bin:/sbin:/bin" \
    POETRY_VERSION="1.8.5" \
    SHELL="/bin/bash" \
    VIRTUAL_ENV="/opt/venv"


FROM rea-ci-base AS rea-ci-step-0
RUN printf '%s\n' REPO_ENV_AGENT_STEP:0:899a56330ed4b47c3a56297c6aa7fe512aef09470c030b71611291b2f1ec0f8b; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && cp -a /opt/env-agent-inputs/wheels/. /opt/env-agent-wheels/ # frozen-wheel-recipe:83c3aad04ab02e98e08504feeffe4db63a54c88170fbc08c9751a2f778d70ceb

FROM rea-ci-step-0 AS rea-ci-step-1
RUN printf '%s\n' REPO_ENV_AGENT_STEP:1:b6647585c45ce878700fa282613f3ffb9521c212ed690fc4ac017165c93d14f5; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pip && /opt/tools/pip/bin/python -m pip install --no-input pip==25.0.1 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pip/bin/pip /opt/env-agent-tools/bin/pip

FROM rea-ci-step-1 AS rea-ci-step-2
RUN printf '%s\n' REPO_ENV_AGENT_STEP:2:ab16f35e35d09db788bbd10d9d84f94fa88b402b51e182244ea47fe38a827b3b; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python -m venv /opt/venv

FROM rea-ci-step-2 AS rea-ci-step-3
RUN printf '%s\n' REPO_ENV_AGENT_STEP:3:f992c69311fa46277723f61094157a5ff2fce0d42bce03f6f2622d1285767c30; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; apt-get update && apt-get install -y --no-install-recommends ca-certificates curl tar xz-utils

FROM rea-ci-step-3 AS rea-ci-step-4
RUN printf '%s\n' REPO_ENV_AGENT_STEP:4:56e48a8b05b18e63ca9b7700a34e9b758bb6fa2421cebcc1ea06ca8381139e2b; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /tmp/recipe-node20 && cd /tmp/recipe-node20 && curl --fail --location --silent --show-error --output SHASUMS256.txt https://nodejs.org/dist/v20.19.5/SHASUMS256.txt && curl --fail --location --silent --show-error --output node-v20.19.5-linux-x64.tar.xz https://nodejs.org/dist/v20.19.5/node-v20.19.5-linux-x64.tar.xz

FROM rea-ci-step-4 AS rea-ci-step-5
RUN printf '%s\n' REPO_ENV_AGENT_STEP:5:89e63d381e42763221c52d79db0f906ad6b402d0dda2fa79370b25b049e3d0d4; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; cd /tmp/recipe-node20 && grep -E '^[0-9a-fA-F]{64}  node-v20[.]19[.]5-linux-x64[.]tar[.]xz$' SHASUMS256.txt > node.sha256 && sha256sum -c node.sha256 && install -d /opt/tools/node-v20.19.5-linux-x64 /opt/env-agent-tools/bin && tar -xJf node-v20.19.5-linux-x64.tar.xz --strip-components=1 -C /opt/tools/node-v20.19.5-linux-x64 && ln -sf /opt/tools/node-v20.19.5-linux-x64/bin/node /opt/env-agent-tools/bin/node && ln -sf /opt/tools/node-v20.19.5-linux-x64/bin/npm /opt/env-agent-tools/bin/npm

FROM rea-ci-step-5 AS rea-ci-step-6
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:6:41a4aca788c06268e449470d9e85cc00b474f8be1e6609b1736c8a233f510229; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export FORCE_COLOR=1; export PIP_DISABLE_VERSION_CHECK=1; python -VV
python -Im site
python -Im pip install --upgrade pip setuptools wheel
python -Im pip install --upgrade nox
python -Im nox --version

REPO_ENV_STEP

FROM rea-ci-step-6 AS rea-ci-step-7
RUN printf '%s\n' REPO_ENV_AGENT_STEP:7:b2c3e4ab77de16d1cd40dec38adcdd6b0c5af6b2a5cbee598ed5ec900f8f28fc; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install -e '.[tests]'

FROM rea-ci-step-7 AS rea-ci-step-8
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:8:ceece21fae5e21f6b7bddc32742e7fff52640201a469185795dcac74c3a8737c; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
from pip._vendor.packaging.specifiers import SpecifierSet
version = subprocess.check_output(['/opt/venv/bin/python', '-c',
    'import platform; print(platform.python_version())'], text=True).strip()
if version.split('.')[:2] != ['3', '8']: raise RuntimeError(('Python version changed', version))
constraints = ['>=3.8']
if not any(version in SpecifierSet(spec) for spec in constraints): raise RuntimeError(('requires-python violated', version))
PY
REPO_ENV_STEP

FROM rea-ci-step-8 AS rea-ci-step-9
RUN printf '%s\n' REPO_ENV_AGENT_STEP:9:b9284b31a3a7f94778e0b03705deda3bbbc9b519d9be8be7b0ae2367dcb4ee15; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export FORCE_COLOR=1; export PIP_DISABLE_VERSION_CHECK=1; python -I -c 'import nox' || ( /opt/tools/pip/bin/python -m pip --python python install --no-input nox==2024.10.9 )

FROM rea-ci-step-9 AS rea-ci-step-10
RUN printf '%s\n' REPO_ENV_AGENT_STEP:10:6550af99fccaf948550ab9a38150d910b01f2d108b5a78bc00a91c511849affa; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && cp -a /opt/env-agent-inputs/wheels/. /opt/env-agent-wheels/ # frozen-wheel-recipe:08d86b73516deba02b8aa5abcd4f79c733e384d211bc76240cc49eed3526f0c8

FROM rea-ci-step-10 AS rea-ci-step-11
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:11:78acd2f579b9280470fcc5a503b4a2fe40fc386b6e1d11a503fa033e930fc859; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export FORCE_COLOR=1; export PIP_DISABLE_VERSION_CHECK=1; /usr/local/bin/python - <<'REA_NOX_LAUNCH'
# argv: ["python", "-Im", "nox", "--non-interactive", "--error-on-external-run", "--python", "3.8", "--install-only", "--reuse-existing-virtualenvs"]
import re
from pathlib import PurePosixPath
def python_invocation(argv):
    """Parse CPython's interface boundary without changing execution argv.

    Short options can be clustered; -W/-X consume the rest of a cluster or
    the next word, and -m/-c end interpreter option parsing. Unknown options
    stay unknown. In particular, module-looking operands are never scanned
    as commands. Kept here so the standalone target probe shares this parser.
    """
    if not argv or not re.fullmatch(r'python(?:[23](?:\.\d+)?)?', PurePosixPath(argv[0]).name):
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

run_nox_preparation(['python', '-Im', 'nox', '--non-interactive', '--error-on-external-run', '--python', '3.8', '--install-only', '--reuse-existing-virtualenvs'], 'import re\nfrom pathlib import PurePosixPath\ndef python_invocation(argv):\n    """Parse CPython\'s interface boundary without changing execution argv.\n\n    Short options can be clustered; -W/-X consume the rest of a cluster or\n    the next word, and -m/-c end interpreter option parsing. Unknown options\n    stay unknown. In particular, module-looking operands are never scanned\n    as commands. Kept here so the standalone target probe shares this parser.\n    """\n    if not argv or not re.fullmatch(r\'python(?:[23](?:\\.\\d+)?)?\', PurePosixPath(argv[0]).name):\n        return None\n    options, flags = [], []\n\n    def result(kind, target, end):\n        return {\'kind\': kind, \'target\': target, \'end\': end, \'args\': list(argv[end:]),\n                \'options\': list(options), \'flags\': list(flags)}\n\n    index = 1\n    while index < len(argv):\n        word = argv[index]\n        if word == \'--\':\n            if index + 1 >= len(argv):\n                return None\n            target = argv[index + 1]\n            return result(\'stdin\' if target == \'-\' else \'script\', target, index + 2)\n        if word == \'-\':\n            return result(\'stdin\', \'-\', index + 1)\n        if not word.startswith(\'-\'):\n            return result(\'script\', word, index + 1)\n        if word in {\'--help\', \'--help-env\', \'--help-xoptions\', \'--help-all\', \'--version\'}:\n            return result(\'inspect\', word, index + 1)\n        if word == \'--check-hash-based-pycs\':\n            if index + 1 >= len(argv) or argv[index + 1] not in {\'default\', \'always\', \'never\'}:\n                return None\n            options.extend(argv[index:index + 2])\n            index += 2\n            continue\n        if word.startswith(\'--\'):\n            return None\n        position = 1\n        while position < len(word):\n            flag = word[position]\n            if flag in \'mcWX\':\n                value = word[position + 1:]\n                if not value:\n                    index += 1\n                    if index >= len(argv):\n                        return None\n                    value = argv[index]\n                if flag in \'mc\':\n                    return result(\'module\' if flag == \'m\' else \'command\', value, index + 1)\n                options.extend([\'-\' + flag, value])\n                break\n            if flag in \'hV?\':\n                return result(\'inspect\', \'-\' + flag, index + 1)\n            if flag not in \'bBdEiIOPqRsSuvx\':\n                return None\n            flags.append(flag)\n            options.append(\'-\' + flag)\n            position += 1\n        index += 1\n    return None\n\ndef _install_nox_setup_adapter(*, preparing=False):\n    """Prepare literal installer runs in their Nox venv; reuse only recorded runs.\n\n    This self-contained function is also embedded in the online preparation\n    command. Repository files and test commands are never rewritten.\n    """\n    import hashlib\n    import json\n    import os\n    from pathlib import Path\n    import re\n    import sys\n    from nox.sessions import Session\n\n    if getattr(Session.run, \'_repo_env_setup_adapter\', False):\n        return getattr(Session.run, \'_repo_env_verify_preparation\', None)\n    original = Session.run\n    reset = set()\n\n    verify_preparation = None\n    if preparing:\n        from nox import tasks\n        original_manifest = tasks.run_manifest\n        observed = {\'complete\': False, \'sessions\': [], \'problem\': \'No Nox session manifest was executed.\'}\n\n        def run_manifest(manifest, global_config):\n            # Snapshot the selected sessions before Nox consumes its iterator.\n            # Notifications/dependencies may add more, but cannot replace any\n            # originally selected session. Skips are not completed preparation.\n            selected = {id(session) for session, enabled in manifest.list_all_sessions() if enabled}\n            observed[\'problem\'] = \'Nox stopped before the selected session preparation completed.\'\n            results = original_manifest(manifest, global_config)\n            finished = set()\n            for result in results:\n                status = getattr(getattr(result, \'status\', None), \'name\', \'\')\n                session = getattr(result, \'session\', None)\n                observed[\'sessions\'].append({\'name\': str(getattr(session, \'name\', \'?\')), \'status\': status})\n                if status == \'SUCCESS\':\n                    finished.add(id(session))\n            observed[\'complete\'] = (bool(selected) and selected <= finished and bool(results)\n                                    and all(item[\'status\'] == \'SUCCESS\' for item in observed[\'sessions\']))\n            observed[\'problem\'] = \'One or more selected Nox sessions were absent, skipped or unsuccessful.\'\n            return results\n\n        def verify_preparation():\n            if not observed[\'complete\']:\n                raise RuntimeError(\'[repo-env-setup] Nox preparation incomplete: \' + observed[\'problem\']\n                                   + \' Sessions: \' + json.dumps(observed[\'sessions\'], sort_keys=True)\n                                   + \' Inspect the original output, entry guards and runtime prerequisites.\')\n            print(\'[repo-env-setup] Nox preparation verified: \' + json.dumps(observed[\'sessions\'], sort_keys=True),\n                  file=sys.stderr, flush=True)\n\n        tasks.run_manifest = run_manifest\n\n    def installer(args):\n        if not args or not all(isinstance(arg, (str, os.PathLike)) for arg in args):\n            return False\n        argv = [os.fspath(arg) for arg in args]\n        parsed = python_invocation(argv)\n        if parsed:\n            if parsed[\'kind\'] != \'module\':\n                return False\n            argv = [parsed[\'target\'], *parsed[\'args\']]\n        if not argv:\n            return False\n        tool, tail = Path(argv[0]).name, argv[1:]\n        return (tool in {\'poetry\', \'pdm\'} and tail[:1] in ([\'install\'], [\'sync\']) or\n                tool in {\'pip\', \'pip3\'} and tail[:1] == [\'install\'] or\n                tool == \'uv\' and (tail[:1] == [\'sync\'] or tail[:2] == [\'pip\', \'install\']))\n\n    def version_query(args):\n        # A literal version query is setup input even when its output is used\n        # by Python control flow. Never infer this from silent=True: tests and\n        # arbitrary scripts may also capture output. Module/-c/script operands\n        # must not be mistaken for interpreter options.\n        if not args or not all(isinstance(arg, (str, os.PathLike)) for arg in args):\n            return False\n        argv = [os.fspath(arg) for arg in args]\n        parsed = python_invocation(argv)\n        if parsed:\n            return ((parsed[\'kind\'] == \'inspect\' and parsed[\'target\'] in {\'--version\', \'-V\'}\n                     and not parsed[\'args\']) or\n                    (parsed[\'kind\'] == \'module\' and parsed[\'args\'] == [\'--version\']))\n        return len(argv) == 2 and argv[1] == \'--version\'\n\n    def run(session, *args, **kwargs):\n        if preparing and version_query(args):\n            # Use Nox\'s native execution and error handling, without caching\n            # query results or temporarily mutating its global install mode.\n            return session.run_install(*args, **kwargs)\n        if not installer(args) or not getattr(session.virtualenv, \'is_sandboxed\', False):\n            return original(session, *args, **kwargs)\n        location = getattr(session.virtualenv, \'location\', None)\n        if not location:\n            return original(session, *args, **kwargs)\n        receipt = Path(location) / \'.repo-env-setup.json\'\n        try:\n            # Streams/callables cannot be replayed. Keep their native behavior.\n            call = json.dumps([session.name, str(Path.cwd()), [os.fspath(a) for a in args], kwargs],\n                              sort_keys=True)\n        except (TypeError, ValueError):\n            return original(session, *args, **kwargs)\n        key = hashlib.sha256(call.encode()).hexdigest()\n        if preparing and receipt not in reset:\n            try:\n                receipt.unlink()\n            except FileNotFoundError:\n                pass\n            reset.add(receipt)\n        try:\n            saved = json.loads(receipt.read_text())\n            records = saved[\'calls\'] if saved.get(\'schema_version\') == 1 else {}\n            if not isinstance(records, dict):\n                records = {}\n        except (OSError, ValueError, KeyError, AttributeError):\n            records = {}\n        if preparing:\n            # run_install honors all native run arguments, but is deliberately\n            # executed during --install-only, unlike Session.run.\n            if session._runner.global_config.no_install and session.virtualenv._reused:\n                raise RuntimeError(\'Cannot prepare Nox installer with --no-install: \' + str(location))\n            value = session.run_install(*args, **kwargs)\n            if value is None or isinstance(value, (str, bool)):\n                records[key] = {\'call\': call, \'result\': value}\n                receipt.write_text(json.dumps({\'schema_version\': 1, \'calls\': records}))\n            return value\n        record = records.get(key)\n        if (session._runner.global_config.no_install and session.virtualenv._reused\n                and isinstance(record, dict) and record.get(\'call\') == call):\n            print(\'[repo-env-setup] Reusing prepared installer in \' + str(location) + \': \' + str(args[0]),\n                  file=sys.stderr, flush=True)\n            return record.get(\'result\')\n        # Old images, changed commands and missing receipts must still expose\n        # their real setup failures, never manufacture a successful install.\n        return original(session, *args, **kwargs)\n\n    run._repo_env_setup_adapter = True\n    run._repo_env_verify_preparation = verify_preparation\n    Session.run = run\n    return verify_preparation\n')
REA_NOX_LAUNCH
REPO_ENV_STEP

FROM rea-ci-step-11 AS rea-ci-step-12
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:12:0eb9510050806740897886ada8086f3f24a8faef33c4c2cba16705fbb6642fb7; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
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
RUN printf '%s\n' REPO_ENV_AGENT_STEP:13:f9cdacb8f8975f1d7b1d8b598d0472e9fde913868c54ffcfc7e4fe72473d4b42; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; printf '%s\n' /workspace > /workspace/.nox/tests_with_coverage-python-3-8-django-3-2/lib/python3.8/site-packages/workspace-checkout.pth && printf '%s\n' /workspace > /workspace/.nox/tests_with_coverage-python-3-8-django-4-2/lib/python3.8/site-packages/workspace-checkout.pth

FROM rea-ci-step-13 AS rea-ci-step-14
RUN printf '%s\n' REPO_ENV_AGENT_STEP:14:9a187a546d4805c7ed0f610ff4e8936e759568db58936051d4fbd003a40dd6f2; test -x /opt/tools/pip/bin/python && /opt/tools/pip/bin/python -m pip --version >/dev/null && test -x /opt/venv/bin/python && /opt/venv/bin/python --version >/dev/null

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

FROM rea-ci-step-14
COPY --from=rea-ci-audit-14 /opt/rea-ci-result.json /opt/env-agent-ci-artifacts.json
CMD ["/opt/venv/bin/python", "--version"]
