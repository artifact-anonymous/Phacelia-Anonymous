# syntax=docker/dockerfile:1
FROM python:3.10-slim-bookworm@sha256:5be5aaecb962a41567bc8041f1e9e3432cb085b037fe057f9a562630b2e4b370
LABEL org.opencontainers.image.revision="070b339b67d64773fbfdf296a52a334fa27af2ac"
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
    VIRTUAL_ENV="/opt/venv"

RUN printf '%s\n' REPO_ENV_AGENT_STEP:0:bd28161506345d5db4fdb0e20031c4cd5fc2b5c049e78daf7e619e47c2bcb8dc; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels

RUN printf '%s\n' REPO_ENV_AGENT_STEP:1:097556d5251ec6312b9ba78a69d646f92fc68f0c5bcd9b2880b6a1e916f9e90f; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends make && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends make) || (sleep 2 && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends make))

RUN printf '%s\n' REPO_ENV_AGENT_STEP:2:2c616a68be81cf84899b6961a8923c320c8765412a0f852a3c623756a56fc70e; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pip && /opt/tools/pip/bin/python -m pip install --no-input pip==25.1.1 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pip/bin/pip /opt/env-agent-tools/bin/pip

RUN printf '%s\n' REPO_ENV_AGENT_STEP:3:ab16f35e35d09db788bbd10d9d84f94fa88b402b51e182244ea47fe38a827b3b; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python -m venv /opt/venv

RUN printf '%s\n' REPO_ENV_AGENT_STEP:4:5e12c9bd131e3e8fe7c730c1aa0e4a307fc262ed787dc458752cc89ea62639f7; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/poetry && /opt/tools/pip/bin/python -m pip --python /opt/tools/poetry/bin/python install --no-input poetry==1.7.1 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/poetry/bin/poetry /opt/env-agent-tools/bin/poetry

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:5:ec842e815b1bc766594aa2f9cd0d5b6e7f3096f577f96a1d59b8fd870d6a3adf; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/poetry/bin/python -c 'def runtime_tool_probe(tool, modules):
    """Import installed network/installer paths without making network requests."""
    import importlib
    import importlib.metadata as metadata
    import json
    import sys

    dist = metadata.distribution(tool)
    files = {str(p) for p in dist.files or []}
    selected = [name for name in modules if name.replace('"'"'.'"'"', '"'"'/'"'"') + '"'"'.py'"'"' in files
                or name.replace('"'"'.'"'"', '"'"'/'"'"') + '"'"'/__init__.py'"'"' in files]
    record = {'"'"'kind'"'"': '"'"'tool_keypath'"'"', '"'"'tool'"'"': tool, '"'"'version'"'"': dist.version,
              '"'"'python'"'"': sys.executable, '"'"'environment'"'"': sys.prefix, '"'"'modules'"'"': selected,
              '"'"'status'"'"': '"'"'checking'"'"' if selected else '"'"'unsupported_keypath'"'"'}
    print(json.dumps(record), flush=True)
    try:
        for name in selected:
            importlib.import_module(name)
    except Exception:
        # Preserve the real exception and enough installed ownership to tell a
        # removed submodule apart from a missing distribution.
        print(json.dumps({'"'"'kind'"'"': '"'"'tool_dependency_inventory'"'"', '"'"'python'"'"': sys.executable,
            '"'"'environment'"'"': sys.prefix, '"'"'packages'"'"': sorted(
                [{'"'"'name'"'"': d.metadata['"'"'Name'"'"'], '"'"'version'"'"': d.version} for d in metadata.distributions()],
                key=lambda d: d['"'"'name'"'"'].lower())}), flush=True)
        raise
    record['"'"'status'"'"'] = '"'"'passed'"'"' if selected else '"'"'unsupported_keypath'"'"'
    print(json.dumps(record), flush=True)

runtime_tool_probe('"'"'poetry'"'"', ['"'"'poetry.utils.authenticator'"'"', '"'"'poetry.repositories.http_repository'"'"'])'
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:6:63ca76210e9676be8afe7a849947d0127947df2e10264d9089ad52d52085bc22; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /opt/tools/pip/bin/python -m pip --python /opt/tools/poetry/bin/python install --no-input --upgrade --upgrade-strategy eager cachecontrol==0.14.4 poetry-core==1.9.1 poetry==1.8.5 && /opt/tools/pip/bin/python -m pip --python /opt/tools/poetry/bin/python check

