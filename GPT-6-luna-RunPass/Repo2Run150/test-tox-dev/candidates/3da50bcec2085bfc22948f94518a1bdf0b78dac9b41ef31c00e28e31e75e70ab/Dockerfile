# syntax=docker/dockerfile:1
FROM python:3.11-slim-bookworm@sha256:0a310eeecf4e1f5a0743f9a6520c90c88d089c903ca5fd283f501e3a805f5f89
LABEL org.opencontainers.image.revision="d7405a6ed4f35d0ae525009cc1cd298fe2bc4bf4"
WORKDIR /workspace
COPY source/ /workspace/
COPY inputs/ /opt/env-agent-inputs/
SHELL ["/bin/bash", "-euo", "pipefail", "-c"]

ENV PATH="/opt/env-agent-tools/bin:/opt/venv/bin:/usr/local/bin:/usr/local/sbin:/usr/sbin:/usr/bin:/sbin:/bin" \
    PIP_CACHE_DIR="/opt/env-agent-cache/pip" \
    PIP_DEFAULT_TIMEOUT="120" \
    PIP_DISABLE_PIP_VERSION_CHECK="1" \
    PIP_FIND_LINKS="/opt/env-agent-wheels /opt/env-agent-inputs/wheels" \
    PIP_NO_CACHE_DIR="" \
    PIP_NO_INPUT="1" \
    PIP_RESUME_RETRIES="10" \
    PIP_RETRIES="5" \
    POETRY_CACHE_DIR="/opt/env-agent-cache/poetry" \
    PYTHONUNBUFFERED="1" \
    SHELL="/bin/bash" \
    UV_CACHE_DIR="/opt/env-agent-cache/uv" \
    UV_NO_CACHE="false" \
    UV_PROJECT_ENVIRONMENT="/opt/venv" \
    UV_PYTHON_DOWNLOADS="never" \
    UV_TOOL_BIN_DIR="/opt/env-agent-tools/bin" \
    UV_TOOL_DIR="/opt/tools/uv-installed" \
    VIRTUAL_ENV="/opt/venv"

RUN printf '%s\n' REPO_ENV_AGENT_STEP:0:bd28161506345d5db4fdb0e20031c4cd5fc2b5c049e78daf7e619e47c2bcb8dc; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels

RUN printf '%s\n' REPO_ENV_AGENT_STEP:1:2a68b7d77d02f6a8c47a8760783990f4f1747e05100b03b2070542eea892f279; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends git && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends git) || (sleep 2 && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends git))

RUN printf '%s\n' REPO_ENV_AGENT_STEP:2:2c616a68be81cf84899b6961a8923c320c8765412a0f852a3c623756a56fc70e; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pip && /opt/tools/pip/bin/python -m pip install --no-input pip==25.1.1 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pip/bin/pip /opt/env-agent-tools/bin/pip

RUN printf '%s\n' REPO_ENV_AGENT_STEP:3:ab16f35e35d09db788bbd10d9d84f94fa88b402b51e182244ea47fe38a827b3b; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python -m venv /opt/venv

RUN printf '%s\n' REPO_ENV_AGENT_STEP:4:f086cbad9c5c1957a8e1240a55eec04d9b7320ee0c45a7be83ffdc5c75d87eab; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/uv && /opt/tools/pip/bin/python -m pip --python /opt/tools/uv/bin/python install --no-input uv==0.6.17 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/uv/bin/uv /opt/env-agent-tools/bin/uv

RUN printf '%s\n' REPO_ENV_AGENT_STEP:5:582c552861db404d075979a496a7e265395bdd9f3bf2290dd05e794c3d70903d; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export UV_PYTHON_DOWNLOADS=manual; /opt/tools/uv/bin/uv python install 3.13

RUN printf '%s\n' REPO_ENV_AGENT_STEP:6:622ca8060174d6c7abb3292f93b08f885b136d0399d91d4ac050e61e5ae5285f; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/uv/bin/uv tool install --python-preference only-managed --python 3.13 tox --with tox-uv

