# syntax=docker/dockerfile:1
FROM python:3.9-slim-bookworm@sha256:a02e9c5406c416c504d6c9a1a306ff4080c3173f1008d192f953bd20382a2d5c
LABEL org.opencontainers.image.revision="0a41ea141394ccca9df1625e1d44ea132a2ccf37"
WORKDIR /workspace
COPY source/ /workspace/
COPY inputs/ /opt/env-agent-inputs/
SHELL ["/bin/bash", "-euo", "pipefail", "-c"]

ENV PATH="/opt/venv/bin:/opt/env-agent-tools/bin:/usr/local/bin:/usr/local/sbin:/usr/sbin:/usr/bin:/sbin:/bin:/opt/env-agent-pipx/bin" \
    PIPX_BIN_DIR="/opt/env-agent-pipx/bin" \
    PIP_CONSTRAINT="/opt/env-agent-preflight/constraints.txt" \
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
printf '%s\n' REPO_ENV_AGENT_STEP:2:12aeeca071d64290e0f9daf9a86390eb219218c0eb11fb369f7d30029a533a63; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; # REA_POETRY_INVOCATION_V1
export PATH="/opt/env-agent-preflight/shims:$PATH"
mkdir -p /opt/env-agent-preflight && printf '%s\n' 'nodeenv>=1.9.1' 'setuptools<66' > /opt/env-agent-preflight/constraints.txt
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:3:c5316af8bbfc5f9d57a47b3c8c715e2da89f1033371eb2d1280242b814f9d528; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; # REA_POETRY_INVOCATION_V1
export PATH="/opt/env-agent-preflight/shims:$PATH"
printf '%s\n' 'nodeenv>=1.9.1' 'setuptools<66' > /opt/env-agent-preflight/constraints.txt
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:4:10a86d6a9d5d1f81d3e405d3ea8f1a3c90e1233096379d1d0e94124123a5f20e; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python -I -S - <<'REA_DEBIAN_HTTPS'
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

RUN printf '%s\n' REPO_ENV_AGENT_STEP:5:425fc59dfc0dfdffc1a62a80901762c4073b6d7252e1a768cc975ed744f60178; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends git && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends git) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends git))

RUN printf '%s\n' REPO_ENV_AGENT_STEP:6:fcf51ee2fc76bfb8effaaca2f9109cbe0b4758268168e5a8eebd926312fa7f8a; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends build-essential patch pkg-config && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential patch pkg-config) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential patch pkg-config))

RUN printf '%s\n' REPO_ENV_AGENT_STEP:7:91e3e52e6f9d417b6498c38fd1d2bbf09560c2d5f63d637a761d1391438770b5; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PIP_CONSTRAINT=''; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pip && /opt/tools/pip/bin/python -m pip install --no-input pip==25.1.1 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pip/bin/pip /opt/env-agent-tools/bin/pip

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:8:b50a5e6cfc1b76f7d96939083faadd96f1bcbf37fe672b7a43f0fb4b47a6a0e1; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; # REA_POETRY_INVOCATION_V1
export PATH="/opt/env-agent-preflight/shims:$PATH"
/usr/local/bin/python -m venv /opt/venv
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:9:818eb299e99c9ea34aac31bb66947227ddc710d7d4df27f6f4ca9b81bd336fe3; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PIP_CONSTRAINT=''; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/nox && /opt/tools/pip/bin/python -m pip --python /opt/tools/nox/bin/python install --no-input nox==2025.2.9 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/nox/bin/nox /opt/env-agent-tools/bin/nox

RUN printf '%s\n' REPO_ENV_AGENT_STEP:10:03a4c2dae2daf23df2c32bb8ef57c43cdc6194efef84a7a10c007cf453ae82f0; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PIP_CONSTRAINT=''; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/poetry && /opt/tools/pip/bin/python -m pip --python /opt/tools/poetry/bin/python install --no-input poetry==1.8.2 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/poetry/bin/poetry /opt/env-agent-tools/bin/poetry

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:11:846a45c36a79c74b63916737f3ad68b290a9a1834d1f850518b6b611878c505c; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; # REA_POETRY_INVOCATION_V1
export PATH="/opt/env-agent-preflight/shims:$PATH"
python3 -m pip install pipx
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:12:f21611f2d92e920552c3c33452ef6e4278e762e74fa673bf52a684c0fbfc98e7; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; # REA_POETRY_INVOCATION_V1
export PATH="/opt/env-agent-preflight/shims:$PATH"
python3 -m pipx ensurepath
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:13:00ec837bc67690ca58fa0ae236f38686f8563aaf33d05eded18d0c39b31745b8; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PIP_CONSTRAINT=''; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pipx && /opt/tools/pip/bin/python -m pip --python /opt/tools/pipx/bin/python install --no-input pipx==1.7.1 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pipx/bin/pipx /opt/env-agent-tools/bin/pipx

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:14:266ab5a685074da2849a629c9947fbb17e570c3c19f435308a3118d3450c96b9; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; # REA_POETRY_INVOCATION_V1
export PATH="/opt/env-agent-preflight/shims:$PATH"
pipx install poetry
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:15:a3a3c45fed2a55263946b47d0a13cbfbc5568972b32bafdf0fcf19dfbe60778c; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PYTHONHOME=''; export PYTHONNOUSERSITE=1; export PYTHONPATH=''; /opt/tools/poetry/bin/python -I -c 'def runtime_tool_probe(tool, modules, installer_python=None):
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

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:16:a355dd34bce25ef3b840ce62b3c0312d8f576e1e8fc2a9adfdd4f09b7ec1a2e8; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; # REA_POETRY_INVOCATION_V1
export PATH="/opt/env-agent-preflight/shims:$PATH"
poetry --version
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:17:913e3475f6e41e25f61f65c789f1628248356341c3668361b3f0fffd97883f29; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; # REA_POETRY_INVOCATION_V1
export PATH="/opt/env-agent-preflight/shims:$PATH"
pipx install nox
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:18:eb7f3240a16825cdb7854e3993e0ad32aa5894e55c56355f19da1985cb291913; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; # REA_POETRY_INVOCATION_V1
export PATH="/opt/env-agent-preflight/shims:$PATH"
pipx inject nox nox-poetry
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:19:d1831538dc01ad3ebffdb13628185b737c42f7459e25b10f92c5edebeec253f3; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export POETRY_INSTALLER_MAX_WORKERS=4; export POETRY_NO_INTERACTION=1; export POETRY_VIRTUALENVS_CREATE=false; export PYTHONHOME=''; export PYTHONNOUSERSITE=1; export PYTHONPATH=''; export VIRTUAL_ENV=/opt/venv; # REA_POETRY_PREFLIGHT_V1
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

