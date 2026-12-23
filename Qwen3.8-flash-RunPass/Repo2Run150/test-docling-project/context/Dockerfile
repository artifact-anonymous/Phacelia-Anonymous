# syntax=docker/dockerfile:1
FROM python:3.12-slim-bookworm@sha256:44cf1793efa7c7a476bb0f2cff81443f4a072c90c1cb127e2924933daa3e8c64
LABEL org.opencontainers.image.revision="aee9c0b324a07190ad03ad3a6266e76c465d4cdf"
WORKDIR /workspace
COPY source/ /workspace/
COPY inputs/ /opt/env-agent-inputs/
SHELL ["/bin/bash", "-euo", "pipefail", "-c"]

ENV PATH="/opt/env-agent-tools/bin:/opt/venv/bin:/usr/local/bin:/usr/local/sbin:/usr/sbin:/usr/bin:/sbin:/bin" \
    POETRY_VERSION="1.8.3" \
    SHELL="/bin/bash" \
    VIRTUAL_ENV="/opt/venv"

RUN printf '%s\n' REPO_ENV_AGENT_STEP:0:899a56330ed4b47c3a56297c6aa7fe512aef09470c030b71611291b2f1ec0f8b; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && cp -a /opt/env-agent-inputs/wheels/. /opt/env-agent-wheels/ # frozen-wheel-recipe:83c3aad04ab02e98e08504feeffe4db63a54c88170fbc08c9751a2f778d70ceb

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

RUN printf '%s\n' REPO_ENV_AGENT_STEP:3:7f52c7f365dc28a535e4d80b56c4c791df701b1ea2eee55d5676c7550f7405a6; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true --simulate install -y --no-install-recommends git && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends git) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends git))

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:4:565d402b9ff4a99778accdeb8ef2f521acf3aafee3e8db8bb7d544a7447fefcf; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; # REA_POETRY_INVOCATION_V1
export PATH="/opt/env-agent-preflight/shims:$PATH"
mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends libleptonica-dev libtesseract-dev pkg-config tesseract-ocr tesseract-ocr-deu tesseract-ocr-eng tesseract-ocr-fra tesseract-ocr-spa && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends libleptonica-dev libtesseract-dev pkg-config tesseract-ocr tesseract-ocr-deu tesseract-ocr-eng tesseract-ocr-fra tesseract-ocr-spa) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends libleptonica-dev libtesseract-dev pkg-config tesseract-ocr tesseract-ocr-deu tesseract-ocr-eng tesseract-ocr-fra tesseract-ocr-spa))
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:5:07ccc31fa581b57db29e40515812c4de7f6d2967f9ce5ff3cfd34ef35e10f2f4; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true --simulate install -y --no-install-recommends build-essential patch && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential patch) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential patch))

RUN printf '%s\n' REPO_ENV_AGENT_STEP:6:2c616a68be81cf84899b6961a8923c320c8765412a0f852a3c623756a56fc70e; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pip && /opt/tools/pip/bin/python -m pip install --no-input pip==25.1.1 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pip/bin/pip /opt/env-agent-tools/bin/pip

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:7:b50a5e6cfc1b76f7d96939083faadd96f1bcbf37fe672b7a43f0fb4b47a6a0e1; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; # REA_POETRY_INVOCATION_V1
export PATH="/opt/env-agent-preflight/shims:$PATH"
/usr/local/bin/python -m venv /opt/venv
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:8:fc427d8d9634d38a2d5780b421ff817f7a02caaf96f9e77733eacc6fe5760aba; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/poetry && /opt/tools/pip/bin/python -m pip --python /opt/tools/poetry/bin/python install --no-input poetry==1.8.3 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/poetry/bin/poetry /opt/env-agent-tools/bin/poetry

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:9:325c7aeea95bd7132527eefbb232224f518bb6660afc7f1d63867bc6025f6b93; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export GITHUB_ACTIONS=true; # REA_POETRY_INVOCATION_V1
export PATH="/opt/env-agent-preflight/shims:$PATH"
/usr/local/bin/python -c 'import os,subprocess
def resolve_part(kind,value):
 if kind=='"'"'literal'"'"': return value
 if kind=='"'"'env'"'"': return os.environ[value]
 if kind!='"'"'command'"'"': raise ValueError('"'"'Unsupported environment value'"'"')
 result=subprocess.run(['"'"'/bin/bash'"'"','"'"'--noprofile'"'"','"'"'--norc'"'"','"'"'-e'"'"','"'"'-o'"'"','"'"'pipefail'"'"','"'"'-c'"'"',value],check=True,stdout=subprocess.PIPE,text=True)
 return result.stdout.rstrip('"'"'\n'"'"')
import json,os,shlex,sys; writes=json.loads(sys.argv[1]); pending={}; paths=[]
for w in writes:
 v='"'"''"'"'.join(resolve_part(kind,value) for kind,value in w['"'"'parts'"'"'])
 if any(c in v for c in '"'"'\r\n\0'"'"'): raise ValueError('"'"'Multiline environment values are unsupported'"'"')
 if w['"'"'destination'"'"']=='"'"'GITHUB_PATH'"'"': paths.insert(0,v)
 else: pending[w['"'"'key'"'"']]=v
if paths: pending['"'"'PATH'"'"']='"'"':'"'"'.join(paths+[pending.get('"'"'PATH'"'"',os.environ.get('"'"'PATH'"'"','"'"''"'"'))])
with open('"'"'/opt/env-agent-runtime.env'"'"','"'"'a'"'"') as f:
 for k,v in pending.items(): f.write('"'"'export '"'"'+k+'"'"'='"'"'+shlex.quote(v)+'"'"'\n'"'"')