RUN printf '%s\n' REPO_ENV_AGENT_STEP:7:a93764107c1c8e002af0f9bd026a7b0947387cbd2a936a874b622803420d24ef; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export UV_PYTHON_DOWNLOADS=manual; /opt/tools/uv/bin/uv python install --python-preference only-managed 3.11

RUN printf '%s\n' REPO_ENV_AGENT_STEP:8:9a5c700dcda8cbe8d1f0abc13148f5b35318cf7c1a38b20d50eee9ce78ec2041; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export UV_PROJECT_ENVIRONMENT=/opt/venv; export UV_PYTHON=/usr/local/bin/python; export UV_PYTHON_DOWNLOADS=never; /opt/tools/uv/bin/uv sync --python /usr/local/bin/python --group dev --group test

RUN printf '%s\n' REPO_ENV_AGENT_STEP:9:fa7348f452b7c978ef1a990f2a5c90d82c6bbbd9a376f5f21e0eea92a1eca53c; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; tox run -vv --notest --skip-missing-interpreters false -e 3.11

RUN printf '%s\n' REPO_ENV_AGENT_STEP:10:4b80a65f5a6b0ffc67694d2e10c0c73fd52e4b93d5850c9dbabc1c032711b6c5; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && cp -a /opt/env-agent-inputs/wheels/. /opt/env-agent-wheels/ # frozen-wheel-recipe:36f0cb4e33b915051f7614985f11fa1fae895c1216808373160e5b406639637e

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:11:7eb94df6f19c0e9ef7e25c955e0694f75d4afec2d29c29bf815215e34f020616; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export DIFF_AGAINST=HEAD; export PYTEST_ADDOPTS='-vv --durations=20'; export UV_NO_SYNC=1; /usr/local/bin/python - <<'REA_TOX_PREPARE'
# argv: ["tox", "run", "-e", "3.11"]
import os, pathlib, subprocess, tempfile
with tempfile.TemporaryDirectory(prefix="rea-tox-prepare-") as folder:
    pathlib.Path(folder, "sitecustomize.py").write_text('import importlib.machinery, importlib.util, os, sys\npaths = [p for p in sys.path if os.path.realpath(p) != os.path.realpath(os.path.dirname(__file__))]\nspec = importlib.machinery.PathFinder.find_spec("sitecustomize", paths)\nif spec is not None:\n    spec.loader.exec_module(importlib.util.module_from_spec(spec))\ndef _install_tox_setup_adapter(*, preparing=False):\n    """Reuse only a successful, unchanged tox-pdm dependency installation.\n\n    Embedded in preparation and loaded by the validation sitecustomize. Test\n    commands and tox environment/package setup retain their native behavior.\n    """\n    import hashlib\n    import importlib.metadata\n    import json\n    import os\n    from pathlib import Path\n    import sys\n    import time\n\n    argv = getattr(sys, \'orig_argv\', [])\n    if not (Path(sys.argv[0]).name in {\'tox\', \'tox.exe\'} or\n            any(argv[i:i + 2] == [\'-m\', \'tox\'] for i in range(len(argv) - 1))):\n        return\n    try:\n        from tox_pdm.plugin import PdmRunner\n        from tox.execute.api import Outcome\n        from tox.execute.request import ExecuteRequest\n    except ImportError:\n        return\n    if getattr(PdmRunner.execute, \'_repo_env_setup_adapter\', False):\n        return\n    original = PdmRunner.execute\n\n    def execute(self, cmd, stdin, show=None, cwd=None, run_id=\'\', executor=None):\n        def native():\n            return original(self, cmd, stdin, show, cwd, run_id, executor)\n        # Only tox-pdm\'s own dependency phase qualifies. Commands, commands_pre\n        # and custom executors must always execute, even if they invoke PDM.\n        if (run_id != \'install_deps\' or executor is not None or len(cmd) < 3\n                or str(cmd[0]) != self.options.pdm or list(cmd[1:3]) != [\'sync\', \'--no-self\']):\n            return native()\n        receipt = Path(self.env_dir) / \'.repo-env-pdm-setup.json\'\n        try:\n            root = Path(self.core[\'tox_root\'])\n            inputs = {}\n            for name in (\'pyproject.toml\', \'pdm.lock\', \'pdm.toml\', \'.pdm.toml\', \'tox.ini\', \'setup.cfg\', \'.pdm-python\'):\n                path = root / name\n                if path.exists():\n                    if path.stat().st_size > 8_000_000:\n                        return native()\n                    inputs[name] = hashlib.sha256(path.read_bytes()).hexdigest()\n            if \'pdm.lock\' not in inputs:\n                return native()\n            environment = self.environment_variables\n            policy = {k: v for k, v in environment.items()\n                      if k.startswith((\'PDM_\', \'PIP_\', \'UV_\')) or k == \'VIRTUAL_ENV\'}\n            for key in (\'PIP_CONSTRAINT\', \'PIP_BUILD_CONSTRAINT\', \'PIP_REQUIREMENT\',\n                        \'UV_CONSTRAINT\', \'UV_BUILD_CONSTRAINT\'):\n                for name in policy.get(key, \'\').split():\n                    path = Path(cwd or root) / name\n                    if not path.is_file() or path.stat().st_size > 8_000_000:\n                        return native()\n                    inputs[str(path)] = hashlib.sha256(path.read_bytes()).hexdigest()\n            identity = {\'command\': [str(arg) for arg in cmd], \'cwd\': str(cwd or root),\n                \'environment\': str(self.env_dir), \'policy\': policy, \'inputs\': inputs,\n                \'venv\': (Path(self.env_dir) / \'pyvenv.cfg\').read_text(),\n                \'tools\': {name: importlib.metadata.version(name) for name in (\'tox\', \'tox-pdm\')}}\n            key = hashlib.sha256(json.dumps(identity, sort_keys=True).encode()).hexdigest()\n            saved = json.loads(receipt.read_text()) if receipt.is_file() and receipt.stat().st_size < 4096 else {}\n        except (OSError, ValueError, KeyError, AttributeError, importlib.metadata.PackageNotFoundError):\n            return native()\n        if not preparing and saved == {\'schema_version\': 1, \'key\': key, \'exit_code\': 0}:\n            notice = \'[repo-env-setup] Reusing prepared PDM dependencies in \' + str(self.env_dir)\n            print(notice, file=sys.stderr, flush=True)\n            now = time.monotonic()\n            return Outcome(ExecuteRequest(cmd, Path(cwd or root), environment, stdin, run_id),\n                False, 0, \'\', notice + \'\\n\', now, now, [str(arg) for arg in cmd],\n                {\'repo_env_setup\': \'reused_preparation\', \'receipt_sha256\': key})\n        # Never retain an earlier success if a new preparation fails.\n        receipt.unlink(missing_ok=True)\n        outcome = native()\n        if preparing and outcome.exit_code == 0:\n            receipt.write_text(json.dumps({\'schema_version\': 1, \'key\': key, \'exit_code\': 0}))\n        return outcome\n\n    execute._repo_env_setup_adapter = True\n    PdmRunner.execute = execute\n\n_install_tox_setup_adapter(preparing=True)\n')
    env = dict(os.environ)
    env["PYTHONPATH"] = os.pathsep.join([folder, env.get("PYTHONPATH", "")]).rstrip(os.pathsep)
    raise SystemExit(subprocess.call(['tox', 'run', '-e', '3.11', '--notest'], env=env))