RUN <<'REPO_ENV_STEP'
cd /workspace/libs/langgraph; printf '%s\n' REPO_ENV_AGENT_STEP:7:4923a21ebafb11c0941c3d8d1243627ada74fc532626e12ab05fd6672f1b584c; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export POETRY_VERSION=1.7.1; # REA_POETRY_PREFLIGHT_V1
/opt/tools/poetry/bin/python - <<'REA_PREFLIGHT'
def official_artifact_status(name, version, locked_files):
    """Absence in an authoritative release listing, never a wheel-tag inference."""
    import json
    import urllib.error
    import urllib.parse
    import urllib.request
    url = 'https://pypi.org/pypi/' + urllib.parse.quote(name, safe='') + '/' + urllib.parse.quote(version, safe='') + '/json'
    result = {'url': url, 'package': name, 'version': version, 'locked_files': locked_files}
    try:
        with urllib.request.urlopen(url, timeout=20) as response:
            release = json.load(response)
        files = release['urls']
        if not isinstance(files, list) or any(not isinstance(f, dict) or not isinstance(f.get('digests'), dict) for f in files):
            raise ValueError('Invalid official release listing')
        hashes = {f.get('digests', {}).get('sha256') for f in files}
        expected = {f['hash'][len('sha256:'):] for f in locked_files
                    if isinstance(f.get('hash'), str) and f['hash'].startswith('sha256:')}
        status = ('release_files_absent' if not files else 'locked_artifacts_absent'
                  if expected and not expected.intersection(hashes) else 'original_artifact_present')
        return {**result, 'status': status, 'published_files': len(files),
                'missing_confirmed': status != 'original_artifact_present'}
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return {**result, 'status': 'release_absent', 'http_status': 404, 'missing_confirmed': True}
        return {**result, 'status': 'unconfirmed', 'http_status': exc.code, 'missing_confirmed': False}
    except (OSError, ValueError, KeyError, TypeError) as exc:
        return {**result, 'status': 'unconfirmed', 'error': type(exc).__name__, 'missing_confirmed': False}


def locked_poetry_selection(args):
    import re
    import subprocess
    from pathlib import Path
    from poetry.factory import Factory
    from packaging.utils import canonicalize_name

    preview = subprocess.run(['/opt/tools/poetry/bin/poetry', '--no-ansi', 'install',
        '--dry-run', '-vv', '--no-root', *[a for a in args if a != '--no-root']],
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=60)
    if preview.returncode:
        print(preview.stdout, flush=True)
        raise RuntimeError('Poetry locked selection failed before installation')
    poetry = Factory().create_poetry(Path.cwd())
    packages = poetry.locker.locked_repository().packages
    selected = {}
    for line in preview.stdout.splitlines():
        operation = re.search(r'(?:Installing|Updating|Downgrading) ([A-Za-z0-9_.-]+) \(([^)]+)\)', line)
        if not operation or re.search(r'(?i)Skipped.*Not required', line):
            continue
        name, display = operation.groups()
        version = display.split(' -> ')[-1].split()[0]
        name = canonicalize_name(name)
        matches = [p for p in packages if p.name == name and str(p.version) == version]
        if len(matches) != 1 or name in selected and selected[name] != matches[0]:
            raise RuntimeError('Ambiguous locked selection for ' + name)
        selected[name] = matches[0]
    if not selected and packages:
        raise RuntimeError('Poetry preview did not expose its locked selection')
    return poetry, selected


