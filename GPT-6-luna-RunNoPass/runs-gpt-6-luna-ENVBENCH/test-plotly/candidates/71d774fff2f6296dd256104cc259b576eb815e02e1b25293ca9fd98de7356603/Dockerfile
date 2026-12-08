# syntax=docker/dockerfile:1
FROM python:3.7.5-slim@sha256:59af1bb7fb92ff97c9a23abae23f6beda13a95dbfd8100c7a2f71d150c0dc6e5
LABEL org.opencontainers.image.revision="f6bd02de725a86779f6f0be260e730e1970cea5f"
WORKDIR /workspace
COPY source/ /workspace/
COPY inputs/ /opt/env-agent-inputs/
SHELL ["/bin/bash", "-euo", "pipefail", "-c"]

ENV DISPLAY=":99" \
    PATH="/opt/venv/bin:/opt/env-agent-tools/bin:/usr/local/bin:/usr/local/sbin:/usr/sbin:/usr/bin:/sbin:/bin" \
    SHELL="/bin/bash" \
    VIRTUAL_ENV="/opt/venv"

RUN printf '%s\n' REPO_ENV_AGENT_STEP:0:bd28161506345d5db4fdb0e20031c4cd5fc2b5c049e78daf7e619e47c2bcb8dc; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:1:2b77e97274e61e9a58474e668f97c36b3747d1db611a975e5b8d20e0da9841af; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; cat > /etc/apt/sources.list <<'EOF'
deb [check-valid-until=no] http://snapshot.debian.org/archive/debian/20191118T000000Z buster main
deb [check-valid-until=no] http://snapshot.debian.org/archive/debian-security/20191118T000000Z buster/updates main
deb [check-valid-until=no] http://snapshot.debian.org/archive/debian/20191118T000000Z buster-updates main
EOF
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:2:7f52c7f365dc28a535e4d80b56c4c791df701b1ea2eee55d5676c7550f7405a6; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true --simulate install -y --no-install-recommends git && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends git) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends git))

RUN printf '%s\n' REPO_ENV_AGENT_STEP:3:4afbd2e5338b70d885f403411601998aff2675251b5cb057625bca4a567ae06a; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true --simulate install -y --no-install-recommends build-essential patch pkg-config && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential patch pkg-config) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential patch pkg-config))

RUN printf '%s\n' REPO_ENV_AGENT_STEP:4:a2ca579b66507f8bf30d04f8fd17fbcdf4331dcee9b34ad9350ee4e5cf4934d2; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pip && /opt/tools/pip/bin/python -m pip install --no-input pip==24.0 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pip/bin/pip /opt/env-agent-tools/bin/pip

RUN printf '%s\n' REPO_ENV_AGENT_STEP:5:ab16f35e35d09db788bbd10d9d84f94fa88b402b51e182244ea47fe38a827b3b; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python -m venv /opt/venv

RUN printf '%s\n' REPO_ENV_AGENT_STEP:6:6a13617d17cd30b286eee61928559223723c720f046ce2ace2ed033adef4129d; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; printf '%s\n' 'setuptools==41.2.0' > /opt/ipdb-build-constraints.txt

RUN printf '%s\n' REPO_ENV_AGENT_STEP:7:843969702badd68f051b73ab26fcf45c3ce2174dd13080d5d4e2765b05257e0e; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PIP_CONSTRAINT=/opt/ipdb-build-constraints.txt; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install -r tests/requirements.txt

RUN printf '%s\n' REPO_ENV_AGENT_STEP:8:8b06a0af62b1029d3998ab54257c011080044432b0a261012918a6de437c787b; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install dash[testing]

RUN printf '%s\n' REPO_ENV_AGENT_STEP:9:7d5b831e9ae4147608d779dcaacabf77297f77373b1cd316d1b099464b956d73; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install -e .

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:10:ed935a94a020865de5a5878e0179bb3338ef952993b998db070748559fe95a68; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
from pip._vendor.packaging.specifiers import SpecifierSet
version = subprocess.check_output(['/opt/venv/bin/python', '-c',
    'import platform; print(platform.python_version())'], text=True).strip()