runtime_poetry_preflight([], [], '/opt/env-agent-preflight/ci-test-prereq-07-1958d345.json')
REA_PREFLIGHT
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:20:1b0f16ea5ed5932dc899a1f8a7b86045c3d754b990c351fe44caa8db9e12d635; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; if /usr/local/bin/python -I -c 'import json,sys; sys.exit(0 if json.load(open('"'"'/opt/env-agent-preflight/ci-test-prereq-07-1958d345.json'"'"'))['"'"'source_builds'"'"'] else 1)'; then mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends build-essential && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential)); fi

RUN printf '%s\n' REPO_ENV_AGENT_STEP:21:296cabdf904eda85c188ea2c7075c39dd6bdcc0287a35be5487fe542dab181c9; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export POETRY_INSTALLER_MAX_WORKERS=4; export POETRY_NO_INTERACTION=1; export POETRY_VIRTUALENVS_CREATE=false; export VIRTUAL_ENV=/opt/venv; poetry install

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:22:d16fa2a662d2c9e704e049125c82f988edfa1e564df6f93b867a812f15312e09; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export POETRY_INSTALLER_MAX_WORKERS=4; export POETRY_NO_INTERACTION=1; export POETRY_VIRTUALENVS_CREATE=false; export PYTHONHOME=''; export PYTHONNOUSERSITE=1; export PYTHONPATH=''; export VIRTUAL_ENV=/opt/venv; # REA_POETRY_PREFLIGHT_V1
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

runtime_poetry_preflight(['--extras', 'dxf rhino'], [], '/opt/env-agent-preflight/ci-test-prereq-08-ae87006b.json')
REA_PREFLIGHT
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:23:16c0facd1c0528bb048dc9d084a61c4dfdb7c03006215b3ca11730316fe30495; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; if /usr/local/bin/python -I -c 'import json,sys; sys.exit(0 if json.load(open('"'"'/opt/env-agent-preflight/ci-test-prereq-08-ae87006b.json'"'"'))['"'"'source_builds'"'"'] else 1)'; then mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends build-essential && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential)); fi

RUN printf '%s\n' REPO_ENV_AGENT_STEP:24:6e09a941c5b9ccc37f091fcad22c8c220b24953759c6c4cb516716113361d8ee; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export POETRY_INSTALLER_MAX_WORKERS=4; export POETRY_NO_INTERACTION=1; export POETRY_VIRTUALENVS_CREATE=false; export VIRTUAL_ENV=/opt/venv; poetry install --extras 'dxf rhino'

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:25:ab9540c9575eeedcb1a0fb3b4573b93e6b38fdf65f17eee1492e3799c9f83992; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
from pip._vendor.packaging.specifiers import SpecifierSet
version = subprocess.check_output(['/opt/venv/bin/python', '-c',
    'import platform; print(platform.python_version())'], text=True).strip()
if version.split('.')[:2] != ['3', '9']: raise RuntimeError(('Python version changed', version))
constraints = ['<3.13,>=3.9.0']
if not any(version in SpecifierSet(spec) for spec in constraints): raise RuntimeError(('requires-python violated', version))
PY
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:26:0eb9510050806740897886ada8086f3f24a8faef33c4c2cba16705fbb6642fb7; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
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

RUN printf '%s\n' REPO_ENV_AGENT_STEP:27:dffdfc94d5ecd7de617d3de62e0ddc1b54cddc59bb2935391d0be42d6165b81e; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PIP_CONSTRAINT=''; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/uv && /opt/tools/pip/bin/python -m pip --python /opt/tools/uv/bin/python install --no-input uv==0.6.17 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/uv/bin/uv /opt/env-agent-tools/bin/uv

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:28:93d979bfc9c3b0f410d6d5cd9218e1f3e4566e729ce85afc022d64340994b3f3; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PIP_CONSTRAINT=''; # REA_POETRY_INVOCATION_V1
export PATH="/opt/env-agent-preflight/shims:$PATH"
( test -x /opt/tools/nox/bin/nox || ( /usr/local/bin/python -m venv /opt/tools/nox && /opt/tools/pip/bin/python -m pip --python /opt/tools/nox/bin/python install --no-input nox==2025.2.9 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/nox/bin/nox /opt/env-agent-tools/bin/nox ) ) && nox --version
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:29:513aa3454fbffa70d7055b95aaa209f2d4d1910637645410d4f07bd482a32ec3; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'REA_NOX'
from __future__ import annotations
import ast, json, subprocess, warnings
from pathlib import Path
def parse_source(text: str | bytes, filename: str, diagnostics: list[str] | None = None,
                 *, mode: str = 'exec', type_comments: bool = False) -> ast.AST:
    # Scope this policy to static analysis. Repository execution and its warning
    # filters are untouched; syntax errors still propagate to the caller.
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter('always', SyntaxWarning)
        warnings.simplefilter('always', DeprecationWarning)
        try:
            return ast.parse(text, filename=filename, mode=mode, type_comments=type_comments)
        finally:
            if diagnostics is not None:
                for warning in caught:
                    item = f'{filename}:{warning.lineno}: {warning.category.__name__}: {warning.message}'
                    if len(diagnostics) < 200 and item not in diagnostics:
                        diagnostics.append(item)

tree = parse_source(Path('noxfile.py').read_text(), 'noxfile.py')
names = sorted({name for node in tree.body for name in
    ([a.name.split('.')[0] for a in node.names] if isinstance(node, ast.Import) else
     [node.module.split('.')[0]] if isinstance(node, ast.ImportFrom) and node.module and not node.level else [])})