def poetry_artifact_context(package, pool):
    from urllib.parse import urlsplit, urlunsplit

    def safe_url(value):
        if not isinstance(value, str):
            return None
        try:
            parts = urlsplit(value)
            return urlunsplit((parts.scheme, parts.netloc.rsplit('@', 1)[-1], parts.path, '', ''))
        except ValueError:
            return None

    result = {'name': package.name, 'version': str(package.version),
              'source_type': package.source_type or 'index',
              'source_reference': package.source_reference,
              'locked_files': [dict(f) for f in package.files[:100]],
              'locked_files_total': len(package.files)}
    if package.source_type in {'git', 'directory', 'file', 'url'}:
        result['source_url'] = safe_url(getattr(package, 'source_url', None))
        return result, None
    if package.source_reference:
        repository = pool.repository(package.source_reference)
    elif pool.has_repository('pypi'):
        repository = pool.repository('pypi')
    else:
        repository = pool.repositories[0]
    name = getattr(repository, 'name', None)
    result.update(repository=name if isinstance(name, str) else None,
                  source_url=safe_url(getattr(repository, 'url', None)))
    return result, repository


def inspect_poetry_artifact(package, pool, env):
    from poetry.utils.wheel import Wheel
    result, repository = poetry_artifact_context(package, pool)
    if repository is None:
        # Direct artifacts retain their source and defer validation to installation.
        return {**result, 'status': 'direct_source'}
    links = repository.find_links_for_package(package)
    locked_hashes = {f['hash'] for f in package.files}
    candidates, records, rejected = [], [], {}
    for link in links:
        hashes = {kind + ':' + value for kind, value in link.hashes.items()}
        reason = ('wheel_platform_mismatch' if link.is_wheel and not Wheel(link.filename).is_supported_by_environment(env)
                  else 'unsupported_format' if not link.is_wheel and not link.is_sdist
                  else 'lock_hash_mismatch' if locked_hashes and hashes and not locked_hashes.intersection(hashes)
                  else None)
        if reason:
            rejected[reason] = rejected.get(reason, 0) + 1
        else:
            candidates.append(link)
        if len(records) < 50:
            records.append({'filename': link.filename, 'reported_hashes': sorted(hashes),
                            'decision': reason or 'candidate',
                            'hash_check': 'metadata_match' if locked_hashes.intersection(hashes)
                            else 'metadata_mismatch' if locked_hashes and hashes else 'deferred_to_installer'})
    official = {}
    if not candidates and (result.get('source_url') or '').rstrip('/') in {'https://pypi.org/simple', 'https://pypi.org'}:
        official['official_availability'] = official_artifact_status(result['name'], result['version'], [dict(f) for f in package.files])
    return {**result, **official, 'candidates': len(candidates), 'raw_candidates': len(links),
            'candidate_records': records, 'candidate_records_truncated': len(links) > len(records),
            'rejected_candidates': rejected,
            'reason': 'no_index_candidates' if not links else 'all_candidates_rejected' if not candidates else None,
            'status': 'available' if candidates else 'unavailable',
            'source_build': bool(candidates) and not any(link.is_wheel for link in candidates)}