if version.split('.')[:2] != ['3', '7']: raise RuntimeError(('Python version changed', version))
constraints = ['']
if not any(version in SpecifierSet(spec) for spec in constraints): raise RuntimeError(('requires-python violated', version))
if version != '3.7.5': raise RuntimeError(('Python patch version changed', version))
PY
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:11:0d61122ba697e81585666b61bd9c794eef3a657b20f562428255c251535cc40b; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
import sys
probe = """
from importlib.util import find_spec
if find_spec('pytest') is None:
    raise SystemExit(42)
"""
result = subprocess.run(['/opt/venv/bin/python', '-c', probe])
if result.returncode == 42:
    raise SystemExit(subprocess.call(['/opt/tools/pip/bin/python', '-m', 'pip', '--python', '/opt/venv/bin/python', 'install', 'pytest==7.4.4']))
raise SystemExit(result.returncode)
PY
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:12:05c983e3622696f5e13d6cdf043ad9993519f0980c3de3d09d23e2df122a85ec; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; if ! command -v Xvfb >/dev/null; then
mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends xvfb && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends xvfb) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends xvfb))
fi
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:13:e240dac20265d821f9c582e7048381c388ffbb285e93514a588c3e4aaef027de; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; if ! command -v chromedriver >/dev/null; then
mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends chromium-driver && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends chromium-driver) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends chromium-driver))
fi
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:14:3d1bc14648be8cf9180e65137b4d50ec01f560a32a019a9d89f81ab572822cda; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; if ! dpkg-query -W -f='${Status}' libgl1-mesa-dri 2>/dev/null | grep -qx 'install ok installed'; then
mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends libgl1-mesa-dri && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends libgl1-mesa-dri) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends libgl1-mesa-dri))
fi
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:15:7eb95d7e2142e8362a3240fbc12c972b237b0dd6cab4707f40f21c1bed2f47d4; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; python3 -I -c 'import sys; exec(sys.argv[1]); install(sys.argv[2], sys.argv[1])' '"""Local WebDriver session preflight, shared by test clients of any language (Python 3.7+)."""
import copy
import http.client
import json
import os
import re
import select
import shutil
import signal
import socket
import subprocess
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import quote, urlsplit


WEBGL = """var c = document.createElement('"'"'canvas'"'"');
var gl = c.getContext('"'"'webgl'"'"') || c.getContext('"'"'experimental-webgl'"'"');
if (!gl || gl.isContextLost()) return false;
var version = gl.getParameter(gl.VERSION);
var ext = gl.getExtension('"'"'WEBGL_debug_renderer_info'"'"');
var renderer = ext ? gl.getParameter(ext.UNMASKED_RENDERER_WEBGL) : '"'"''"'"';
var lose = gl.getExtension('"'"'WEBGL_lose_context'"'"');
if (lose) lose.loseContext();
return version ? {version: version, renderer: renderer} : false;"""


def graphics_arguments(args):
    # Retain only graphics options in diagnostic records. In particular,
    # proxy credentials and browser profile paths must never enter reports.
    return [a for a in args if re.fullmatch(
        r'"'"'--?(?:headless|disable-gpu|disable-webgl2?|disable-3d-apis|disable-software-rasterizer|'"'"'
        r'"'"'use-gl|use-angle|enable-unsafe-swiftshader)(?:=[A-Za-z0-9_-]{1,40})?'"'"', a)]


def graphics_fallback(payload):
    """Keep capability negotiation intact. Adapt only a single local Chromium configuration."""
    updated = copy.deepcopy(payload)
    caps = updated.get('"'"'capabilities'"'"', {})
    matches = caps.get('"'"'firstMatch'"'"', [{}])
    if len(matches) != 1:
        return None
    changed = False
    for section in (caps.get('"'"'alwaysMatch'"'"', {}), matches[0], updated.get('"'"'desiredCapabilities'"'"', {})):
        for key in ('"'"'goog:chromeOptions'"'"', '"'"'ms:edgeOptions'"'"', '"'"'chromeOptions'"'"'):
            options = section.get(key, {})
            if '"'"'debuggerAddress'"'"' in options:  # The caller owns the existing browser.
                return None
            args = options.get('"'"'args'"'"', [])
            if any(a.lstrip('"'"'-'"'"').split('"'"'='"'"')[0] in ('"'"'disable-webgl'"'"', '"'"'disable-3d-apis'"'"',
                    '"'"'disable-software-rasterizer'"'"', '"'"'use-gl'"'"', '"'"'use-angle'"'"') for a in args):
                return None
            remaining = [a for a in args if a.lstrip('"'"'-'"'"') != '"'"'disable-gpu'"'"']
            if remaining != args:
                section[key]['"'"'args'"'"'] = remaining
                changed = True
    return updated if changed else None


