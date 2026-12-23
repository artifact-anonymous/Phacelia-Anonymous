# syntax=docker/dockerfile:1
FROM python:3.9-slim-bookworm@sha256:a02e9c5406c416c504d6c9a1a306ff4080c3173f1008d192f953bd20382a2d5c AS rea-ci-base
USER 0:0
LABEL org.opencontainers.image.revision="0ac06b7b7bd8c45737cf8232719d249297a0fc26"
WORKDIR /workspace
COPY source/ /workspace/
COPY inputs/ /opt/env-agent-inputs/
SHELL ["/bin/bash", "-euo", "pipefail", "-c"]

ENV PATH="/opt/env-agent-tools/bin:/opt/venv/bin:/usr/local/bin:/usr/local/sbin:/usr/sbin:/usr/bin:/sbin:/bin" \
    POETRY_VERSION="1.8.2" \
    SHELL="/bin/bash" \
    VIRTUAL_ENV="/opt/venv"


FROM rea-ci-base AS rea-ci-step-0
RUN printf '%s\n' REPO_ENV_AGENT_STEP:0:899a56330ed4b47c3a56297c6aa7fe512aef09470c030b71611291b2f1ec0f8b; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && cp -a /opt/env-agent-inputs/wheels/. /opt/env-agent-wheels/ # frozen-wheel-recipe:83c3aad04ab02e98e08504feeffe4db63a54c88170fbc08c9751a2f778d70ceb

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
RUN printf '%s\n' REPO_ENV_AGENT_STEP:3:7f52c7f365dc28a535e4d80b56c4c791df701b1ea2eee55d5676c7550f7405a6; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true --simulate install -y --no-install-recommends git && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends git) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends git))

FROM rea-ci-step-3 AS rea-ci-step-4
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:4:3106a603f1f052500fdd5e759bda362c35a6b263d7426bb464548a50ad553767; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; # REA_POETRY_INVOCATION_V1
export PATH="/opt/env-agent-preflight/shims:$PATH"
mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends graphviz graphviz-dev && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends graphviz graphviz-dev) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends graphviz graphviz-dev))
REPO_ENV_STEP

FROM rea-ci-step-4 AS rea-ci-step-5
RUN printf '%s\n' REPO_ENV_AGENT_STEP:5:4afbd2e5338b70d885f403411601998aff2675251b5cb057625bca4a567ae06a; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true --simulate install -y --no-install-recommends build-essential patch pkg-config && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential patch pkg-config) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential patch pkg-config))

FROM rea-ci-step-5 AS rea-ci-step-6
RUN printf '%s\n' REPO_ENV_AGENT_STEP:6:2c616a68be81cf84899b6961a8923c320c8765412a0f852a3c623756a56fc70e; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/pip && /opt/tools/pip/bin/python -m pip install --no-input pip==25.1.1 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/pip/bin/pip /opt/env-agent-tools/bin/pip

FROM rea-ci-step-6 AS rea-ci-step-7
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:7:b50a5e6cfc1b76f7d96939083faadd96f1bcbf37fe672b7a43f0fb4b47a6a0e1; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; # REA_POETRY_INVOCATION_V1
export PATH="/opt/env-agent-preflight/shims:$PATH"
/usr/local/bin/python -m venv /opt/venv
REPO_ENV_STEP

FROM rea-ci-step-7 AS rea-ci-step-8
RUN printf '%s\n' REPO_ENV_AGENT_STEP:8:1161c483787a4bd3ba8bec765ad5f1588cbba38b785817292430bb53c47792e9; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export VIRTUAL_ENV=''; /usr/local/bin/python -m venv /opt/tools/poetry && /opt/tools/pip/bin/python -m pip --python /opt/tools/poetry/bin/python install --no-input poetry==1.8.2 && install -d /opt/env-agent-tools/bin && ln -sf /opt/tools/poetry/bin/poetry /opt/env-agent-tools/bin/poetry

