# syntax=docker/dockerfile:1
FROM python:3.12-slim-bookworm@sha256:632b142d1919e68b62ff253ce73cec78dc0ea7ae7809f096f50e36311ac3d0b2 AS rea-python-base
USER 0:0
LABEL org.opencontainers.image.revision="4dcdd6a378d82329c1375fcca140d8ff159e93b6"
WORKDIR /workspace
COPY source/ /workspace/
COPY inputs/ /opt/env-agent-inputs/
FROM rea-python-base AS rea-ci-base
SHELL ["/bin/bash", "-euo", "pipefail", "-c"]

ENV PATH="/opt/env-agent-tools/bin:/opt/venv/bin:/usr/local/bin:/usr/local/sbin:/usr/sbin:/usr/bin:/sbin:/bin:/opt/env-agent-pipx/bin" \
    PIPX_BIN_DIR="/opt/env-agent-pipx/bin" \
    POETRY_VERSION="1.8.2" \
    SHELL="/bin/bash" \
    VIRTUAL_ENV="/opt/venv"


FROM rea-ci-base AS rea-ci-step-0
RUN printf '%s\n' REPO_ENV_AGENT_STEP:0:bd28161506345d5db4fdb0e20031c4cd5fc2b5c049e78daf7e619e47c2bcb8dc; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels

FROM rea-ci-step-0 AS rea-ci-step-1
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:1:b62727eff3bfa669965ae726e265b784a8cb102bcd78d752d9025ed060a6d50e; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; install -d /opt/env-agent-preflight/shims && printf %s '#!/usr/local/bin/python -I
import re
PROBE_IMPORT_ENV = {'"'"'PYTHONPATH'"'"': '"'"''"'"', '"'"'PYTHONHOME'"'"': '"'"''"'"', '"'"'PYTHONNOUSERSITE'"'"': '"'"'1'"'"'}
def official_artifact_status(name, version, locked_files):
    """Absence in an authoritative release listing, never a wheel-tag inference."""
    import json
    import re
    import urllib.error
    import urllib.parse
    import urllib.request
    url = '"'"'https://pypi.org/pypi/'"'"' + urllib.parse.quote(name, safe='"'"''"'"') + '"'"'/'"'"' + urllib.parse.quote(version, safe='"'"''"'"') + '"'"'/json'"'"'
    result = {'"'"'url'"'"': url, '"'"'package'"'"': name, '"'"'version'"'"': version, '"'"'locked_files'"'"': locked_files,
              '"'"'scope'"'"': '"'"'official_release_listing'"'"', '"'"'direct_artifact_availability'"'"': '"'"'unchecked'"'"'}
    try:
        with urllib.request.urlopen(url, timeout=20) as response:
            release = json.load(response)
        files = release['"'"'urls'"'"']
        if not isinstance(files, list) or any(not isinstance(f, dict) or not isinstance(f.get('"'"'digests'"'"'), dict)
                or not isinstance(f['"'"'digests'"'"'].get('"'"'sha256'"'"'), str)
                or not re.fullmatch(r'"'"'[a-fA-F0-9]{64}'"'"', f['"'"'digests'"'"']['"'"'sha256'"'"']) for f in files):
            raise ValueError('"'"'Invalid official release listing'"'"')
        hashes = {f['"'"'digests'"'"']['"'"'sha256'"'"'].lower() for f in files}
        expected = {f['"'"'hash'"'"'][len('"'"'sha256:'"'"'):].lower() for f in locked_files
                    if isinstance(f.get('"'"'hash'"'"'), str) and re.fullmatch(r'"'"'sha256:[a-fA-F0-9]{64}'"'"', f['"'"'hash'"'"'])}
        status = ('"'"'release_files_absent'"'"' if not files else '"'"'locked_artifacts_absent'"'"'
                  if expected and not expected.intersection(hashes) else '"'"'original_artifact_present'"'"')
        # A release can publish files with different interpreter requirements.
        # An omitted file constraint leaves that artifact unrestricted.
        from packaging.utils import canonicalize_name, canonicalize_version
        info = release.get('"'"'info'"'"') or {}
        metadata = {}
        if (status == '"'"'original_artifact_present'"'"' and canonicalize_name(info.get('"'"'name'"'"') or '"'"''"'"') == canonicalize_name(name)
                and isinstance(info.get('"'"'version'"'"'), str) and canonicalize_version(info['"'"'version'"'"']) == canonicalize_version(version)):
            eligible = [f for f in files if not expected or f['"'"'digests'"'"']['"'"'sha256'"'"'].lower() in expected]
            ranges = [f.get('"'"'requires_python'"'"') or '"'"''"'"' for f in eligible]
            if ranges and all(isinstance(value, str) and value for value in ranges):
                metadata['"'"'file_python_constraints'"'"'] = sorted(set(ranges))
        return {**result, '"'"'status'"'"': status, '"'"'published_files'"'"': len(files),
                '"'"'missing_confirmed'"'"': status != '"'"'original_artifact_present'"'"', **metadata}
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return {**result, '"'"'status'"'"': '"'"'release_absent'"'"', '"'"'http_status'"'"': 404, '"'"'missing_confirmed'"'"': True}
        return {**result, '"'"'status'"'"': '"'"'unconfirmed'"'"', '"'"'http_status'"'"': exc.code, '"'"'missing_confirmed'"'"': False}
    except (OSError, ValueError, KeyError, TypeError) as exc:
        return {**result, '"'"'status'"'"': '"'"'unconfirmed'"'"', '"'"'error'"'"': type(exc).__name__, '"'"'missing_confirmed'"'"': False}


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
        raise RuntimeError('"'"'Locked dependency selection requires a Poetry executable'"'"')
    command = [executable, '"'"'--no-ansi'"'"', '"'"'install'"'"',
               '"'"'--dry-run'"'"', '"'"'-vv'"'"', '"'"'--no-root'"'"', *[a for a in args if a not in
                   {'"'"'--no-root'"'"', '"'"'-q'"'"', '"'"'--quiet'"'"', '"'"'-v'"'"', '"'"'-vv'"'"', '"'"'-vvv'"'"', '"'"'--no-ansi'"'"'}]]
    preview = subprocess.run(command,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=60)
    if preview.returncode:
        print(preview.stdout, flush=True)
        raise subprocess.CalledProcessError(preview.returncode, command, output=preview.stdout)
    packages = poetry.locker.locked_repository().packages
    selected = {}
    for line in preview.stdout.splitlines():
        operation = re.search(r'"'"'(?:Installing|Updating|Downgrading) ([A-Za-z0-9_.-]+) \(([^)]+)\)'"'"', line)
        if not operation or re.search(r'"'"'(?i)Skipped'"'"', line):
            continue
        name, display = operation.groups()
        version = display.split('"'"' -> '"'"')[-1].split()[0]
        name = canonicalize_name(name)
        matches = [p for p in packages if p.name == name and str(p.version) == version]
        if len(matches) != 1 or name in selected and selected[name] != matches[0]:
            raise RuntimeError('"'"'Ambiguous locked selection for '"'"' + name)
        selected[name] = matches[0]
    no_operations = re.search(r'"'"'No dependencies to install or update|Package operations: 0 installs, 0 updates, \d+ removals?'"'"', preview.stdout)
    if not selected and packages and not no_operations:
        raise RuntimeError('"'"'Poetry preview did not expose its locked selection'"'"')
    return poetry, selected


def poetry_artifact_context(package, pool):
    from urllib.parse import urlsplit, urlunsplit

    def safe_url(value):
        if not isinstance(value, str):
            return None
        try:
            parts = urlsplit(value)
            return urlunsplit((parts.scheme, parts.netloc.rsplit('"'"'@'"'"', 1)[-1], parts.path, '"'"''"'"', '"'"''"'"'))
        except ValueError:
            return None

    result = {'"'"'name'"'"': package.name, '"'"'version'"'"': str(package.version),
              '"'"'source_type'"'"': package.source_type or '"'"'index'"'"',
              '"'"'source_reference'"'"': package.source_reference,
              '"'"'locked_files'"'"': [dict(f) for f in package.files[:100]],
              '"'"'locked_files_total'"'"': len(package.files)}
    if package.source_type in {'"'"'git'"'"', '"'"'directory'"'"', '"'"'file'"'"', '"'"'url'"'"'}:
        result['"'"'source_url'"'"'] = safe_url(getattr(package, '"'"'source_url'"'"', None))
        return result, None
    if package.source_reference:
        repository = pool.repository(package.source_reference)
    elif pool.has_repository('"'"'pypi'"'"'):
        repository = pool.repository('"'"'pypi'"'"')
    else:
        repository = pool.repositories[0]
    name = getattr(repository, '"'"'name'"'"', None)
    result.update(repository=name if isinstance(name, str) else None,
                  source_url=safe_url(getattr(repository, '"'"'url'"'"', None)))
    return result, repository


def poetry_link_hashes(link, locked_kinds):
    """Compare index metadata without downloading an archive for missing hashes."""
    reported = getattr(link, '"'"'hashes'"'"', None)
    if reported is None:
        # Older poetry-core stores a single digest in the URL fragment.
        kind, value = link.hash_name, link.hash
        reported = {kind: value} if kind and value else {}
        comparable = kind + '"'"':'"'"' + value if kind in locked_kinds and value else None
    else:
        from poetry.utils.helpers import get_highest_priority_hash_type
        common = locked_kinds.intersection(reported)
        kind = get_highest_priority_hash_type(common, link.filename) if common else None
        comparable = kind + '"'"':'"'"' + reported[kind] if kind else None
    return {k + '"'"':'"'"' + v for k, v in reported.items()}, comparable


