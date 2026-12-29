# syntax=docker/dockerfile:1
FROM python:3.8-slim-bookworm@sha256:1d52838af602b4b5a831beb13a0e4d073280665ea7be7f69ce2382f29c5a613f AS rea-python-base
LABEL org.opencontainers.image.revision="b0005ffe995efffa3f00a26636d563929e187483"
WORKDIR /workspace
COPY source/ /workspace/
COPY inputs/ /opt/env-agent-inputs/
FROM rea-python-base AS rea-python-candidate
SHELL ["/bin/bash", "-euo", "pipefail", "-c"]

ENV PATH="/opt/env-agent-tools/bin:/opt/venv/bin:/usr/local/bin:/usr/local/sbin:/usr/sbin:/usr/bin:/sbin:/bin" \
    POETRY_VERSION="1.8.2" \
    SHELL="/bin/bash" \
    VIRTUAL_ENV="/opt/venv"

RUN printf '%s\n' REPO_ENV_AGENT_STEP:0:bd28161506345d5db4fdb0e20031c4cd5fc2b5c049e78daf7e619e47c2bcb8dc; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels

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

RUN printf '%s\n' REPO_ENV_AGENT_STEP:3:828bdc76ec15eaf7573d692e0e12a9c0d71cda2f843a1a2bd3c41bf9031886a0; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export REA_FROZEN_APT_ARCHIVES=d09774c42e42107c7c3f24f15e30ef8e0208b58962d4c992c5fc0c02c6540845; /usr/local/bin/python -I -S /opt/env-agent-inputs/apt-installer.py a0c0ca18d107c7add8da5e0881235cf5616294f984d78a447c38bc537e9634b9 d09774c42e42107c7c3f24f15e30ef8e0208b58962d4c992c5fc0c02c6540845 'mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends git && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends git) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends git))'

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:4:d55b34d0aadb9bbaac4df242fed2fa152e076e1ba65a56361fb47922c2182b30; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; # REA_POETRY_INVOCATION_V1
export PATH="/opt/env-agent-preflight/shims:$PATH"
mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends make && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends make) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends make))
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:5:7bffaa95754878449bdad2ac1b766832ad8aa3b9cf6217b8b2118ac07047d28c; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export REA_FROZEN_APT_ARCHIVES=991cd6487f81180b11a1eed33b129778a8d447ec34d84233a38b407d7098cfb2; /usr/local/bin/python -I -S /opt/env-agent-inputs/apt-installer.py 09c34836ab102875612858167cf827b94108172452f88f22b7b07aaba6590fee 991cd6487f81180b11a1eed33b129778a8d447ec34d84233a38b407d7098cfb2 'mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends build-essential patch pkg-config && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential patch pkg-config) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential patch pkg-config))'

RUN printf '%s\n' REPO_ENV_AGENT_STEP:6:b6647585c45ce878700fa282613f3ffb9521c212ed690fc4ac017165c93d14f5; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pip && /opt/tools/pip/bin/python -m pip install --no-input pip==25.0.1 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pip/bin/pip /opt/env-agent-tools/bin/pip

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:7:b50a5e6cfc1b76f7d96939083faadd96f1bcbf37fe672b7a43f0fb4b47a6a0e1; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; # REA_POETRY_INVOCATION_V1
export PATH="/opt/env-agent-preflight/shims:$PATH"
/usr/local/bin/python -m venv /opt/venv
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:8:1161c483787a4bd3ba8bec765ad5f1588cbba38b785817292430bb53c47792e9; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/poetry && /opt/tools/pip/bin/python -m pip --python /opt/tools/poetry/bin/python install --no-input poetry==1.8.2 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/poetry/bin/poetry /opt/env-agent-tools/bin/poetry

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:9:030f4aead7f44d20d902222cf0b6dc0a866eebf06f75a8d10c603c81abf8e6a7; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export POETRY_INSTALLER_MAX_WORKERS=4; export POETRY_NO_INTERACTION=1; export POETRY_VIRTUALENVS_CREATE=false; export PYTHONHOME=''; export PYTHONNOUSERSITE=1; export PYTHONPATH=''; export VIRTUAL_ENV=/opt/venv; # REA_POETRY_PREFLIGHT_V1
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