FROM rea-ci-step-8 AS rea-ci-step-9
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:9:a939ac87853a54c1c210311d545061f87bc6096b84395c0279d38276d9e86363; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export GITHUB_ACTIONS=true; export GITHUB_ACTION_PATH=/opt/env-agent-actions/8bc334386c98c5db3303878c; export INSTALLATION_ARGUMENTS=''; export INSTALLER_PARALLEL=true; export POETRY_PLUGINS=''; export VERSION=latest; export VIRTUALENVS_CREATE=true; export VIRTUALENVS_IN_PROJECT=true; export VIRTUALENVS_PATH='{cache-dir}/virtualenvs'; # REA_POETRY_INVOCATION_V1
export PATH="/opt/env-agent-preflight/shims:$PATH"
/usr/local/bin/python -c 'import hashlib,json,os,platform,re,shlex,subprocess,sys,tempfile
from pathlib import Path
p=json.loads(sys.argv[1])
root=Path(p['"'"'directory'"'"'])
root.mkdir(parents=True,exist_ok=True)
for name,item in p['"'"'files'"'"'].items():
    relative=Path(name)
    if relative.is_absolute() or any(x in ('"'"''"'"', '"'"'.'"'"', '"'"'..'"'"') for x in name.split('"'"'/'"'"')):
        raise ValueError('"'"'Invalid Action asset path'"'"')
    target=root/relative
    if any(x.is_symlink() for x in [target,*target.parents]):
        raise ValueError('"'"'Action asset path is a symlink'"'"')
    data=item['"'"'content'"'"'].encode('"'"'utf-8'"'"')
    if hashlib.sha256(data).hexdigest()!=item['"'"'sha256'"'"']:
        raise ValueError('"'"'Action asset hash mismatch: '"'"'+name)
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_bytes(data)
    target.chmod(0o700)