def inspect_poetry_artifact(package, pool, env, config=None):
    import logging
    import threading
    from poetry.installation.chooser import Chooser, Wheel
    from requests.exceptions import HTTPError
    result, repository = poetry_artifact_context(package, pool)
    if repository is None:
        # Direct artifacts retain their source and defer validation to installation.
        return {**result, '"'"'status'"'"': '"'"'direct_source'"'"'}
    # Poetry'"'"'s legacy repository swallows 401/403 and returns no links. Keep
    # that authentication failure distinct from an absent release, per worker.
    class AccessFailure(logging.Handler):
        denied = False

        def emit(self, record):
            if record.thread == owner and '"'"'Authorization error accessing '"'"' in record.getMessage():
                self.denied = True

    owner = threading.get_ident()
    handler, logger = AccessFailure(), logging.getLogger('"'"'poetry.repositories'"'"')
    logger.addHandler(handler)
    try:
        links = repository.find_links_for_package(package)
    finally:
        logger.removeHandler(handler)
    if handler.denied:
        error = HTTPError('"'"'Poetry repository denied metadata access'"'"')
        error.preflight_authentication_failure = True
        raise error
    # Reuse the installed Poetry version'"'"'s policy objects without choose_for:
    # that method can download whole archives to compute missing index hashes.
    chooser = Chooser(pool, env, config)
    no_binary = chooser._no_binary_policy
    only_binary = getattr(chooser, '"'"'_only_binary_policy'"'"', None)
    exact_no = getattr(no_binary, '"'"'has_exact_package'"'"', lambda name: False)(package.name)
    exact_only = bool(only_binary and getattr(only_binary, '"'"'has_exact_package'"'"', lambda name: False)(package.name))
    reject_wheel = exact_no or not no_binary.allows(package.name) and not exact_only
    reject_sdist = bool(only_binary and (exact_only or not only_binary.allows(package.name) and not exact_no))
    locked_hashes = {f['"'"'hash'"'"'] for f in package.files}
    locked_kinds = {value.split('"'"':'"'"', 1)[0] for value in locked_hashes}
    candidates, records, rejected = [], [], {}
    for link in links:
        hashes, comparable = poetry_link_hashes(link, locked_kinds)
        reason = ('"'"'binary_policy'"'"' if link.is_wheel and reject_wheel or link.is_sdist and reject_sdist
                  else '"'"'wheel_platform_mismatch'"'"' if link.is_wheel and not Wheel(link.filename).is_supported_by_environment(env)
                  else '"'"'unsupported_format'"'"' if not link.is_wheel and not link.is_sdist
                  else '"'"'lock_hash_mismatch'"'"' if comparable and comparable not in locked_hashes
                  else None)
        if reason:
            rejected[reason] = rejected.get(reason, 0) + 1
        else:
            candidates.append(link)
        if len(records) < 50:
            records.append({'"'"'filename'"'"': link.filename, '"'"'reported_hashes'"'"': sorted(hashes),
                            '"'"'decision'"'"': reason or '"'"'candidate'"'"',
                            '"'"'hash_check'"'"': '"'"'metadata_match'"'"' if comparable in locked_hashes
                            else '"'"'metadata_mismatch'"'"' if comparable else '"'"'deferred_to_installer'"'"'})
    official = {}
    if not candidates and (result.get('"'"'source_url'"'"') or '"'"''"'"').rstrip('"'"'/'"'"') in {'"'"'https://pypi.org/simple'"'"', '"'"'https://pypi.org'"'"'}:
        official['"'"'official_availability'"'"'] = official_artifact_status(result['"'"'name'"'"'], result['"'"'version'"'"'], [dict(f) for f in package.files])
    return {**result, **official, '"'"'candidates'"'"': len(candidates), '"'"'raw_candidates'"'"': len(links),
            '"'"'candidate_records'"'"': records, '"'"'candidate_records_truncated'"'"': len(links) > len(records),
            '"'"'rejected_candidates'"'"': rejected,
            '"'"'reason'"'"': '"'"'no_index_candidates'"'"' if not links else '"'"'all_candidates_rejected'"'"' if not candidates else None,
            '"'"'status'"'"': '"'"'available'"'"' if candidates else '"'"'unavailable'"'"',
            '"'"'source_build'"'"': bool(candidates) and not any(link.is_wheel for link in candidates)}


def failed_request_settings(causes):
    """Read the adapter arguments of the failed request, including redirects."""
    import os
    from urllib.parse import urlsplit
    from requests import adapters
    from requests.utils import select_proxy

    for cause in causes:
        trace = cause.__traceback__
        while trace is not None:
            frame = trace.tb_frame
            trace = trace.tb_next
            if frame.f_code.co_name != '"'"'send'"'"' or frame.f_globals.get('"'"'__name__'"'"') != adapters.__name__:
                continue
            args = frame.f_locals
            url = getattr(args.get('"'"'request'"'"'), '"'"'url'"'"', None)
            if not isinstance(url, str):
                continue
            try:
                host = urlsplit(url).hostname
                proxy = select_proxy(url, args.get('"'"'proxies'"'"') or {})
            except (TypeError, ValueError):
                continue
            request = {'"'"'host'"'"': host, '"'"'proxy_used'"'"': bool(proxy)}
            if proxy:
                try:
                    endpoint = urlsplit(proxy)
                    request.update(proxy_host=endpoint.hostname, proxy_port=endpoint.port)
                except ValueError:
                    pass
            verify = args.get('"'"'verify'"'"')
            if verify is True:
                request['"'"'verification'"'"'] = '"'"'requests_default'"'"'
                bundle = adapters.DEFAULT_CA_BUNDLE_PATH
            elif isinstance(verify, str):
                request['"'"'verification'"'"'] = '"'"'custom_bundle'"'"'
                bundle = verify
            else:
                request['"'"'verification'"'"'] = '"'"'disabled'"'"' if verify is False else '"'"'unknown'"'"'
                bundle = None
            if bundle and '"'"'://'"'"' not in bundle:
                request.update(ca_bundle=bundle, ca_bundle_exists=os.path.exists(bundle))
            return request
    return None


def poetry_transport_failure(exc):
    """Describe the failure without issuing another request or logging credentials."""
    import errno
    import re
    import ssl
    from requests.exceptions import RequestException, SSLError

    # urllib3 preserves some causes in MaxRetryError.reason, ProxyError.original_error
    # or exception arguments, even when Python'"'"'s explicit chain ends at the wrapper.
    causes, pending = [], [exc]
    while pending and len(causes) < 16:
        cause = pending.pop(0)
        if any(cause is seen for seen in causes):
            continue
        causes.append(cause)
        children = (cause.__cause__ or cause.__context__, getattr(cause, '"'"'reason'"'"', None),
                    getattr(cause, '"'"'original_error'"'"', None), *cause.args[:4])
        pending.extend(child for child in children if isinstance(child, BaseException))

    status = next((e.response.status_code for e in causes
                   if getattr(getattr(e, '"'"'response'"'"', None), '"'"'status_code'"'"', None) is not None), None)
    evidence = {'"'"'exception_type'"'"': type(exc).__name__, '"'"'http_status'"'"': status,
                '"'"'exception_chain'"'"': [type(e).__name__ for e in causes]}
    # Only retain structured OpenSSL diagnostics. Wrapper text can contain
    # authenticated URLs, query strings, headers and proxy credentials.
    ssl_reasons = []
    for cause in causes:
        reason = getattr(cause, '"'"'reason'"'"', None)
        if isinstance(cause, ssl.SSLError) and isinstance(reason, str):
            ssl_reasons.append(reason)
        elif isinstance(cause, SSLError) or type(cause).__name__ == '"'"'SSLError'"'"':
            ssl_reasons.extend(re.findall(r'"'"'\[SSL: ([A-Z0-9_]{1,96})\]'"'"', str(cause)[:4096]))
        if isinstance(cause, ssl.SSLCertVerificationError):
            evidence['"'"'verify_code'"'"'] = getattr(cause, '"'"'verify_code'"'"', None)
            evidence['"'"'verify_message'"'"'] = (getattr(cause, '"'"'verify_message'"'"', '"'"''"'"') or '"'"''"'"')[:256]
    if ssl_reasons:
        evidence['"'"'ssl_reasons'"'"'] = list(dict.fromkeys(ssl_reasons))

    request = failed_request_settings(causes)
    if request:
        evidence['"'"'request'"'"'] = request
    denied = status in {401, 403, 407} or any(getattr(e, '"'"'preflight_authentication_failure'"'"', False) for e in causes)
    tls = any(isinstance(e, (SSLError, ssl.SSLError)) for e in causes)
    interrupted = ('"'"'UNEXPECTED_EOF_WHILE_READING'"'"' in ssl_reasons or any(
        isinstance(e, (ssl.SSLEOFError, TimeoutError)) or
        isinstance(e, OSError) and e.errno in {errno.ECONNRESET, errno.EPIPE} for e in causes))
    missing_bundle = evidence.get('"'"'request'"'"', {}).get('"'"'ca_bundle_exists'"'"') is False
    verify_failed = '"'"'verify_code'"'"' in evidence or '"'"'CERTIFICATE_VERIFY_FAILED'"'"' in ssl_reasons
    if denied or missing_bundle or verify_failed or (tls and not interrupted):
        category = '"'"'authentication_or_certificate_failure'"'"'
    elif any(isinstance(e, (RequestException, OSError)) for e in causes):
        category = '"'"'network_failure'"'"'
    else:
        category = '"'"'adapter_failure'"'"'
    return category, evidence