' '[{"destination": "GITHUB_ENV", "key": "TESSDATA_PREFIX", "parts": [["literal", ""], ["command", "dpkg -L tesseract-ocr-eng | grep tessdata$"]]}]'
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:10:99a1668225bd74e532559a7fa331683557849bdb2809b57c60fda03dce21800a; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export GITHUB_ACTIONS=true; export GITHUB_ACTION_PATH=/workspace/.github/actions/setup-poetry; export POETRY_INSTALLER_MAX_WORKERS=4; export POETRY_NO_INTERACTION=1; export POETRY_VIRTUALENVS_CREATE=false; export PYTHONHOME=''; export PYTHONNOUSERSITE=1; export PYTHONPATH=''; export VIRTUAL_ENV=/opt/venv; # REA_POETRY_PREFLIGHT_V1
# poetry-executable: "/opt/tools/poetry/bin/poetry"
export REA_PREFLIGHT_POETRY_EXECUTABLE="$(command -v /opt/tools/poetry/bin/poetry)"
"$(/usr/local/bin/python -I -c 'import os, pathlib, shlex, shutil
path = shutil.which('"'"'/opt/tools/poetry/bin/poetry'"'"')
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

runtime_poetry_preflight(['--all-extras'], ['torch', 'torchvision', 'torchaudio'], '/opt/env-agent-preflight/ci-test-prereq-02-3cae1c73.json')
REA_PREFLIGHT
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:11:55aeede1482ffaea7a8703bfc7321b53a9f6bc519b0c0e88719802c108335d4e; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; if /usr/local/bin/python -I -c 'import json,sys; sys.exit(0 if json.load(open('"'"'/opt/env-agent-preflight/ci-test-prereq-02-3cae1c73.json'"'"'))['"'"'source_builds'"'"'] else 1)'; then mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends build-essential && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential)); fi

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:12:15329f2b79fdcdc97fdede183e1fa6983c952c5a73497cba4d528740d0f1c06b; REA_FROZEN_WHEEL_BINDINGS=c334501b1c5373024f087960c1779c9f745a527bbd90708e71117be4e9a1a30b /usr/local/bin/python -I -S /opt/env-agent-inputs/wheel-installer.py --step ci-test-prereq-02 'if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR='"'"''"'"'; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export GITHUB_ACTIONS=true; export GITHUB_ACTION_PATH=/workspace/.github/actions/setup-poetry; export POETRY_INSTALLER_MAX_WORKERS=4; export POETRY_NO_INTERACTION=1; export POETRY_VIRTUALENVS_CREATE=false; export REA_FROZEN_WHEEL_BINDINGS=c334501b1c5373024f087960c1779c9f745a527bbd90708e71117be4e9a1a30b; export VIRTUAL_ENV=/opt/venv; # REA_CPU_PROFILE_V1
/opt/tools/poetry/bin/python - <<'"'"'REA_CPU'"'"'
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

def locked_requirement(package):
    import re
    from pathlib import PurePosixPath
    from urllib.parse import urlsplit, quote
    if package.source_type == '"'"'git'"'"':
        url = urlsplit(package.source_url)
        revision = package.source_resolved_reference
        subdirectory = package.source_subdirectory
        if (url.scheme != '"'"'https'"'"' or not url.hostname or url.username or url.password or url.query or url.fragment or
                not re.fullmatch(r'"'"'[0-9a-f]{40}'"'"', revision or '"'"''"'"') or
                subdirectory and (PurePosixPath(subdirectory).is_absolute() or '"'"'..'"'"' in PurePosixPath(subdirectory).parts)):
            raise RuntimeError('"'"'CPU projection requires an immutable HTTPS Git source for '"'"' + package.name)
        requirement = package.name + '"'"' @ git+'"'"' + package.source_url + '"'"'@'"'"' + revision
        if subdirectory:
            requirement += '"'"'#subdirectory='"'"' + quote(subdirectory, safe='"'"'/'"'"')
        return requirement
    if package.source_type not in {None, '"'"'legacy'"'"'}:
        raise RuntimeError('"'"'CPU projection needs an adapter for direct source: '"'"' + package.name)
    return package.name + '"'"'=='"'"' + str(package.version)