def verify_session(request, path, payload):
    """Validate the session before returning its ID to the client. Release failed sessions."""
    def record(caps, info, ok):
        fields = {'"'"'webgl_verified'"'"': ok, '"'"'session_options'"'"': '"'"'original'"'"' if caps is payload else '"'"'without --disable-gpu'"'"',
                  '"'"'renderer'"'"': str(info.get('"'"'renderer'"'"') or '"'"''"'"')[:160] if isinstance(info, dict) else '"'"''"'"'}
        negotiated = caps.get('"'"'capabilities'"'"', {})
        for section in [negotiated.get('"'"'alwaysMatch'"'"', {}), *negotiated.get('"'"'firstMatch'"'"', []),
                        caps.get('"'"'desiredCapabilities'"'"', {})]:
            for key in ('"'"'goog:chromeOptions'"'"', '"'"'ms:edgeOptions'"'"', '"'"'chromeOptions'"'"', '"'"'moz:firefoxOptions'"'"'):
                flags = graphics_arguments(section.get(key, {}).get('"'"'args'"'"', []))
                recorded = fields.setdefault('"'"'graphics_arguments'"'"', [])
                recorded.extend(a for a in flags if a not in recorded)
        line = json.dumps(fields)
        print(line, file=sys.stderr, flush=True)
        report = os.environ.get('"'"'REPO_ENV_WEBGL_OBSERVATIONS'"'"')
        if report:
            try:
                with open(report, '"'"'a'"'"') as stream:
                    stream.write(line + '"'"'\n'"'"')
            except OSError as exc:
                print('"'"'Could not append WebGL observation: '"'"' + str(exc), file=sys.stderr, flush=True)

    def attempt(caps):
        result = request('"'"'POST'"'"', path, json.dumps(caps).encode())
        status_created, headers_created, data = result
        if status_created >= 400:
            return result
        response = json.loads(data)
        value = response.get('"'"'value'"'"')
        sid = (value.get('"'"'sessionId'"'"') if isinstance(value, dict) else None) or response.get('"'"'sessionId'"'"')
        if not sid:  # Legacy driver errors can use HTTP 200.
            return result
        session = urlsplit(path).path.rstrip('"'"'/'"'"') + '"'"'/'"'"' + quote(sid, safe='"'"''"'"')
        endpoint = '"'"'/execute/sync'"'"' if isinstance(value, dict) and value.get('"'"'sessionId'"'"') else '"'"'/execute'"'"'
        keep = False
        try:
            status, _, data = request('"'"'POST'"'"', session + endpoint, json.dumps({'"'"'script'"'"': WEBGL, '"'"'args'"'"': []}).encode())
            reply = json.loads(data)
            if status >= 400 or reply.get('"'"'status'"'"', 0) != 0:
                raise RuntimeError('"'"'Driver could not execute WebGL preflight'"'"')
            info = reply.get('"'"'value'"'"')
            verified = isinstance(info, dict) and bool(info.get('"'"'version'"'"'))
            if verified and caps is not payload:
                # A request to disable the GPU may only fall back to a verified
                # software renderer, even on a host exposing a hardware device.
                verified = bool(re.search(r'"'"'llvmpipe|softpipe|swiftshader|software rasterizer|lavapipe|\bwarp\b'"'"',
                                      info.get('"'"'renderer'"'"') or '"'"''"'"', re.I))
            record(caps, info, verified)
            if verified:
                keep = True
                mode = '"'"'original'"'"' if caps is payload else '"'"'without --disable-gpu'"'"'
                return status_created, headers_created + [('"'"'X-Repo-Env-WebGL'"'"', mode)], result[2]
            return None
        finally:
            if not keep:
                status, _, _ = request('"'"'DELETE'"'"', session, None)
                if status >= 400:
                    raise RuntimeError('"'"'Driver could not release the failed WebGL session'"'"')

    result = attempt(payload)
    if result is None:
        alternative = graphics_fallback(payload)
        if alternative:
            result = attempt(alternative)

    if result is None:
        raise RuntimeError('"'"'WebGL context unavailable with the test browser configuration'"'"')
    return result