def runtime_poetry_preflight(args, skip_packages, receipt):
    import json
    import os
    import re
    import signal
    import subprocess
    import sys
    import traceback
    from concurrent.futures import ThreadPoolExecutor, as_completed
    try:
        from importlib import metadata
    except ImportError:
        import importlib_metadata as metadata
    from pathlib import Path

    results, selected, environment = [], {}, {}
    executable = os.environ.get('"'"'REA_PREFLIGHT_POETRY_EXECUTABLE'"'"')
    tool = {'"'"'python'"'"': sys.executable, '"'"'prefix'"'"': sys.prefix, '"'"'versions'"'"': {}}
    for distribution in ('"'"'poetry'"'"', '"'"'poetry-core'"'"'):
        try:
            tool['"'"'versions'"'"'][distribution] = metadata.version(distribution)
        except metadata.PackageNotFoundError:
            tool['"'"'versions'"'"'][distribution] = None

    def record(status, failure=None):
        document = {'"'"'status'"'"': status, '"'"'packages'"'"': list(results), '"'"'selected_count'"'"': len(selected),
                    '"'"'selection'"'"': {'"'"'args'"'"': args, '"'"'cwd'"'"': str(Path.cwd()),
                                  '"'"'poetry_executable'"'"': executable,
                                  '"'"'tool'"'"': tool, '"'"'environment'"'"': environment},
                    '"'"'checked_count'"'"': len(results),
                    '"'"'deferred_packages'"'"': sorted(set(selected).intersection(skip_packages)),
                    '"'"'source_builds'"'"': [p['"'"'name'"'"'] for p in results if p.get('"'"'source_build'"'"')]}
        if failure:
            document['"'"'failure'"'"'] = failure
        try:
            target = Path(receipt)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(json.dumps(document), encoding='"'"'utf-8'"'"')
            receipt_status = '"'"'written'"'"'
        except OSError as exc:
            receipt_status = type(exc).__name__
        if status != '"'"'metadata_checked'"'"':
            # Export failure evidence before terminating worker threads. Container
            # cleanup must not erase the only copy of candidate/source diagnostics.
            print('"'"'[dependency-preflight] evidence: '"'"' + json.dumps({
                key: value for key, value in {**document, '"'"'receipt_status'"'"': receipt_status}.items()
                if key != '"'"'packages'"'"'}), flush=True)
        elif receipt_status != '"'"'written'"'"':
            raise RuntimeError('"'"'Cannot persist preflight receipt: '"'"' + receipt_status)

    def expired(*unused):
        record('"'"'network_failure'"'"', {'"'"'reason'"'"': '"'"'metadata_timeout'"'"', '"'"'availability'"'"': '"'"'unconfirmed'"'"'})
        print('"'"'[dependency-preflight] network_failure: metadata inspection exceeded 180 seconds; '"'"'
              '"'"'artifact availability remains unconfirmed'"'"', flush=True)
        os._exit(75)

    def failed_exception(exc, package=None):
        # A failed package-manager command is not a broken metadata adapter.
        # Keep its output verbatim above the receipt and preserve the original
        # status/command so the host can classify the underlying installer error.
        if package is None and isinstance(exc, (subprocess.CalledProcessError, subprocess.TimeoutExpired)):
            timed_out = isinstance(exc, subprocess.TimeoutExpired)
            category = '"'"'timeout'"'"' if timed_out else '"'"'package_manager_failure'"'"'
            if timed_out and exc.output:
                print(exc.output.decode('"'"'utf-8'"'"', errors='"'"'replace'"'"') if isinstance(exc.output, bytes)
                      else exc.output, flush=True)
            record(category, {'"'"'exception_type'"'"': type(exc).__name__, '"'"'manager'"'"': '"'"'poetry'"'"',
                              '"'"'command'"'"': exc.cmd, '"'"'returncode'"'"': getattr(exc, '"'"'returncode'"'"', None),
                              '"'"'timeout_seconds'"'"': getattr(exc, '"'"'timeout'"'"', None),
                              '"'"'availability'"'"': '"'"'unconfirmed'"'"'})
            print('"'"'[dependency-preflight] '"'"' + category + '"'"': poetry install --dry-run '"'"' +
                  ('"'"'exceeded its timeout'"'"' if timed_out else '"'"'exited with code '"'"' + str(exc.returncode)), flush=True)
            os._exit(75)
        category, transport = poetry_transport_failure(exc)
        context = {}
        if package is not None:
            try:
                context, _ = poetry_artifact_context(package, poetry.pool)
            except Exception:
                context = {'"'"'name'"'"': package.name, '"'"'version'"'"': str(package.version)}
        reason = transport.get('"'"'verify_message'"'"') or '"'"', '"'"'.join(transport.get('"'"'ssl_reasons'"'"', []))
        if category == '"'"'adapter_failure'"'"':
            # No source lines or locals: they can contain repository credentials.
            message = re.sub(r'"'"'(?i)\b[a-z][a-z0-9+.-]*://[^\s\x27"<>]+'"'"', '"'"'[redacted URL]'"'"', str(exc))
            message = re.sub(r'"'"'(?i)\b(authorization|cookie|set-cookie)\s*:[^\r\n]+'"'"', r'"'"'\1: [redacted]'"'"', message)
            message = re.sub(r'"'"'(?i)\b([\w.-]*(?:token|password|secret|signature)|api[_-]?key)'"'"'
                             r'"'"'([\x27"]?\s*[=:]\s*[\x27"]?)[^\s\x27",;}&]+'"'"', r'"'"'\1\2[redacted]'"'"', message)
            reason = '"'"' '"'"'.join(message.splitlines())[:1000]
            transport.update(message=reason, traceback=[
                {'"'"'file'"'"': frame.f_code.co_filename, '"'"'function'"'"': frame.f_code.co_name, '"'"'line'"'"': line}
                for frame, line in traceback.walk_tb(exc.__traceback__)])
        record(category, {**context, **transport, '"'"'availability'"'"': '"'"'unconfirmed'"'"'})
        print('"'"'[dependency-preflight] '"'"' + category + '"'"': cannot inspect '"'"' +
              (package.name if package is not None else '"'"'locked selection'"'"') +
              '"'"' ('"'"' + type(exc).__name__ + ('"'"': '"'"' + reason if reason else '"'"''"'"') + '"'"'); availability unconfirmed'"'"', flush=True)
        os._exit(75)

    # Bound repository retries and thread shutdowns, including a slow repository.
    signal.signal(signal.SIGALRM, expired)
    signal.alarm(180)
    try:
        from poetry.utils.env import EnvManager
        poetry, selected = locked_poetry_selection(args, executable)
    except Exception as exc:
        failed_exception(exc)
        return
    if selected is None:
        selected = {}
        record('"'"'selection_unchecked'"'"', {'"'"'reason'"'"': '"'"'no_lockfile'"'"', '"'"'availability'"'"': '"'"'unconfirmed'"'"'})
        signal.alarm(0)
        print('"'"'[dependency-preflight] selection_unchecked: no existing Poetry lock; original installation will resolve dependencies'"'"', flush=True)
        return
    if skip_packages:
        skip_packages = [*skip_packages, *[name for name in selected if name.startswith('"'"'nvidia-'"'"') or name in {'"'"'triton'"'"', '"'"'pytorch-triton'"'"'}]]
    try:
        env = EnvManager(poetry).get()
        environment = {'"'"'path'"'"': str(env.path), '"'"'python'"'"': str(env.python)}
    except Exception as exc:
        failed_exception(exc)
        return
    print('"'"'[dependency-preflight] Checking selected dependency metadata: '"'"' + str(len(selected)), flush=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        futures = {pool.submit(inspect_poetry_artifact, p, poetry.pool, env, poetry.config): p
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
                            if key not in {'"'"'candidate_records'"'"', '"'"'locked_files'"'"'}})
            if item['"'"'status'"'"'] == '"'"'unavailable'"'"':
                record('"'"'unavailable'"'"', item)
                print('"'"'Unable to find installation candidates for '"'"' + package.name + '"'"' ('"'"' + str(package.version) +
                      '"'"') during metadata preflight; immutable lock and configured source retained'"'"', flush=True)
                os._exit(1)
    record('"'"'metadata_checked'"'"')
    signal.alarm(0)
    print('"'"'[dependency-preflight] Metadata checks completed before dependency downloads'"'"', flush=True)


def supported_preflight_args(args) -> bool:
    if not isinstance(args, list) or not all(isinstance(arg, str) for arg in args):
        return False
    flags = {'"'"'--all-extras'"'"', '"'"'--all-groups'"'"', '"'"'--no-root'"'"', '"'"'--only-root'"'"', '"'"'--no-directory'"'"',
             '"'"'--sync'"'"', '"'"'--compile'"'"', '"'"'--no-interaction'"'"', '"'"'-n'"'"', '"'"'-v'"'"', '"'"'-vv'"'"', '"'"'-vvv'"'"', '"'"'-q'"'"', '"'"'--quiet'"'"'}
    selectors = {'"'"'--with'"'"', '"'"'--without'"'"', '"'"'--only'"'"', '"'"'--extras'"'"', '"'"'-E'"'"'}
    index = 0
    while index < len(args):
        arg = args[index]
        if arg in selectors:
            index += 1
            if index >= len(args) or not re.fullmatch(r'"'"'[A-Za-z0-9_., -]+'"'"', args[index]) or args[index].startswith('"'"'-'"'"'):
                return False
        elif '"'"'='"'"' in arg and arg.split('"'"'='"'"', 1)[0] in selectors:
            if not re.fullmatch(r'"'"'[A-Za-z0-9_., -]+'"'"', arg.split('"'"'='"'"', 1)[1]):
                return False
        elif arg not in flags:
            return False
        index += 1
    return True