def runtime_cpu_profile(config, installer_prefix=()):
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
    profile = Path('"'"'/opt/env-agent-profiles'"'"') / profile_id
    profile.mkdir(parents=True, exist_ok=True)
    frozen = Path('"'"'/opt/env-agent-inputs/profiles'"'"') / profile_id
    if (frozen / '"'"'profile.json'"'"').is_file():
        saved = json.loads((frozen / '"'"'profile.json'"'"').read_text())
        if saved['"'"'config'"'"'] != config:
            raise RuntimeError('"'"'Frozen dependency profile does not match installation recipe'"'"')
        shutil.copytree(frozen, profile, dirs_exist_ok=True)
    receipt_file = profile / '"'"'profile.json'"'"'
    pip = ['"'"'/opt/tools/pip/bin/python'"'"', '"'"'-m'"'"', '"'"'pip'"'"', '"'"'--python'"'"', '"'"'/opt/venv/bin/python'"'"']
    pip_env = dict(os.environ)
    if config.get('"'"'previous_profile'"'"'):
        previous = profile.parent / config['"'"'previous_profile'"'"']
        for key, owned in [('"'"'PIP_CONSTRAINT'"'"', previous / '"'"'constraints.txt'"'"'), ('"'"'PIP_FIND_LINKS'"'"', previous / '"'"'wheels'"'"')]:
            pip_env[key] = '"'"' '"'"'.join(value for value in pip_env.get(key, '"'"''"'"').split() if value != str(owned))
    def run(argv, **kwargs):
        print('"'"'[dependency-profile]'"'"', '"'"' '"'"'.join(str(x) for x in argv), flush=True)
        if argv[:len(pip)] == pip and not kwargs:
            # A truncated PEP 691 index response can be cached by pip. Retry
            # that specific failure once without the cache; other transport
            # retries remain governed by the controller'"'"'s shared budget.
            for attempt in range(2):
                command = [str(x) for x in argv]
                if attempt:
                    command.append('"'"'--no-cache-dir'"'"')
                env = pip_env
                if '"'"'download'"'"' in argv:
                    # A project-wide extra index must not compete with the CPU
                    # index for these framework artifacts. Keep its settings on
                    # ordinary dependency installation, as well as proxy/retry
                    # settings here, but disable alternative artifact sources.
                    env = {**pip_env, '"'"'PIP_CONFIG_FILE'"'"': os.devnull, '"'"'PIP_EXTRA_INDEX_URL'"'"': '"'"''"'"',
                           '"'"'PIP_FIND_LINKS'"'"': '"'"''"'"', '"'"'PIP_NO_INDEX'"'"': '"'"''"'"'}
                if installer_prefix and argv[len(pip)] == '"'"'install'"'"':
                    # The locked projection also writes direct wheel references
                    # into its generated requirements file, one PEP 508 entry
                    # per line. Observe these inputs without changing pip'"'"'s argv.
                    inputs = []
                    if '"'"'--requirement'"'"' in argv:
                        requirements_file = Path(argv[argv.index('"'"'--requirement'"'"') + 1])
                        for requirement in requirements_file.read_text().splitlines():
                            if '"'"' @ file:'"'"' in requirement:
                                inputs.extend(['"'"'--wheel-input'"'"', requirement])
                    command = [*installer_prefix, *inputs, *command]
                child = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=env)
                tail = '"'"''"'"'
                for line in child.stdout:
                    print(line, end='"'"''"'"', flush=True)
                    tail = (tail + line)[-20000:]
                child.stdout.close()
                code = child.wait()
                if not code:
                    return subprocess.CompletedProcess(command, code)
                if attempt or not ('"'"'pip/_internal/index/'"'"' in tail and '"'"'JSONDecodeError:'"'"' in tail):
                    raise subprocess.CalledProcessError(code, command)
                print('"'"'[dependency-profile] Truncated package index; retry once without cached response'"'"', flush=True)
        return subprocess.run([str(x) for x in argv], check=True, **kwargs)
    if config['"'"'mode'"'"'] == '"'"'pip'"'"':
        specs = config['"'"'requirements'"'"']
        if receipt_file.is_file():
            specs = json.loads(receipt_file.read_text())['"'"'selected_requirements'"'"']
        environment = default_environment()
        environment.update(json.loads(subprocess.check_output(['"'"'/opt/venv/bin/python'"'"', '"'"'-c'"'"',
            '"'"'import json,sys; print(json.dumps({"python_version":"%s.%s"%sys.version_info[:2],"python_full_version":"%s.%s.%s"%sys.version_info[:3]}))'"'"'], text=True)))
        specs = [str(r) for s in specs for r in [Requirement(s)] if not r.marker or r.marker.evaluate(environment)]
        if not specs:
            return
        # Apply repository bounds during transitive resolution without pulling
        # an unrelated framework package into a later installation.
        constraint_args = []
        if config.get('"'"'constraints'"'"'):
            bounds = []
            for value in config['"'"'constraints'"'"']:
                req = Requirement(value)
                if not req.marker or req.marker.evaluate(environment):
                    bounds.append(req.name + str(req.specifier))
            declared = profile / '"'"'repository-constraints.txt'"'"'
            declared.write_text('"'"'\n'"'"'.join(bounds) + '"'"'\n'"'"')
            constraint_args = ['"'"'--constraint'"'"', str(declared)]
        # Download just framework wheels from the CPU index. Their ordinary
        # dependencies still use the repository'"'"'s regular package indexes.
        wheelhouse = profile / '"'"'wheels'"'"'
        wheelhouse.mkdir(exist_ok=True)
        if not receipt_file.is_file() or not list(wheelhouse.glob('"'"'*.whl'"'"')):
            run(pip + ['"'"'download'"'"', '"'"'--no-deps'"'"', '"'"'--only-binary=:all:'"'"', '"'"'--index-url'"'"', config['"'"'index'"'"'], '"'"'--dest'"'"', str(wheelhouse), *constraint_args, *specs])
            # torchvision/torchaudio themselves depend on torch. Resolve the
            # complete framework family from wheel metadata before the regular
            # installer can select a CUDA torch from the ordinary index.
            import email
            import zipfile
            family = {'"'"'torch'"'"', '"'"'torchvision'"'"', '"'"'torchaudio'"'"'}
            for _ in range(len(family)):
                needed = set(specs)
                for wheel in wheelhouse.glob('"'"'*.whl'"'"'):
                    with zipfile.ZipFile(wheel) as archive:
                        metadata = next(n for n in archive.namelist() if n.endswith('"'"'.dist-info/METADATA'"'"'))
                        message = email.message_from_bytes(archive.read(metadata))
                    for value in message.get_all('"'"'Requires-Dist'"'"', []):
                        req = Requirement(value)
                        if req.name.lower() in family and (not req.marker or req.marker.evaluate(environment)):
                            if req.url:
                                raise RuntimeError('"'"'CPU framework dependency requires an explicit artifact URL'"'"')
                            needed.add(str(req))
                if needed == set(specs):
                    break
                specs = sorted(needed)
                # Remove obsolete selections before resolving intersecting
                # original and transitive version constraints together.
                for wheel in wheelhouse.glob('"'"'*.whl'"'"'):
                    wheel.unlink()
                run(pip + ['"'"'download'"'"', '"'"'--no-deps'"'"', '"'"'--only-binary=:all:'"'"', '"'"'--index-url'"'"', config['"'"'index'"'"'], '"'"'--dest'"'"', str(wheelhouse), *constraint_args, *specs])
        wheels = sorted(wheelhouse.glob('"'"'*.whl'"'"'))
        if config.get('"'"'previous_profile'"'"'):
            # A later authored pip invocation owns the actual transition,
            # including its --no-deps, resolver and installation options.
            import email
            import zipfile
            versions = {}
            for wheel in wheels:
                with zipfile.ZipFile(wheel) as archive:
                    dist = next(n for n in archive.namelist() if n.endswith('"'"'.dist-info/METADATA'"'"'))
                    metadata = email.message_from_bytes(archive.read(dist))
                versions[metadata['"'"'Name'"'"']] = metadata['"'"'Version'"'"']
            # Retain unrelated previously selected CPU builds and their local
            # wheels for later reinstallations. New transitive selections take
            # precedence along with explicitly requested packages.
            present = {name.lower() for name in versions}
            if (previous / '"'"'constraints.txt'"'"').is_file():
                for line in (previous / '"'"'constraints.txt'"'"').read_text().splitlines():
                    req = Requirement(line)
                    if req.name.lower() not in present:
                        source, = (previous / '"'"'wheels'"'"').glob(req.name.lower() + '"'"'-*.whl'"'"')
                        try:
                            os.link(source, wheelhouse / source.name)
                        except OSError:
                            shutil.copy2(source, wheelhouse / source.name)
                        versions[req.name] = next(iter(req.specifier)).version
        else:
            run(pip + ['"'"'install'"'"', *wheels])
            query = '"'"'import json,importlib.metadata as m; print(json.dumps({n:m.version(n) for n in '"'"' + repr([Requirement(r).name for r in specs]) + '"'"'}))'"'"'
            versions = json.loads(subprocess.check_output(['"'"'/opt/venv/bin/python'"'"', '"'"'-c'"'"', query], text=True))
        specs = [name + '"'"'=='"'"' + version for name, version in sorted(versions.items())]
        constraints = profile / '"'"'constraints.txt'"'"'
        constraints.write_text('"'"'\n'"'"'.join(specs) + '"'"'\n'"'"')
        import shlex
        with open('"'"'/opt/env-agent-runtime.env'"'"', '"'"'a'"'"') as stream:
            prior = pip_env.get('"'"'PIP_CONSTRAINT'"'"', '"'"''"'"').split()
            value = '"'"' '"'"'.join(dict.fromkeys([*prior, str(constraints)]))
            stream.write('"'"'export PIP_CONSTRAINT='"'"' + shlex.quote(value) + '"'"'\n'"'"')
            # Later authored installs (including --force-reinstall) must be
            # able to resolve the same constrained artifacts. Keep the CPU
            # index package-scoped; publish only its downloaded local wheels.
            links = pip_env.get('"'"'PIP_FIND_LINKS'"'"', '"'"''"'"').split()
            value = '"'"' '"'"'.join(dict.fromkeys([*links, str(wheelhouse)]))
            stream.write('"'"'export PIP_FIND_LINKS='"'"' + shlex.quote(value) + '"'"'\n'"'"')
        receipt_file.write_text(json.dumps({'"'"'config'"'"': config, '"'"'selected_requirements'"'"': specs,
                                            '"'"'mode'"'"': '"'"'cpu_artifacts'"'"', '"'"'original_source_unchanged'"'"': True}, indent=2))
        return

    original = Path.cwd()
    manager = '"'"'/opt/tools/poetry/bin/poetry'"'"'
    args = config['"'"'args'"'"']
    pyproject = original / '"'"'pyproject.toml'"'"'
    lock = original / '"'"'poetry.lock'"'"'
    source_hashes = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (pyproject, lock) if p.is_file()}
    if receipt_file.is_file():
        saved = json.loads(receipt_file.read_text())
        if saved.get('"'"'source_hashes'"'"') != source_hashes:
            raise RuntimeError('"'"'CPU dependency profile belongs to different repository inputs'"'"')
    else:
        # Use Poetry'"'"'s actual installation selection for this interpreter and
        # group/extra set. Export'"'"'s independent dependency walker can reject
        # otherwise installable historical locks with overlapping markers.
        poetry, packages = locked_poetry_selection(args, manager)
        import re
        operations = [(p.name, str(p.version)) for p in packages.values()]
        selected = {}
        for name, version in operations:
            if name not in {'"'"'torch'"'"', '"'"'torchvision'"'"', '"'"'torchaudio'"'"'}:
                continue
            version = version.split('"'"' -> '"'"')[-1]
            if name in selected and selected[name] != version:
                raise RuntimeError('"'"'Ambiguous active lock versions for '"'"' + name)
            selected[name] = version
        if not selected:
            receipt_file.write_text(json.dumps({'"'"'config'"'"': config, '"'"'source_hashes'"'"': source_hashes,
                '"'"'mode'"'"': '"'"'repository'"'"', '"'"'reason'"'"': '"'"'No active framework dependencies in selected groups'"'"'}))
        else:
            # Poetry already resolved its immutable lock for the actual target.
            # Preserve that selection as exact pip requirements. Only NVIDIA'"'"'s
            # transitive CUDA distributions are omitted from the root list:
            # pip still resolves every selected package'"'"'s real metadata, so any
            # remaining dependency on NVIDIA is installed rather than ignored.
            # Explicit accelerator dependencies opt out at controller selection.
            requirements, omitted = [], []
            for name, version in operations:
                package = packages[name]
                if package.source_type == '"'"'git'"'"':
                    requirements.append(locked_requirement(package))
                    continue
                if package.source_type == '"'"'file'"'"':
                    artifact = Path(package.source_url).resolve()
                    profiles = Path('"'"'/opt/env-agent-profiles'"'"')
                    if not artifact.is_relative_to(profiles) or artifact.suffix != '"'"'.whl'"'"':
                        raise RuntimeError('"'"'CPU projection needs a verified compatibility wheel: '"'"' + name)
                    digest = hashlib.sha256(artifact.read_bytes()).hexdigest()
                    if '"'"'sha256:'"'"' + digest not in {f['"'"'hash'"'"'] for f in package.files}:
                        raise RuntimeError('"'"'Compatibility wheel differs from its projected lock: '"'"' + name)
                    requirements.append(name + '"'"' @ '"'"' + artifact.as_uri() + '"'"'#sha256='"'"' + digest)
                    continue
                if package.source_type not in {None, '"'"'legacy'"'"'}:
                    raise RuntimeError('"'"'CPU projection needs an adapter for direct source: '"'"' + name)
                version = version.split('"'"' -> '"'"')[-1]
                if not re.fullmatch(r'"'"'[0-9][A-Za-z0-9.!+_-]*'"'"', version):
                    raise RuntimeError('"'"'CPU projection cannot preserve this non-index artifact: '"'"' + name + '"'"' '"'"' + version)
                if name in selected:
                    continue
                if name.lower().startswith('"'"'nvidia-'"'"') or name.lower() in {'"'"'triton'"'"', '"'"'pytorch-triton'"'"'}:
                    omitted.append(name + '"'"'=='"'"' + version)
                else:
                    requirements.append(name + '"'"'=='"'"' + version)
            requirements = sorted(set(requirements))
            (profile / '"'"'requirements.txt'"'"').write_text('"'"'\n'"'"'.join(requirements) + '"'"'\n'"'"')
            wheelhouse = profile / '"'"'wheels'"'"'
            wheelhouse.mkdir(exist_ok=True)
            specs = [name + '"'"'=='"'"' + version for name, version in sorted(selected.items())]
            run(pip + ['"'"'download'"'"', '"'"'--no-deps'"'"', '"'"'--only-binary=:all:'"'"', '"'"'--index-url'"'"', config['"'"'index'"'"'],
                       '"'"'--dest'"'"', str(wheelhouse), *specs])
            receipt_file.write_text(json.dumps({'"'"'config'"'"': config, '"'"'source_hashes'"'"': source_hashes,
                '"'"'mode'"'"': '"'"'locked_cpu_projection'"'"', '"'"'selected_framework_versions'"'"': selected,
                '"'"'repository_versions_preserved'"'"': requirements, '"'"'omitted_cuda_roots'"'"': omitted,
                '"'"'resolver_checks_remaining_dependencies'"'"': True, '"'"'original_source_unchanged'"'"': True}, indent=2))
    saved = json.loads(receipt_file.read_text())
    if saved['"'"'mode'"'"'] == '"'"'repository'"'"':
        run([manager, '"'"'install'"'"', *args])
        return
    if saved['"'"'mode'"'"'] != '"'"'locked_cpu_projection'"'"':
        raise RuntimeError('"'"'Unsupported frozen CPU dependency profile'"'"')
    wheels = sorted((profile / '"'"'wheels'"'"').glob('"'"'*.whl'"'"'))
    if len(wheels) != len(saved['"'"'selected_framework_versions'"'"']):
        raise RuntimeError('"'"'Incomplete frozen CPU framework wheels'"'"')
    run(pip + ['"'"'install'"'"', '"'"'--requirement'"'"', str(profile / '"'"'requirements.txt'"'"'), *wheels])
    if '"'"'--no-root'"'"' not in args:
        run(pip + ['"'"'install'"'"', '"'"'--no-deps'"'"', '"'"'-e'"'"', str(original)])
    if {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (pyproject, lock) if p.is_file()} != source_hashes:
        raise RuntimeError('"'"'Repository dependency inputs changed during CPU preparation'"'"')

