# syntax=docker/dockerfile:1
FROM python:3.10-slim-bookworm@sha256:5be5aaecb962a41567bc8041f1e9e3432cb085b037fe057f9a562630b2e4b370
LABEL org.opencontainers.image.revision="3e6249387a5a6b0739f76605ff3a1c704aab0395"
WORKDIR /workspace
COPY source/ /workspace/
COPY inputs/ /opt/env-agent-inputs/
SHELL ["/bin/bash", "-euo", "pipefail", "-c"]

ENV PATH="/opt/venv/bin:/opt/env-agent-tools/bin:/usr/local/bin:/usr/local/sbin:/usr/sbin:/usr/bin:/sbin:/bin" \
    PIP_CACHE_DIR="/opt/env-agent-cache/pip" \
    PIP_DEFAULT_TIMEOUT="120" \
    PIP_DISABLE_PIP_VERSION_CHECK="1" \
    PIP_FIND_LINKS="/opt/env-agent-inputs/wheels" \
    PIP_NO_CACHE_DIR="" \
    PIP_NO_INPUT="1" \
    PIP_RESUME_RETRIES="10" \
    PIP_RETRIES="5" \
    POETRY_CACHE_DIR="/opt/env-agent-cache/poetry" \
    PYTHONUNBUFFERED="1" \
    SHELL="/bin/bash" \
    UV_CACHE_DIR="/opt/env-agent-cache/uv" \
    UV_NO_CACHE="false" \
    VIRTUAL_ENV="/opt/venv"

RUN printf '%s\n' REPO_ENV_AGENT_STEP:0:899a56330ed4b47c3a56297c6aa7fe512aef09470c030b71611291b2f1ec0f8b; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && cp -a /opt/env-agent-inputs/wheels/. /opt/env-agent-wheels/ # frozen-wheel-recipe:83c3aad04ab02e98e08504feeffe4db63a54c88170fbc08c9751a2f778d70ceb

RUN printf '%s\n' REPO_ENV_AGENT_STEP:1:2c616a68be81cf84899b6961a8923c320c8765412a0f852a3c623756a56fc70e; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pip && /opt/tools/pip/bin/python -m pip install --no-input pip==25.1.1 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pip/bin/pip /opt/env-agent-tools/bin/pip

RUN printf '%s\n' REPO_ENV_AGENT_STEP:2:ab16f35e35d09db788bbd10d9d84f94fa88b402b51e182244ea47fe38a827b3b; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python -m venv /opt/venv

RUN printf '%s\n' REPO_ENV_AGENT_STEP:3:20ec4210b4c4a78bbd59acd3e9d5d4ab04c315105177f56f75daf349fe803826; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; apt-get update && apt-get install -y ca-certificates curl xz-utils

RUN printf '%s\n' REPO_ENV_AGENT_STEP:4:4f333d94295eff49d031221c3943e95069ec768c3661012c212744f10851db91; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /tmp/node18-download && cd /tmp/node18-download && curl -fsSLo index.json https://nodejs.org/dist/index.json && version="$(python -c 'import json; print(next(item["version"] for item in json.load(open("index.json")) if item["version"].startswith("v18.")))')" && printf '%s\n' "$version" > /tmp/node18-version && archive="node-${version}-linux-x64.tar.xz" && curl -fsSLo "$archive" "https://nodejs.org/dist/${version}/${archive}" && curl -fsSLo SHASUMS256.txt "https://nodejs.org/dist/${version}/SHASUMS256.txt" && grep -E "^[0-9a-fA-F]{64}  ${archive}$" SHASUMS256.txt > artifact.sha256 && sha256sum -c artifact.sha256 && mkdir -p /opt/node-v18 && tar -xJf "$archive" --strip-components=1 -C /opt/node-v18 && printf 'export PATH=%q\n' "/opt/node-v18/bin:$PATH" >> /opt/env-agent-runtime.env

RUN printf '%s\n' REPO_ENV_AGENT_STEP:5:0538bf709a266721d5ecf49e5d1c74e35cf99aebcc9c18e62240e4f2449bd4e6; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python -c 'import subprocess; actual=subprocess.check_output(["node","-p","process.versions.node"],text=True).strip(); expected=['"'"'18'"'"']; source='"'"'unmodeled_action:actions/setup-node@v4#step-3'"'"'; assert actual.split(".")[:len(expected)] == expected, (source,actual,expected)'

RUN printf '%s\n' REPO_ENV_AGENT_STEP:6:c1dcdd71d6462718d61c36ab900ec995b3738a04c7f043ad71c8fb524483ec05; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export NETBOX_CONFIGURATION=netbox.configuration_testing; npm install -g yarn