def invocation_selection(argv, cwd, *, check=True, lock_input=False):
    """Literal CLI selection only; unsupported forms remain explicit gaps."""
    import os
    args, directory, project, operation, index = [], cwd, None, None, 0
    while index < len(argv):
        arg = argv[index]
        project_option = lock_input and (arg in {'"'"'-P'"'"', '"'"'--project'"'"'} or arg.startswith('"'"'--project='"'"'))
        if project_option or arg in {'"'"'-C'"'"', '"'"'--directory'"'"'} or arg.startswith('"'"'--directory='"'"'):
            if '"'"'='"'"' in arg:
                value = arg.split('"'"'='"'"', 1)[1]
            else:
                index += 1
                if index >= len(argv):
                    return None
                value = argv[index]
            if project_option:
                project = value
            else:
                directory = os.path.abspath(os.path.join(cwd, value))
        elif operation is None and arg in {'"'"'-n'"'"', '"'"'--no-interaction'"'"', '"'"'--no-ansi'"'"', '"'"'-v'"'"', '"'"'-vv'"'"', '"'"'-vvv'"'"', '"'"'-q'"'"', '"'"'--quiet'"'"'}:
            if arg != '"'"'--no-ansi'"'"':
                args.append(arg)
        elif operation is None:
            if arg != '"'"'install'"'"' and not (lock_input and arg == '"'"'sync'"'"'):
                return None
            operation = arg
        else:
            args.append(arg)
        index += 1
    if project is not None:
        directory = os.path.abspath(os.path.join(directory, project))
    return (args, directory) if operation and (not check or supported_preflight_args(args)) else None


def runtime_invocation():
    import json
    import os
    from pathlib import Path
    import shlex
    import shutil
    import subprocess
    import sys
    import uuid

    if sys.argv[1:2] == ['"'"'--rea-preflight'"'"']:
        args, executable, receipt = json.loads(sys.argv[2])
        os.environ['"'"'REA_PREFLIGHT_POETRY_EXECUTABLE'"'"'] = executable
        runtime_poetry_preflight(args, [], receipt)
        return
    own = Path(__file__).resolve().parent
    paths = [path for path in os.environ.get('"'"'PATH'"'"', '"'"''"'"').split(os.pathsep)
             if Path(path or '"'"'.'"'"').resolve() != own]
    executable = shutil.which('"'"'poetry'"'"', path=os.pathsep.join(paths))
    if executable is None:
        print('"'"'Poetry executable is unavailable behind the preflight adapter'"'"', file=sys.stderr)
        raise SystemExit(127)
    selection = invocation_selection(sys.argv[1:], os.getcwd())
    if selection and '"'"'--dry-run'"'"' not in sys.argv[1:] and '"'"'--only-root'"'"' not in selection[0]:
        args, directory = selection
        header = Path(executable).read_text().splitlines()[0]
        interpreter = shlex.split(header[2:]) if header.startswith('"'"'#!'"'"') else []
        if len(interpreter) != 1 or not os.path.isabs(interpreter[0]) or not Path(interpreter[0]).is_file():
            print('"'"'[dependency-preflight] adapter_failure: active Poetry has no supported Python shebang'"'"', flush=True)
            raise SystemExit(75)
        receipt = '"'"'/opt/env-agent-preflight/invocation-'"'"' + uuid.uuid4().hex + '"'"'.json'"'"'
        status = subprocess.run([interpreter[0], '"'"'-I'"'"', str(Path(__file__).resolve()), '"'"'--rea-preflight'"'"',
                                 json.dumps([args, executable, receipt])], cwd=directory,
                                env={**os.environ, **PROBE_IMPORT_ENV}).returncode
        if status:
            raise SystemExit(status)
    elif (invocation_selection(sys.argv[1:], os.getcwd(), check=False)
          and '"'"'--dry-run'"'"' not in sys.argv[1:] and '"'"'--only-root'"'"' not in sys.argv[1:]):
        print('"'"'[dependency-preflight] selection_unchecked: unsupported Poetry CLI form; '"'"'
              '"'"'installation retains its original arguments'"'"', flush=True)
    os.execv(executable, [executable, *sys.argv[1:]])

runtime_invocation()
' > /opt/env-agent-preflight/shims/poetry && chmod 755 /opt/env-agent-preflight/shims/poetry
REPO_ENV_STEP

FROM rea-ci-step-1 AS rea-ci-step-2
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:2:10a86d6a9d5d1f81d3e405d3ea8f1a3c90e1233096379d1d0e94124123a5f20e; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python -I -S - <<'REA_DEBIAN_HTTPS'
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

FROM rea-ci-step-2 AS rea-ci-step-3
RUN printf '%s\n' REPO_ENV_AGENT_STEP:3:f5fd89e8d74e88bed8ee612089c91b7302db00ba71309f1797ba6f6fb9822765; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export REA_FROZEN_APT_ARCHIVES=c3293618796c14f671a07140e76ef55a64c3dc46fe301a56052e529f44441175; /usr/local/bin/python -I -S /opt/env-agent-inputs/apt-installer.py a0c0ca18d107c7add8da5e0881235cf5616294f984d78a447c38bc537e9634b9 c3293618796c14f671a07140e76ef55a64c3dc46fe301a56052e529f44441175 'mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends git && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends git) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends git))'

FROM rea-ci-step-3 AS rea-ci-step-4
RUN printf '%s\n' REPO_ENV_AGENT_STEP:4:fb9108a4a45d4b6fe37e04410fe682109e119ad6c5abb005bf3113ef6800caff; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export REA_FROZEN_APT_ARCHIVES=03cff399a48bd6e2bf09a5bc4f4c738fd2e829f9f7dba2bcc23062f75c0a8072; /usr/local/bin/python -I -S /opt/env-agent-inputs/apt-installer.py 09c34836ab102875612858167cf827b94108172452f88f22b7b07aaba6590fee 03cff399a48bd6e2bf09a5bc4f4c738fd2e829f9f7dba2bcc23062f75c0a8072 'mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends build-essential patch pkg-config && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential patch pkg-config) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential patch pkg-config))'

FROM rea-ci-step-4 AS rea-ci-step-5
RUN printf '%s\n' REPO_ENV_AGENT_STEP:5:2c616a68be81cf84899b6961a8923c320c8765412a0f852a3c623756a56fc70e; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pip && /opt/tools/pip/bin/python -m pip install --no-input pip==25.1.1 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pip/bin/pip /opt/env-agent-tools/bin/pip

FROM rea-ci-step-5 AS rea-ci-step-6
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:6:b50a5e6cfc1b76f7d96939083faadd96f1bcbf37fe672b7a43f0fb4b47a6a0e1; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; # REA_POETRY_INVOCATION_V1
export PATH="/opt/env-agent-preflight/shims:$PATH"
/usr/local/bin/python -m venv /opt/venv
REPO_ENV_STEP

FROM rea-ci-step-6 AS rea-ci-step-7
RUN printf '%s\n' REPO_ENV_AGENT_STEP:7:1161c483787a4bd3ba8bec765ad5f1588cbba38b785817292430bb53c47792e9; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/poetry && /opt/tools/pip/bin/python -m pip --python /opt/tools/poetry/bin/python install --no-input poetry==1.8.2 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/poetry/bin/poetry /opt/env-agent-tools/bin/poetry

FROM rea-ci-step-7 AS rea-ci-step-8
RUN printf '%s\n' REPO_ENV_AGENT_STEP:8:26b827573d7738688b3a52aa649ef949cf54f1d7d63610be685b9d4563fa81db; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pipx && /opt/tools/pip/bin/python -m pip --python /opt/tools/pipx/bin/python install --no-input pipx==1.7.1 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pipx/bin/pipx /opt/env-agent-tools/bin/pipx