runtime_cpu_profile({'"'"'mode'"'"': '"'"'poetry'"'"', '"'"'packages'"'"': ['"'"'torch'"'"', '"'"'torchaudio'"'"', '"'"'torchvision'"'"'], '"'"'args'"'"': ['"'"'--all-extras'"'"'], '"'"'index'"'"': '"'"'https://download.pytorch.org/whl/cpu'"'"', '"'"'cwd'"'"': '"'"'.'"'"'}, installer_prefix=['"'"'/usr/local/bin/python'"'"', '"'"'-I'"'"', '"'"'-S'"'"', '"'"'/opt/env-agent-inputs/wheel-installer.py'"'"', '"'"'ci-test-prereq-02'"'"', '"'"'profile'"'"'])
REA_CPU'
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:13:e61da26753eb4e959ccdf529c902671121c9222272d8ba56b466772e86d2f15b; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export GITHUB_ACTIONS=true; export POETRY_INSTALLER_MAX_WORKERS=4; export POETRY_NO_INTERACTION=1; export POETRY_VIRTUALENVS_CREATE=false; export PYTHONHOME=''; export PYTHONNOUSERSITE=1; export PYTHONPATH=''; export VIRTUAL_ENV=/opt/venv; # REA_POETRY_PREFLIGHT_V1
# poetry-executable: "/opt/tools/poetry/bin/poetry"
export REA_PREFLIGHT_POETRY_EXECUTABLE="$(command -v /opt/tools/poetry/bin/poetry)"
"$(/usr/local/bin/python -I -c 'import os, pathlib, shlex, shutil
path = shutil.which('"'"'/opt/tools/poetry/bin/poetry'"'"')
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