RUN printf '%s\n' REPO_ENV_AGENT_STEP:7:158bc57778c319f146603241fe7853463fc446704cbfc5a47063139cbff21a29; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; cd /tmp/node18-download && version="$(cat /tmp/node18-version)" && archive="node-${version}-linux-x64.tar.xz" && sha256sum -c artifact.sha256 && mkdir -p /opt/node-v18-cache-setup && tar -xJf "$archive" --strip-components=1 -C /opt/node-v18-cache-setup && printf 'export PATH=%q\n' "/opt/node-v18-cache-setup/bin:$PATH" >> /opt/env-agent-runtime.env

RUN printf '%s\n' REPO_ENV_AGENT_STEP:8:f0d55c1e26ac049fc33e1e8b7487976e68c2a81c47bd5e4aecf78e5d5dfe096c; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python -c 'import subprocess; actual=subprocess.check_output(["node","-p","process.versions.node"],text=True).strip(); expected=['"'"'18'"'"']; source='"'"'unmodeled_action:actions/setup-node@v4#step-5'"'"'; assert actual.split(".")[:len(expected)] == expected, (source,actual,expected)'

RUN printf '%s\n' REPO_ENV_AGENT_STEP:9:c54dd026e96c925602ecd9fc521ba9e8fcb8dde008e6e67de61194f404acfb76; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export NETBOX_CONFIGURATION=netbox.configuration_testing; yarn --cwd netbox/project-static

RUN printf '%s\n' REPO_ENV_AGENT_STEP:10:8e80bf17aea7b1dad9369877fdcc85e0453dd7fa415700b705944ff199222622; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; apt-get install -y --no-install-recommends build-essential libpq-dev

RUN printf '%s\n' REPO_ENV_AGENT_STEP:11:4e24824ad527248fe3db99921b875bf2eef51b4c8f248b1e4cb81d68b540db9b; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export NETBOX_CONFIGURATION=netbox.configuration_testing; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install -r requirements.txt

RUN printf '%s\n' REPO_ENV_AGENT_STEP:12:18a91417f58567f50daa806e25f51a7516664b3dcfb1bc90c1d1c394bac396a9; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export NETBOX_CONFIGURATION=netbox.configuration_testing; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install pycodestyle coverage tblib

RUN printf '%s\n' REPO_ENV_AGENT_STEP:13:8dae11b3691863054dcf03046e73c406721138ba18b5f9187f1a968c1f83cb0e; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install -r requirements.txt

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:14:a8e38521305ad94fa646065e844c1bfd39e7d2b20f429f95db4b425889b308f5; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
from pip._vendor.packaging.specifiers import SpecifierSet
version = subprocess.check_output(['/opt/venv/bin/python', '-c',
    'import platform; print(platform.python_version())'], text=True).strip()
if version.split('.')[:2] != ['3', '10']: raise RuntimeError(('Python version changed', version))
constraints = ['']
if not any(version in SpecifierSet(spec) for spec in constraints): raise RuntimeError(('requires-python violated', version))
PY
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:15:e7ae545b9d61bcc57614a9f3e78f6f9e5c529ad9ca83c3a438c69160211aa08e; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install --no-input --upgrade 'mkdocs-autorefs==1.3.0'

RUN printf '%s\n' REPO_ENV_AGENT_STEP:16:600ebe21d10300864189fabe1f94e923d71fc1b6419a8353ae3823b2ee2422e2; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export NETBOX_CONFIGURATION=netbox.configuration_testing; mkdocs build

RUN printf '%s\n' REPO_ENV_AGENT_STEP:17:0d14d1b73f5db0707974818c9b9c7047a5dd164b4305e3166d250aca261fae6b; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export NETBOX_CONFIGURATION=netbox.configuration_testing; pycodestyle --ignore=W504,E501 --exclude=node_modules netbox/

RUN printf '%s\n' REPO_ENV_AGENT_STEP:18:710a8a5060254518e0ec321f8fccbe427ed29cb1c13b4a6ad97137b473de242d; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export NETBOX_CONFIGURATION=netbox.configuration_testing; yarn --cwd netbox/project-static validate

RUN printf '%s\n' REPO_ENV_AGENT_STEP:19:161e97aafe5cebcced4c8af78a80ef3bc02abd9d7bb30a50a815846faf7fa02d; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export NETBOX_CONFIGURATION=netbox.configuration_testing; scripts/verify-bundles.sh

RUN printf '%s\n' REPO_ENV_AGENT_STEP:20:28b98438c3f31050393bc26e039ebe6520fafdc7dd9a38aac500287efd0d6b36; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install --no-input rq==1.16.2 && /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python check

RUN printf '%s\n' REPO_ENV_AGENT_STEP:21:9a187a546d4805c7ed0f610ff4e8936e759568db58936051d4fbd003a40dd6f2; test -x /opt/tools/pip/bin/python && /opt/tools/pip/bin/python -m pip --version >/dev/null && test -x /opt/venv/bin/python && /opt/venv/bin/python --version >/dev/null
CMD ["/opt/venv/bin/python", "--version"]