def runtime_poetry_preflight(args, skip_packages, receipt):
    import json
    import os
    import signal
    from concurrent.futures import ThreadPoolExecutor, as_completed
    from pathlib import Path
    from poetry.utils.env import VirtualEnv
    from requests.exceptions import RequestException, SSLError

    results, selected = [], {}

    def record(status, failure=None):
        document = {'status': status, 'packages': list(results), 'selected_count': len(selected),
                    'checked_count': len(results),
                    'deferred_packages': sorted(set(selected).intersection(skip_packages)),
                    'source_builds': [p['name'] for p in results if p.get('source_build')]}
        if failure:
            document['failure'] = failure
        try:
            target = Path(receipt)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(json.dumps(document), encoding='utf-8')
            receipt_status = 'written'
        except OSError as exc:
            receipt_status = type(exc).__name__
        if status != 'metadata_checked':
            # Export failure evidence before terminating worker threads. Container
            # cleanup must not erase the only copy of candidate/source diagnostics.
            print('[dependency-preflight] evidence: ' + json.dumps({
                key: value for key, value in {**document, 'receipt_status': receipt_status}.items()
                if key != 'packages'}), flush=True)
        elif receipt_status != 'written':
            raise RuntimeError('Cannot persist preflight receipt: ' + receipt_status)

    def expired(*unused):
        record('network_failure', {'reason': 'metadata_timeout', 'availability': 'unconfirmed'})
        print('[dependency-preflight] network_failure: metadata inspection exceeded 180 seconds; '
              'artifact availability remains unconfirmed', flush=True)
        os._exit(75)

    def failed_exception(exc, package=None):
        status = getattr(getattr(exc, 'response', None), 'status_code', None)
        category = ('authentication_or_certificate_failure' if isinstance(exc, SSLError) or status in {401, 403, 407}
                    else 'network_failure' if isinstance(exc, (RequestException, OSError)) else 'adapter_failure')
        context = {}
        if package is not None:
            try:
                context, _ = poetry_artifact_context(package, poetry.pool)
            except Exception:
                context = {'name': package.name, 'version': str(package.version)}
        record(category, {**context, 'exception_type': type(exc).__name__, 'http_status': status,
                          'availability': 'unconfirmed'})
        print('[dependency-preflight] ' + category + ': cannot inspect ' +
              (package.name if package is not None else 'locked selection') +
              ' (' + type(exc).__name__ + '); availability unconfirmed', flush=True)
        os._exit(75)

    # Bound repository retries and thread shutdowns, including a slow repository.
    signal.signal(signal.SIGALRM, expired)
    signal.alarm(180)
    try:
        poetry, selected = locked_poetry_selection(args)
    except Exception as exc:
        failed_exception(exc)
        return
    if skip_packages:
        skip_packages = [*skip_packages, *[name for name in selected if name.startswith('nvidia-') or name in {'triton', 'pytorch-triton'}]]
    env = VirtualEnv(Path('/opt/venv'))
    print('[dependency-preflight] Checking selected dependency metadata: ' + str(len(selected)), flush=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        futures = {pool.submit(inspect_poetry_artifact, p, poetry.pool, env): p
                   for name, p in selected.items() if name not in skip_packages}
        for future in as_completed(futures):
            package = futures[future]
            try:
                item = future.result()
            except Exception as exc:
                failed_exception(exc, package)
                return
            # Keep full candidate evidence for failures, compact successful checks.
            results.append({key: value for key, value in item.items()
                            if key not in {'candidate_records', 'locked_files'}})
            if item['status'] == 'unavailable':
                record('unavailable', item)
                print('Unable to find installation candidates for ' + package.name + ' (' + str(package.version) +
                      ') during metadata preflight; immutable lock and configured source retained', flush=True)
                os._exit(1)
    record('metadata_checked')
    signal.alarm(0)
    print('[dependency-preflight] Metadata checks completed before dependency downloads', flush=True)

runtime_poetry_preflight(['--with', 'dev'], [], '/opt/env-agent-preflight/ci-test-prereq-01-38a00ec9.json')
REA_PREFLIGHT
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:8:0101999b0cb90e3269ab08dbef04ebccd21f3b2569498d0466ed0c294799788e; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; if /usr/local/bin/python -c 'import json,sys; sys.exit(0 if json.load(open('"'"'/opt/env-agent-preflight/ci-test-prereq-01-38a00ec9.json'"'"'))['"'"'source_builds'"'"'] else 1)'; then mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends build-essential && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends build-essential) || (sleep 2 && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends build-essential)); fi