runtime_poetry_preflight(['--all-extras'], ['torch', 'torchvision', 'torchaudio'], '/opt/env-agent-preflight/ci-test-prereq-03-a4b66711.json')
REA_PREFLIGHT
REPO_ENV_STEP

RUN printf '%s\n' REPO_ENV_AGENT_STEP:14:a7f6863e6ddcab8c8d84d9500561766a46220c5b5cad2202a62d8d2c42629c33; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; if /usr/local/bin/python -I -c 'import json,sys; sys.exit(0 if json.load(open('"'"'/opt/env-agent-preflight/ci-test-prereq-03-a4b66711.json'"'"'))['"'"'source_builds'"'"'] else 1)'; then mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends build-essential && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential)); fi

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:15:c816d658df3e87114436644a2673d972811d752af825be1db4262f289253c764; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export GITHUB_ACTIONS=true; export POETRY_INSTALLER_MAX_WORKERS=4; export POETRY_NO_INTERACTION=1; export POETRY_VIRTUALENVS_CREATE=false; export VIRTUAL_ENV=/opt/venv; # REA_CPU_PROFILE_V1
/opt/tools/poetry/bin/python - <<'REA_CPU'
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

def locked_requirement(package):
    import re
    from pathlib import PurePosixPath
    from urllib.parse import urlsplit, quote
    if package.source_type == 'git':
        url = urlsplit(package.source_url)
        revision = package.source_resolved_reference
        subdirectory = package.source_subdirectory
        if (url.scheme != 'https' or not url.hostname or url.username or url.password or url.query or url.fragment or
                not re.fullmatch(r'[0-9a-f]{40}', revision or '') or
                subdirectory and (PurePosixPath(subdirectory).is_absolute() or '..' in PurePosixPath(subdirectory).parts)):
            raise RuntimeError('CPU projection requires an immutable HTTPS Git source for ' + package.name)
        requirement = package.name + ' @ git+' + package.source_url + '@' + revision
        if subdirectory:
            requirement += '#subdirectory=' + quote(subdirectory, safe='/')
        return requirement
    if package.source_type not in {None, 'legacy'}:
        raise RuntimeError('CPU projection needs an adapter for direct source: ' + package.name)
    return package.name + '==' + str(package.version)