REA_TOX_PREPARE
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:12:c407735c453e698c9d149f3d0baa75c4c6d6825931e95ece6025310f60d09f13; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/pip/bin/python -m pip --python /workspace/.tox/3.11/bin/python install --no-input uv==0.4.18 && /opt/tools/pip/bin/python -m pip --python /workspace/.tox/3.11/bin/python check

RUN printf '%s\n' REPO_ENV_AGENT_STEP:13:a215e65d60888ad9bbaf4c3db4aa1212d3249a1a6faec95b390d210b6fc55ba4; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/pip/bin/python -m pip --python /workspace/.tox/3.11/bin/python install --no-input tox==4.21.2 && /opt/tools/pip/bin/python -m pip --python /workspace/.tox/3.11/bin/python check

RUN printf '%s\n' REPO_ENV_AGENT_STEP:14:e5d3d17588809eab70c2b9f099152aea24e47dbb870825390dea74d3beb662d7; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/pip/bin/python -m pip --python /workspace/.tox/3.11/bin/python install --no-input virtualenv==20.26.6 && /opt/tools/pip/bin/python -m pip --python /workspace/.tox/3.11/bin/python check

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:15:cba29c25c9d19bd50bcc1d7522635dbe1f9bfadfd2fb347c12dc9f76c47a75c6; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; # REA_RESOLVER_POLICY {"before": "2024-10-01", "policy": "exclude_newer", "target": {"behavior_ids": ["behavior:3a5a086f7ebf97cb"], "changes": "Selection of packages installed by future resolver invocations", "does_not_change": ["installed executable version", "interpreter request parsing", "exit code translation in the running executable"], "executable": "/workspace/.tox/3.11/bin/uv", "id": "resolver:34488f7b8f3aeaaf", "identity": "logged_command; executable support is checked during provisioning", "nodeids": ["tests/test_tox_uv_installer.py::test_uv_install_in_ci_seed"], "policies": ["exclude_newer"], "reporter_python": "/workspace/.tox/3.11/bin/python", "scope": "test process and descendants that inherit the policy environment variable", "subcommand": ["venv"]}, "target_id": "resolver:34488f7b8f3aeaaf", "value": "2024-10-01", "variable": "UV_EXCLUDE_NEWER"}
/usr/local/bin/python -c 'import json, pathlib, subprocess
r = subprocess.run(['"'"'/workspace/.tox/3.11/bin/uv'"'"', '"'"'venv'"'"', '"'"'--help'"'"'], capture_output=True, text=True, timeout=30)
help_text = r.stdout + r.stderr
if r.returncode or '"'"'--exclude-newer'"'"' not in help_text or '"'"'UV_EXCLUDE_NEWER'"'"' not in help_text:
    raise SystemExit("Selected resolver does not advertise this policy: UV_EXCLUDE_NEWER")