RUN cd /workspace/libs/langgraph; printf '%s\n' REPO_ENV_AGENT_STEP:9:515eb1666ca2c3aa62a869ebf9ef46a41bc464b473a1f3b4117471949dcad3ef; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export POETRY_VERSION=1.7.1; poetry install --with dev

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:10:ccd76085a2830ee41e8bcafcf195c23932478d1dd13d8b67035e9ea34c59578e; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export POETRY_INSTALLER_MAX_WORKERS=4; export POETRY_NO_INTERACTION=1; export POETRY_VIRTUALENVS_CREATE=false; # REA_POETRY_PREFLIGHT_V1
/opt/tools/poetry/bin/python - <<'REA_PREFLIGHT'
def official_artifact_status(name, version, locked_files):
    """Absence in an authoritative release listing, never a wheel-tag inference."""
    import json
    import urllib.error
    import urllib.parse
    import urllib.request
    url = 'https://pypi.org/pypi/' + urllib.parse.quote(name, safe='') + '/' + urllib.parse.quote(version, safe='') + '/json'
    result = {'url': url, 'package': name, 'version': version, 'locked_files': locked_files}
    try:
        with urllib.request.urlopen(url, timeout=20) as response:
            release = json.load(response)
        files = release['urls']
        if not isinstance(files, list) or any(not isinstance(f, dict) or not isinstance(f.get('digests'), dict) for f in files):
            raise ValueError('Invalid official release listing')
        hashes = {f.get('digests', {}).get('sha256') for f in files}
        expected = {f['hash'][len('sha256:'):] for f in locked_files
                    if isinstance(f.get('hash'), str) and f['hash'].startswith('sha256:')}
        status = ('release_files_absent' if not files else 'locked_artifacts_absent'
                  if expected and not expected.intersection(hashes) else 'original_artifact_present')
        return {**result, 'status': status, 'published_files': len(files),
                'missing_confirmed': status != 'original_artifact_present'}
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return {**result, 'status': 'release_absent', 'http_status': 404, 'missing_confirmed': True}
        return {**result, 'status': 'unconfirmed', 'http_status': exc.code, 'missing_confirmed': False}
    except (OSError, ValueError, KeyError, TypeError) as exc:
        return {**result, 'status': 'unconfirmed', 'error': type(exc).__name__, 'missing_confirmed': False}


def locked_poetry_selection(args):
    import re
    import subprocess
    from pathlib import Path
    from poetry.factory import Factory
    from packaging.utils import canonicalize_name

    preview = subprocess.run(['/opt/tools/poetry/bin/poetry', '--no-ansi', 'install',
        '--dry-run', '-vv', '--no-root', *[a for a in args if a != '--no-root']],
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=60)
    if preview.returncode:
        print(preview.stdout, flush=True)
        raise RuntimeError('Poetry locked selection failed before installation')
    poetry = Factory().create_poetry(Path.cwd())
    packages = poetry.locker.locked_repository().packages
    selected = {}
    for line in preview.stdout.splitlines():
        operation = re.search(r'(?:Installing|Updating|Downgrading) ([A-Za-z0-9_.-]+) \(([^)]+)\)', line)
        if not operation or re.search(r'(?i)Skipped.*Not required', line):
            continue
        name, display = operation.groups()
        version = display.split(' -> ')[-1].split()[0]
        name = canonicalize_name(name)
        matches = [p for p in packages if p.name == name and str(p.version) == version]
        if len(matches) != 1 or name in selected and selected[name] != matches[0]:
            raise RuntimeError('Ambiguous locked selection for ' + name)
        selected[name] = matches[0]
    if not selected and packages:
        raise RuntimeError('Poetry preview did not expose its locked selection')
    return poetry, selected


def poetry_artifact_context(package, pool):
    from urllib.parse import urlsplit, urlunsplit

    def safe_url(value):
        if not isinstance(value, str):
            return None
        try:
            parts = urlsplit(value)
            return urlunsplit((parts.scheme, parts.netloc.rsplit('@', 1)[-1], parts.path, '', ''))
        except ValueError:
            return None

    result = {'name': package.name, 'version': str(package.version),
              'source_type': package.source_type or 'index',
              'source_reference': package.source_reference,
              'locked_files': [dict(f) for f in package.files[:100]],
              'locked_files_total': len(package.files)}
    if package.source_type in {'git', 'directory', 'file', 'url'}:
        result['source_url'] = safe_url(getattr(package, 'source_url', None))
        return result, None
    if package.source_reference:
        repository = pool.repository(package.source_reference)
    elif pool.has_repository('pypi'):
        repository = pool.repository('pypi')
    else:
        repository = pool.repositories[0]
    name = getattr(repository, 'name', None)
    result.update(repository=name if isinstance(name, str) else None,
                  source_url=safe_url(getattr(repository, 'url', None)))
    return result, repository