def runtime_cpu_profile(config, installer_prefix=()):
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
    pip_env = dict(os.environ)
    if config.get('previous_profile'):
        previous = profile.parent / config['previous_profile']
        for key, owned in [('PIP_CONSTRAINT', previous / 'constraints.txt'), ('PIP_FIND_LINKS', previous / 'wheels')]:
            pip_env[key] = ' '.join(value for value in pip_env.get(key, '').split() if value != str(owned))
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
                env = pip_env
                if 'download' in argv:
                    # A project-wide extra index must not compete with the CPU
                    # index for these framework artifacts. Keep its settings on
                    # ordinary dependency installation, as well as proxy/retry
                    # settings here, but disable alternative artifact sources.
                    env = {**pip_env, 'PIP_CONFIG_FILE': os.devnull, 'PIP_EXTRA_INDEX_URL': '',
                           'PIP_FIND_LINKS': '', 'PIP_NO_INDEX': ''}
                if installer_prefix and argv[len(pip)] == 'install':
                    # The locked projection also writes direct wheel references
                    # into its generated requirements file, one PEP 508 entry
                    # per line. Observe these inputs without changing pip's argv.
                    inputs = []
                    if '--requirement' in argv:
                        requirements_file = Path(argv[argv.index('--requirement') + 1])
                        for requirement in requirements_file.read_text().splitlines():
                            if ' @ file:' in requirement:
                                inputs.extend(['--wheel-input', requirement])
                    command = [*installer_prefix, *inputs, *command]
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
        # Apply repository bounds during transitive resolution without pulling
        # an unrelated framework package into a later installation.
        constraint_args = []
        if config.get('constraints'):
            bounds = []
            for value in config['constraints']:
                req = Requirement(value)
                if not req.marker or req.marker.evaluate(environment):
                    bounds.append(req.name + str(req.specifier))
            declared = profile / 'repository-constraints.txt'
            declared.write_text('\n'.join(bounds) + '\n')
            constraint_args = ['--constraint', str(declared)]
        # Download just framework wheels from the CPU index. Their ordinary
        # dependencies still use the repository's regular package indexes.
        wheelhouse = profile / 'wheels'
        wheelhouse.mkdir(exist_ok=True)
        if not receipt_file.is_file() or not list(wheelhouse.glob('*.whl')):
            run(pip + ['download', '--no-deps', '--only-binary=:all:', '--index-url', config['index'], '--dest', str(wheelhouse), *constraint_args, *specs])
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
                run(pip + ['download', '--no-deps', '--only-binary=:all:', '--index-url', config['index'], '--dest', str(wheelhouse), *constraint_args, *specs])
        wheels = sorted(wheelhouse.glob('*.whl'))
        if config.get('previous_profile'):
            # A later authored pip invocation owns the actual transition,
            # including its --no-deps, resolver and installation options.
            import email
            import zipfile
            versions = {}
            for wheel in wheels:
                with zipfile.ZipFile(wheel) as archive:
                    dist = next(n for n in archive.namelist() if n.endswith('.dist-info/METADATA'))
                    metadata = email.message_from_bytes(archive.read(dist))
                versions[metadata['Name']] = metadata['Version']
            # Retain unrelated previously selected CPU builds and their local
            # wheels for later reinstallations. New transitive selections take
            # precedence along with explicitly requested packages.
            present = {name.lower() for name in versions}
            if (previous / 'constraints.txt').is_file():
                for line in (previous / 'constraints.txt').read_text().splitlines():
                    req = Requirement(line)
                    if req.name.lower() not in present:
                        source, = (previous / 'wheels').glob(req.name.lower() + '-*.whl')
                        try:
                            os.link(source, wheelhouse / source.name)
                        except OSError:
                            shutil.copy2(source, wheelhouse / source.name)
                        versions[req.name] = next(iter(req.specifier)).version
        else:
            run(pip + ['install', *wheels])
            query = 'import json,importlib.metadata as m; print(json.dumps({n:m.version(n) for n in ' + repr([Requirement(r).name for r in specs]) + '}))'
            versions = json.loads(subprocess.check_output(['/opt/venv/bin/python', '-c', query], text=True))
        specs = [name + '==' + version for name, version in sorted(versions.items())]
        constraints = profile / 'constraints.txt'
        constraints.write_text('\n'.join(specs) + '\n')
        import shlex
        with open('/opt/env-agent-runtime.env', 'a') as stream:
            prior = pip_env.get('PIP_CONSTRAINT', '').split()
            value = ' '.join(dict.fromkeys([*prior, str(constraints)]))
            stream.write('export PIP_CONSTRAINT=' + shlex.quote(value) + '\n')
            # Later authored installs (including --force-reinstall) must be
            # able to resolve the same constrained artifacts. Keep the CPU
            # index package-scoped; publish only its downloaded local wheels.
            links = pip_env.get('PIP_FIND_LINKS', '').split()
            value = ' '.join(dict.fromkeys([*links, str(wheelhouse)]))
            stream.write('export PIP_FIND_LINKS=' + shlex.quote(value) + '\n')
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
        poetry, packages = locked_poetry_selection(args, manager)
        import re
        operations = [(p.name, str(p.version)) for p in packages.values()]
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
                package = packages[name]
                if package.source_type == 'git':
                    requirements.append(locked_requirement(package))
                    continue
                if package.source_type == 'file':
                    artifact = Path(package.source_url).resolve()
                    profiles = Path('/opt/env-agent-profiles')
                    if not artifact.is_relative_to(profiles) or artifact.suffix != '.whl':
                        raise RuntimeError('CPU projection needs a verified compatibility wheel: ' + name)
                    digest = hashlib.sha256(artifact.read_bytes()).hexdigest()
                    if 'sha256:' + digest not in {f['hash'] for f in package.files}:
                        raise RuntimeError('Compatibility wheel differs from its projected lock: ' + name)
                    requirements.append(name + ' @ ' + artifact.as_uri() + '#sha256=' + digest)
                    continue
                if package.source_type not in {None, 'legacy'}:
                    raise RuntimeError('CPU projection needs an adapter for direct source: ' + name)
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