runtime_poetry_preflight(['--all-extras'], [], '/opt/env-agent-preflight/ci-test-prereq-01-38a00ec9.json')
REA_PREFLIGHT
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:10:e110055641424cec841c8c9e66247f7513d9e518cb21d939ff890e9d7b7f13fb; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; if /usr/local/bin/python -I -c 'import json,sys; sys.exit(0 if json.load(open('"'"'/opt/env-agent-preflight/ci-test-prereq-01-38a00ec9.json'"'"'))['"'"'source_builds'"'"'] else 1)'; then mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends build-essential && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential)); fi

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:11:a3a3c45fed2a55263946b47d0a13cbfbc5568972b32bafdf0fcf19dfbe60778c; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PYTHONHOME=''; export PYTHONNOUSERSITE=1; export PYTHONPATH=''; /opt/tools/poetry/bin/python -I -c 'def runtime_tool_probe(tool, modules, installer_python=None):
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

RUN printf '%s\n' REPO_ENV_AGENT_STEP:12:3a77de302c67b54fa959d2a3cace5ac34168ef2c3647ddfa1adac9614553d8c1; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export POETRY_INSTALLER_MAX_WORKERS=4; export POETRY_NO_INTERACTION=1; export POETRY_VIRTUALENVS_CREATE=false; export VIRTUAL_ENV=/opt/venv; poetry install --all-extras

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:13:5f5fffa2c59d85eed75c5819df2f600a0c7f7d6dcec0fba7b782a70c9fcaf799; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
from pip._vendor.packaging.specifiers import SpecifierSet
version = subprocess.check_output(['/opt/venv/bin/python', '-c',
    'import platform; print(platform.python_version())'], text=True).strip()
if version.split('.')[:2] != ['3', '8']: raise RuntimeError(('Python version changed', version))
constraints = ['<3.11,>=3.8']
if not any(version in SpecifierSet(spec) for spec in constraints): raise RuntimeError(('requires-python violated', version))
PY
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:14:0eb9510050806740897886ada8086f3f24a8faef33c4c2cba16705fbb6642fb7; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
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

RUN printf '%s\n' REPO_ENV_AGENT_STEP:15:205c484118a7387e2a0f428bc698ed746650c683cf2205be23503b4a6b4d6d2d; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && cp -a /opt/env-agent-inputs/wheels/. /opt/env-agent-wheels/ # frozen-wheel-recipe:02df88753b60fbb69ab41ebedcf8d7cb1556a1c38f3689a5a1afef524412796b

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:16:7fe0e9d8b23763897c5eecedaf13821a469e16e4cfffb7753b28b6cafc70ce62; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export POETRY_INSTALLER_MAX_WORKERS=4; export POETRY_NO_INTERACTION=1; export POETRY_VIRTUALENVS_CREATE=false; export PYTHONHOME=''; export PYTHONNOUSERSITE=1; export PYTHONPATH=''; export VIRTUAL_ENV=/opt/venv; # REA_POETRY_PREFLIGHT_V1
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

runtime_poetry_preflight(['--all-extras', '--with', 'sortingExtension'], [], '/opt/env-agent-preflight/install-sorting-extensio-a30b4d7e.json')
REA_PREFLIGHT
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:17:ebeb8d1e230544d2bc3cf832ae71fa0005c4a148d1669a4401cce1d74f09b597; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; if /usr/local/bin/python -I -c 'import json,sys; sys.exit(0 if json.load(open('"'"'/opt/env-agent-preflight/install-sorting-extensio-a30b4d7e.json'"'"'))['"'"'source_builds'"'"'] else 1)'; then mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends build-essential && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential)); fi

RUN printf '%s\n' REPO_ENV_AGENT_STEP:18:d9ab648a1c68e8a7473a956d627176afc537abd818637ac0ccb2cc1bb7f268df; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export POETRY_INSTALLER_MAX_WORKERS=4; export POETRY_NO_INTERACTION=1; export POETRY_VIRTUALENVS_CREATE=false; export VIRTUAL_ENV=/opt/venv; poetry install --all-extras --with sortingExtension

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:19:5159c55ca030f7f55798ee40680f200490c1488633b2403bafe012118a8054fb; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; # REA_POETRY_INVOCATION_V1
export PATH="/opt/env-agent-preflight/shims:$PATH"
apt-get update && apt-get install -y --no-install-recommends openmpi-bin libopenmpi-dev
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:20:b0a9e26315f02c56596cbf4c21f9e67e6a7219cf2b657907a245b580dabd377e; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export POETRY_INSTALLER_MAX_WORKERS=4; export POETRY_NO_INTERACTION=1; export POETRY_VIRTUALENVS_CREATE=false; export PYTHONHOME=''; export PYTHONNOUSERSITE=1; export PYTHONPATH=''; export VIRTUAL_ENV=/opt/venv; # REA_POETRY_PREFLIGHT_V1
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