def inspect_poetry_artifact(package, pool, env):
    from poetry.utils.wheel import Wheel
    result, repository = poetry_artifact_context(package, pool)
    if repository is None:
        # Direct artifacts retain their source and defer validation to installation.
        return {**result, 'status': 'direct_source'}
    links = repository.find_links_for_package(package)
    locked_hashes = {f['hash'] for f in package.files}
    candidates, records, rejected = [], [], {}
    for link in links:
        hashes = {kind + ':' + value for kind, value in link.hashes.items()}
        reason = ('wheel_platform_mismatch' if link.is_wheel and not Wheel(link.filename).is_supported_by_environment(env)
                  else 'unsupported_format' if not link.is_wheel and not link.is_sdist
                  else 'lock_hash_mismatch' if locked_hashes and hashes and not locked_hashes.intersection(hashes)
                  else None)
        if reason:
            rejected[reason] = rejected.get(reason, 0) + 1
        else:
            candidates.append(link)
        if len(records) < 50:
            records.append({'filename': link.filename, 'reported_hashes': sorted(hashes),
                            'decision': reason or 'candidate',
                            'hash_check': 'metadata_match' if locked_hashes.intersection(hashes)
                            else 'metadata_mismatch' if locked_hashes and hashes else 'deferred_to_installer'})
    official = {}
    if not candidates and (result.get('source_url') or '').rstrip('/') in {'https://pypi.org/simple', 'https://pypi.org'}:
        official['official_availability'] = official_artifact_status(result['name'], result['version'], [dict(f) for f in package.files])
    return {**result, **official, 'candidates': len(candidates), 'raw_candidates': len(links),
            'candidate_records': records, 'candidate_records_truncated': len(links) > len(records),
            'rejected_candidates': rejected,
            'reason': 'no_index_candidates' if not links else 'all_candidates_rejected' if not candidates else None,
            'status': 'available' if candidates else 'unavailable',
            'source_build': bool(candidates) and not any(link.is_wheel for link in candidates)}


def runtime_poetry_preflight(args, skip_packages, receipt):
    import json
    import os
    import signal
    from concurrent.futures import ThreadPoolExecutor, as_completed
    from pathlib import Path
    from poetry.utils.env import VirtualEnv
    from requests.exceptions import RequestException, SSLError

    results, selected = [], {}

    def record(status, failure=None):
        document = {'status': status, 'packages': list(results), 'selected_count': len(selected),
                    'checked_count': len(results),
                    'deferred_packages': sorted(set(selected).intersection(skip_packages)),
                    'source_builds': [p['name'] for p in results if p.get('source_build')]}
        if failure:
            document['failure'] = failure
        try:
            target = Path(receipt)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(json.dumps(document), encoding='utf-8')
            receipt_status = 'written'
        except OSError as exc:
            receipt_status = type(exc).__name__
        if status != 'metadata_checked':
            # Export failure evidence before terminating worker threads. Container
            # cleanup must not erase the only copy of candidate/source diagnostics.
            print('[dependency-preflight] evidence: ' + json.dumps({
                key: value for key, value in {**document, 'receipt_status': receipt_status}.items()
                if key != 'packages'}), flush=True)
        elif receipt_status != 'written':
            raise RuntimeError('Cannot persist preflight receipt: ' + receipt_status)

    def expired(*unused):
        record('network_failure', {'reason': 'metadata_timeout', 'availability': 'unconfirmed'})
        print('[dependency-preflight] network_failure: metadata inspection exceeded 180 seconds; '
              'artifact availability remains unconfirmed', flush=True)
        os._exit(75)

    def failed_exception(exc, package=None):
        status = getattr(getattr(exc, 'response', None), 'status_code', None)
        category = ('authentication_or_certificate_failure' if isinstance(exc, SSLError) or status in {401, 403, 407}
                    else 'network_failure' if isinstance(exc, (RequestException, OSError)) else 'adapter_failure')
        context = {}
        if package is not None:
            try:
                context, _ = poetry_artifact_context(package, poetry.pool)
            except Exception:
                context = {'name': package.name, 'version': str(package.version)}
        record(category, {**context, 'exception_type': type(exc).__name__, 'http_status': status,
                          'availability': 'unconfirmed'})
        print('[dependency-preflight] ' + category + ': cannot inspect ' +
              (package.name if package is not None else 'locked selection') +
              ' (' + type(exc).__name__ + '); availability unconfirmed', flush=True)
        os._exit(75)

    # Bound repository retries and thread shutdowns, including a slow repository.
    signal.signal(signal.SIGALRM, expired)
    signal.alarm(180)
    try:
        poetry, selected = locked_poetry_selection(args)
    except Exception as exc:
        failed_exception(exc)
        return
    if skip_packages:
        skip_packages = [*skip_packages, *[name for name in selected if name.startswith('nvidia-') or name in {'triton', 'pytorch-triton'}]]
    env = VirtualEnv(Path('/opt/venv'))
    print('[dependency-preflight] Checking selected dependency metadata: ' + str(len(selected)), flush=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        futures = {pool.submit(inspect_poetry_artifact, p, poetry.pool, env): p
                   for name, p in selected.items() if name not in skip_packages}
        for future in as_completed(futures):
            package = futures[future]
            try:
                item = future.result()
            except Exception as exc:
                failed_exception(exc, package)
                return
            # Keep full candidate evidence for failures, compact successful checks.
            results.append({key: value for key, value in item.items()
                            if key not in {'candidate_records', 'locked_files'}})
            if item['status'] == 'unavailable':
                record('unavailable', item)
                print('Unable to find installation candidates for ' + package.name + ' (' + str(package.version) +
                      ') during metadata preflight; immutable lock and configured source retained', flush=True)
                os._exit(1)
    record('metadata_checked')
    signal.alarm(0)
    print('[dependency-preflight] Metadata checks completed before dependency downloads', flush=True)

runtime_poetry_preflight(['--no-interaction'], [], '/opt/env-agent-preflight/install-project-7a61252a.json')
REA_PREFLIGHT
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:11:22da27de42b0ba75455b5576e485d10b18c39d9b68cbe3308f9c26451e2502cc; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; if /usr/local/bin/python -c 'import json,sys; sys.exit(0 if json.load(open('"'"'/opt/env-agent-preflight/install-project-7a61252a.json'"'"'))['"'"'source_builds'"'"'] else 1)'; then mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends build-essential && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends build-essential) || (sleep 2 && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-missing --no-install-recommends build-essential)); fi