runtime_cpu_profile({'mode': 'poetry', 'packages': ['torch', 'torchaudio', 'torchvision'], 'args': ['--all-extras'], 'index': 'https://download.pytorch.org/whl/cpu', 'cwd': '.'})
REA_CPU
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:16:5e2475ab6fba63beacf6a11d54ace830c0869067c5b8b529e3689c92b8bdc02a; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
from pip._vendor.packaging.specifiers import SpecifierSet
version = subprocess.check_output(['/opt/venv/bin/python', '-c',
    'import platform; print(platform.python_version())'], text=True).strip()
if version.split('.')[:2] != ['3', '12']: raise RuntimeError(('Python version changed', version))
constraints = ['<4.0,>=3.9.0']
if not any(version in SpecifierSet(spec) for spec in constraints): raise RuntimeError(('requires-python violated', version))
PY
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:17:0eb9510050806740897886ada8086f3f24a8faef33c4c2cba16705fbb6642fb7; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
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

RUN printf '%s\n' REPO_ENV_AGENT_STEP:18:3db4caf4f1e6ffc07e82ae6b52ea4f3e9a860321dcb2355baf203371d656a3b5; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && cp -a /opt/env-agent-inputs/wheels/. /opt/env-agent-wheels/ # frozen-wheel-recipe:f447331528cf6842d0c6a960f234cc836ffaf55f4cea8d71732ac1471eb8db57

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:19:6e97fa0ae71e7c5fee8bad0bd3a7f10ae2c0ddad18fb5c68051fa67e0b2bc665; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; # REA_POETRY_INVOCATION_V1
export PATH="/opt/env-agent-preflight/shims:$PATH"
apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends libgl1 libglib2.0-0
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:20:4de4a8267c79458260bb2b329c489b5dcb485d86afd6f206c6d8148a3ec06a83; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export HOME=/root; # REA_POETRY_INVOCATION_V1
export PATH="/opt/env-agent-preflight/shims:$PATH"
/opt/venv/bin/python -c "import easyocr; reader = easyocr.Reader(['en'], gpu=False, download_enabled=True); import os; models_dir = os.path.expanduser('~/.EasyOCR/model/'); files = [f for f in os.listdir(models_dir) if f.endswith('.pth')]; print('Cached models:', files); assert len(files) >= 2, f'Expected >= 2 model files, got {len(files)}'"
REPO_ENV_STEP

RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:21:a3a3c45fed2a55263946b47d0a13cbfbc5568972b32bafdf0fcf19dfbe60778c; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PYTHONHOME=''; export PYTHONNOUSERSITE=1; export PYTHONPATH=''; /opt/tools/poetry/bin/python -I -c 'def runtime_tool_probe(tool, modules, installer_python=None):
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