runtime_poetry_preflight(['--all-extras', '--with', 'sortingExtension,mpi'], [], '/opt/env-agent-preflight/install-mpi-dependency-g-c9f12834.json')
REA_PREFLIGHT
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:21:1fd73a761a6e301da56a91cf272624dd597de0912158080e103da6c579e72dac; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; if /usr/local/bin/python -I -c 'import json,sys; sys.exit(0 if json.load(open('"'"'/opt/env-agent-preflight/install-mpi-dependency-g-c9f12834.json'"'"'))['"'"'source_builds'"'"'] else 1)'; then mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends build-essential && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential)); fi

RUN printf '%s\n' REPO_ENV_AGENT_STEP:22:4dcbadbde447902ae128b1635f7fd55aafb6a04ac11df2b77dc572c17fcf432e; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export POETRY_INSTALLER_MAX_WORKERS=4; export POETRY_NO_INTERACTION=1; export POETRY_VIRTUALENVS_CREATE=false; export VIRTUAL_ENV=/opt/venv; poetry install --all-extras --with sortingExtension,mpi

RUN printf '%s\n' REPO_ENV_AGENT_STEP:23:c6df12c3f97e67949edd8f131c3cc5666dd6ae2a363cb28a4b67a314b70843c5; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PIP_CONSTRAINT=''; export PIP_EDITABLE=''; export PIP_REQUIREMENT=''; /opt/tools/pip/bin/python -m pip --python /opt/tools/poetry/bin/python install --no-input --no-deps build===1.2.2.post1 cachecontrol===0.14.2 certifi===2026.11.20 cffi===1.17.1 charset-normalizer===3.5.3 cleo===2.1.0 crashtest===0.4.1 cryptography===47.0.0 distlib===0.4.5 dulwich===0.21.7 fastjsonschema===2.21.2 filelock===3.16.1 idna===3.15 importlib-metadata===8.5.0 importlib-resources===6.4.5 installer===0.7.0 jaraco-classes===3.4.0 jeepney===0.9.0 keyring===24.3.1 more-itertools===10.5.0 msgpack===1.1.1 packaging===26.2 pexpect===4.9.0 pip===23.0.1 pkginfo===1.12.1.2 platformdirs===4.3.6 poetry===1.8.2 poetry-core===1.9.0 poetry-plugin-export===1.8.0 ptyprocess===0.7.0 pycparser===2.23 pyproject-hooks===1.3.3 rapidfuzz===3.9.7 requests===2.32.4 requests-toolbelt===1.0.0 secretstorage===3.3.3 setuptools===56.0.0 shellingham===1.5.4 tomli===2.5.0 tomlkit===0.13.3 trove-classifiers===2026.9.21.13 typing-extensions===4.13.2 urllib3===2.2.3 virtualenv===20.39.1 zipp===3.20.2 && /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install --no-input --no-deps accessible-pygments===0.0.4 alabaster===0.7.13 annotated-types===0.6.0 antlr4-python3-runtime===4.9.3 arrow===1.3.0 astroid===2.15.8 asttokens===2.4.0 attrs===23.1.0 babel===2.13.1 backcall===0.2.0 beautifulsoup4===4.12.2 black===24.3.0 certifi===2023.7.22 cfgv===3.4.0 charset-normalizer===3.3.1 click===8.1.7 colorama===0.4.6 comm===0.1.4 contourpy===1.1.1 coverage===7.3.2 cycler===0.12.1 debugpy===1.8.0 decorator===5.1.1 dill===0.3.7 distlib===0.3.7 docutils===0.19 dtaidistance===2.3.10 elephant===0.13.0 exceptiongroup===1.1.3 executing===2.0.0 fastjsonschema===2.18.1 filelock===3.12.4 flake8===5.0.4 flatten-dict===0.4.2 fonttools===4.43.1 graphviz===0.20.1 greenlet===3.0.0 h5py===3.10.0 identify===2.5.30 idna===3.7 imagesize===1.4.1 importlib-metadata===6.8.0 importlib-resources===6.1.0 iniconfig===2.0.0 ipykernel===6.25.2 ipython===8.12.3 isort===5.12.0 jedi===0.19.1 jinja2===3.1.3 joblib===1.3.2 jsonlines===4.0.0 jsonpickle===3.0.2 jsonschema===4.19.1 jsonschema-specifications===2023.7.1 jupyter-cache===0.6.1 jupyter-client===8.4.0 jupyter-core===5.4.0 kiwisolver===1.4.5 lazy-object-proxy===1.9.0 llvmlite===0.41.1 machinable===4.6.1 markdown-it-py===2.2.0 markupsafe===2.1.3 matplotlib===3.7.3 matplotlib-inline===0.1.6 mccabe===0.7.0 mdit-py-plugins===0.3.5 mdurl===0.1.2 meautility===1.5.1 mpi4py===3.1.5 mypy===1.6.1 mypy-extensions===1.0.0 myst-nb===0.17.2 myst-parser===0.18.1 nbclient===0.7.4 nbformat===5.9.2 neo===0.11.1 nest-asyncio===1.5.8 networkx===3.1 nodeenv===1.8.0 numba===0.58.1 numpy===1.24.4 numpydoc===1.6.0 omegaconf===2.3.0 opencv-python===4.8.1.78 packaging===23.2 pandas===2.0.3 parso===0.8.3 pathspec===0.11.2 pexpect===4.8.0 pickleshare===0.7.5 pillow===10.3.0 pip===23.0.1 pkgutil-resolve-name===1.3.10 platformdirs===3.11.0 pluggy===1.3.0 pre-commit===3.5.0 prompt-toolkit===3.0.39 psutil===5.9.6 ptyprocess===0.7.0 pure-eval===0.2.2 pycodestyle===2.9.1 pydantic===2.4.2 pydantic-core===2.10.1 pydata-sphinx-theme===0.13.3 pydocstyle===6.3.0 pyflakes===2.5.0 pygments===2.16.1 pyinform===0.2.0 pylint===2.17.7 pyparsing===3.1.1 pyserial===3.5 pytest===7.4.2 pytest-cov===4.1.0 pytest-html===4.0.2 pytest-metadata===3.0.0 pytest-mock===3.12.0 pytest-mpi===0.6 python-dateutil===2.8.2 pytz===2023.3.post1 pyupgrade===3.8.0 pyvis===0.3.2 pywavelets===1.4.1 pyyaml===6.0.1 pyzmq===25.1.1 quantities===0.14.1 readthedocs-sphinx-search===0.3.2 referencing===0.30.2 requests===2.32.0 rpds-py===0.10.6 scikit-learn===1.3.2 scikit-learn-extra===0.3.0 scipy===1.10.1 seaborn===0.12.2 setuptools===68.2.2 setuptools-scm===8.0.4 six===1.16.0 snowballstemmer===2.2.0 soupsieve===2.5 sphinx===5.3.0 sphinx-autodoc-typehints===1.23.0 sphinx-copybutton===0.5.2 sphinx-togglebutton===0.3.2 sphinxcontrib-applehelp===1.0.4 sphinxcontrib-devhelp===1.0.2 sphinxcontrib-htmlhelp===2.0.1 sphinxcontrib-jsmath===1.0.1 sphinxcontrib-mermaid===0.9.2 sphinxcontrib-qthelp===1.0.3 sphinxcontrib-serializinghtml===1.1.5 sqlalchemy===2.0.22 stack-data===0.6.3 tabulate===0.9.0 threadpoolctl===3.2.0 tokenize-rt===5.2.0 tomli===2.0.1 tomlkit===0.12.1 tornado===6.4.1 tqdm===4.66.3 traitlets===5.11.2 types-python-dateutil===2.8.19.14 typing-extensions===4.8.0 tzdata===2023.3 urllib3===2.2.2 uuid7===0.1.0 virtualenv===20.24.6 viziphant===0.3.0 wcwidth===0.2.8 wheel===0.41.2 wrapt===1.15.0 zipp===3.17.0 && /opt/tools/pip/bin/python -m pip --python /opt/tools/pip/bin/python install --no-input --no-deps pip===25.0.1 setuptools===56.0.0

RUN printf '%s\n' REPO_ENV_AGENT_STEP:24:ccc94309cd4c110db14ea5718d18eacb75330e5771c59e1e10de715d9b691d8b; test -x /opt/tools/poetry/bin/poetry && /opt/tools/poetry/bin/poetry --version >/dev/null && test -x /opt/venv/bin/python && /opt/venv/bin/python --version >/dev/null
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
