# syntax=docker/dockerfile:1
FROM python:3.7-slim-bookworm@sha256:b53f496ca43e5af6994f8e316cf03af31050bf7944e0e4a308ad86c001cf028b
LABEL org.opencontainers.image.revision="b5bfe43520623a5e42c6e4034878ec8dd7d9d242"
WORKDIR /workspace
COPY source/ /workspace/
COPY inputs/ /opt/env-agent-inputs/
SHELL ["/bin/bash", "-euo", "pipefail", "-c"]

ENV PATH="/opt/venv/bin:/opt/env-agent-tools/bin:/usr/local/bin:/usr/local/sbin:/usr/sbin:/usr/bin:/sbin:/bin" \
    PIP_CACHE_DIR="/opt/env-agent-cache/pip" \
    PIP_DEFAULT_TIMEOUT="120" \
    PIP_DISABLE_PIP_VERSION_CHECK="1" \
    PIP_FIND_LINKS="/opt/env-agent-wheels /opt/env-agent-inputs/wheels" \
    PIP_NO_CACHE_DIR="" \
    PIP_NO_INPUT="1" \
    PIP_RETRIES="5" \
    POETRY_CACHE_DIR="/opt/env-agent-cache/poetry" \
    PYTHONUNBUFFERED="1" \
    SHELL="/bin/bash" \
    UV_CACHE_DIR="/opt/env-agent-cache/uv" \
    UV_NO_CACHE="false" \
    VIRTUAL_ENV="/opt/venv"

RUN printf '%s\n' REPO_ENV_AGENT_STEP:0:bd28161506345d5db4fdb0e20031c4cd5fc2b5c049e78daf7e619e47c2bcb8dc; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels

RUN printf '%s\n' REPO_ENV_AGENT_STEP:1:a2ca579b66507f8bf30d04f8fd17fbcdf4331dcee9b34ad9350ee4e5cf4934d2; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pip && /opt/tools/pip/bin/python -m pip install --no-input pip==24.0 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pip/bin/pip /opt/env-agent-tools/bin/pip

RUN printf '%s\n' REPO_ENV_AGENT_STEP:2:ab16f35e35d09db788bbd10d9d84f94fa88b402b51e182244ea47fe38a827b3b; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python -m venv /opt/venv

RUN printf '%s\n' REPO_ENV_AGENT_STEP:3:a2dae264fe87259c1398641051d101afcd50c75c11f994931276b70d5e7bbe18; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install --upgrade setuptools wheel

RUN printf '%s\n' REPO_ENV_AGENT_STEP:4:7d5b831e9ae4147608d779dcaacabf77297f77373b1cd316d1b099464b956d73; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install -e .

RUN printf '%s\n' REPO_ENV_AGENT_STEP:5:dc0958d1710cd0bb2bb9167799c4832f3d26b286cb444dd1a7d04c78089bb74d; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; apt-get -o Acquire::Retries=5 -o Acquire::http::Timeout=30 update && apt-get -o Acquire::Retries=5 -o Acquire::http::Timeout=30 install -y --no-install-recommends openssl

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:6:0a85984f58b39bb6b1b64f977ee4883e056fe7513ffa2a63d67b53dd1d5bbcca; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; install -d /opt/env-agent-service-config && openssl req -x509 -newkey rsa:2048 -nodes -sha256 -days 365 -keyout /opt/env-agent-service-config/httpbun.key -out /opt/env-agent-service-config/httpbun.crt -subj /CN=httpbun.com -addext 'subjectAltName=DNS:httpbun.com' -addext 'basicConstraints=critical,CA:FALSE' -addext 'keyUsage=critical,digitalSignature,keyEncipherment' -addext 'extendedKeyUsage=serverAuth' && cat > /opt/env-agent-service-config/default.conf <<'NGINX'
server {
    listen 443 ssl;
    server_name httpbun.com;
    ssl_certificate /etc/nginx/certs/httpbun.crt;
    ssl_certificate_key /etc/nginx/certs/httpbun.key;
    location / {
        proxy_pass http://httpbun-backend:80;
        proxy_set_header Host $http_host;
        proxy_set_header X-Forwarded-Proto https;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_redirect off;
    }
}
NGINX
/opt/venv/bin/python - <<'PY'
from pathlib import Path
import certifi
bundle = Path('/opt/venv/lib/python3.7/site-packages/certifi/cacert.pem')
if Path(certifi.where()) != bundle:
    raise RuntimeError('certifi trust-store path differs from the expected project path')
certificate = Path('/opt/env-agent-service-config/httpbun.crt').read_bytes()
contents = bundle.read_bytes()
if certificate not in contents:
    bundle.write_bytes(contents.rstrip(b'\n') + b'\n' + certificate)
PY
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:7:7a3e978a30ee29c7dfaa160351613eece896dda5b88111370d68617f65df9835; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install flake8

RUN printf '%s\n' REPO_ENV_AGENT_STEP:8:e201815b6af629c079f807fbad3dcd38cd9f4c50761cb7844aed95b2fc1f5429; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install pytest pytest-cov --constraint /opt/env-agent-inputs/constraints-5e9e782492abe769.txt

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:9:b0efc3ca325951ba1a708e458282a873eb944f15b5c30481626b5fa9c51a608c; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
from pip._vendor.packaging.specifiers import SpecifierSet
version = subprocess.check_output(['/opt/venv/bin/python', '-c',
    'import platform; print(platform.python_version())'], text=True).strip()
if version.split('.')[:2] != ['3', '7']: raise RuntimeError(('Python version changed', version))
constraints = ['>=3.6']
if not any(version in SpecifierSet(spec) for spec in constraints): raise RuntimeError(('requires-python violated', version))
PY
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:10:0d61122ba697e81585666b61bd9c794eef3a657b20f562428255c251535cc40b; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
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

RUN printf '%s\n' REPO_ENV_AGENT_STEP:11:77e7b3b8882aa8a878481105700b3b1469fdf5aa8b46b2420b1ffb7aaadcd60a; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && cp -a /opt/env-agent-inputs/wheels/. /opt/env-agent-wheels/ # frozen-wheel-recipe:e16f78aac3fdca847907444a97304f8f0eefd387b918a9c294faeb7592af7148

RUN printf '%s\n' REPO_ENV_AGENT_STEP:12:139929bb9c3468a1eed301adebbcc18d0805fa4438fe44491a6fa6881cae2064; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; rm -rf /root/forbidden && chmod 0555 /root

RUN printf '%s\n' REPO_ENV_AGENT_STEP:13:9a187a546d4805c7ed0f610ff4e8936e759568db58936051d4fbd003a40dd6f2; test -x /opt/tools/pip/bin/python && /opt/tools/pip/bin/python -m pip --version >/dev/null && test -x /opt/venv/bin/python && /opt/venv/bin/python --version >/dev/null
CMD ["/opt/venv/bin/python", "--version"]