with tempfile.TemporaryDirectory(prefix='"'"'env-agent-action-'"'"') as temporary:
    env=dict(os.environ)
    runner_temp=root.parent/'"'"'tmp'"'"'
    runner_temp.mkdir(exist_ok=True)
    env.update(GITHUB_ACTION_PATH=str(root),GITHUB_WORKSPACE='"'"'/workspace'"'"',RUNNER_OS='"'"'Linux'"'"',
               RUNNER_ARCH='"'"'ARM64'"'"' if platform.machine().lower() in ('"'"'aarch64'"'"','"'"'arm64'"'"') else '"'"'X64'"'"',
               RUNNER_TEMP=str(runner_temp))
    for key in ('"'"'GITHUB_ENV'"'"','"'"'GITHUB_PATH'"'"','"'"'GITHUB_OUTPUT'"'"','"'"'GITHUB_STATE'"'"'):
        env[key]=str(Path(temporary)/key)
        Path(env[key]).touch()
    shell=['"'"'/bin/sh'"'"','"'"'-e'"'"'] if p['"'"'shell'"'"']=='"'"'sh'"'"' else ['"'"'/bin/bash'"'"','"'"'--noprofile'"'"','"'"'--norc'"'"','"'"'-e'"'"','"'"'-o'"'"','"'"'pipefail'"'"']
    result=subprocess.run(shell+['"'"'-c'"'"',p['"'"'command'"'"']],env=env)
    if result.returncode:
        sys.exit(result.returncode if result.returncode>0 else 128-result.returncode)
    values={}
    paths=[]
    for key in ('"'"'GITHUB_ENV'"'"','"'"'GITHUB_PATH'"'"','"'"'GITHUB_OUTPUT'"'"','"'"'GITHUB_STATE'"'"'):
        file=Path(env[key])
        if file.stat().st_size>1048576:
            raise ValueError('"'"'Action environment file exceeds limit: '"'"'+key)
        text=file.read_text()
        if key in ('"'"'GITHUB_OUTPUT'"'"','"'"'GITHUB_STATE'"'"') and text.strip():
            raise ValueError('"'"'Action outputs/state require an explicit adapter: '"'"'+key)
        for line in text.splitlines():
            if not line:
                continue
            if '"'"'\0'"'"' in line:
                raise ValueError('"'"'NUL in Action environment'"'"')
            if key=='"'"'GITHUB_PATH'"'"':
                paths.insert(0,line)
            elif key=='"'"'GITHUB_ENV'"'"':
                name,separator,value=line.partition('"'"'='"'"')
                if not separator or not re.fullmatch(r'"'"'[A-Za-z_]\w*'"'"',name):
                    raise ValueError('"'"'Unsupported Action environment-file format'"'"')
                if name in ('"'"'BASH_ENV'"'"','"'"'ENV'"'"','"'"'SHELLOPTS'"'"','"'"'BASHOPTS'"'"','"'"'PYTHONHOME'"'"') or name.startswith(('"'"'GITHUB_'"'"','"'"'RUNNER_'"'"','"'"'REPO_ENV_'"'"')):
                    raise ValueError('"'"'Protected Action environment variable: '"'"'+name)
                values[name]=value
    if paths:
        values['"'"'PATH'"'"']='"'"':'"'"'.join(paths+[values.get('"'"'PATH'"'"',os.environ.get('"'"'PATH'"'"','"'"''"'"'))])
    with open(p['"'"'runtime_env'"'"'],'"'"'a'"'"') as output:
        for name,value in values.items():
            output.write('"'"'export '"'"'+name+'"'"'='"'"'+shlex.quote(value)+'"'"'\n'"'"')' '{"directory": "/opt/env-agent-actions/8bc334386c98c5db3303878c", "runtime_env": "/opt/env-agent-runtime.env", "command": "$GITHUB_ACTION_PATH/main.sh", "shell": "bash", "files": {"action.yml": {"content": "name: \"Install Poetry Action\"\nauthor: \"Sondre Lilleb\u00f8 Gundersen <sondrelg@live.no>\"\ndescription: \"Installs and configures Poetry\"\nbranding:\n  icon: \"package\"\n  color: \"green\"\ninputs:\n  version:\n    description: \"The Poetry version to install\"\n    required: true\n    default: \"latest\"\n  virtualenvs-create:\n    description: \"Whether Poetry should create a virtualenv or not\"\n    required: false\n    default: \"true\"\n  virtualenvs-in-project:\n    description: \"Whether Poetry should create virtualenvs in the project directory or not\"\n    required: false\n    default: \"false\"\n  virtualenvs-path:\n    description: \"The Poetry virtualenv path\"\n    required: false\n    default: \"{cache-dir}/virtualenvs\"\n  installer-parallel:\n    description: \"Whether to install many packages at once or one by one. This can fix PyPI DNS resolution errors, but also slows down the installation\"\n    required: false\n    default: \"true\"\n  installation-arguments:\n    description: \"Arguments passed directly to the Poetry installation script. For example --force.\"\n    required: false\n  plugins:\n    description: \"Whitespace-delimited list of poetry plugins to install. Requires Poetry>=1.2\"\n    required: false\nruns:\n  using: \"composite\"\n  steps:\n    - name: Install and configure Poetry\n      run: $GITHUB_ACTION_PATH/main.sh\n      shell: bash\n      env:\n        VERSION:                ${{ inputs.version }}\n        VIRTUALENVS_CREATE:     ${{ inputs.virtualenvs-create }}\n        VIRTUALENVS_IN_PROJECT: ${{ inputs.virtualenvs-in-project }}\n        VIRTUALENVS_PATH:       ${{ inputs.virtualenvs-path }}\n        INSTALLER_PARALLEL:     ${{ inputs.installer-parallel }}\n        INSTALLATION_ARGUMENTS: ${{ inputs.installation-arguments }}\n        POETRY_PLUGINS:         ${{ inputs.plugins }}\n", "sha256": "32e7374f544601247fb652aa6be2b163851a2909b44105fd95759d4a2658144a"}, "main.sh": {"content": "#!/usr/bin/env bash\n\nset -eo pipefail\n\ndownload_script() {\n# controller urllib GET host=raw.githubusercontent.com source=70a5f65e387e38611485099b1258a257b140ecbd0f3e373f7540788417ccfc39\n  python3 -c '"'"'import sys, http.client\ndef read_https(url):\n    \"\"\"Target-side, Python 3.7+. Never combine responses without a strong validator.\"\"\"\n    import http.client\n    import re\n    import sys\n    import urllib.parse\n    import urllib.request\n\n    host = urllib.parse.urlsplit(url).hostname\n    data = b'"'"'\"'"'"'\"'"'"''"'"'\"'"'"'\"'"'"'\n    etag = None\n    total = None\n    target = None\n    for attempt in range(3):\n        request = urllib.request.Request(url)\n        if attempt:\n            request.add_unredirected_header('"'"'\"'"'"'\"'"'"'Cache-Control'"'"'\"'"'"'\"'"'"', '"'"'\"'"'"'\"'"'"'no-cache'"'"'\"'"'"'\"'"'"')\n        if data:\n            request.add_unredirected_header('"'"'\"'"'"'\"'"'"'Range'"'"'\"'"'"'\"'"'"', '"'"'\"'"'"'\"'"'"'bytes=%d-'"'"'\"'"'"'\"'"'"' % len(data))\n            request.add_unredirected_header('"'"'\"'"'"'\"'"'"'If-Range'"'"'\"'"'"'\"'"'"', etag)\n        with urllib.request.urlopen(request, timeout=60) as response:\n            if urllib.parse.urlsplit(response.geturl()).scheme != '"'"'\"'"'"'\"'"'"'https'"'"'\"'"'"'\"'"'"':\n                raise ValueError('"'"'\"'"'"'\"'"'"'Insecure download redirect'"'"'\"'"'"'\"'"'"')\n            if response.status == 200:\n                # A server may ignore Range or return a new representation.\n                data = b'"'"'\"'"'"'\"'"'"''"'"'\"'"'"'\"'"'"'\n                target = response.geturl()\n                total = response.getheader('"'"'\"'"'"'\"'"'"'Content-Length'"'"'\"'"'"'\"'"'"')\n                total = int(total) if total and total.isdecimal() else None\n                etag = response.getheader('"'"'\"'"'"'\"'"'"'ETag'"'"'\"'"'"'\"'"'"')\n            elif (not data or response.status != 206 or response.geturl() != target\n                    or response.getheader('"'"'\"'"'"'\"'"'"'ETag'"'"'\"'"'"'\"'"'"') != etag\n                    or response.getheader('"'"'\"'"'"'\"'"'"'Content-Range'"'"'\"'"'"'\"'"'"') != '"'"'\"'"'"'\"'"'"'bytes %d-%d/%d'"'"'\"'"'"'\"'"'"' % (len(data), total - 1, total)\n                    or response.getheader('"'"'\"'"'"'\"'"'"'Content-Length'"'"'\"'"'"'\"'"'"') != str(total - len(data))):\n                raise ValueError('"'"'\"'"'"'\"'"'"'Unverified partial HTTP response'"'"'\"'"'"'\"'"'"')\n            if response.getheader('"'"'\"'"'"'\"'"'"'Content-Encoding'"'"'\"'"'"'\"'"'"', '"'"'\"'"'"'\"'"'"'identity'"'"'\"'"'"'\"'"'"') != '"'"'\"'"'"'\"'"'"'identity'"'"'\"'"'"'\"'"'"' or response.chunked:\n                if data:\n                    raise ValueError('"'"'\"'"'"'\"'"'"'Encoded partial HTTP response'"'"'\"'"'"'\"'"'"')\n                return response.read()\n            try:\n                chunk = response.read()\n            except http.client.IncompleteRead as exc:\n                if total is None:\n                    raise\n                chunk = exc.partial\n            data += chunk\n            if total is None or len(data) == total:\n                return data\n            if len(data) > total:\n                raise ValueError('"'"'\"'"'"'\"'"'"'HTTP response exceeds declared length'"'"'\"'"'"'\"'"'"')\n            print('"'"'\"'"'"'\"'"'"'CI HTTPS download incomplete host=%s read=%d expected=%d attempt=%d'"'"'\"'"'"'\"'"'"' %\n                  (host, len(data), total, attempt + 1), file=sys.stderr)\n            if attempt == 2:\n                raise http.client.IncompleteRead(data, total - len(data))\n            if not (target == url and re.fullmatch(r'"'"'\"'"'"'\"'"'"'\"[!#-~]+\"'"'"'\"'"'"'\"'"'"', etag or '"'"'\"'"'"'\"'"'"''"'"'\"'"'"'\"'"'"')):\n                data = b'"'"'\"'"'"'\"'"'"''"'"'\"'"'"'\"'"'"'\n\nif sys.argv[1:] != ['"'"'\"'"'"'\"'"'"'https://raw.githubusercontent.com/python-poetry/install.python-poetry.org/d7fd0502ef807e711f65204b1ab39c1a1e23c69c/install-poetry.py'"'"'\"'"'"'\"'"'"']: raise ValueError(\"Unexpected download target\")\ntry:\n    print(read_https(sys.argv[1]).decode(\"utf8\"))\nexcept (OSError, http.client.HTTPException):\n    print(\"CI urllib failed host=raw.githubusercontent.com\", file=sys.stderr)\n    raise'"'"' $1\n}\n\nINSTALL_PATH=\"${POETRY_HOME:-$HOME/.local}\"\n\nYELLOW=\"\\033[33m\"\nRESET=\"\\033[0m\"\n\nINSTALLATION_SCRIPT=\"$(mktemp)\"\n\n# Pin the installer to a specific commit for supply-chain security.\n# To update, replace the commit hash below and verify the diff at:\n# https://github.com/python-poetry/install.python-poetry.org/compare/<old-hash>...<new-hash>\nINSTALLER_COMMIT=\"d7fd0502ef807e711f65204b1ab39c1a1e23c69c\"\nINSTALLER_URL=\"https://raw.githubusercontent.com/python-poetry/install.python-poetry.org/${INSTALLER_COMMIT}/install-poetry.py\"\n\ndownload_script \"$INSTALLER_URL\" >\"$INSTALLATION_SCRIPT\"\n\necho -e \"\\n${YELLOW}Setting Poetry installation path as $INSTALL_PATH${RESET}\\n\"\necho -e \"${YELLOW}Installing Poetry \ud83d\udc77${RESET}\\n\"\n\nif [ \"$VERSION\" == \"latest\" ]; then\n  # Note: If we quote installation arguments, the call below fails\n  # shellcheck disable=SC2086\n  POETRY_HOME=$INSTALL_PATH python3 \"$INSTALLATION_SCRIPT\" --yes $INSTALLATION_ARGUMENTS\nelse\n  # shellcheck disable=SC2086\n  POETRY_HOME=$INSTALL_PATH python3 \"$INSTALLATION_SCRIPT\" --yes --version=\"$VERSION\" $INSTALLATION_ARGUMENTS\nfi\n\necho \"$INSTALL_PATH/bin\" >>\"$GITHUB_PATH\"\nexport PATH=\"$INSTALL_PATH/bin:$PATH\"\n\n# Expand any \"~\" in VIRTUALENVS_PATH\nVIRTUALENVS_PATH=\"${VIRTUALENVS_PATH/#\\~/$HOME}\"\n\npoetry config virtualenvs.create \"$VIRTUALENVS_CREATE\"\npoetry config virtualenvs.in-project \"$VIRTUALENVS_IN_PROJECT\"\npoetry config virtualenvs.path \"$VIRTUALENVS_PATH\"\n\n# Parse plugin array from string, handle whitespace or newline delimiters\nif [ -n \"$POETRY_PLUGINS\" ]; then\n  plugins=\"$(echo \"$POETRY_PLUGINS\" | tr -s '"'"' '"'"')\" # Replace linesep to space\n  if [[ \"$plugins\" && \"$plugins\" != \" \" ]]; then\n    echo \"Installing plugins: ${plugins}\"\n    poetry self add ${plugins} || exit 1\n  fi\nfi\n\nconfig=\"$(poetry config --list)\"\n\nif echo \"$config\" | grep -q -c \"installer.parallel\"; then\n  poetry config installer.parallel \"$INSTALLER_PARALLEL\"\nfi\n\nif [ \"$RUNNER_OS\" == \"Windows\" ]; then\n  # When inside a virtualenv, python uses the scripts dir, with no shortcut\n  act=\"source .venv/scripts/activate\"\n  echo \"VENV=.venv/scripts/activate\" >>\"$GITHUB_ENV\"\nelse\n  act=\"source .venv/bin/activate\"\n  echo \"VENV=.venv/bin/activate\" >>\"$GITHUB_ENV\"\nfi\n\necho -e \"\\n${YELLOW}Done \u2705${RESET}\"\n\nif [ \"$VIRTUALENVS_CREATE\" == true ] || [ \"$VIRTUALENVS_CREATE\" == \"true\" ]; then\n  echo -e \"\\n${YELLOW}If you are creating a venv in your project, you can activate it by running '"'"'$act'"'"'. If you'"'"'re running this in an OS matrix, you can use '"'"'source \\$VENV'"'"' instead, as an OS agnostic option${RESET}\"\nfi\nif [ \"$RUNNER_OS\" == \"Windows\" ]; then\n  echo -e \"\\n${YELLOW}Make sure to set your default shell to bash when on Windows.${RESET}\"\n  echo -e \"\\n${YELLOW}See the github action docs for more information and examples.${RESET}\"\nfi\n", "sha256": "c4b8073ab01950acaa4c2efe32862cad735911ecf0256f6ab6e848f690144f92"}}}'
REPO_ENV_STEP

FROM rea-ci-step-9 AS rea-ci-step-10
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:10:a3a3c45fed2a55263946b47d0a13cbfbc5568972b32bafdf0fcf19dfbe60778c; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PYTHONHOME=''; export PYTHONNOUSERSITE=1; export PYTHONPATH=''; /opt/tools/poetry/bin/python -I -c 'def runtime_tool_probe(tool, modules, installer_python=None):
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

FROM rea-ci-step-10 AS rea-ci-step-11
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:11:d74953d281ebd1a640c3656b80a9a4b54b1e25288fa4ca52615da3dcec8784b9; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export GITHUB_ACTIONS=true; # REA_POETRY_INVOCATION_V1
export PATH="/opt/env-agent-preflight/shims:$PATH"
poetry env use python3.9
REPO_ENV_STEP

FROM rea-ci-step-11 AS rea-ci-step-12
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:12:1132fd09c16a7be7940739951df5c1b8d7369855a7527a73bc81b8555e7b57b0; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export GITHUB_ACTIONS=true; export POETRY_INSTALLER_MAX_WORKERS=4; export POETRY_NO_INTERACTION=1; export POETRY_VIRTUALENVS_CREATE=false; export PYTHONHOME=''; export PYTHONNOUSERSITE=1; export PYTHONPATH=''; export VIRTUAL_ENV=/opt/venv; # REA_POETRY_PREFLIGHT_V1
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

runtime_poetry_preflight(['--no-interaction', '--all-extras'], ['torch', 'torchvision', 'torchaudio'], '/opt/env-agent-preflight/ci-test-prereq-03-a4b66711.json')
REA_PREFLIGHT
REPO_ENV_STEP

FROM rea-ci-step-12 AS rea-ci-step-13
RUN printf '%s\n' REPO_ENV_AGENT_STEP:13:a7f6863e6ddcab8c8d84d9500561766a46220c5b5cad2202a62d8d2c42629c33; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; if /usr/local/bin/python -I -c 'import json,sys; sys.exit(0 if json.load(open('"'"'/opt/env-agent-preflight/ci-test-prereq-03-a4b66711.json'"'"'))['"'"'source_builds'"'"'] else 1)'; then mkdir -p /opt/env-agent-cache/apt/archives/partial && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update) || (sleep 2 && rm -rf /var/lib/apt/lists/partial/* && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update)) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends && apt-get --simulate install -y --no-install-recommends build-essential && ((apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential) || (sleep 2 && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true -o APT::Update::Error-Mode=any update && (dpkg --configure -a || apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --fix-broken --no-remove --no-install-recommends) && apt-get -o Acquire::Retries=2 -o Acquire::http::Timeout=60 -o Acquire::https::Timeout=60 -o Acquire::http::Pipeline-Depth=0 -o Acquire::https::Pipeline-Depth=0 -o Acquire::http::No-Cache=true -o Dir::Cache::archives=/opt/env-agent-cache/apt/archives -o APT::Keep-Downloaded-Packages=true install -y --no-install-recommends build-essential)); fi

FROM rea-ci-step-13 AS rea-ci-step-14
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:14:64eefbefa2c7ee3f29aafb2baebb794b1195fd16ca9419e8bb1106188270d57a; REA_FROZEN_WHEEL_BINDINGS=0f049beb0e9a14360de3994ddfcc06f29f3453a6848208104c8bf2b2a8baef9f /usr/local/bin/python -I -S /opt/env-agent-inputs/wheel-installer.py --step ci-test-prereq-03 'if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR='"'"''"'"'; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export CI=true; export GITHUB_ACTIONS=true; export POETRY_INSTALLER_MAX_WORKERS=4; export POETRY_NO_INTERACTION=1; export POETRY_VIRTUALENVS_CREATE=false; export REA_FROZEN_WHEEL_BINDINGS=0f049beb0e9a14360de3994ddfcc06f29f3453a6848208104c8bf2b2a8baef9f; export VIRTUAL_ENV=/opt/venv; # REA_CPU_PROFILE_V1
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

runtime_cpu_profile({'"'"'mode'"'"': '"'"'poetry'"'"', '"'"'packages'"'"': ['"'"'torch'"'"', '"'"'torchaudio'"'"', '"'"'torchvision'"'"'], '"'"'args'"'"': ['"'"'--no-interaction'"'"', '"'"'--all-extras'"'"'], '"'"'index'"'"': '"'"'https://download.pytorch.org/whl/cpu'"'"', '"'"'cwd'"'"': '"'"'.'"'"'}, installer_prefix=['"'"'/usr/local/bin/python'"'"', '"'"'-I'"'"', '"'"'-S'"'"', '"'"'/opt/env-agent-inputs/wheel-installer.py'"'"', '"'"'ci-test-prereq-03'"'"', '"'"'profile'"'"'])
REA_CPU'
REPO_ENV_STEP

FROM rea-ci-step-14 AS rea-ci-step-15
RUN <<'REPO_ENV_STEP'
printf '%s\n' REPO_ENV_AGENT_STEP:15:f0a23fd42ce0031239824ba96551e65a73bd335972038a8e344b07446b00f655; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; /usr/local/bin/python - <<'PY'
import subprocess
from pip._vendor.packaging.specifiers import SpecifierSet
version = subprocess.check_output(['/opt/venv/bin/python', '-c',
    'import platform; print(platform.python_version())'], text=True).strip()
if version.split('.')[:2] != ['3', '9']: raise RuntimeError(('Python version changed', version))
constraints = ['<4.0,>=3.9.0']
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
RUN printf '%s\n' REPO_ENV_AGENT_STEP:17:28f5caaf53b8ff241edfcae7780457f56503c3d643653269b276c9b0fc04185a; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; mkdir -p /opt/env-agent-wheels && cp -a /opt/env-agent-inputs/wheels/. /opt/env-agent-wheels/ # frozen-wheel-recipe:941a9a6e580396889b224c0791e9a1a05f28dc9e25361195f361f83e9faf7059

FROM rea-ci-step-17 AS rea-ci-step-18
RUN printf '%s\n' REPO_ENV_AGENT_STEP:18:cf55a5412a70deb0d7489343af7abb0697dde042f03c9a93947bdb0a4c3f5c36; if [ "${PIP_CACHE_DIR+set}" != set ]; then export PIP_CACHE_DIR=/opt/env-agent-cache/pip; fi; if [ "${PIP_DEFAULT_TIMEOUT+set}" != set ]; then export PIP_DEFAULT_TIMEOUT=120; fi; if [ "${PIP_DISABLE_PIP_VERSION_CHECK+set}" != set ]; then export PIP_DISABLE_PIP_VERSION_CHECK=1; fi; if [ "${PIP_FIND_LINKS+set}" != set ]; then export PIP_FIND_LINKS=/opt/env-agent-wheels; fi; if [ "${PIP_NO_CACHE_DIR+set}" != set ]; then export PIP_NO_CACHE_DIR=''; fi; if [ "${PIP_NO_INPUT+set}" != set ]; then export PIP_NO_INPUT=1; fi; if [ "${PIP_RESUME_RETRIES+set}" != set ]; then export PIP_RESUME_RETRIES=5; fi; if [ "${PIP_RETRIES+set}" != set ]; then export PIP_RETRIES=5; fi; if [ "${POETRY_CACHE_DIR+set}" != set ]; then export POETRY_CACHE_DIR=/opt/env-agent-cache/poetry; fi; if [ "${UV_CACHE_DIR+set}" != set ]; then export UV_CACHE_DIR=/opt/env-agent-cache/uv; fi; if [ "${UV_NO_CACHE+set}" != set ]; then export UV_NO_CACHE=false; fi; if test -f /opt/env-agent-runtime.env; then source /opt/env-agent-runtime.env; fi; export PIP_CONSTRAINT=''; export PIP_EDITABLE=''; export PIP_REQUIREMENT=''; /opt/tools/pip/bin/python -m pip --python /opt/tools/poetry/bin/python install --no-input --no-deps build===1.4.4 cachecontrol===0.14.3 certifi===2026.11.20 cffi===2.0.0 charset-normalizer===3.5.3 cleo===2.1.0 crashtest===0.4.1 cryptography===51.0.1 distlib===0.4.5 dulwich===0.21.7 fastjsonschema===2.21.2 filelock===3.19.1 idna===3.20 importlib-metadata===8.7.1 installer===0.7.0 jaraco-classes===3.4.0 jeepney===0.9.0 keyring===24.3.1 more-itertools===10.8.0 msgpack===1.1.2 packaging===26.3 pexpect===4.9.0 pip===23.0.1 pkginfo===1.13.3 platformdirs===4.4.0 poetry===1.8.2 poetry-core===1.9.0 poetry-plugin-export===1.8.0 ptyprocess===0.7.0 pycparser===2.23 pyproject-hooks===1.3.3 rapidfuzz===3.13.0 requests===2.32.5 requests-toolbelt===1.0.0 secretstorage===3.3.3 setuptools===79.0.1 shellingham===1.5.4 tomli===2.5.0 tomlkit===0.15.3 trove-classifiers===2026.9.21.13 typing-extensions===4.16.0 urllib3===2.6.3 virtualenv===20.39.1 zipp===3.23.1 && /opt/tools/pip/bin/python -m pip --python /opt/venv/bin/python install --no-input --no-deps aiohappyeyeballs===2.4.4 aiohttp===3.11.10 aiosignal===1.3.1 alabaster===0.7.16 annotated-types===0.7.0 anthropic===0.36.2 anyio===4.7.0 async-timeout===5.0.1 attrs===24.2.0 authlib===1.3.1 babel===2.16.0 beautifulsoup4===4.12.3 cachetools===5.5.0 certifi===2024.8.30 cffi===1.17.1 cfgv===3.4.0 charset-normalizer===3.4.0 click===8.1.7 cohere===5.13.3 coverage===7.6.9 cryptography===43.0.3 dataclasses-json===0.6.7 deprecated===1.2.15 dirtyjson===1.0.8 distlib===0.3.9 distro===1.9.0 docstring-parser===0.16 docutils===0.21.2 eval-type-backport===0.2.0 exceptiongroup===1.2.2 fastavro===1.9.7 filelock===3.16.1 frozenlist===1.5.0 fsspec===2024.10.0 google-api-core===2.24.0 google-auth===2.36.0 google-cloud-aiplatform===1.74.0 google-cloud-bigquery===3.27.0 google-cloud-core===2.4.1 google-cloud-resource-manager===1.13.1 google-cloud-storage===2.19.0 google-crc32c===1.6.0 google-resumable-media===2.7.2 googleapis-common-protos===1.66.0 greenlet===3.1.1 grpc-google-iam-v1===0.13.1 grpcio===1.68.1 grpcio-health-checking===1.68.1 grpcio-status===1.68.1 grpcio-tools===1.68.1 h11===0.14.0 h2===4.1.0 hpack===4.0.0 httpcore===1.0.7 httpx===0.27.0 httpx-sse===0.4.0 huggingface-hub===0.26.5 hyperframe===6.0.1 identify===2.6.3 idna===3.10 imagesize===1.4.1 importlib-metadata===8.5.0 iniconfig===2.0.0 jinja2===3.1.4 jiter===0.8.2 joblib===1.4.2 json-repair===0.30.3 jsonpatch===1.33 jsonpath-python===1.0.6 jsonpointer===3.0.0 langchain-core===0.3.23 langchain-text-splitters===0.3.2 langsmith===0.1.147 llama-cloud===0.1.6 llama-index===0.10.68 llama-index-agent-openai===0.2.9 llama-index-cli===0.1.13 llama-index-core===0.10.68.post1 llama-index-embeddings-openai===0.1.11 llama-index-indices-managed-llama-cloud===0.2.7 llama-index-legacy===0.9.48.post4 llama-index-llms-openai===0.1.31 llama-index-multi-modal-llms-openai===0.1.9 llama-index-program-openai===0.1.7 llama-index-question-gen-openai===0.1.3 llama-index-readers-file===0.1.33 llama-index-readers-llama-parse===0.1.6 llama-parse===0.4.9 markupsafe===3.0.2 marshmallow===3.23.1 mistralai===1.2.5 mpmath===1.3.0 multidict===6.1.0 mypy===1.13.0 mypy-extensions===1.0.0 neo4j===5.27.0 nest-asyncio===1.6.0 networkx===3.2.1 nltk===3.9.1 nodeenv===1.9.1 numpy===1.26.4 openai===1.57.1 orjson===3.10.12 packaging===24.2 pandas===2.2.3 parameterized===0.9.0 pillow===11.0.0 pinecone-client===4.1.2 pinecone-plugin-interface===0.0.7 pip===23.0.1 platformdirs===4.3.6 pluggy===1.5.0 portalocker===2.10.1 pre-commit===3.8.0 propcache===0.2.1 proto-plus===1.25.0 protobuf===5.29.1 pyasn1===0.6.1 pyasn1-modules===0.4.1 pycparser===2.22 pydantic===2.10.3 pydantic-core===2.27.1 pygments===2.18.0 pygraphviz===1.11 pypdf===4.3.1 pytest===8.3.4 pytest-asyncio===0.23.8 python-dateutil===2.9.0.post0 pytz===2024.2 pyyaml===6.0.2 qdrant-client===1.12.1 regex===2024.11.6 requests===2.32.3 requests-toolbelt===1.0.0 rsa===4.9 ruff===0.3.7 safetensors===0.4.5 scikit-learn===1.6.0 scipy===1.13.1 sentence-transformers===3.3.1 setuptools===75.6.0 shapely===2.0.6 six===1.17.0 sniffio===1.3.1 snowballstemmer===2.2.0 soupsieve===2.6 sphinx===7.4.7 sphinxcontrib-applehelp===2.0.0 sphinxcontrib-devhelp===2.0.0 sphinxcontrib-htmlhelp===2.1.0 sphinxcontrib-jsmath===1.0.1 sphinxcontrib-qthelp===2.0.0 sphinxcontrib-serializinghtml===2.0.0 sqlalchemy===2.0.36 striprtf===0.0.26 sympy===1.13.1 tenacity===8.5.0 threadpoolctl===3.5.0 tiktoken===0.8.0 tokenizers===0.21.0 tomli===2.2.1 tqdm===4.67.1 transformers===4.47.0 types-requests===2.31.0.6 types-urllib3===1.26.25.14 typing-extensions===4.12.2 typing-inspect===0.9.0 tzdata===2024.2 urllib3===1.26.20 validators===0.34.0 virtualenv===20.28.0 weaviate-client===4.9.6 wrapt===1.17.0 yarl===1.18.3 zipp===3.21.0 && /opt/tools/pip/bin/python -m pip --python /opt/tools/pip/bin/python install --no-input --no-deps pip===25.1.1 setuptools===79.0.1

FROM rea-ci-step-18 AS rea-ci-step-19
RUN printf '%s\n' REPO_ENV_AGENT_STEP:19:ccc94309cd4c110db14ea5718d18eacb75330e5771c59e1e10de715d9b691d8b; test -x /opt/tools/poetry/bin/poetry && /opt/tools/poetry/bin/poetry --version >/dev/null && test -x /opt/venv/bin/python && /opt/venv/bin/python --version >/dev/null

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

FROM rea-ci-auditor AS rea-ci-audit-19
COPY --from=rea-ci-audit-18 /opt/rea-ci-result.json /opt/rea-ci-previous.json
RUN --network=none --mount=type=bind,from=rea-ci-step-19,source=/workspace,target=/workspace /usr/local/bin/python -I -S /opt/rea-ci-audit/probe.py ci-artifacts --step 19 --previous /opt/rea-ci-previous.json --output /opt/rea-ci-result.json

FROM rea-ci-step-19
COPY --from=rea-ci-audit-19 /opt/rea-ci-result.json /opt/env-agent-ci-artifacts.json
CMD ["/opt/venv/bin/python", "--version"]