RUN printf '%s\n' REPO_ENV_AGENT_STEP:12:11520654df98c23c99aee59609c5d68dd9f3772ebc3ba9b95c4a473ca69b89ed; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export POETRY_INSTALLER_MAX_WORKERS=4; export POETRY_NO_INTERACTION=1; export POETRY_VIRTUALENVS_CREATE=false; /opt/tools/poetry/bin/poetry install --no-interaction

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:13:72de741e077b608a2d51ddfd1c332bf983b8f7096817455d2d11762664abca89; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
from pip._vendor.packaging.specifiers import SpecifierSet
version = subprocess.check_output(['/opt/venv/bin/python', '-c',
    'import platform; print(platform.python_version())'], text=True).strip()
if version.split('.')[:2] != ['3', '10']: raise RuntimeError(('Python version changed', version))
constraints = ['<4.0,>=3.10.0']
if not any(version in SpecifierSet(spec) for spec in constraints): raise RuntimeError(('requires-python violated', version))
PY
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:14:0eb9510050806740897886ada8086f3f24a8faef33c4c2cba16705fbb6642fb7; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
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

RUN printf '%s\n' REPO_ENV_AGENT_STEP:15:18ef795b6951f9c137202fe9adb5539d2129acf7704d6efc5d97683448f4c84b; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && cp -a /opt/env-agent-inputs/wheels/. /opt/env-agent-wheels/ # frozen-wheel-recipe:e2ee6a8f9444075ee6ab3771069485caa0e3c20feaaa5d46e0cf60d9aa9b6e67

RUN printf '%s\n' REPO_ENV_AGENT_STEP:16:ccc94309cd4c110db14ea5718d18eacb75330e5771c59e1e10de715d9b691d8b; test -x /opt/tools/poetry/bin/poetry && /opt/tools/poetry/bin/poetry --version >/dev/null && test -x /opt/venv/bin/python && /opt/venv/bin/python --version >/dev/null
CMD ["/opt/venv/bin/python", "--version"]