print('"'"'{"resolver_policy_preflight": {"executable": "/workspace/.tox/3.11/bin/uv", "subcommand": ["venv"], "variable": "UV_EXCLUDE_NEWER", "value": "2024-10-01"}}'"'"')
'
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:16:fa1ba33d7347867019afb774ad0178b78213864b897d9390ee5eb6d004f88bef; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/pip/bin/python -m pip --python /workspace/.tox/3.11/bin/python install --no-input coverage==7.10.6 pytest-cov==5.0.0 && /opt/tools/pip/bin/python -m pip --python /workspace/.tox/3.11/bin/python check

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:17:3282bb7f3b32822d5dca97da76824fc3d9da245dbdfc051b6fa3dc55a789959c; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
from pip._vendor.packaging.specifiers import SpecifierSet
version = subprocess.check_output(['/opt/venv/bin/python', '-c',
    'import platform; print(platform.python_version())'], text=True).strip()
if version.split('.')[:2] != ['3', '11']: raise RuntimeError(('Python version changed', version))
constraints = ['>=3.9']
if not any(version in SpecifierSet(spec) for spec in constraints): raise RuntimeError(('requires-python violated', version))
PY
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:18:b226dfb98a723715d8e2dc85ff5a51ef663e4497d03e44374fe93523ae856980; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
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

RUN printf '%s\n' REPO_ENV_AGENT_STEP:19:0220067403ca0d6b476f14163f25b12dc4eb7baeb2d55f7bb19f2003027fbd86; test -x /opt/tools/uv/bin/uv && /opt/tools/uv/bin/uv --version >/dev/null && test -x /opt/venv/bin/python && /opt/venv/bin/python --version >/dev/null
CMD ["/opt/venv/bin/python", "--version"]