RUN printf '%s\n' REPO_ENV_AGENT_STEP:22:75e4263fc464b995229e38514fc524fd2c422e9de261a760f3dbbf6101a6e345; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PIP_CONSTRAINT=''; export PIP_EDITABLE=''; export PIP_REQUIREMENT=''; /opt/tools/pip/bin/python -m pip --python /opt/tools/poetry/bin/python install --no-input --no-deps build===1.6.1 cachecontrol===0.14.4 certifi===2026.11.20 cffi===2.1.1 charset-normalizer===3.5.3 cleo===2.1.0 crashtest===0.4.1 cryptography===51.0.1 distlib===0.4.5 dulwich===0.21.7 fastjsonschema===2.22.3 filelock===3.32.7 idna===3.22 installer===0.7.0 jaraco-classes===3.4.0 jeepney===0.9.0 keyring===24.3.1 more-itertools===11.2.1 msgpack===1.2.4 packaging===26.4 pexpect===4.9.0 pip===25.0.1 pkginfo===1.13.3 platformdirs===4.15.1 poetry===1.8.3 poetry-core===1.9.0 poetry-plugin-export===1.8.0 ptyprocess===0.7.0 pycparser===3.12 pyproject-hooks===1.3.3 rapidfuzz===3.14.7 requests===2.34.2 requests-toolbelt===1.0.0 secretstorage===3.5.0 shellingham===1.5.4 tomlkit===0.15.3 trove-classifiers===2026.9.21.13 urllib3===2.8.1 virtualenv===20.39.1 && /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install --no-input --no-deps aiohappyeyeballs===2.4.4 aiohttp===3.11.10 aiosignal===1.3.1 annotated-types===0.7.0 anyio===4.7.0 astroid===2.15.8 asttokens===3.0.0 attrs===24.2.0 autoflake===2.3.1 autopep8===2.2.0 babel===2.16.0 beautifulsoup4===4.12.3 black===24.10.0 bleach===6.2.0 certifi===2024.8.30 cffi===1.17.1 cfgv===3.4.0 charset-normalizer===3.4.0 click===8.1.7 click-log===0.4.0 colorama===0.4.6 coloredlogs===15.0.1 comm===0.2.2 cryptography===43.0.3 datasets===2.21.0 debugpy===1.8.9 decorator===5.1.1 deepsearch-glm===1.0.0 defusedxml===0.7.1 dill===0.3.8 distlib===0.3.9 docling-core===2.9.0 docling-ibm-models===2.0.7 docling-parse===3.0.0 docutils===0.21.2 dotty-dict===1.3.1 easyocr===1.7.2 et-xmlfile===2.0.0 execnet===2.1.1 executing===2.1.0 fastjsonschema===2.21.1 filelock===3.16.1 filetype===1.2.0 flake8===6.1.0 flake8-pyproject===1.2.3 flatbuffers===24.3.25 frozenlist===1.5.0 fsspec===2024.6.1 ghp-import===2.1.0 gitdb===4.0.11 gitpython===3.1.43 griffe===1.5.1 griffe-pydantic===1.1.0 grpcio===1.67.1 h11===0.14.0 httpcore===1.0.7 httpx===0.28.1 huggingface-hub===0.26.5 humanfriendly===10.0 identify===2.6.3 idna===3.10 imageio===2.36.1 importlib-metadata===8.5.0 iniconfig===2.0.0 invoke===2.2.0 ipykernel===6.29.5 ipython===8.18.1 ipywidgets===8.1.5 isort===5.13.2 jaraco-classes===3.4.0 jaraco-context===6.0.1 jaraco-functools===4.1.0 jedi===0.19.2 jeepney===0.8.0 jinja2===3.1.4 joblib===1.4.2 jsonlines===3.1.0 jsonpatch===1.33 jsonpointer===3.0.0 jsonref===1.1.0 jsonschema===4.23.0 jsonschema-specifications===2024.10.1 jupyter-client===8.6.3 jupyter-core===5.7.2 jupyterlab-pygments===0.3.0 jupyterlab-widgets===3.0.13 jupytext===1.16.4 keyring===25.5.0 langchain-core===0.2.43 langchain-huggingface===0.0.3 langchain-milvus===0.1.7 langchain-text-splitters===0.2.4 langsmith===0.1.147 lazy-loader===0.4 lazy-object-proxy===1.10.0 lxml===5.3.0 markdown===3.7 markdown-it-py===3.0.0 marko===2.1.2 markupsafe===3.0.2 matplotlib-inline===0.1.7 mccabe===0.7.0 mdit-py-plugins===0.4.2 mdurl===0.1.2 mergedeep===1.3.4 milvus-lite===2.4.10 mistune===3.0.2 mkdocs===1.6.1 mkdocs-autorefs===1.2.0 mkdocs-click===0.8.1 mkdocs-get-deps===0.2.0 mkdocs-jupyter===0.25.1 mkdocs-material===9.5.48 mkdocs-material-extensions===1.3.1 mkdocstrings===0.27.0 mkdocstrings-python===1.12.2 more-itertools===10.5.0 mpire===2.10.2 mpmath===1.3.0 multidict===6.1.0 multiprocess===0.70.16 mypy===1.13.0 mypy-extensions===1.0.0 nbclient===0.10.1 nbconvert===7.16.4 nbformat===5.10.4 nbqa===1.9.1 nest-asyncio===1.6.0 networkx===3.2.1 nh3===0.2.19 ninja===1.11.1.2 nodeenv===1.9.1 numpy===2.2.0 onnxruntime===1.20.1 opencv-python===4.10.0.84 opencv-python-headless===4.10.0.84 openpyxl===3.1.5 orjson===3.10.12 packaging===24.2 paginate===0.5.7 pandas===2.2.3 pandas-stubs===2.2.2.240807 pandocfilters===1.5.1 parso===0.8.4 pathspec===0.12.1 pexpect===4.9.0 pillow===10.4.0 pip===25.0.1 pkginfo===1.12.0 platformdirs===4.3.6 pluggy===1.5.0 pre-commit===3.8.0 prompt-toolkit===3.0.48 propcache===0.2.1 protobuf===5.29.1 psutil===6.1.0 ptyprocess===0.7.0 pure-eval===0.2.3 pyarrow===18.1.0 pyclipper===1.3.0.post6 pycodestyle===2.11.1 pycparser===2.22 pydantic===2.10.3 pydantic-core===2.27.1 pydantic-settings===2.6.1 pyflakes===3.1.0 pygments===2.18.0 pylint===2.17.7 pymdown-extensions===10.12 pymilvus===2.5.0 pypdfium2===4.30.0 pyproject-flake8===6.1.0 pytest===7.4.4 pytest-xdist===3.6.1 python-bidi===0.6.3 python-dateutil===2.9.0.post0 python-docx===1.1.2 python-dotenv===1.0.1 python-gitlab===3.15.0 python-pptx===1.0.2 python-semantic-release===7.34.6 pytz===2024.2 pyyaml===6.0.2 pyyaml-env-tag===0.1 pyzmq===26.2.0 rapidocr-onnxruntime===1.4.2 readme-renderer===44.0 referencing===0.35.1 regex===2024.11.6 requests===2.32.3 requests-toolbelt===1.0.0 rfc3986===2.0.0 rich===13.9.4 rpds-py===0.22.3 rtree===1.3.0 safetensors===0.4.5 scikit-image===0.24.0 scikit-learn===1.5.2 scipy===1.13.1 secretstorage===3.3.3 semchunk===2.2.0 semver===2.13.0 sentence-transformers===3.3.1 setuptools===75.6.0 shapely===2.0.6 shellingham===1.5.4 six===1.17.0 smmap===5.0.1 sniffio===1.3.1 soupsieve===2.6 stack-data===0.6.3 sympy===1.13.1 tabulate===0.9.0 tenacity===8.5.0 tesserocr===2.7.1 threadpoolctl===3.5.0 tifffile===2024.8.30 tinycss2===1.4.0 tokenize-rt===6.1.0 tokenizers===0.21.0 tomli===2.2.1 tomlkit===0.13.2 tornado===6.4.2 tqdm===4.67.1 traitlets===5.14.3 transformers===4.47.0 twine===3.8.0 typer===0.12.5 types-openpyxl===3.1.5.20241126 types-pytz===2024.2.0.20241003 types-requests===2.32.0.20241016 typing-extensions===4.12.2 tzdata===2024.2 ujson===5.10.0 urllib3===2.2.3 virtualenv===20.28.0 watchdog===6.0.0 wcwidth===0.2.13 webencodings===0.5.1 wheel===0.45.1 widgetsnbextension===4.0.13 wrapt===1.17.0 xlsxwriter===3.2.0 xxhash===3.5.0 yarl===1.18.3 zipp===3.21.0 && /opt/tools/pip/bin/python -m pip --python /opt/tools/pip/bin/python install --no-input --no-deps pip===25.1.1

RUN printf '%s\n' REPO_ENV_AGENT_STEP:23:ccc94309cd4c110db14ea5718d18eacb75330e5771c59e1e10de715d9b691d8b; test -x /opt/tools/poetry/bin/poetry && /opt/tools/poetry/bin/poetry --version >/dev/null && test -x /opt/venv/bin/python && /opt/venv/bin/python --version >/dev/null
CMD ["/opt/venv/bin/python", "--version"]