target = '/opt/tools/nox/bin/python'
# Only fill imports absent from the tool owner. An existing CI tool cohort is
# authoritative even when the project installs different versions of it.
probe = """import importlib.util, json
try:
    from importlib import metadata as m
except ImportError:
    import importlib_metadata as m
names = NAMES
print(json.dumps({'missing': [n for n in names if importlib.util.find_spec(n) is None],
                  'nox': m.version('nox')}))
""".replace('NAMES', repr(names))
observed = json.loads(subprocess.check_output([target, '-c', probe], text=True))
query = 'def installed_script_requirements(names):\n    """Resolve imports from installed metadata, including wheels without top_level.txt."""\n    import json\n    from pathlib import PurePosixPath\n    try:\n        from importlib import metadata\n    except ImportError:\n        try:\n            import importlib_metadata as metadata\n        except ImportError:\n            metadata = None\n\n    def records():\n        if metadata is not None:\n            for distribution in metadata.distributions():\n                yield (distribution.metadata, distribution.read_text(\'top_level.txt\') or \'\',\n                       distribution.files or (), distribution.read_text(\'direct_url.json\') or \'{}\')\n            return\n        # A Python 3.7 project need not install the metadata backport. Read the\n        # same declared wheel metadata rather than guessing distribution names.\n        import csv\n        from email.parser import Parser\n        from pathlib import Path\n        import sys\n        for entry in sys.path:\n            for pattern in (\'*.dist-info\', \'*.egg-info\'):\n                for directory in Path(entry or \'.\').glob(pattern):\n                    if not directory.is_dir():\n                        continue\n                    def read(name):\n                        path = directory / name\n                        return path.read_text() if path.is_file() else \'\'\n                    headers = Parser().parsestr(read(\'METADATA\') or read(\'PKG-INFO\'), headersonly=True)\n                    files = [row[0] for row in csv.reader(read(\'RECORD\').splitlines()) if row]\n                    yield headers, read(\'top_level.txt\'), files, read(\'direct_url.json\') or \'{}\'\n\n    requirements = set()\n    for headers, top_level, files, direct_url in records():\n        if json.loads(direct_url):\n            continue  # Do not replace local/VCS/archive inputs by a registry name.\n        modules = set(top_level.split())\n        for file in files:\n            parts = PurePosixPath(str(file)).parts\n            if not parts or parts[0] in {\'.\', \'..\'}:\n                continue\n            if len(parts) > 1 and parts[0].isidentifier():\n                modules.add(parts[0])\n            elif len(parts) == 1 and parts[0].endswith(\'.py\'):\n                modules.add(parts[0][:-3])\n        name, version = headers.get(\'Name\'), headers.get(\'Version\')\n        if name and version and name.lower() not in {\'nox\', \'pip\', \'setuptools\', \'wheel\'} and modules & set(names):\n            requirements.add(name + \'==\' + version)\n    return sorted(requirements)\n' + "\nimport json\nprint(json.dumps(installed_script_requirements(" + repr(observed['missing']) + ")))"
requirements = json.loads(subprocess.check_output(['/opt/venv/bin/python', '-c', query], text=True))
if requirements:
    subprocess.run(['/opt/tools/pip/bin/python', '-m', 'pip', '--python', target,
                    'install', 'nox==' + observed['nox'], *requirements], check=True)
REA_NOX
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:30:ba8925dbb19f3787d1497f1fcaf776c2e5c504ecfb7769488fca49694fae4cf6; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && /opt/tools/pip/bin/python -m pip wheel --wheel-dir /opt/env-agent-wheels 'poetry-core>=1.0.0'

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:31:0ffd68dd923be3dd00fc32d55ee3e56c5762ae46d3259d643ce04f518a7c7782; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; # REA_POETRY_INVOCATION_V1
export PATH="/opt/env-agent-preflight/shims:$PATH"
/opt/tools/pip/bin/python -m pip --python /opt/tools/nox/bin/python install --no-input 'nox-poetry==1.0.3'
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:32:fa5c88ca876d6a1420723e79ab4accc47fba45e5b43039c889db5f03ed0c651d; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PYTHONHOME=''; export PYTHONNOUSERSITE=1; export PYTHONPATH=''; /opt/tools/nox/bin/python -I -c 'def runtime_tool_probe(tool, modules, installer_python=None):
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

runtime_tool_probe('"'"'nox'"'"', ['"'"'nox'"'"', '"'"'nox.sessions'"'"', '"'"'nox.virtualenv'"'"'], installer_python="/opt/tools/pip/bin/python")'
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:33:4b074748a55478df632fca266f42d3ec9d9d3e4797344b2823b6b866c3915e45; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'REA_NOX_LAUNCH'
# argv: ["nox", "--install-only", "--reuse-existing-virtualenvs"]
import re
from pathlib import PurePosixPath
def python_invocation(argv):
    """Parse CPython's interface boundary without changing execution argv.

    Short options can be clustered; -W/-X consume the rest of a cluster or
    the next word, and -m/-c end interpreter option parsing. Unknown options
    stay unknown. In particular, module-looking operands are never scanned
    as commands. Kept here so the standalone target probe shares this parser.
    """
    if not argv or not all(isinstance(word, str) for word in argv) or not re.fullmatch(r'python(?:[23](?:\.\d+)?)?', PurePosixPath(argv[0]).name):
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