class DriverRelay(BaseHTTPRequestHandler):
    """Forward local driver traffic, checking only creation of a new session."""

    # HTTP clients send WebSocket frames after the upstream 101 response.
    # Use a buffered rfile so a split TCP packet cannot truncate capabilities.
    def body_parts(self):
        def read_exact(length):
            while length:
                data = self.rfile.read(min(length, 65536))
                if not data:
                    raise ValueError('"'"'Incomplete WebDriver request body'"'"')
                yield data
                length -= len(data)
        if self.headers.get('"'"'Transfer-Encoding'"'"', '"'"''"'"').lower() == '"'"'chunked'"'"':
            while True:
                size = int(self.rfile.readline(8192).split(b'"'"';'"'"', 1)[0].strip(), 16)
                if size < 0:
                    raise ValueError('"'"'Invalid WebDriver HTTP chunk size'"'"')
                if size == 0:
                    while self.rfile.readline(8192) not in (b'"'"'\r\n'"'"', b'"'"''"'"'):
                        pass
                    return
                yield from read_exact(size)
                if self.rfile.read(2) != b'"'"'\r\n'"'"':
                    raise ValueError('"'"'Invalid WebDriver HTTP chunk'"'"')
        length = int(self.headers.get('"'"'Content-Length'"'"', 0))
        if length < 0:
            raise ValueError('"'"'Invalid WebDriver content length'"'"')
        yield from read_exact(length)


    def upstream(self, method, path, body=None, passthrough=False):
        conn = http.client.HTTPConnection('"'"'127.0.0.1'"'"', self.server.backend_port, timeout=600)
        try:
            headers = {k: v for k, v in self.headers.items() if k.lower()
                       not in ('"'"'content-length'"'"', '"'"'connection'"'"', '"'"'transfer-encoding'"'"', '"'"'expect'"'"')}
            for host in ('"'"'localhost'"'"', '"'"'127.0.0.1'"'"'):
                if self.headers.get('"'"'Host'"'"') == '"'"'%s:%s'"'"' % (host, self.server.server_port):
                    headers = {k: v for k, v in headers.items() if k.lower() != '"'"'host'"'"'}
                    headers['"'"'Host'"'"'] = '"'"'%s:%s'"'"' % (host, self.server.backend_port)
                    break
            if passthrough and self.headers.get('"'"'Content-Length'"'"') and not self.headers.get('"'"'Transfer-Encoding'"'"'):
                headers['"'"'Content-Length'"'"'] = self.headers['"'"'Content-Length'"'"']
            conn.request(method, path, body=body, headers=headers)
            res = conn.getresponse()
            if not passthrough:
                return res.status, res.getheaders(), res.read()
            self.send_response_only(res.status)
            for key, value in res.getheaders():
                if key.lower() not in ('"'"'connection'"'"', '"'"'transfer-encoding'"'"'):
                    self.send_header(key, value)
            self.end_headers()
            shutil.copyfileobj(res, self.wfile)
        finally:
            conn.close()

    def forward(self):
        new_session = self.command == '"'"'POST'"'"' and urlsplit(self.path).path.rstrip('"'"'/'"'"').endswith('"'"'/session'"'"')
        try:
            if self.headers.get('"'"'Upgrade'"'"', '"'"''"'"').lower() == '"'"'websocket'"'"':
                self.tunnel()
                return
            if not new_session:
                body = None
                if self.headers.get('"'"'Transfer-Encoding'"'"'):
                    body = b'"'"''"'"'.join(self.body_parts())
                elif self.headers.get('"'"'Content-Length'"'"'):
                    body = self.body_parts()
                self.upstream(self.command, self.path, body, passthrough=True)
                return
            payload = json.loads(b'"'"''"'"'.join(self.body_parts()))
            status, headers, data = verify_session(self.upstream, self.path, payload)
        except (OSError, ValueError, RuntimeError, TypeError, http.client.HTTPException) as exc:
            status, headers = 500, [('"'"'Content-Type'"'"', '"'"'application/json'"'"')]
            data = json.dumps({'"'"'value'"'"': {'"'"'error'"'"': '"'"'session not created'"'"' if new_session else '"'"'unknown error'"'"',
                '"'"'message'"'"': ('"'"'Local browser preflight: '"'"' if new_session else '"'"'Local WebDriver: '"'"') + str(exc),
                '"'"'stacktrace'"'"': '"'"''"'"'}}).encode()
        self.send_response_only(status)
        for k, v in headers:
            if k.lower() not in ('"'"'transfer-encoding'"'"', '"'"'content-length'"'"', '"'"'connection'"'"'):
                self.send_header(k, v)
        self.send_header('"'"'Content-Length'"'"', str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def tunnel(self):
        with socket.create_connection(('"'"'127.0.0.1'"'"', self.server.backend_port)) as upstream:
            upstream.sendall(self.raw_requestline + self.headers.as_bytes().replace(b'"'"'\n'"'"', b'"'"'\r\n'"'"'))
            peers = [self.connection, upstream]
            while True:
                for origin in select.select(peers, [], [])[0]:
                    data = origin.recv(65536)
                    if not data:
                        return
                    (upstream if origin is self.connection else self.connection).sendall(data)

    do_GET = do_POST = do_DELETE = do_PUT = do_OPTIONS = do_HEAD = forward

    def log_message(self, *args):
        pass


def driver_main(executable, argv):
    # Service launchers for Chrome/Edge use --port=N, Gecko uses --port N.
    if any(arg in ('"'"'-h'"'"', '"'"'--help'"'"', '"'"'-V'"'"', '"'"'--version'"'"', '"'"'--build-check'"'"') for arg in argv):
        os.execv(executable, [executable] + argv)
    # Preserve network-facing standalone services. Only local automation
    # listeners owned by the reconstructed environment are interposed.
    if any(arg.split('"'"'='"'"')[0] in ('"'"'--allowed-ips'"'"', '"'"'--whitelisted-ips'"'"') for arg in argv):
        os.execv(executable, [executable] + argv)
    public_port = 4444 if os.path.basename(executable).startswith('"'"'geckodriver'"'"') else 9515
    port_option = []
    for i, flag in enumerate(argv):
        name, equals, value = flag.partition('"'"'='"'"')
        if name in ('"'"'--host'"'"', '"'"'--port'"'"', '"'"'-p'"'"'):
            if not equals and i + 1 == len(argv):
                os.execv(executable, [executable] + argv)
            value = value if equals else argv[i + 1]
            if name == '"'"'--host'"'"':
                if value not in ('"'"'127.0.0.1'"'"', '"'"'localhost'"'"'):
                    os.execv(executable, [executable] + argv)
            else:
                public_port = int(value)
                port_option = [i] if equals else [i, i + 1]

    with ThreadingHTTPServer(('"'"'127.0.0.1'"'"', public_port), DriverRelay, bind_and_activate=False) as server:
        server.server_bind()
        with socket.socket() as sock:
            sock.bind(('"'"'127.0.0.1'"'"', 0))
            server.backend_port = sock.getsockname()[1]
        args = [arg for i, arg in enumerate(argv) if i not in port_option]
        if os.path.basename(executable).startswith('"'"'geckodriver'"'"'):
            args.extend(['"'"'--port'"'"', str(server.backend_port)])
        else:
            args.append('"'"'--port='"'"' + str(server.backend_port))
        # With --port=0 some clients discover the assigned port from the
        # driver'"'"'s startup message. Advertise the verified endpoint there.
        streams = {'"'"'stdout'"'"': subprocess.PIPE, '"'"'stderr'"'"': subprocess.PIPE} if not public_port else {}
        ready = threading.Event()

        def relay_log(stream, target):
            pattern = rb'"'"'(?<![0-9])'"'"' + str(server.backend_port).encode() + rb'"'"'(?![0-9])'"'"'
            for line in stream:
                if re.search(pattern, line):
                    ready.wait()
                    line = re.sub(pattern, str(server.server_port).encode(), line)
                target.write(line)
                target.flush()

        with subprocess.Popen([executable] + args, **streams) as driver:
            readers = []
            for key in streams:
                reader = threading.Thread(target=relay_log, args=(getattr(driver, key), getattr(sys, key).buffer),
                                          daemon=True)
                reader.start()
                readers.append(reader)

            def stop(*_):
                driver.terminate()
            signal.signal(signal.SIGTERM, stop)
            try:
                # Some bindings only wait for connect(), then immediately POST /session.
                while driver.poll() is None:
                    try:
                        with socket.create_connection(('"'"'127.0.0.1'"'"', server.backend_port), timeout=.1):
                            break
                    except OSError:
                        time.sleep(.05)
                server.server_activate()
                ready.set()
                server.timeout = .15
                while driver.poll() is None:
                    server.handle_request()
            finally:
                ready.set()
                stop()
                try:
                    driver.wait(timeout=3)
                except subprocess.TimeoutExpired:
                    driver.kill()
                    driver.wait()
                for reader in readers:
                    reader.join(timeout=1)
            return driver.returncode


def install(driver, source):
    """Keep the image'"'"'s actual driver path, including callers with an absolute executable."""
    import tempfile
    from pathlib import Path
    location = shutil.which(driver)
    if not location:
        raise RuntimeError('"'"'Missing declared WebDriver: '"'"' + driver)
    path = Path(location).absolute()
    # A repository can ship its own driver. Never rewrite the checkout during
    # image provisioning. System symlinks must keep their original targets.
    if path == Path.cwd() or Path.cwd() in path.parents and Path.cwd() != Path('"'"'/'"'"'):
        raise RuntimeError('"'"'Cannot install a WebDriver launcher inside the source checkout: '"'"' + str(path))
    original = path.with_name(path.name + '"'"'.repo-env-original'"'"')
    marker = '"'"'# repo-env local WebDriver guard'"'"'
    with path.open('"'"'rb'"'"') as stream:
        prefix = stream.read(2048).splitlines()
    guarded = len(prefix) >= 2 and prefix[1] == marker.encode()
    if guarded:
        # Launchers produced before the backup name was recorded used the
        # fixed sibling path above.
        if len(prefix) > 2 and prefix[2].startswith(b'"'"'# original '"'"'):
            basename = json.loads(prefix[2][11:])
            if Path(basename).name != basename or not basename.startswith(original.name):
                raise RuntimeError('"'"'Invalid WebDriver backup name'"'"')
            original = path.with_name(basename)
        if not original.is_file():
            raise RuntimeError('"'"'Missing original driver: '"'"' + str(original))
    else:
        # A later package install may have replaced the launcher. Keep the
        # newly installed version without overwriting a previous driver.
        if original.exists() and not os.path.samefile(str(path), str(original)):
            import hashlib
            original = path.with_name(original.name + '"'"'-'"'"' + hashlib.sha256(path.read_bytes()).hexdigest())
        try:
            os.link(str(path), str(original), follow_symlinks=False)
        except FileExistsError:
            if not os.path.samefile(str(path), str(original)) and path.read_bytes() != original.read_bytes():
                raise RuntimeError('"'"'Conflicting WebDriver backup: '"'"' + str(original))
    data = ('"'"'#!'"'"' + sys.executable + '"'"' -I\n'"'"' + marker + '"'"'\n# original '"'"' + json.dumps(original.name) +
            '"'"'\n'"'"' + source + '"'"'\nraise SystemExit(driver_main('"'"' + repr(str(original)) + '"'"', sys.argv[1:]))\n'"'"')
    with tempfile.NamedTemporaryFile(dir=str(path.parent), delete=False) as f:
        try:
            f.write(data.encode())
            f.flush()
            os.fchmod(f.fileno(), path.stat().st_mode & 0o777)
            os.replace(f.name, str(path))
        finally:
            if os.path.exists(f.name):
                os.unlink(f.name)
' chromedriver
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:16:a85f24258b73218d65d8d7e64b0bd0eee3165d7c27a653a59690adc4e3be5b8e; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && /opt/tools/pip/bin/python -m pip wheel --wheel-dir /opt/env-agent-wheels 'setuptools>=40.8.0' && /opt/tools/pip/bin/python -m pip wheel --wheel-dir /opt/env-agent-wheels wheel

RUN printf '%s\n' REPO_ENV_AGENT_STEP:17:9a187a546d4805c7ed0f610ff4e8936e759568db58936051d4fbd003a40dd6f2; test -x /opt/tools/pip/bin/python && /opt/tools/pip/bin/python -m pip --version >/dev/null && test -x /opt/venv/bin/python && /opt/venv/bin/python --version >/dev/null
CMD ["/opt/venv/bin/python", "--version"]