FROM rea-ci-step-8 AS rea-ci-step-9
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:9:a3a3c45fed2a55263946b47d0a13cbfbc5568972b32bafdf0fcf19dfbe60778c; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PYTHONHOME=''; export PYTHONNOUSERSITE=1; export PYTHONPATH=''; /opt/tools/poetry/bin/python -I -c 'def runtime_tool_probe(tool, modules, installer_python=None):
    """Observe this interpreter and exercise its installed tool/plugin cohort.

    Self-contained for delivery to an isolated tool interpreter. Probe files are
    temporary; repository configuration, commands and tests are never replaced.
    A passing probe covers only the named capabilities, not project acceptance.
    """
    import hashlib
    import importlib
    try:
        import importlib.metadata as metadata
    except ImportError:
        import importlib_metadata as metadata
    import json
    import os
    from pathlib import Path
    import platform
    import signal
    import subprocess
    import sys
    import tempfile
    import traceback

    def digest(value):
        return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()

    groups = {'"'"'tox'"'"': ['"'"'tox'"'"'], '"'"'nox'"'"': [], '"'"'pdm'"'"': ['"'"'pdm'"'"'],
              '"'"'poetry'"'"': ['"'"'poetry.plugin'"'"', '"'"'poetry.application.plugin'"'"'],
              '"'"'hatch'"'"': ['"'"'hatch'"'"'], '"'"'pipenv'"'"': []}.get(tool, [])
    packages, plugins = [], []
    for dist in metadata.distributions():
        package = {'"'"'name'"'"': dist.metadata.get('"'"'Name'"'"'), '"'"'version'"'"': dist.version}
        if not package['"'"'name'"'"']:
            continue
        packages.append(package)
        for entry in dist.entry_points:
            if entry.group in groups:
                plugins.append({**package, '"'"'group'"'"': entry.group, '"'"'entry_point'"'"': entry.name,
                                '"'"'value'"'"': entry.value, '"'"'requires_dist'"'"': list(dist.requires or [])})
    packages.sort(key=lambda value: (value['"'"'name'"'"'].lower(), value['"'"'version'"'"']))
    plugins.sort(key=lambda value: (value['"'"'group'"'"'], value['"'"'name'"'"'], value['"'"'entry_point'"'"']))
    policy = {key: value for key, value in os.environ.items()
              if key.startswith(('"'"'PIP_'"'"', '"'"'UV_'"'"', '"'"'TOX_'"'"', '"'"'NOX_'"'"', '"'"'PDM_'"'"', '"'"'POETRY_'"'"', '"'"'HATCH_'"'"', '"'"'PIPENV_'"'"',
                                 '"'"'PYTHON'"'"', '"'"'VIRTUALENV_'"'"')) or key in {'"'"'PATH'"'"', '"'"'VIRTUAL_ENV'"'"'}}
    identity = {'"'"'tool'"'"': tool, '"'"'python'"'"': sys.executable, '"'"'environment'"'"': sys.prefix,
                '"'"'python_version'"'"': platform.python_version(), '"'"'platform'"'"': sys.platform,
                '"'"'machine'"'"': platform.machine(), '"'"'packages_sha256'"'"': digest(packages),
                '"'"'policy_sha256'"'"': digest(policy), '"'"'probe_schema'"'"': 1}
    record = {'"'"'kind'"'"': '"'"'tool_compatibility'"'"', **identity, '"'"'combination_id'"'"': digest([identity, plugins]),
              '"'"'plugins'"'"': plugins, '"'"'capabilities'"'"': [], '"'"'status'"'"': '"'"'checking'"'"',
              '"'"'scope'"'"': '"'"'temporary_capability_probe_not_repository_test_result'"'"'}
    print(json.dumps({'"'"'kind'"'"': '"'"'tool_dependency_inventory'"'"', **identity, '"'"'packages'"'"': packages}), flush=True)
    print(json.dumps(record), flush=True)
    stage = '"'"'tool_metadata'"'"'

    def invoke(argv, directory, *, environment=None, capability, plugin_receipt=None):
        nonlocal stage
        stage = capability
        with subprocess.Popen(argv, cwd=directory, env=environment, start_new_session=True,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True) as process:
            try:
                stdout, stderr = process.communicate(timeout=60)
            except subprocess.TimeoutExpired:
                # Native tools create children too; a timed-out check must not
                # leave installers or environment creation running behind it.
                try:
                    os.killpg(process.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                stdout, stderr = process.communicate()
                record['"'"'native_error_tail'"'"'] = (stdout + stderr)[-6000:]
                raise
            result = subprocess.CompletedProcess(argv, process.returncode, stdout, stderr)
        if result.stdout:
            print(result.stdout, end='"'"''"'"' if result.stdout.endswith('"'"'\n'"'"') else '"'"'\n'"'"', flush=True)
        if result.stderr:
            print(result.stderr, end='"'"''"'"' if result.stderr.endswith('"'"'\n'"'"') else '"'"'\n'"'"', file=sys.stderr, flush=True)
        observed = {'"'"'capability'"'"': capability, '"'"'returncode'"'"': result.returncode,
                    '"'"'status'"'"': '"'"'passed'"'"' if result.returncode == 0 else '"'"'failed'"'"'}
        if plugin_receipt is not None:
            if plugin_receipt.is_file():
                observed['"'"'loaded_plugins'"'"'] = json.loads(plugin_receipt.read_text())
            elif result.returncode == 0:
                raise RuntimeError('"'"'Native tool exited without completing the plugin observation'"'"')
        record['"'"'capabilities'"'"'].append(observed)
        if result.returncode:
            record['"'"'native_error_tail'"'"'] = (result.stdout + result.stderr)[-6000:]
            raise RuntimeError('"'"'Tool capability failed: '"'"' + capability + '"'"' (exit '"'"' + str(result.returncode) + '"'"')'"'"')

    try:
        dist = metadata.distribution(tool)
        record['"'"'version'"'"'] = dist.version
        files = {str(path) for path in dist.files or []}
        selected = [name for name in modules if name.replace('"'"'.'"'"', '"'"'/'"'"') + '"'"'.py'"'"' in files
                    or name.replace('"'"'.'"'"', '"'"'/'"'"') + '"'"'/__init__.py'"'"' in files]
        stage = '"'"'keypath_imports'"'"'
        for name in selected:
            importlib.import_module(name)
        record['"'"'capabilities'"'"'].append({'"'"'capability'"'"': stage, '"'"'modules'"'"': selected,
                                      '"'"'status'"'"': '"'"'passed'"'"' if selected else '"'"'unverified'"'"'})
        with tempfile.TemporaryDirectory(prefix='"'"'rea-tool-probe-'"'"', dir='"'"'/tmp'"'"') as folder:
            root = Path(folder)
            if installer_python:
                invoke([installer_python, '"'"'-m'"'"', '"'"'pip'"'"', '"'"'--python'"'"', sys.executable, '"'"'check'"'"'], root,
                       capability='"'"'declared_dependency_consistency'"'"')
            # Plugin discovery belongs to the host CLI. Observe modules actually
            # loaded by that process, rather than calling entry points ourselves.
            launcher = root / '"'"'observe_tool.py'"'"'
            receipt = root / '"'"'loaded-plugins.json'"'"'
            launcher.write_text('"'"'import json, runpy, sys\n'"'"'
                '"'"'tool, receipt, plugins = sys.argv[1:4]\n'"'"'
                '"'"'sys.argv = [tool] + sys.argv[4:]\n'"'"'
                '"'"'try:\n    runpy.run_module(tool, run_name="__main__", alter_sys=True)\n'"'"'
                '"'"'finally:\n'"'"'
                '"'"'    loaded = [p for p in json.loads(plugins) if p["value"].split(":", 1)[0] in sys.modules]\n'"'"'
                '"'"'    with open(receipt, "w") as f: json.dump(loaded, f)\n'"'"')
            environment = dict(os.environ)
            # The synthetic operation must not be redirected into a checkout
            # by user-level native configuration selectors. Actual repository
            # execution still receives its original configuration/environment.
            removed = [key for key in environment if key.startswith(('"'"'TOX_'"'"', '"'"'NOX_'"'"')) or key == '"'"'TOXENV'"'"']
            for key in removed:
                environment.pop(key)
            record['"'"'probe_only_removed_selectors'"'"'] = sorted(removed)
            environment.update(PIP_NO_INDEX='"'"'1'"'"', PIP_DISABLE_PIP_VERSION_CHECK='"'"'1'"'"',
                               VIRTUALENV_DOWNLOAD='"'"'0'"'"', VIRTUALENV_OVERRIDE_APP_DATA=str(root / '"'"'virtualenv-cache'"'"'))
            environment['"'"'PATH'"'"'] = str(Path(sys.executable).parent) + os.pathsep + environment.get('"'"'PATH'"'"', '"'"''"'"')
            argv = [sys.executable, str(launcher), tool, str(receipt), json.dumps(plugins)]
            native_report = root / '"'"'native-report.json'"'"'
            if tool == '"'"'tox'"'"':
                config = root / '"'"'tox.ini'"'"'
                config.write_text('"'"'[tox]\nenvlist = rea-probe\nskipsdist = true\n'"'"'
                    '"'"'[testenv]\nbasepython = '"'"' + sys.executable + '"'"'\n'"'"'
                    '"'"'skip_install = true\npackage = skip\n'"'"')
                invoke([*argv, '"'"'-c'"'"', str(config), '"'"'-e'"'"', '"'"'rea-probe'"'"', '"'"'--notest'"'"',
                        '"'"'--result-json'"'"', str(native_report)], root, environment=environment,
                       capability='"'"'environment_setup_and_dependency_report'"'"', plugin_receipt=receipt)
                stage = '"'"'native_report_validation'"'"'
                report = json.loads(native_report.read_text())
                native = report['"'"'testenvs'"'"']['"'"'rea-probe'"'"']
                # Older tox reports commands rather than an aggregate result.
                result = native.get('"'"'result'"'"')
                if (not native.get('"'"'python'"'"') or '"'"'installed_packages'"'"' not in native
                        or result is not None and (result.get('"'"'success'"'"') is not True or result.get('"'"'skipped'"'"'))):
                    raise RuntimeError('"'"'Native tool report does not prove completed environment preparation'"'"')
            elif tool == '"'"'nox'"'"':
                config = root / '"'"'noxfile.py'"'"'
                config.write_text('"'"'import nox, sys\n@nox.session(python=False)\n'"'"'
                    '"'"'def compatibility(session):\n'"'"'
                    '"'"'    session.run(sys.executable, "-c", "print(42)", external=True)\n'"'"')
                invoke([*argv, '"'"'-f'"'"', str(config), '"'"'-s'"'"', '"'"'compatibility'"'"', '"'"'--report'"'"', str(native_report)], root,
                       environment=environment, capability='"'"'native_session_dispatch'"'"', plugin_receipt=receipt)
                stage = '"'"'native_report_validation'"'"'
                sessions = json.loads(native_report.read_text()).get('"'"'sessions'"'"', [])
                if not sessions or any(session.get('"'"'result'"'"') != '"'"'success'"'"' for session in sessions):
                    raise RuntimeError('"'"'Native tool report does not prove completed session dispatch'"'"')
            else:
                invoke([*argv, '"'"'--version'"'"'], root, environment=environment,
                       capability='"'"'cli_startup'"'"', plugin_receipt=receipt)
        record['"'"'status'"'"'] = '"'"'passed'"'"' if selected else '"'"'unverified'"'"'
    except Exception as exc:
        record.update(status='"'"'unverified'"'"' if isinstance(exc, subprocess.TimeoutExpired) else '"'"'failed'"'"',
                      failed_capability=stage, error_type=type(exc).__name__, error=str(exc))
        traceback.print_exc()
        print(json.dumps(record), flush=True)
        raise SystemExit(1)
    print(json.dumps(record), flush=True)

runtime_tool_probe('"'"'poetry'"'"', ['"'"'poetry.utils.authenticator'"'"', '"'"'poetry.repositories.http_repository'"'"'], installer_python="/opt/tools/pip/bin/python")'
REPO_ENV_STEP

FROM rea-ci-step-9 AS rea-ci-step-10
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:10:980613b6f2b9fc5b7eb1fcee653a0ddd7393f57a81ffeb2873fc65ee6074a871; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export GITHUB_ACTIONS=true; # REA_POETRY_INVOCATION_V1
export PATH="/opt/env-agent-preflight/shims:$PATH"
pipx install poetry
poetry config virtualenvs.prefer-active-python true
cp peering_manager/configuration.example.py peering_manager/configuration.py

REPO_ENV_STEP

FROM rea-ci-step-10 AS rea-ci-step-11
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:11:dffd66554d68274980b0d2ff3ae3de3bde8328814c45d68e2d183fe1c47d6c15; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export GITHUB_ACTIONS=true; export POETRY_INSTALLER_MAX_WORKERS=4; export POETRY_NO_INTERACTION=1; export POETRY_VIRTUALENVS_CREATE=false; export PYTHONHOME=''; export PYTHONNOUSERSITE=1; export PYTHONPATH=''; export VIRTUAL_ENV=/opt/venv; # REA_POETRY_PREFLIGHT_V1
# poetry-executable: "poetry"
export REA_PREFLIGHT_POETRY_EXECUTABLE="$(command -v poetry)"
"$(/usr/local/bin/python -I -c 'import os, pathlib, shlex, shutil
path = shutil.which('"'"'poetry'"'"')
if not path: raise RuntimeError("Poetry executable is unavailable")
head = pathlib.Path(path).read_text().splitlines()[0]
argv = shlex.split(head[2:]) if head.startswith("#!") else []
if len(argv) != 1 or not os.path.isabs(argv[0]) or not pathlib.Path(argv[0]).is_file():
    raise RuntimeError("Poetry preflight requires an explicit Python shebang: " + path)
print(argv[0])
')" -I - <<'REA_PREFLIGHT'
def official_artifact_status(name, version, locked_files):
    """Absence in an authoritative release listing, never a wheel-tag inference."""
    import json
    import re
    import urllib.error
    import urllib.parse
    import urllib.request
    url = 'https://pypi.org/pypi/' + urllib.parse.quote(name, safe='') + '/' + urllib.parse.quote(version, safe='') + '/json'
    result = {'url': url, 'package': name, 'version': version, 'locked_files': locked_files,
              'scope': 'official_release_listing', 'direct_artifact_availability': 'unchecked'}
    try:
        with urllib.request.urlopen(url, timeout=20) as response:
            release = json.load(response)
        files = release['urls']
        if not isinstance(files, list) or any(not isinstance(f, dict) or not isinstance(f.get('digests'), dict)
                or not isinstance(f['digests'].get('sha256'), str)
                or not re.fullmatch(r'[a-fA-F0-9]{64}', f['digests']['sha256']) for f in files):
            raise ValueError('Invalid official release listing')
        hashes = {f['digests']['sha256'].lower() for f in files}
        expected = {f['hash'][len('sha256:'):].lower() for f in locked_files
                    if isinstance(f.get('hash'), str) and re.fullmatch(r'sha256:[a-fA-F0-9]{64}', f['hash'])}
        status = ('release_files_absent' if not files else 'locked_artifacts_absent'
                  if expected and not expected.intersection(hashes) else 'original_artifact_present')
        # A release can publish files with different interpreter requirements.
        # An omitted file constraint leaves that artifact unrestricted.
        from packaging.utils import canonicalize_name, canonicalize_version
        info = release.get('info') or {}
        metadata = {}
        if (status == 'original_artifact_present' and canonicalize_name(info.get('name') or '') == canonicalize_name(name)
                and isinstance(info.get('version'), str) and canonicalize_version(info['version']) == canonicalize_version(version)):
            eligible = [f for f in files if not expected or f['digests']['sha256'].lower() in expected]
            ranges = [f.get('requires_python') or '' for f in eligible]
            if ranges and all(isinstance(value, str) and value for value in ranges):
                metadata['file_python_constraints'] = sorted(set(ranges))
        return {**result, 'status': status, 'published_files': len(files),
                'missing_confirmed': status != 'original_artifact_present', **metadata}
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return {**result, 'status': 'release_absent', 'http_status': 404, 'missing_confirmed': True}
        return {**result, 'status': 'unconfirmed', 'http_status': exc.code, 'missing_confirmed': False}
    except (OSError, ValueError, KeyError, TypeError) as exc:
        return {**result, 'status': 'unconfirmed', 'error': type(exc).__name__, 'missing_confirmed': False}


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


def poetry_link_hashes(link, locked_kinds):
    """Compare index metadata without downloading an archive for missing hashes."""
    reported = getattr(link, 'hashes', None)
    if reported is None:
        # Older poetry-core stores a single digest in the URL fragment.
        kind, value = link.hash_name, link.hash
        reported = {kind: value} if kind and value else {}
        comparable = kind + ':' + value if kind in locked_kinds and value else None
    else:
        from poetry.utils.helpers import get_highest_priority_hash_type
        common = locked_kinds.intersection(reported)
        kind = get_highest_priority_hash_type(common, link.filename) if common else None
        comparable = kind + ':' + reported[kind] if kind else None
    return {k + ':' + v for k, v in reported.items()}, comparable


def inspect_poetry_artifact(package, pool, env, config=None):
    import logging
    import threading
    from poetry.installation.chooser import Chooser, Wheel
    from requests.exceptions import HTTPError
    result, repository = poetry_artifact_context(package, pool)
    if repository is None:
        # Direct artifacts retain their source and defer validation to installation.
        return {**result, 'status': 'direct_source'}
    # Poetry's legacy repository swallows 401/403 and returns no links. Keep
    # that authentication failure distinct from an absent release, per worker.
    class AccessFailure(logging.Handler):
        denied = False

        def emit(self, record):
            if record.thread == owner and 'Authorization error accessing ' in record.getMessage():
                self.denied = True

    owner = threading.get_ident()
    handler, logger = AccessFailure(), logging.getLogger('poetry.repositories')
    logger.addHandler(handler)
    try:
        links = repository.find_links_for_package(package)
    finally:
        logger.removeHandler(handler)
    if handler.denied:
        error = HTTPError('Poetry repository denied metadata access')
        error.preflight_authentication_failure = True
        raise error
    # Reuse the installed Poetry version's policy objects without choose_for:
    # that method can download whole archives to compute missing index hashes.
    chooser = Chooser(pool, env, config)
    no_binary = chooser._no_binary_policy
    only_binary = getattr(chooser, '_only_binary_policy', None)
    exact_no = getattr(no_binary, 'has_exact_package', lambda name: False)(package.name)
    exact_only = bool(only_binary and getattr(only_binary, 'has_exact_package', lambda name: False)(package.name))
    reject_wheel = exact_no or not no_binary.allows(package.name) and not exact_only
    reject_sdist = bool(only_binary and (exact_only or not only_binary.allows(package.name) and not exact_no))
    locked_hashes = {f['hash'] for f in package.files}
    locked_kinds = {value.split(':', 1)[0] for value in locked_hashes}
    candidates, records, rejected = [], [], {}
    for link in links:
        hashes, comparable = poetry_link_hashes(link, locked_kinds)
        reason = ('binary_policy' if link.is_wheel and reject_wheel or link.is_sdist and reject_sdist
                  else 'wheel_platform_mismatch' if link.is_wheel and not Wheel(link.filename).is_supported_by_environment(env)
                  else 'unsupported_format' if not link.is_wheel and not link.is_sdist
                  else 'lock_hash_mismatch' if comparable and comparable not in locked_hashes
                  else None)
        if reason:
            rejected[reason] = rejected.get(reason, 0) + 1
        else:
            candidates.append(link)
        if len(records) < 50:
            records.append({'filename': link.filename, 'reported_hashes': sorted(hashes),
                            'decision': reason or 'candidate',
                            'hash_check': 'metadata_match' if comparable in locked_hashes
                            else 'metadata_mismatch' if comparable else 'deferred_to_installer'})
    official = {}
    if not candidates and (result.get('source_url') or '').rstrip('/') in {'https://pypi.org/simple', 'https://pypi.org'}:
        official['official_availability'] = official_artifact_status(result['name'], result['version'], [dict(f) for f in package.files])
    return {**result, **official, 'candidates': len(candidates), 'raw_candidates': len(links),
            'candidate_records': records, 'candidate_records_truncated': len(links) > len(records),
            'rejected_candidates': rejected,
            'reason': 'no_index_candidates' if not links else 'all_candidates_rejected' if not candidates else None,
            'status': 'available' if candidates else 'unavailable',
            'source_build': bool(candidates) and not any(link.is_wheel for link in candidates)}


def failed_request_settings(causes):
    """Read the adapter arguments of the failed request, including redirects."""
    import os
    from urllib.parse import urlsplit
    from requests import adapters
    from requests.utils import select_proxy

    for cause in causes:
        trace = cause.__traceback__
        while trace is not None:
            frame = trace.tb_frame
            trace = trace.tb_next
            if frame.f_code.co_name != 'send' or frame.f_globals.get('__name__') != adapters.__name__:
                continue
            args = frame.f_locals
            url = getattr(args.get('request'), 'url', None)
            if not isinstance(url, str):
                continue
            try:
                host = urlsplit(url).hostname
                proxy = select_proxy(url, args.get('proxies') or {})
            except (TypeError, ValueError):
                continue
            request = {'host': host, 'proxy_used': bool(proxy)}
            if proxy:
                try:
                    endpoint = urlsplit(proxy)
                    request.update(proxy_host=endpoint.hostname, proxy_port=endpoint.port)
                except ValueError:
                    pass
            verify = args.get('verify')
            if verify is True:
                request['verification'] = 'requests_default'
                bundle = adapters.DEFAULT_CA_BUNDLE_PATH
            elif isinstance(verify, str):
                request['verification'] = 'custom_bundle'
                bundle = verify
            else:
                request['verification'] = 'disabled' if verify is False else 'unknown'
                bundle = None
            if bundle and '://' not in bundle:
                request.update(ca_bundle=bundle, ca_bundle_exists=os.path.exists(bundle))
            return request
    return None


def poetry_transport_failure(exc):
    """Describe the failure without issuing another request or logging credentials."""
    import errno
    import re
    import ssl
    from requests.exceptions import RequestException, SSLError

    # urllib3 preserves some causes in MaxRetryError.reason, ProxyError.original_error
    # or exception arguments, even when Python's explicit chain ends at the wrapper.
    causes, pending = [], [exc]
    while pending and len(causes) < 16:
        cause = pending.pop(0)
        if any(cause is seen for seen in causes):
            continue
        causes.append(cause)
        children = (cause.__cause__ or cause.__context__, getattr(cause, 'reason', None),
                    getattr(cause, 'original_error', None), *cause.args[:4])
        pending.extend(child for child in children if isinstance(child, BaseException))

    status = next((e.response.status_code for e in causes
                   if getattr(getattr(e, 'response', None), 'status_code', None) is not None), None)
    evidence = {'exception_type': type(exc).__name__, 'http_status': status,
                'exception_chain': [type(e).__name__ for e in causes]}
    # Only retain structured OpenSSL diagnostics. Wrapper text can contain
    # authenticated URLs, query strings, headers and proxy credentials.
    ssl_reasons = []
    for cause in causes:
        reason = getattr(cause, 'reason', None)
        if isinstance(cause, ssl.SSLError) and isinstance(reason, str):
            ssl_reasons.append(reason)
        elif isinstance(cause, SSLError) or type(cause).__name__ == 'SSLError':
            ssl_reasons.extend(re.findall(r'\[SSL: ([A-Z0-9_]{1,96})\]', str(cause)[:4096]))
        if isinstance(cause, ssl.SSLCertVerificationError):
            evidence['verify_code'] = getattr(cause, 'verify_code', None)
            evidence['verify_message'] = (getattr(cause, 'verify_message', '') or '')[:256]
    if ssl_reasons:
        evidence['ssl_reasons'] = list(dict.fromkeys(ssl_reasons))

    request = failed_request_settings(causes)
    if request:
        evidence['request'] = request
    denied = status in {401, 403, 407} or any(getattr(e, 'preflight_authentication_failure', False) for e in causes)
    tls = any(isinstance(e, (SSLError, ssl.SSLError)) for e in causes)
    interrupted = ('UNEXPECTED_EOF_WHILE_READING' in ssl_reasons or any(
        isinstance(e, (ssl.SSLEOFError, TimeoutError)) or
        isinstance(e, OSError) and e.errno in {errno.ECONNRESET, errno.EPIPE} for e in causes))
    missing_bundle = evidence.get('request', {}).get('ca_bundle_exists') is False
    verify_failed = 'verify_code' in evidence or 'CERTIFICATE_VERIFY_FAILED' in ssl_reasons
    if denied or missing_bundle or verify_failed or (tls and not interrupted):
        category = 'authentication_or_certificate_failure'
    elif any(isinstance(e, (RequestException, OSError)) for e in causes):
        category = 'network_failure'
    else:
        category = 'adapter_failure'
    return category, evidence


def runtime_poetry_preflight(args, skip_packages, receipt):
    import json
    import os
    import re
    import signal
    import subprocess
    import sys
    import traceback
    from concurrent.futures import ThreadPoolExecutor, as_completed
    try:
        from importlib import metadata
    except ImportError:
        import importlib_metadata as metadata
    from pathlib import Path

    results, selected, environment = [], {}, {}
    executable = os.environ.get('REA_PREFLIGHT_POETRY_EXECUTABLE')
    tool = {'python': sys.executable, 'prefix': sys.prefix, 'versions': {}}
    for distribution in ('poetry', 'poetry-core'):
        try:
            tool['versions'][distribution] = metadata.version(distribution)
        except metadata.PackageNotFoundError:
            tool['versions'][distribution] = None

    def record(status, failure=None):
        document = {'status': status, 'packages': list(results), 'selected_count': len(selected),
                    'selection': {'args': args, 'cwd': str(Path.cwd()),
                                  'poetry_executable': executable,
                                  'tool': tool, 'environment': environment},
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
        # A failed package-manager command is not a broken metadata adapter.
        # Keep its output verbatim above the receipt and preserve the original
        # status/command so the host can classify the underlying installer error.
        if package is None and isinstance(exc, (subprocess.CalledProcessError, subprocess.TimeoutExpired)):
            timed_out = isinstance(exc, subprocess.TimeoutExpired)
            category = 'timeout' if timed_out else 'package_manager_failure'
            if timed_out and exc.output:
                print(exc.output.decode('utf-8', errors='replace') if isinstance(exc.output, bytes)
                      else exc.output, flush=True)
            record(category, {'exception_type': type(exc).__name__, 'manager': 'poetry',
                              'command': exc.cmd, 'returncode': getattr(exc, 'returncode', None),
                              'timeout_seconds': getattr(exc, 'timeout', None),
                              'availability': 'unconfirmed'})
            print('[dependency-preflight] ' + category + ': poetry install --dry-run ' +
                  ('exceeded its timeout' if timed_out else 'exited with code ' + str(exc.returncode)), flush=True)
            os._exit(75)
        category, transport = poetry_transport_failure(exc)
        context = {}
        if package is not None:
            try:
                context, _ = poetry_artifact_context(package, poetry.pool)
            except Exception:
                context = {'name': package.name, 'version': str(package.version)}
        reason = transport.get('verify_message') or ', '.join(transport.get('ssl_reasons', []))
        if category == 'adapter_failure':
            # No source lines or locals: they can contain repository credentials.
            message = re.sub(r'(?i)\b[a-z][a-z0-9+.-]*://[^\s\x27"<>]+', '[redacted URL]', str(exc))
            message = re.sub(r'(?i)\b(authorization|cookie|set-cookie)\s*:[^\r\n]+', r'\1: [redacted]', message)
            message = re.sub(r'(?i)\b([\w.-]*(?:token|password|secret|signature)|api[_-]?key)'
                             r'([\x27"]?\s*[=:]\s*[\x27"]?)[^\s\x27",;}&]+', r'\1\2[redacted]', message)
            reason = ' '.join(message.splitlines())[:1000]
            transport.update(message=reason, traceback=[
                {'file': frame.f_code.co_filename, 'function': frame.f_code.co_name, 'line': line}
                for frame, line in traceback.walk_tb(exc.__traceback__)])
        record(category, {**context, **transport, 'availability': 'unconfirmed'})
        print('[dependency-preflight] ' + category + ': cannot inspect ' +
              (package.name if package is not None else 'locked selection') +
              ' (' + type(exc).__name__ + (': ' + reason if reason else '') + '); availability unconfirmed', flush=True)
        os._exit(75)

    # Bound repository retries and thread shutdowns, including a slow repository.
    signal.signal(signal.SIGALRM, expired)
    signal.alarm(180)
    try:
        from poetry.utils.env import EnvManager
        poetry, selected = locked_poetry_selection(args, executable)
    except Exception as exc:
        failed_exception(exc)
        return
    if selected is None:
        selected = {}
        record('selection_unchecked', {'reason': 'no_lockfile', 'availability': 'unconfirmed'})
        signal.alarm(0)
        print('[dependency-preflight] selection_unchecked: no existing Poetry lock; original installation will resolve dependencies', flush=True)
        return
    if skip_packages:
        skip_packages = [*skip_packages, *[name for name in selected if name.startswith('nvidia-') or name in {'triton', 'pytorch-triton'}]]
    try:
        env = EnvManager(poetry).get()
        environment = {'path': str(env.path), 'python': str(env.python)}
    except Exception as exc:
        failed_exception(exc)
        return
    print('[dependency-preflight] Checking selected dependency metadata: ' + str(len(selected)), flush=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        futures = {pool.submit(inspect_poetry_artifact, p, poetry.pool, env, poetry.config): p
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

runtime_poetry_preflight(['--no-root', '--with', 'dev,docs'], [], '/opt/env-agent-preflight/ci-test-prereq-02-3cae1c73.json')
REA_PREFLIGHT
REPO_ENV_STEP

FROM rea-ci-step-11 AS rea-ci-step-12
RUN printf '%s\n' REPO_ENV_AGENT_STEP:12:55aeede1482ffaea7a8703bfc7321b53a9f6bc519b0c0e88719802c108335d4e; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; if /usr/local/bin/python -I -c 'import json,sys; sys.exit(0 if json.load(open('"'"'/opt/env-agent-preflight/ci-test-prereq-02-3cae1c73.json'"'"'))['"'"'source_builds'"'"'] else 1)'; then mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends build-essential && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential)); fi

FROM rea-ci-step-12 AS rea-ci-step-13
RUN printf '%s\n' REPO_ENV_AGENT_STEP:13:ba06ee24d44ebbc16ad169e5aab82b376b09915318910ad23da44a08cc865b8c; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export GITHUB_ACTIONS=true; export POETRY_INSTALLER_MAX_WORKERS=4; export POETRY_NO_INTERACTION=1; export POETRY_VIRTUALENVS_CREATE=false; export VIRTUAL_ENV=/opt/venv; poetry install --no-root --with dev,docs

FROM rea-ci-step-13 AS rea-ci-step-14
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:14:903308501ce589fd90a99a5b2c8d66e8b4459b3db80943082f3275ea1278bcaf; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export GITHUB_ACTIONS=true; # REA_POETRY_INVOCATION_V1
export PATH="/opt/env-agent-preflight/shims:$PATH"
poetry run mkdocs build
REPO_ENV_STEP

FROM rea-ci-step-14 AS rea-ci-step-15
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:15:87c35a6de573c28def4026f27e5dc4cdb39db1025379100c648c0c9e64da0bc7; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
from pip._vendor.packaging.specifiers import SpecifierSet
version = subprocess.check_output(['/opt/venv/bin/python', '-c',
    'import platform; print(platform.python_version())'], text=True).strip()
if version.split('.')[:2] != ['3', '12']: raise RuntimeError(('Python version changed', version))
constraints = ['<3.13,>=3.10']
if not any(version in SpecifierSet(spec) for spec in constraints): raise RuntimeError(('requires-python violated', version))
PY
REPO_ENV_STEP

FROM rea-ci-step-15 AS rea-ci-step-16
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:16:0eb9510050806740897886ada8086f3f24a8faef33c4c2cba16705fbb6642fb7; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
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

FROM rea-ci-step-16 AS rea-ci-step-17
RUN printf '%s\n' REPO_ENV_AGENT_STEP:17:f535e6d861c85bc317174645a4c9d86e92a2ea9293c7ea66cf91f9d96ad184fc; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PIP_CONSTRAINT=''; export PIP_EDITABLE=''; export PIP_REQUIREMENT=''; /opt/tools/pip/bin/python -m pip --python /opt/tools/pipx/bin/python install --no-input --no-deps argcomplete===3.9.3 click===8.5.1 packaging===26.4 pip===25.0.1 pipx===1.7.1 platformdirs===4.16.0 userpath===1.9.2 && /opt/tools/pip/bin/python -m pip --python /opt/tools/poetry/bin/python install --no-input --no-deps build===1.6.1 cachecontrol===0.14.4 certifi===2026.11.20 cffi===2.1.1 charset-normalizer===3.5.3 cleo===2.1.0 crashtest===0.4.1 cryptography===51.0.1 distlib===0.4.5 dulwich===0.21.7 fastjsonschema===2.22.3 filelock===3.32.7 idna===3.22 installer===0.7.0 jaraco-classes===3.4.0 jeepney===0.9.0 keyring===24.3.1 more-itertools===11.2.1 msgpack===1.2.4 packaging===26.4 pexpect===4.9.0 pip===25.0.1 pkginfo===1.13.3 platformdirs===4.16.0 poetry===1.8.2 poetry-core===1.9.0 poetry-plugin-export===1.8.0 ptyprocess===0.7.0 pycparser===3.12 pyproject-hooks===1.3.3 rapidfuzz===3.14.7 requests===2.34.2 requests-toolbelt===1.0.0 secretstorage===3.5.0 shellingham===1.5.4 tomlkit===0.15.3 trove-classifiers===2026.9.21.13 urllib3===2.8.1 virtualenv===20.39.1 && /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install --no-input --no-deps asgiref===3.8.1 attrs===23.2.0 babel===2.15.0 bcrypt===4.1.3 certifi===2024.6.2 cffi===1.16.0 cfgv===3.4.0 charset-normalizer===3.3.2 click===8.1.7 colorama===0.4.6 coverage===7.4.4 cryptography===42.0.8 defusedxml===0.7.1 distlib===0.3.8 django===5.0.6 django-debug-toolbar===4.3.0 django-filter===24.2 django-netfields===1.3.2 django-prometheus===2.3.1 django-redis===5.4.0 django-rq===2.10.2 django-tables2===2.7.0 django-taggit===5.0.1 djangorestframework===3.15.1 drf-spectacular===0.27.2 drf-spectacular-sidecar===2024.6.1 dulwich===0.21.7 filelock===3.15.1 future===1.0.0 ghp-import===2.1.0 identify===2.5.36 idna===3.7 inflection===0.5.1 iniconfig===2.3.1 jinja2===3.1.4 jsonschema===4.22.0 jsonschema-specifications===2023.12.1 junos-eznc===2.7.1 lxml===5.2.2 markdown===3.5.2 markupsafe===2.1.5 mergedeep===1.3.4 mkdocs===1.6.0 mkdocs-get-deps===0.2.0 mkdocs-material===9.5.27 mkdocs-material-extensions===1.3.1 napalm===5.0.0 ncclient===0.6.15 netaddr===1.3.0 netmiko===4.3.0 netutils===1.8.1 nodeenv===1.9.1 ntc-templates===5.1.0 oauthlib===3.2.2 packaging===23.2 paginate===0.5.6 paramiko===3.4.0 pathspec===0.12.1 pip===25.0.1 platformdirs===4.2.2 pluggy===1.7.0 pre-commit===3.5.0 prometheus-client===0.20.0 psycopg===3.1.19 psycopg-binary===3.1.19 psycopg-pool===3.2.2 pycparser===2.22 pyeapi===1.0.2 pygments===2.18.0 pyixapi===0.2.3 pyjwt===2.8.0 pymdown-extensions===10.7.1 pynacl===1.5.0 pynetbox===7.3.3 pyparsing===3.1.2 pyserial===3.5 pytest===8.3.5 python-dateutil===2.9.0.post0 python3-openid===3.2.0 pyyaml===6.0.1 pyyaml-env-tag===0.1 redis===5.0.6 referencing===0.35.1 regex===2024.5.15 requests===2.32.3 requests-oauthlib===2.0.0 rpds-py===0.18.1 rq===1.16.2 ruff===0.4.9 scp===0.15.0 setuptools===70.0.0 six===1.16.0 social-auth-app-django===5.4.1 social-auth-core===4.5.4 sqlparse===0.5.0 textfsm===1.1.3 transitions===0.9.1 ttp===0.9.5 ttp-templates===0.3.6 typing-extensions===4.12.2 uritemplate===4.1.1 urllib3===2.2.2 virtualenv===20.26.2 watchdog===4.0.1 yamlordereddictloader===0.4.2 && /opt/tools/pip/bin/python -m pip --python /opt/tools/pip/bin/python install --no-input --no-deps pip===25.1.1

FROM rea-ci-step-17 AS rea-ci-step-18
RUN printf '%s\n' REPO_ENV_AGENT_STEP:18:ccc94309cd4c110db14ea5718d18eacb75330e5771c59e1e10de715d9b691d8b; test -x /opt/tools/poetry/bin/poetry && /opt/tools/poetry/bin/poetry --version >/dev/null && test -x /opt/venv/bin/python && /opt/venv/bin/python --version >/dev/null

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

FROM rea-ci-auditor AS rea-ci-audit-15
COPY --from=rea-ci-audit-14 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-15,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 15 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-auditor AS rea-ci-audit-16
COPY --from=rea-ci-audit-15 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-16,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 16 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-auditor AS rea-ci-audit-17
COPY --from=rea-ci-audit-16 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-17,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 17 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-auditor AS rea-ci-audit-18
COPY --from=rea-ci-audit-17 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-18,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 18 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-step-18 AS rea-python-candidate
COPY --from=rea-ci-audit-18 /opt/rea-ci-result.json /opt/env-agent-ci-artifacts.json
CMD ["/opt/venv/bin/python", "--version"]

FROM rea-python-base AS rea-python-audit
RUN --network=none --mount=type=bind,from=rea-python-candidate,target=/opt/rea-installed /usr/local/bin/python -I -S -B - <<'REA_CHECK_PYTHON'
def executable_digest(stream):
    import hashlib

    digest = hashlib.sha256()
    while True:
        chunk = stream.read(1024 * 1024)
        if not chunk:
            return digest.hexdigest()
        digest.update(chunk)
def local_entry(path):
    import os
    import stat

    info = os.lstat(path)
    if stat.S_ISLNK(info.st_mode):
        return {'link': os.readlink(path)}
    if not stat.S_ISREG(info.st_mode) or not info.st_mode & 0o111:
        raise ValueError('Expected an executable file at ' + path)
    with open(path, 'rb') as source:
        return {'sha256': executable_digest(source), 'mode': stat.S_IMODE(info.st_mode)}
def bootstrap_identity():
    """Run only in the clean base, after the controller creates any CI aliases."""
    import os
    import sys

    entries = {}
    # A relocatable CI Python may have an exec wrapper rather than a symlink.
    for path in ('/usr/local/bin/python', os.path.realpath(sys.executable)):
        while path not in entries:
            if len(entries) >= 16:
                raise ValueError('Unexpected Python launcher chain')
            item = entries[path] = local_entry(path)
            if 'link' not in item:
                break
            path = os.path.normpath(os.path.join(os.path.dirname(path), item['link']))
    return entries
def verify_snapshot(root, expected):
    """BuildKit mounts the installed snapshot read-only under an isolated base."""
    import pathlib

    for path, item in expected.items():
        target = pathlib.Path(root, path.lstrip('/'))
        # Never allow an absolute symlink in a mounted directory name to
        # redirect the comparison into the auditor's own filesystem.
        if any(parent.is_symlink() for parent in target.parents) or local_entry(str(target)) != item:
            raise ValueError('Base Python changed at ' + path)

verify_snapshot('/opt/rea-installed', bootstrap_identity())
with open('/rea-python-checked', 'w') as receipt: receipt.write('verified\n')
REA_CHECK_PYTHON
FROM rea-python-candidate
COPY --from=rea-python-audit /rea-python-checked /opt/rea-python-checked