run_nox_preparation(['nox', '--install-only', '--reuse-existing-virtualenvs'], 'import re\nfrom pathlib import PurePosixPath\ndef python_invocation(argv):\n    """Parse CPython\'s interface boundary without changing execution argv.\n\n    Short options can be clustered; -W/-X consume the rest of a cluster or\n    the next word, and -m/-c end interpreter option parsing. Unknown options\n    stay unknown. In particular, module-looking operands are never scanned\n    as commands. Kept here so the standalone target probe shares this parser.\n    """\n    if not argv or not all(isinstance(word, str) for word in argv) or not re.fullmatch(r\'python(?:[23](?:\\.\\d+)?)?\', PurePosixPath(argv[0]).name):\n        return None\n    options, flags = [], []\n\n    def result(kind, target, end):\n        return {\'kind\': kind, \'target\': target, \'end\': end, \'args\': list(argv[end:]),\n                \'options\': list(options), \'flags\': list(flags)}\n\n    index = 1\n    while index < len(argv):\n        word = argv[index]\n        if word == \'--\':\n            if index + 1 >= len(argv):\n                return None\n            target = argv[index + 1]\n            return result(\'stdin\' if target == \'-\' else \'script\', target, index + 2)\n        if word == \'-\':\n            return result(\'stdin\', \'-\', index + 1)\n        if not word.startswith(\'-\'):\n            return result(\'script\', word, index + 1)\n        if word in {\'--help\', \'--help-env\', \'--help-xoptions\', \'--help-all\', \'--version\'}:\n            return result(\'inspect\', word, index + 1)\n        if word == \'--check-hash-based-pycs\':\n            if index + 1 >= len(argv) or argv[index + 1] not in {\'default\', \'always\', \'never\'}:\n                return None\n            options.extend(argv[index:index + 2])\n            index += 2\n            continue\n        if word.startswith(\'--\'):\n            return None\n        position = 1\n        while position < len(word):\n            flag = word[position]\n            if flag in \'mcWX\':\n                value = word[position + 1:]\n                if not value:\n                    index += 1\n                    if index >= len(argv):\n                        return None\n                    value = argv[index]\n                if flag in \'mc\':\n                    return result(\'module\' if flag == \'m\' else \'command\', value, index + 1)\n                options.extend([\'-\' + flag, value])\n                break\n            if flag in \'hV?\':\n                return result(\'inspect\', \'-\' + flag, index + 1)\n            if flag not in \'bBdEiIOPqRsSuvx\':\n                return None\n            flags.append(flag)\n            options.append(\'-\' + flag)\n            position += 1\n        index += 1\n    return None\n\ndef _prepare_missing_nox_python(runner, *, uv=\'/opt/tools/uv/bin/uv\',\n                                directory=\'/opt/env-agent-python\', bin_directory=\'/opt/env-agent-tools/bin\'):\n    """Supply an exact CPython requested by a selected Nox session during setup.\n\n    Called only after Nox\'s own resolver reports a missing interpreter. Keep\n    custom paths, implementations and backend policies under native control.\n    Self-contained because online preparation embeds this source in its owner.\n    """\n    import json\n    import os\n    from pathlib import Path\n    import re\n    import shlex\n    import subprocess\n    import sys\n\n    requested = getattr(runner.func, \'python\', None)\n    if not isinstance(requested, str):\n        return False\n    match = re.fullmatch(r\'(?:python)?(3\\.\\d+(?:\\.\\d+)?)\', requested)\n    backend = (getattr(runner.global_config, \'force_venv_backend\', None)\n               or getattr(runner.func, \'venv_backend\', None)\n               or getattr(runner.global_config, \'default_venv_backend\', \'virtualenv\'))\n    if (not match or not isinstance(backend, str)\n            or not set(backend.split(\'|\')) <= {\'virtualenv\', \'venv\', \'uv\'}):\n        return False\n    # A custom executable PATH remains authoritative. Never replace a project\n    # interpreter or change the unversioned python/python3 defaults.\n    if bin_directory not in os.environ.get(\'PATH\', \'\').split(os.pathsep) or not os.access(uv, os.X_OK):\n        return False\n    version = match[1]\n    alias = Path(bin_directory) / (\'python\' + version)\n    if os.path.lexists(alias):\n        return False\n    env = dict(os.environ, UV_PYTHON_INSTALL_DIR=directory, UV_PYTHON_DOWNLOADS=\'automatic\',\n               UV_NATIVE_TLS=\'true\', UV_NO_CONFIG=\'true\', UV_NO_CACHE=\'true\')\n    # Compatible with pinned uv 0.6.17: --default is preview-only and cannot\n    # accept multiple targets. Neither default aliases nor preview are needed.\n    print(\'[repo-env-setup] Preparing Nox interpreter: \' + json.dumps(\n        {\'session\': str(runner.name), \'python\': requested, \'backend\': backend}), file=sys.stderr, flush=True)\n    subprocess.run([uv, \'python\', \'install\', version], env=env, check=True)\n    found = subprocess.check_output([uv, \'python\', \'find\', \'--managed-python\', \'--no-python-downloads\', version],\n                                    env=env, universal_newlines=True).strip()\n    executable = Path(found).resolve()\n    if not executable.is_file() or Path(directory).resolve() not in executable.parents:\n        raise RuntimeError(\'Nox Python installation resolved outside its managed environment: \' + found)\n    identity = json.loads(subprocess.check_output([str(executable), \'-c\',\n        \'import json, sys; print(json.dumps([sys.implementation.name, list(sys.version_info[:3])]))\'],\n        env=env, universal_newlines=True))\n    expected = [int(part) for part in version.split(\'.\')]\n    if identity[0] != \'cpython\' or identity[1][:len(expected)] != expected:\n        raise RuntimeError(\'Nox Python installation does not match the requested CPython \' + version)\n    alias.parent.mkdir(parents=True, exist_ok=True)\n    # Exec wrappers preserve the real executable/home for relocatable Python\n    # and venv creation. A cross-directory symlink can record the wrong home.\n    with alias.open(\'x\') as stream:\n        stream.write(\'#!/bin/sh\\nexec \' + shlex.quote(str(executable)) + \' "$@"\\n\')\n    alias.chmod(0o755)\n    print(\'[repo-env-setup] Nox interpreter prepared: \' + json.dumps(\n        {\'session\': str(runner.name), \'python\': requested, \'executable\': str(executable), \'alias\': str(alias)}),\n        file=sys.stderr, flush=True)\n    return True\n\n"""Task-scoped snapshots of isolated Nox environments during exploration."""\n\n\ndef checkpointable_noxfile(filename):\n    """Keep sessions with opaque Python setup or shared side effects together."""\n    import ast\n    from pathlib import Path\n\n    try:\n        tree = ast.parse(Path(filename).read_text())\n    except (OSError, ValueError, SyntaxError):\n        return False\n    functions = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}\n    for node in ast.walk(tree):\n        if isinstance(node, (ast.Global, ast.Nonlocal, ast.With, ast.Try, ast.Delete)):\n            return False\n        if isinstance(node, ast.Import) and any(alias.name != \'nox\' for alias in node.names):\n            return False\n        if isinstance(node, ast.ImportFrom) and node.module not in {\'__future__\', \'typing\', \'nox.sessions\'}:\n            return False\n        if (isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name)\n                and node.value.id == \'session\' and node.attr not in {\'install\', \'run\', \'python\', \'posargs\', \'name\'}):\n            return False\n        if isinstance(node, ast.Call):\n            fn = node.func\n            if isinstance(fn, ast.Name) and fn.id in functions | {\'str\', \'int\', \'float\', \'len\', \'range\'}:\n                continue\n            if isinstance(fn, ast.Attribute) and isinstance(fn.value, ast.Name):\n                if fn.value.id == \'nox\' and fn.attr in {\'session\', \'parametrize\', \'param\'}:\n                    continue\n                if fn.value.id == \'session\' and fn.attr in {\'install\', \'run\'}:\n                    continue\n            return False\n    return True\n\n\nclass NoxSessionCheckpoints:\n    """Embedded in Nox. Publish an isolated venv only after native SUCCESS."""\n\n    def __init__(self, directory):\n        import hashlib\n        from pathlib import Path\n        self.directory = Path(directory)\n        status = Path(\'/var/lib/dpkg/status\')\n        self.system_packages = hashlib.sha256(status.read_bytes()).hexdigest() if status.is_file() else None\n        self.restored = set()\n        self.entries = {}\n\n    def attempt(self, operation, runner):\n        import subprocess\n        try:\n            operation(runner)\n        except (OSError, RuntimeError, subprocess.SubprocessError) as exc:\n            self.entries.pop(id(runner), None)\n            self.restored.discard(id(runner))\n            print(\'[repo-env-setup] Nox checkpoint unavailable for \' + runner.friendly_name\n                  + \': \' + str(exc), flush=True)\n\n    def allow_install(self, runner, method, args, env):\n        # Installs targeting shared paths cannot be replayed from a venv copy.\n        flags = {\'--target\', \'--prefix\', \'--root\', \'--user\', \'--system\', \'--python\', \'--path\', \'-t\'}\n        local_targets = {str(runner.venv.location), str(runner.venv.location) + \'/bin/python\'}\n        redirected = (any(env.get(key) for key in (\'PIP_TARGET\', \'PIP_PREFIX\', \'PIP_USER\', \'PIP_ROOT\',\n                                                   \'UV_TARGET\', \'UV_SYSTEM_PYTHON\'))\n                      or any(env.get(key) and env[key] not in local_targets\n                             for key in (\'PIP_PYTHON\', \'UV_PYTHON\', \'UV_PROJECT_ENVIRONMENT\')))\n        argv = [str(arg) for arg in args]\n        local = (method == \'install\' or method == \'run\' and\n                 (argv[:2] in ([\'pip\', \'install\'], [\'pip3\', \'install\']) or argv[:3] == [\'uv\', \'pip\', \'install\']\n                  or argv[:4] in ([\'python\', \'-m\', \'pip\', \'install\'], [\'python3\', \'-m\', \'pip\', \'install\'])))\n        if not local or redirected or any(a.split(\'=\')[0] in flags or a.startswith(\'-t\') for a in argv):\n            self.entries.pop(id(runner), None)\n            self.restored.discard(id(runner))\n\n    def restore(self, runner):\n        import hashlib\n        import json\n        from pathlib import Path\n        import shutil\n        import subprocess\n        import tempfile\n\n        venv = runner.venv\n        if not getattr(venv, \'is_sandboxed\', False) or not runner.reuse_existing_venv():\n            return\n        path = Path(venv.location)\n        config = path / \'pyvenv.cfg\'\n        if path.is_symlink() or not path.is_absolute() or not config.is_file():\n            return\n        settings = config.read_bytes()\n        if b\'include-system-site-packages=true\' in settings.lower().replace(b\' \', b\'\'):\n            return\n        # Resolve the real interpreter with the selected backend before reuse.\n        identity = subprocess.check_output([str(path / \'bin/python\'), \'-c\',\n            \'import sys,os; print(sys.version, os.path.realpath(getattr(sys,"_base_executable",sys.executable)))\'])\n        signature = json.dumps([runner.friendly_name, str(path), type(venv).__name__,\n                                runner.posargs, self.system_packages], sort_keys=True).encode()\n        key = hashlib.sha256(signature + settings + identity).hexdigest()\n        snapshot = self.directory / key\n        self.entries[id(runner)] = path, snapshot\n        if not (snapshot / \'.repo-env-setup.json\').is_file():\n            return\n        with tempfile.TemporaryDirectory(dir=str(path.parent)) as temp:\n            staged = Path(temp) / \'restored\'\n            shutil.copytree(str(snapshot), str(staged), symlinks=True)\n            original = Path(temp) / \'original\'\n            path.rename(original)\n            try:\n                staged.rename(path)\n            except BaseException:\n                original.rename(path)\n                raise\n        self.restored.add(id(runner))\n        print(\'[repo-env-setup] Restored Nox session: \' + runner.friendly_name, flush=True)\n\n    def publish(self, runner):\n        import errno\n        from pathlib import Path\n        import shutil\n        import tempfile\n\n        entry = self.entries.get(id(runner))\n        if not entry:\n            return\n        path, snapshot = entry\n        if snapshot.is_dir() or not (path / \'.repo-env-setup.json\').is_file():\n            return\n        # uv can link installed files into a download cache which is absent\n        # from the next container. Only the venv interpreter may live outside.\n        interpreter = (path / \'bin/python\').resolve()\n        for link in path.rglob(\'*\'):\n            if link.is_symlink():\n                target = link.resolve()\n                if path not in target.parents and target != path and target != interpreter:\n                    return\n        self.directory.mkdir(parents=True, exist_ok=True)\n        with tempfile.TemporaryDirectory(dir=str(self.directory)) as temp:\n            staged = Path(temp) / \'completed\'\n            shutil.copytree(str(path), str(staged), symlinks=True)\n            try:\n                staged.rename(snapshot)\n            except OSError as exc:\n                if exc.errno not in {errno.EEXIST, errno.ENOTEMPTY}:\n                    raise\n        print(\'[repo-env-setup] Saved Nox session: \' + runner.friendly_name, flush=True)\n\n"""Bind literal pip VCS dependencies to the repository\'s own refs during preparation."""\n\n\ndef nox_git_environment(args, environment, cache, inputs):\n    """Keep installer argv intact and scope bundle mappings to this installer."""\n    import errno\n    import hashlib\n    import json\n    import os\n    from pathlib import Path\n    import re\n    import shutil\n    import subprocess\n    import tempfile\n\n    requests = {}\n    for argument in args:\n        match = re.fullmatch(r\'(?:[\\w.\\[\\],-]+\\s*@\\s*)?git\\+(https://[A-Za-z0-9.-]+(?::[0-9]+)?/\'\n                             r\'[A-Za-z0-9_./~-]+)(?:@([\\w./-]+))?(?:#[^\\s]*)?\', str(argument))\n        if match and not {\'\', \'.\', \'..\'}.intersection(match[1].split(\'/\', 3)[-1].split(\'/\')):\n            requests.setdefault(match[1], []).append(match[2] or \'HEAD\')\n    if not requests:\n        return {}\n    inputs = Path(inputs)\n    env = {k: v for k, v in {**os.environ, **environment}.items() if v is not None}\n    count = int(env.get(\'GIT_CONFIG_COUNT\', \'0\'))\n    mapping = {}\n    bundles = {}\n\n    def git(args, cwd, env):\n        return subprocess.check_output([\'git\', \'-c\', \'core.hooksPath=/dev/null\', *args], cwd=cwd,\n                                       env=env, universal_newlines=True).strip()\n\n    for url, refs in requests.items():\n        name = hashlib.sha256(url.encode()).hexdigest()\n        declared = json.loads(os.environ.get(\'REPO_ENV_AGENT_NOX_GIT_SNAPSHOTS\', \'[]\'))\n        operator_url = next((u for u in declared if u == url or u == url + \'.git\'), None)\n        if operator_url:\n            digest = hashlib.sha256(operator_url.encode()).hexdigest()\n            bundle = \'/opt/env-agent-inputs/git-snapshots/\' + digest + \'.bundle\'\n            mapping[\'GIT_CONFIG_KEY_\' + str(count)] = \'url.\' + bundle + \'.insteadOf\'\n            mapping[\'GIT_CONFIG_VALUE_\' + str(count)] = url\n            bundles[url] = bundle\n            count += 1\n            continue\n        published = inputs / name\n        if not published.is_dir() and not cache:\n            continue  # Ordinary clean preparation without a saved Git input.\n        if not published.is_dir():\n            root = Path(cache)\n            root.mkdir(parents=True, exist_ok=True)\n            saved = root / name\n            if not saved.is_dir():\n                effective = git([\'ls-remote\', \'--get-url\', url], None, env)\n                if effective != url:\n                    raise RuntimeError(\'Git dependency source has an undeclared URL rewrite: \' + url)\n                with tempfile.TemporaryDirectory(dir=str(root)) as tmp:\n                    stage = Path(tmp)\n                    bare = stage / \'source\'\n                    dest = stage / \'snapshot\'\n                    dest.mkdir()\n                    acquire = {k: v for k, v in env.items() if not k.startswith(\'GIT_CONFIG\')\n                               and k not in {\'GIT_DIR\', \'GIT_WORK_TREE\', \'GIT_COMMON_DIR\', \'GIT_OBJECT_DIRECTORY\',\n                                             \'GIT_ALTERNATE_OBJECT_DIRECTORIES\'}}\n                    acquire.update(GIT_CONFIG_NOSYSTEM=\'1\', GIT_CONFIG_GLOBAL=os.devnull,\n                                   GIT_ALLOW_PROTOCOL=\'https\', GIT_TERMINAL_PROMPT=\'0\')\n                    git([\'clone\', \'--bare\', \'--no-local\', \'--\', url, str(bare)], stage, acquire)\n                    bundle = dest / \'source.bundle\'\n                    git([\'bundle\', \'create\', str(bundle), \'--branches\', \'--tags\', \'HEAD\'], bare, acquire)\n                    # Test the same filtered clone transport used by pip, in a\n                    # fresh repository with only local object access permitted.\n                    offline = dict(acquire, GIT_ALLOW_PROTOCOL=\'file\')\n                    probe = stage / \'verify\'\n                    git([\'clone\', \'--quiet\', \'--filter=blob:none\', \'--no-checkout\', str(bundle), str(probe)], stage, offline)\n                    head = git([\'rev-parse\', \'HEAD\'], bare, offline)\n                    if git([\'rev-parse\', \'HEAD\'], probe, offline) != head:\n                        raise ValueError(\'Offline Git clone selected a different HEAD from \' + url)\n                    revisions = {}\n                    for ref in refs:\n                        commit = git([\'rev-parse\', \'--verify\', \'--end-of-options\', ref + \'^{commit}\'], bare, offline)\n                        git([\'checkout\', \'--quiet\', \'--detach\', commit], probe, offline)\n                        revisions[ref] = commit\n                    (dest / \'source.json\').write_text(json.dumps({\'url\': url, \'head\': head, \'refs\': revisions}))\n                    try:\n                        dest.rename(saved)\n                    except OSError as exc:\n                        if exc.errno not in {errno.EEXIST, errno.ENOTEMPTY}:\n                            raise\n            inputs.mkdir(parents=True, exist_ok=True)\n            with tempfile.TemporaryDirectory(dir=str(inputs)) as tmp:\n                staged = Path(tmp) / \'snapshot\'\n                shutil.copytree(str(saved), str(staged))\n                try:\n                    staged.rename(published)\n                except OSError as exc:\n                    if exc.errno not in {errno.EEXIST, errno.ENOTEMPTY}:\n                        raise\n        metadata = json.loads((published / \'source.json\').read_text())\n        if metadata[\'url\'] != url or not re.fullmatch(\'[a-f0-9]{40,64}\', metadata[\'head\']):\n            raise ValueError(\'Git source snapshot identity mismatch\')\n        print(\'[repo-env-setup] Git source \' + url + \' HEAD=\' + metadata[\'head\'], flush=True)\n        bundles[url] = str(published / \'source.bundle\')\n        mapping[\'GIT_CONFIG_KEY_\' + str(count)] = \'url.\' + bundles[url] + \'.insteadOf\'\n        mapping[\'GIT_CONFIG_VALUE_\' + str(count)] = url\n        count += 1\n    if mapping:\n        mapping[\'GIT_CONFIG_COUNT\'] = str(count)\n        for url, bundle in bundles.items():\n            if git([\'ls-remote\', \'--get-url\', url], None, dict(env, **mapping)) != bundle:\n                raise RuntimeError(\'Another Git URL rewrite overrides the verified bundle for \' + url)\n    return mapping\n\ndef _install_nox_setup_adapter(*, preparing=False):\n    """Prepare literal installer runs in their Nox venv; reuse only recorded runs.\n\n    This self-contained function is also embedded in the online preparation\n    command. Repository files and test commands are never rewritten.\n    """\n    import hashlib\n    import json\n    import os\n    from pathlib import Path\n    import re\n    import sys\n    from nox.sessions import Session\n\n    if getattr(Session.run, \'_repo_env_setup_adapter\', False):\n        return getattr(Session.run, \'_repo_env_verify_preparation\', None)\n    original = Session.run\n    original_install = getattr(Session, \'run_install\', Session.run_always)\n    install_methods = {name: getattr(Session, name) for name in (\'install\', \'conda_install\')\n                       if hasattr(Session, name)}\n    reset = set()\n\n    checkpoints = None\n    verify_preparation = None\n    if preparing:\n        from nox import tasks\n        from nox.sessions import SessionRunner\n        from nox.virtualenv import InterpreterNotFound\n        original_create_venv = SessionRunner._create_venv\n\n        def create_venv(runner):\n            try:\n                result = original_create_venv(runner)\n            except InterpreterNotFound:\n                if not _prepare_missing_nox_python(runner):\n                    raise\n                result = original_create_venv(runner)\n            if checkpoints is not None:\n                checkpoints.attempt(checkpoints.restore, runner)\n            return result\n\n        SessionRunner._create_venv = create_venv\n        original_manifest = tasks.run_manifest\n        observed = {\'complete\': False, \'sessions\': [], \'problem\': \'No Nox session manifest was executed.\'}\n\n        def run_manifest(manifest, global_config):\n            nonlocal checkpoints\n            # Snapshot the selected sessions before Nox consumes its iterator.\n            # Notifications/dependencies may add more, but cannot replace any\n            # originally selected session. Skips are not completed preparation.\n            sessions = [session for session, enabled in manifest.list_all_sessions() if enabled]\n            selected = {id(session) for session in sessions}\n            directory = os.environ.get(\'REPO_ENV_AGENT_NOX_CHECKPOINT_DIR\')\n            if (directory and len(selected) > 1 and (getattr(global_config, \'parallel\', 1) or 1) == 1\n                    and checkpointable_noxfile(global_config.noxfile)\n                    and len({s.envdir for s in sessions}) == len(sessions)):\n                checkpoints = NoxSessionCheckpoints(directory)\n                for session in sessions:\n                    execute = session.execute\n                    def prepare_one(session=session, execute=execute):\n                        result = execute()\n                        if getattr(result.status, \'name\', \'\') == \'SUCCESS\':\n                            checkpoints.attempt(checkpoints.publish, session)\n                        return result\n                    session.execute = prepare_one\n            observed[\'problem\'] = \'Nox stopped before the selected session preparation completed.\'\n            results = original_manifest(manifest, global_config)\n            finished = set()\n            for result in results:\n                status = getattr(getattr(result, \'status\', None), \'name\', \'\')\n                session = getattr(result, \'session\', None)\n                observed[\'sessions\'].append({\'name\': str(getattr(session, \'name\', \'?\')), \'status\': status})\n                if status == \'SUCCESS\':\n                    finished.add(id(session))\n            observed[\'complete\'] = (bool(selected) and selected <= finished and bool(results)\n                                    and all(item[\'status\'] == \'SUCCESS\' for item in observed[\'sessions\']))\n            observed[\'problem\'] = \'One or more selected Nox sessions were absent, skipped or unsuccessful.\'\n            return results\n\n        def verify_preparation():\n            if not observed[\'complete\']:\n                raise RuntimeError(\'[repo-env-setup] Nox preparation incomplete: \' + observed[\'problem\']\n                                   + \' Sessions: \' + json.dumps(observed[\'sessions\'], sort_keys=True)\n                                   + \' Inspect the original output, entry guards and runtime prerequisites.\')\n            print(\'[repo-env-setup] Nox preparation verified: \' + json.dumps(observed[\'sessions\'], sort_keys=True),\n                  file=sys.stderr, flush=True)\n\n        tasks.run_manifest = run_manifest\n\n    def installer(args):\n        if not args or not all(isinstance(arg, (str, os.PathLike)) for arg in args):\n            return False\n        argv = [os.fspath(arg) for arg in args]\n        parsed = python_invocation(argv)\n        if parsed:\n            if parsed[\'kind\'] != \'module\':\n                return False\n            argv = [parsed[\'target\'], *parsed[\'args\']]\n        if not argv:\n            return False\n        tool, tail = Path(argv[0]).name, argv[1:]\n        return (tool in {\'poetry\', \'pdm\'} and tail[:1] in ([\'install\'], [\'sync\']) or\n                tool in {\'pip\', \'pip3\'} and tail[:1] == [\'install\'] or\n                tool == \'uv\' and (tail[:1] == [\'sync\'] or tail[:2] == [\'pip\', \'install\']))\n\n    def version_query(args):\n        # A literal version query is setup input even when its output is used\n        # by Python control flow. Never infer this from silent=True: tests and\n        # arbitrary scripts may also capture output. Module/-c/script operands\n        # must not be mistaken for interpreter options.\n        if not args or not all(isinstance(arg, (str, os.PathLike)) for arg in args):\n            return False\n        argv = [os.fspath(arg) for arg in args]\n        parsed = python_invocation(argv)\n        if parsed:\n            return ((parsed[\'kind\'] == \'inspect\' and parsed[\'target\'] in {\'--version\', \'-V\'}\n                     and not parsed[\'args\']) or\n                    (parsed[\'kind\'] == \'module\' and parsed[\'args\'] == [\'--version\']))\n        return len(argv) == 2 and argv[1] == \'--version\'\n\n    def prepared_install(method, native, session, args, kwargs):\n        if not getattr(session.virtualenv, \'is_sandboxed\', False):\n            return native(session, *args, **kwargs)\n        location = getattr(session.virtualenv, \'location\', None)\n        if not location:\n            return native(session, *args, **kwargs)\n        receipt = Path(location) / \'.repo-env-setup.json\'\n        try:\n            # Streams/callables cannot be replayed. Keep their native behavior.\n            # Old Nox copies os.environ into session.env; newer Nox stores only\n            # overrides. Inherited observer/process variables are not session\n            # policy and differ between preparation, collection and execution.\n            environment = {name: value for name, value in session.env.items()\n                           if name not in os.environ or value != os.environ[name]}\n            call = json.dumps([method, session.name, str(Path.cwd()),\n                               [os.fspath(a) for a in args], kwargs, environment],\n                              sort_keys=True)\n        except (TypeError, ValueError):\n            return native(session, *args, **kwargs)\n        key = hashlib.sha256(call.encode()).hexdigest()\n        if checkpoints is not None:\n            checkpoints.allow_install(session._runner, method, args,\n                                      {**os.environ, **session.env, **(kwargs.get(\'env\') or {})})\n        restored = checkpoints is not None and id(session._runner) in checkpoints.restored\n        if preparing and not restored and receipt not in reset:\n            try:\n                receipt.unlink()\n            except FileNotFoundError:\n                pass\n            reset.add(receipt)\n        try:\n            saved = json.loads(receipt.read_text())\n            records = saved[\'calls\'] if saved.get(\'schema_version\') == 2 else {}\n            if not isinstance(records, dict):\n                records = {}\n        except (OSError, ValueError, KeyError, AttributeError):\n            records = {}\n        if preparing:\n            if session._runner.global_config.no_install and session.virtualenv._reused:\n                raise RuntimeError(\'Cannot prepare Nox installer with --no-install: \' + str(location))\n            if any(\'git+https://\' in str(arg) for arg in args):\n                effective = {**session.env, **(kwargs.get(\'env\') or {})}\n                mapping = nox_git_environment(args, effective, os.environ.get(\'REPO_ENV_AGENT_NOX_GIT_CACHE\'),\n                                              \'/opt/env-agent-inputs/nox-git\')\n                if mapping:\n                    kwargs = {**kwargs, \'env\': {**(kwargs.get(\'env\') or {}), **mapping}}\n            if restored and isinstance(records.get(key), dict) and \'result\' in records[key]:\n                return records[key][\'result\']\n            value = native(session, *args, **kwargs)\n            if value is None or isinstance(value, (str, bool)):\n                # The digest identifies the call without persisting environment\n                # values or command arguments, which may contain credentials.\n                records[key] = {\'result\': value}\n                receipt.write_text(json.dumps({\'schema_version\': 2, \'calls\': records}))\n            return value\n        record = records.get(key)\n        if session.virtualenv._reused and isinstance(record, dict) and \'result\' in record:\n            print(\'[repo-env-setup] Reusing prepared installer in \' + str(location) + \': \' + method,\n                  file=sys.stderr, flush=True)\n            return record.get(\'result\')\n        # Old images, changed commands and missing receipts must still expose\n        # their real setup failures, never manufacture a successful install.\n        return native(session, *args, **kwargs)\n\n    def run(session, *args, **kwargs):\n        if preparing and version_query(args):\n            return original_install(session, *args, **kwargs)\n        if installer(args):\n            native = original_install if preparing else original\n            if \'--dry-run\' in args:\n                return native(session, *args, **kwargs)  # A preview is a fresh query, not a completed install.\n            return prepared_install(\'run\', native, session, args, kwargs)\n        return original(session, *args, **kwargs)\n\n    def run_install(session, *args, **kwargs):\n        if installer(args) and \'--dry-run\' not in args:\n            return prepared_install(\'run_install\', original_install, session, args, kwargs)\n        # run_always/run_install also carry setup queries whose return values\n        # drive Python control flow. Execute them afresh with native semantics.\n        return original_install(session, *args, **kwargs)\n\n    def wrap_install(method, native):\n        def install(session, *args, **kwargs):\n            if \'--dry-run\' in args:\n                return native(session, *args, **kwargs)\n            return prepared_install(method, native, session, args, kwargs)\n        return install\n\n    run._repo_env_setup_adapter = True\n    run._repo_env_verify_preparation = verify_preparation\n    Session.run = run\n    Session.run_install = run_install\n    Session.run_always = run_install\n    for method, native in install_methods.items():\n        setattr(Session, method, wrap_install(method, native))\n    return verify_preparation\n')
REA_NOX_LAUNCH
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:34:ccc94309cd4c110db14ea5718d18eacb75330e5771c59e1e10de715d9b691d8b; test -x /opt/tools/poetry/bin/poetry && /opt/tools/poetry/bin/poetry --version >/dev/null && test -x /opt/venv/bin/python && /opt/venv/bin/python --version >/dev/null
CMD ["/opt/venv/bin/python", "--version"]
