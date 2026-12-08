"""Standard-library-only probes, executed by the target environment's Python.

This file is also loaded as a pytest plugin in a child process. It never installs
packages. stdout is one JSON document; child output is captured with bounded tails.
Framework adapters import the target environment's installed runner on demand;
those packages are not required to import the probe or start its base commands.
Repository code executes only inside the caller's disposable container.
PYTEST_DONT_REWRITE: controller instrumentation contains no test assertions.
"""
from __future__ import annotations

import argparse
import ast
import base64
import builtins
import codecs
import copy
import csv
import dis
import doctest
from email.parser import Parser
import fnmatch
import functools
import gc
import gzip
import hashlib
import heapq
import importlib.util
import importlib.machinery
import inspect
import ipaddress
import io
import json
import math
import os
import platform
import posixpath
import re
import selectors
import shlex
import shutil
import signal
import socket
import ssl
import stat
import struct
import subprocess
import sys
import tempfile
import textwrap
import threading
import time
import traceback
import types
import unittest
import weakref
import zlib
from urllib.parse import urlsplit, urljoin, unquote
from collections import Counter, OrderedDict, deque
from contextlib import ExitStack, contextmanager
from itertools import islice
from pathlib import Path, PurePosixPath


def resolver_policy_observation():
    """Observe this process's inherited policy and bounded local file hashes.

    Availability is not resolver consumption or installed-version evidence.
    This function stays stdlib-only and compatible with target Python 3.7.
    """
    import hashlib
    import os
    import re
    import stat
    import sys
    keys = ('PIP_CONSTRAINT', 'PIP_BUILD_CONSTRAINT', 'PIP_REQUIREMENT',
            'UV_CONSTRAINT', 'UV_BUILD_CONSTRAINT')
    values, files, complete = {}, [], True
    for key in keys + ('PIP_NO_BUILD_ISOLATION', 'UV_NO_BUILD_ISOLATION', 'UV_EXCLUDE_NEWER'):
        if key not in os.environ:
            continue
        value = os.environ[key]
        if len(value) > 4096 or '://' in value:
            values[key], complete = '[uninspected policy value]', False
            continue
        values[key] = value
        if key not in keys:
            continue
        for name in value.split():
            if len(files) >= 8:
                complete = False
                break
            item = {'option': key, 'path': os.path.abspath(name), 'status': 'unreadable'}
            files.append(item)
            descriptor = None
            try:
                descriptor = os.open(item['path'], os.O_RDONLY | getattr(os, 'O_NONBLOCK', 0))
                before = os.fstat(descriptor)
                if not stat.S_ISREG(before.st_mode) or before.st_size > 1048576:
                    item['status'], complete = 'nonregular_or_oversize', False
                    continue
                with os.fdopen(descriptor, 'rb') as stream:
                    descriptor = None
                    data = stream.read(1048577)
                    after = os.fstat(stream.fileno())
                if len(data) > 1048576 or (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
                    item['status'], complete = 'changed_or_oversize', False
                    continue
                item.update(status='read', sha256=hashlib.sha256(data).hexdigest(), bytes=len(data),
                            resolved_path=os.path.realpath(item['path']))
            except (OSError, ValueError):
                complete = False
            finally:
                if descriptor is not None:
                    os.close(descriptor)
    overlays = list(dict.fromkeys(match[0] for path in sys.path[:256] if isinstance(path, str)
        for match in [re.search(r'/[^\s]*?/pip-build-env-[^/\s]+|/pip-build-env-[^/\s]+', path)] if match))
    return {'python': sys.executable, 'environment': sys.prefix,
            'base_environment': getattr(sys, 'base_prefix', sys.prefix),
            'build_overlay_paths': overlays[:8],
            'scope': 'reporting_process_only', 'values': values, 'files': files, 'complete': complete,
            'instruction': 'Policy inheritance/file identity only; not proof of resolver consumption or build compatibility.'}


class _PathDistribution:
    """Read installed wheel/egg metadata on pre-3.8 Python without importing it."""
    def __init__(self, path):
        self._path = Path(path)

    @property
    def metadata(self):
        for name in ('METADATA', 'PKG-INFO'):
            path = self._path / name if self._path.is_dir() else self._path
            if path.is_file():
                return Parser().parsestr(_bounded_text(path, INVENTORY_METADATA_FILE_BYTES), headersonly=True)
        return Parser().parsestr('')

    @property
    def version(self):
        return self.metadata.get('Version', '')

    def locate_file(self, name):
        return self._path.parent / name


class _FilesystemMetadata:
    PathDistribution = _PathDistribution

    class PackageNotFoundError(LookupError):
        pass

    @staticmethod
    def distributions(path=None):
        seen = set()
        for entry in sys.path if path is None else path:
            root = Path(entry or '.')
            if not root.is_dir():
                continue
            for pattern in ('*.dist-info', '*.egg-info'):
                for metadata in root.glob(pattern):
                    if metadata not in seen:
                        seen.add(metadata)
                        yield _PathDistribution(metadata)

    @classmethod
    def version(cls, name):
        normalize = lambda value: re.sub(r'[-_.]+', '-', value).lower()
        for dist in cls.distributions():
            if normalize(dist.metadata.get('Name', '')) == normalize(name):
                return dist.version
        raise cls.PackageNotFoundError(name)


try:
    from importlib import metadata as _metadata
except ImportError:
    try:
        import importlib_metadata as _metadata
    except ImportError:
        _metadata = _FilesystemMetadata


def _packages_distributions():
    if hasattr(_metadata, 'packages_distributions'):
        return _metadata.packages_distributions()
    result = {}
    for dist in _metadata.distributions():
        location = getattr(dist, '_path', None)
        if not isinstance(location, Path) or not location.is_dir():
            continue
        for module in _distribution_modules(location):
            result.setdefault(module, []).append(dist.metadata.get('Name', ''))
    return result


def _shell_join(args):
    return ' '.join(shlex.quote(str(arg)) for arg in args)


def test_process_environment(environment=None):
    """Default hash ordering before Python starts, preserving explicit settings.

    Independent collection/execution and replay must not randomize parameter
    positions merely by starting another interpreter. Apply this to the parent
    command as well, so native managers (including tox's own seed selection)
    inherit it. This is not an identity normalization or a coverage waiver.
    """
    env = {'PYTHONHASHSEED': '1', **(os.environ if environment is None else environment)}
    for key in ('REPO_ENV_CRASH_RESUME_SCOPE', 'REPO_ENV_CRASH_COLLECTION', 'REPO_ENV_DIRECT_CRASH_LEDGER'):
        env.pop(key, None)
    return env


def _source_segment(source, node):
    if hasattr(ast, 'get_source_segment'):
        return ast.get_source_segment(source, node)
    end = max(getattr(child, 'lineno', node.lineno) for child in ast.walk(node))
    return '\n'.join(source.splitlines()[node.lineno - 1:end])


def _is_relative_to(path, base):
    try:
        path.relative_to(base)
        return True
    except ValueError:
        return False

OUTPUT_LIMIT = 131072
TEST_REPORT_LIMIT = 5 * 1024 * 1024  # Shared by report serialization, readers, and snapshot export.
INVENTORY_METADATA_BYTES = 8 * 1024 * 1024
INVENTORY_METADATA_TOTAL_BYTES = 64 * 1024 * 1024
INVENTORY_METADATA_MAX_BYTES = 256 * 1024 * 1024
INVENTORY_METADATA_FILE_BYTES = 2 * 1024 * 1024
INVENTORY_ENVIRONMENTS = 128
INVENTORY_DISTRIBUTIONS = 20000
INVENTORY_CHUNK_CHARS = 262144
INVENTORY_TRANSPORT_OVERHEAD = 8 * 1024 * 1024
MAX_FILES = 4000
# Generated tables can be large Python modules in an otherwise small import
# closure. Admit them within the unchanged aggregate 32 MiB scan budget.
MAX_FILE_BYTES = 8 * 1_048_576
MAX_SCAN_BYTES = 32 * 1_048_576
MAX_ENTRIES = 30000
MAX_IMPORT_RECORDS = 50000
MAX_IMPORT_MODULES = 2048
MAX_LOCAL_IMPORT_RESOLUTIONS = 2048
PROGRESS_INTERVAL = 5.0
DEFAULT_TEST_TIMEOUT = 300
SLOW_TEST_TIMEOUT = 1000
TEST_TRANSFER_GRACE = 120
TEST_TRANSFER_MAX_TIMEOUT = 3600
TEST_ACTIVITY_INTERVAL = 5.0
TEST_ACTIVITY_WINDOW = 15.0
TEST_ACTIVITY_MIN_BYTES = 65536
TEST_COMPUTATION_WINDOW = 60.0
TEST_COMPUTATION_MIN_CPU_RATIO = 0.1
TEST_COMPUTATION_MIN_LOCATIONS = 3
TEST_COMPUTATION_MAX_SAMPLES = 32
SKIP_DIRS = {'.git', '.venv', 'venv', 'env', '__pycache__', 'node_modules',
             '.tox', '.nox', '.pixi', 'build', 'dist', '.mypy_cache', '.pytest_cache'}


def _json_text(value):
    # POSIX filenames can contain surrogate-escaped bytes. Keep their JSON
    # escapes while using UTF-8 directly for ordinary multilingual errors.
    return json.dumps(value, ensure_ascii=False).encode('utf-8', 'backslashreplace').decode('utf-8')


def _exception_message(exc):
    try:
        return str(exc)
    except Exception as formatting_error:
        return f'<{type(exc).__name__} message unavailable: {type(formatting_error).__name__}>'


def _exception_children(exc):
    """Read native/backported groups without importing or patching a runner."""
    native = vars(builtins).get('BaseExceptionGroup')
    if native is not None and isinstance(exc, native):
        return native.exceptions.__get__(exc)
    if any(cls.__module__ in {'exceptiongroup', 'exceptiongroup._exceptions'}
           and cls.__name__ == 'BaseExceptionGroup' for cls in type(exc).__mro__):
        children = (_stored_result_fields(exc) or {}).get('_exceptions')
        if type(children) is not tuple or not all(isinstance(item, BaseException) for item in children[:64]):
            raise ValueError('Backported exception group storage unavailable')
        return children
    return ()


def _hypothesis_reproduction(tb):
    """Observe stored seeds/settings only; never generate or override them."""
    from datetime import timedelta
    records, seen, count = [], set(), 0
    while tb is not None and count < 64 and len(records) < 8:
        frame, count = tb.tb_frame, count + 1
        tb = tb.tb_next
        if not str(frame.f_globals.get('__name__', '')).startswith('hypothesis.'):
            continue
        function = frame.f_locals.get('wrapped_test')
        if type(function) is not types.FunctionType or id(function) in seen:
            continue
        seen.add(id(function))
        fields = function.__dict__
        values = {}
        for name, key in [('explicit_seed', '_hypothesis_internal_use_seed'),
                          ('generated_seed', '_hypothesis_internal_use_generated_seed')]:
            value = fields.get(key)
            if type(value) is int and value.bit_length() <= 4096:
                values[name] = value
        forced = frame.f_globals.get('global_force_seed')
        if type(forced) is int and forced.bit_length() <= 4096:
            values['forced_seed'] = forced
        settings = _stored_result_fields(fields.get('_hypothesis_internal_use_settings')) or {}
        for key in ('derandomize', 'max_examples'):
            value = settings.get(key)
            if type(value) in (bool, int):
                values[key] = value
        if 'deadline' in settings:
            deadline = settings['deadline']
            if deadline is None:
                values['deadline_ms'] = None
            elif isinstance(deadline, timedelta):
                values['deadline_ms'] = timedelta.total_seconds(deadline) * 1000
        if values:
            records.append({'framework': 'hypothesis', 'function': function.__qualname__[:500],
                            'stored_values': values})
    return {'source': 'stored_failure_frame_values', 'records': records,
            'complete': tb is None,
            'instruction': 'Observed settings/seeds, not a guaranteed reproducer. Notes may contain '
                'a failing example or reproduce_failure blob. External state and timing can still vary. '
                'Absent values are unknown; no settings, random state or example database were changed.'}


def _argparse_failure_context(trace, text):
    """Read stored stdlib parser inputs; never parse again or change sys.argv.

    The process argv may already have been restored by a mock/context manager.
    Only the args retained in argparse's own traceback frames describe its input.
    Parser state is observed now, not a history of which test registered it.
    """
    records, seen, scanned = [], set(), 0
    while trace is not None and scanned < 128:
        frame, trace, scanned = trace.tb_frame, trace.tb_next, scanned + 1
        if (frame.f_globals.get('__name__') != 'argparse'
                or frame.f_code.co_name not in {'parse_known_args', '_parse_known_args2'}):
            continue
        parser, args = frame.f_locals.get('self'), frame.f_locals.get('args')
        if (not isinstance(parser, argparse.ArgumentParser) or id(parser) in seen
                or type(args) not in (list, tuple)):
            continue
        seen.add(id(parser))
        if len(records) >= 4:
            records[-1]['complete'] = False
            break
        fields = _stored_result_fields(parser) or {}
        record = {'source': 'stored_argparse_frame', 'function': frame.f_code.co_name,
                  'arguments': [], 'subcommands': [], 'complete': True,
                  'state_scope': 'parser_at_exception_observation; registration_origin_unknown'}

        def strings(values):
            if type(values) not in (list, tuple):
                record['complete'] = False
                return []
            record['complete'] = record['complete'] and len(values) <= 64
            result = []
            for value in values[:64]:
                if type(value) is not str:
                    record['complete'] = False
                    continue
                shown = text(value, 128)
                record['complete'] = record['complete'] and shown == value
                result.append(shown)
            return result

        record['arguments'] = strings(args)
        prog = fields.get('prog')
        if type(prog) is str:
            record['prog'] = text(prog, 512)
            record['complete'] = record['complete'] and record['prog'] == prog
        actions = fields.get('_actions')
        if type(actions) in (list, tuple):
            record['complete'] = record['complete'] and len(actions) <= 128
            for action in actions[:128]:
                if type(action) is not argparse._SubParsersAction:
                    continue
                choices = (_stored_result_fields(action) or {}).get('choices')
                if type(choices) is not dict:
                    record['complete'] = False
                    continue
                record['complete'] = record['complete'] and len(choices) <= 64
                names = []
                for name in choices:
                    if len(names) >= 64:
                        break
                    names.append(name)
                record['subcommands'].extend(strings(names))
        else:
            record['complete'] = False
        records.append(record)
    if trace is not None:
        for record in records:
            record['complete'] = False
    return records


def _exception_evidence(exc, tb=None):
    """Bounded exception graph independent of the target traceback formatter.

    Python 3.7+ stdlib only: preserve groups, causes, suppressed contexts and
    notes, with explicit references for cycles and shared children. Do not dump
    arbitrary frame locals or evaluate exception properties.
    """
    if not isinstance(exc, BaseException):
        return None
    result = {'schema_version': 1, 'source': 'observed_exception_object',
              'python': sys.executable, 'root': '0', 'nodes': [], 'complete': True,
              'completeness_scope': 'structured_exception_summary',
              'limitations': [], 'limits': {'nodes': 64, 'depth': 16, 'frames_per_node': 32,
                                           'text_characters': 65536, 'argument_context_characters': 8192}}
    seen, remaining = {}, [65536]
    argument_remaining = [8192]

    def limited(reason):
        result['complete'] = False
        if reason not in result['limitations']:
            result['limitations'].append(reason)

    def text(value, maximum):
        size = min(maximum, remaining[0])
        if len(value) > size:
            limited('exception_text_truncated')
        remaining[0] -= min(size, len(value))
        return value[:size]

    def argument_text(value, maximum):
        # Supplemental parser state must not consume the exception/cause text
        # budget or turn an otherwise complete graph into a truncated failure.
        size = min(maximum, argument_remaining[0])
        argument_remaining[0] -= min(size, len(value))
        return value[:size]

    def visit(value, depth, trace=None):
        if id(value) in seen:
            return seen[id(value)]
        if depth > 16 or len(seen) >= 64:
            limited('exception_structure_truncated')
            return None
        identifier = str(len(seen))
        seen[id(value)] = identifier
        node = {'id': identifier, 'type': type(value).__module__ + '.' + type(value).__qualname__,
                'message': text(_exception_message(value), 8000), 'children': []}
        result['nodes'].append(node)
        trace = trace if trace is not None else BaseException.__traceback__.__get__(value)
        frames, cursor, scanned = deque(maxlen=32), trace, 0
        while cursor is not None and scanned < 128:
            frames.append(cursor)
            cursor, scanned = cursor.tb_next, scanned + 1
        if scanned > 32 or cursor is not None:
            limited('exception_frames_truncated')
        node['traceback_tail_observed'] = cursor is None
        node['frames'] = [{'file': text(frame.tb_frame.f_code.co_filename, 2000),
                           'line': frame.tb_lineno,
                           'function': text(frame.tb_frame.f_code.co_name, 500)} for frame in frames]
        if frames and cursor is None and type(value) in (ValueError, TypeError):
            frame = frames[-1].tb_frame
            code = frame.f_code
            if code.co_flags & inspect.CO_VARKEYWORDS and {'site-packages', 'dist-packages'} & set(Path(code.co_filename).parts):
                index = code.co_argcount + code.co_kwonlyargcount + bool(code.co_flags & inspect.CO_VARARGS)
                parameter = code.co_varnames[index]
                mapping = frame.f_locals.get(parameter)
                if type(mapping) is dict and mapping:
                    # Store only bounded identifier keys, never argument values or their repr.
                    keys = [k for k in islice(mapping, 16) if type(k) is str and len(k) <= 128 and k.isidentifier()]
                    node['variadic_keywords_at_raise'] = {'parameter': parameter, 'keys': keys,
                                                          'complete': len(keys) == len(mapping)}
        argument_parsing = _argparse_failure_context(trace, argument_text)
        if argument_parsing:
            node['argument_parsing'] = argument_parsing
        fields = _stored_result_fields(value) or {}
        notes = fields.get('__notes__', ())
        if type(notes) in (list, tuple):
            if len(notes) > 16:
                limited('exception_notes_truncated')
            node['notes'] = [text(note, 8000) for note in notes[:16] if type(note) is str]
            if any(type(note) is not str for note in notes[:16]):
                limited('non_string_exception_notes')
        children = _exception_children(value)
        if children:
            node['group_size'] = len(children)
            if len(children) > 64:
                limited('exception_structure_truncated')
            for child in children[:64]:
                node['children'].append(visit(child, depth + 1))
        node['suppress_context'] = bool(BaseException.__suppress_context__.__get__(value))
        for relation, descriptor in [('cause', BaseException.__cause__), ('context', BaseException.__context__)]:
            related = descriptor.__get__(value)
            if related is not None:
                node[relation] = visit(related, depth + 1)
        return identifier

    try:
        visit(exc, 0, tb)
        result['reproduction'] = _hypothesis_reproduction(tb or BaseException.__traceback__.__get__(exc))
    except BaseException as error:
        limited('exception_observation_error:' + type(error).__name__)
    return result


def _dns_name(packet, offset):
    """Decode a bounded DNS name, including compression, without following cycles."""
    labels, seen, end = [], set(), None
    for _ in range(128):
        if offset in seen or offset >= len(packet):
            raise ValueError('Invalid DNS name')
        seen.add(offset)
        size = packet[offset]
        if size & 0xc0 == 0xc0:
            if offset + 1 >= len(packet):
                raise ValueError('Truncated DNS pointer')
            end = end or offset + 2
            offset = ((size & 63) << 8) | packet[offset + 1]
            continue
        if size & 0xc0 or offset + 1 + size > len(packet):
            raise ValueError('Invalid DNS label')
        offset += 1
        if not size:
            return '.'.join(labels), end or offset
        labels.append(packet[offset:offset + size].decode('ascii'))
        offset += size
    raise ValueError('DNS name limit exceeded')


def _dns_query(server, hostname, kind, timeout, port=53):
    """One bounded UDP query to the container's configured resolver; no fallback."""
    qtype = {'A': 1, 'AAAA': 28, 'MX': 15}[kind]
    identifier = int.from_bytes(os.urandom(2), 'big')
    question = b''.join(bytes([len(label)]) + label.encode('ascii') for label in hostname.split('.'))
    packet = struct.pack('!6H', identifier, 0x100, 1, 0, 0, 0) + question + b'\0' + struct.pack('!HH', qtype, 1)
    family = socket.AF_INET6 if ipaddress.ip_address(server).version == 6 else socket.AF_INET
    with socket.socket(family, socket.SOCK_DGRAM) as sock:
        sock.settimeout(timeout)
        sock.connect((server, port))
        sock.send(packet)
        response = sock.recv(4096)
    rid, flags, questions, answers, _, _ = struct.unpack('!6H', response[:12])
    if rid != identifier or not flags & 0x8000 or questions != 1 or answers > 128:
        raise ValueError('Unexpected DNS response')
    name, offset = _dns_name(response, 12)
    if name.lower() != hostname.lower() or response[offset:offset + 4] != struct.pack('!HH', qtype, 1):
        raise ValueError('DNS question mismatch')
    offset += 4
    if flags & 0x200:
        return {'status': 'truncated', 'answers': []}
    rcode = flags & 15
    if rcode:
        return {'status': {3: 'nxdomain', 2: 'servfail', 5: 'refused'}.get(rcode, 'rcode_' + str(rcode)), 'answers': []}
    values = []
    for _ in range(answers):
        _, offset = _dns_name(response, offset)
        rtype, rclass, _, length = struct.unpack('!HHIH', response[offset:offset + 10])
        offset += 10
        if offset + length > len(response):
            raise ValueError('Truncated DNS answer')
        if rclass == 1 and rtype == qtype:
            if kind in ('A', 'AAAA') and length == (4 if kind == 'A' else 16):
                address = ipaddress.ip_address(response[offset:offset + length])
                # Recognize translated as well as mapped IPv6 Fake-IP ranges.
                embedded = (ipaddress.IPv4Address(int(address) & 0xffffffff)
                            if address.version == 6 and address in ipaddress.ip_network('::ffff:0:0:0/96') else address)
                if address.version == 6 and address.ipv4_mapped:
                    embedded = address.ipv4_mapped
                values.append({'address': str(address), 'is_global': address.is_global,
                    'synthetic_range': embedded.version == 4 and embedded in ipaddress.ip_network('198.18.0.0/15')})
            elif kind == 'MX' and length >= 3:
                exchange, _ = _dns_name(response, offset + 2)
                values.append({'preference': struct.unpack('!H', response[offset:offset + 2])[0], 'exchange': exchange})
        offset += length
    return {'status': 'answer' if values else 'no_answer', 'answers': values[:8]}


def https_route_control(host, budget):
    """Make independent, certificate-verified HEAD requests without following redirects."""
    from urllib.error import HTTPError
    from urllib.request import build_opener, HTTPRedirectHandler, Request

    class NoRedirect(HTTPRedirectHandler):
        def redirect_request(self, *args):
            return None

    if os.environ.get('REPO_ENV_AGENT_NETWORK_POLICY') != 'bridge':
        return {'status': 'disabled_by_network_policy', 'attempts': []}
    if not re.fullmatch(r'[A-Za-z0-9.-]+', host) or not 0 < budget <= 10:
        raise ValueError('Invalid HTTPS control')
    attempts = []
    deadline = time.monotonic() + budget
    for _ in range(3):
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            break
        try:
            with build_opener(NoRedirect()).open(Request('https://' + host + '/', method='HEAD'),
                                                  timeout=min(3, remaining)) as response:
                attempts.append({'http_status': response.status})
        except HTTPError as exc:
            # An HTTP status from inside the verified HTTPS connection proves TLS completed.
            with exc:
                attempts.append({'http_status': exc.code})
        except OSError as exc:
            reason = getattr(exc, 'reason', exc)
            attempts.append({'error': type(reason).__name__,
                             **({'ssl_reason': reason.reason} if getattr(reason, 'reason', None)
                                and isinstance(reason, ssl.SSLError) else {})})
            break
    return {'status': 'verified' if len(attempts) == 3 and all('http_status' in a for a in attempts)
            else 'unverified', 'hostname': host, 'attempts': attempts}


def runtime_dns_diagnostics(result, *, budget=6.0, resolv_path='/etc/resolv.conf', hostnames=None,
                            query_attempts=1, address_only=False):
    """Diagnose failed network-dependent tests in their actual container.

    Queries contain only observed hostname literals and a reserved .invalid
    negative control. This observes DNS semantics, not application causality.
    No imports, resolver overrides, or modifications to test outcomes. Preflight
    may retry transient queries, retaining completed queries in the same probe.
    """
    traces = '\n'.join((str(f.get('traceback', '')) + '\n' +
                        str(f.get('timeout_context', {}).get('stack_head', '')))[:16000] for f in
                       (result.get('failures', []) + result.get('timeouts', []))[:8])
    # Process output may hold an unstructured network exception, but arbitrary
    # footer/documentation URLs must not displace the failing request host.
    output = str(result.get('stderr', ''))[-4000:] + '\n' + str(result.get('stdout', ''))[-4000:]
    traces += '\n' + '\n'.join(line for line in output.splitlines() if re.search(
        r'\b(?:NameResolutionError|gaierror|ConnectionError|ConnectTimeout|ReadTimeout|ProxyError|unexpected EOF)\b', line))
    endpoint_hosts = []
    endpoint_sources = []
    for index, failure in enumerate(result.get('failures', [])[:8]):
        observed = failure.get('http_evidence', {})
        if (observed.get('scope') != 'same_test_process_passive' or any(
                observed.get(key) != failure.get(key) for key in ('nodeid', 'phase', 'python'))):
            continue
        responses = list(reversed(observed.get('responses', [])[-32:]))
        responses.sort(key=lambda item: item.get('status', 0) < 400)
        for response in (list(reversed(observed.get('pending_requests', [])[-16:])) +
                         list(reversed(observed.get('incomplete_requests', [])[-16:])) +
                         observed.get('failure_requests', {}).get('requests', [])[:16] + responses):
            for url in response.get('request_urls', [])[:16]:
                try:
                    parsed = urlsplit(url)
                    host = parsed.hostname
                    if parsed.scheme not in {'http', 'https'} or not host:
                        continue
                except (ValueError, TypeError):
                    continue
                endpoint_hosts.append(host)
                endpoint_sources.append({'hostname': host.lower().rstrip('.'), 'failure_index': index,
                                         'nodeid': failure.get('nodeid'), 'response_id': response.get('id')})
    names = re.findall(r'(?:https?://|[\w.+-]+@)([A-Za-z0-9][A-Za-z0-9.-]*\.[A-Za-z][A-Za-z0-9-]*)', traces)
    names += re.findall(r"\bhost(?:name)?=['\"]([A-Za-z0-9][A-Za-z0-9.-]+)['\"]", traces)
    names = list(dict.fromkeys(endpoint_hosts[:1] + names + endpoint_hosts[1:]))
    network_error = re.search(r'\b(?:DNS|NXDOMAIN|gaierror|NameResolutionError|check_deliverability|'
                              r'ConnectionError|ConnectTimeout|ReadTimeout|No internet connection)\b', traces)
    # Per-test timeout stacks need not contain an exception message or a URL.
    network_error = network_error or re.search(r'(?:http/client|urllib3/connectionpool|requests/(?:sessions|adapters))\.py', traces)
    if not names and not network_error and hostnames is None:
        return None
    target_source = 'same_test_process_http_then_failure_text' if endpoint_hosts else 'failure_text'
    if hostnames is not None:
        names, target_source = hostnames, 'controller_preflight'
    elif not names:
        try:
            names = json.loads(os.environ.get('REPO_ENV_AGENT_NETWORK_HOSTS', '[]'))
        except ValueError:
            names = []
        target_source = 'repository_url_literals'
    if not isinstance(names, list):
        names = []
    names = [name.lower().rstrip('.') for name in names if isinstance(name, str)
             and len(name) <= 253 and '.' in name and all(
                 re.fullmatch(r'[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?', label)
                 for label in name.rstrip('.').split('.'))]
    names = list(dict.fromkeys(names))[:3]
    policy = os.environ.get('REPO_ENV_AGENT_NETWORK_POLICY', 'unknown')
    data = {'scope': 'same_test_container_after_execution', 'network_policy': policy,
            'causality': 'unconfirmed', 'target_source': target_source, 'hostnames': names,
            'queries': [], 'findings': [], 'status': 'observed'}
    data['endpoint_sources'] = [s for s in endpoint_sources if s['hostname'] in names]
    if type(query_attempts) is not int or not 1 <= query_attempts <= 3:
        raise ValueError('DNS query attempts must be between 1 and 3')
    if policy == 'none':
        return {**data, 'status': 'disabled_by_network_policy'}
    started = time.monotonic()
    servers = []
    try:
        text = _bounded_text(Path(resolv_path), 8192)
        for server in re.findall(r'(?m)^\s*nameserver\s+(\S+)', text):
            try:
                servers.append(str(ipaddress.ip_address(server)))
            except ValueError:
                continue
        data['nameservers'] = list(dict.fromkeys(servers))[:3]
        control = 'rea-' + os.urandom(8).hex() + '.invalid'
        # Retry only transient queries. Successful controls/answers retain the
        # same resolver, nonce and probe identity across all retry waves.
        kinds = ('A', 'AAAA') if hostnames is not None else ('A', 'AAAA', 'MX')
        targets = names if address_only else [control, *names]
        pending = [{'hostname': hostname, 'type': kind, 'server': server,
                    'negative_control': hostname == control, 'status': 'not_attempted', 'answers': []}
                   for kind in kinds for hostname in targets for server in data['nameservers']]
        data['queries'] = pending[:]
        for attempt in range(1, query_attempts + 1):
            retry = []
            for item in pending:
                remaining = budget - (time.monotonic() - started)
                if remaining <= 0:
                    data['status'] = 'budget_exhausted'
                    return data
                timeout = min(0.75 * 2 ** (attempt - 1), remaining)
                try:
                    answer = _dns_query(item['server'], item['hostname'], item['type'], timeout)
                except socket.timeout:
                    answer = {'status': 'timeout', 'answers': []}
                except Exception as exc:
                    answer = {'status': 'unavailable', 'error': type(exc).__name__, 'answers': []}
                item.pop('error', None)
                item.update(answer)
                item.setdefault('attempts', []).append({'attempt': attempt, 'timeout_seconds': timeout, **answer})
                if answer['status'] in {'timeout', 'servfail'} or (
                        answer['status'] == 'unavailable' and answer.get('error') in {'OSError', 'ConnectionRefusedError'}):
                    retry.append(item)
                if item['negative_control'] and item['status'] == 'answer':
                    if 'reserved_domain_resolved' not in data['findings']:
                        data['findings'].append('reserved_domain_resolved')
                if any(a.get('synthetic_range') for a in item['answers']):
                    if 'synthetic_address' not in data['findings']:
                        data['findings'].append('synthetic_address')
                if hostnames is not None and not address_only and data['findings']:
                    return data  # A semantic failure cannot be repaired by retrying DNS.
            pending = retry
            if not pending:
                break
        if not servers:
            data['status'] = 'no_nameservers'
    except Exception as exc:
        data.update(status='unavailable', error=type(exc).__name__)
    finally:
        data['duration_seconds'] = round(time.monotonic() - started, 3)
    return data


def repair_dependency_evidence():
    """Observe requested versions in this failing interpreter, never a parent inventory."""
    try:
        owners = json.loads(os.environ.get('REPO_ENV_REPAIR_PACKAGES', '{}'))
        names, future = owners.get(sys.prefix, []), owners.get('*', [])
        if not isinstance(names, list) or not isinstance(future, list):
            return []
        names = list(dict.fromkeys(name for name in future + names if isinstance(name, str)))
        result = []
        for name in names[:64]:
            if not isinstance(name, str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,127}', name):
                continue
            try:
                version = _metadata.version(name)
            except Exception:
                continue
            result.append({'name': name, 'version': str(version), 'python': sys.executable,
                'environment': sys.prefix, 'source': 'requested_repair_metadata_in_failing_interpreter',
                'relation': 'requested_repair_constraint', 'causality': 'unconfirmed'})
        return result
    except (AttributeError, TypeError, ValueError):
        return []


def progress(stage, **details):
    """stderr carries progress; stdout remains a single final JSON document."""
    print('[auto-env-progress] ' + json.dumps({'stage': stage, **details}, ensure_ascii=False),
          file=sys.stderr, flush=True)


class _NativeOutputProgress:
    """Forward bounded native output without changing the final stdout protocol."""

    def __init__(self, mode):
        self.mode = mode
        self.started = time.monotonic()
        self.last_output_at = None
        self.output_bytes = 0
        self.latest = {}
        self.decoders = {name: codecs.getincrementaldecoder('utf-8')('replace')
                         for name in ('stdout', 'stderr')}
        self.pending = {name: '' for name in self.decoders}
        self.excerpt_truncated = {name: False for name in self.decoders}
        self.next_emit = {name: 0.0 for name in self.decoders}
        self.remaining_bytes = OUTPUT_LIMIT
        self.remaining_events = 128
        self.forwarding_truncated = False

    def __call__(self, name, data):
        self.last_output_at = time.monotonic()
        self.output_bytes += len(data)
        self._append(name, self.decoders[name].decode(data))
        if self.last_output_at >= self.next_emit[name]:
            self.flush(name)
            self.next_emit[name] = self.last_output_at + 0.5

    def _append(self, name, text):
        if not text:
            return
        self.latest = {'stream': name, 'text': (self.latest.get('text', '') + text)[-512:]
                       if self.latest.get('stream') == name else text[-512:]}
        combined = self.pending[name] + text
        self.excerpt_truncated[name] |= len(combined) > 2048
        self.pending[name] = combined[-2048:]

    def flush(self, name=None):
        for stream in (name,) if name else self.pending:
            text = self.pending[stream]
            if not text:
                continue
            details = {'requested_mode': self.mode, 'stream': stream, 'text': text,
                       'output_excerpt_truncated': self.excerpt_truncated[stream]}
            size = len(_json_text({'stage': 'native_output', **details}).encode('utf-8'))
            if self.remaining_events and size <= self.remaining_bytes:
                progress('native_output', **details)
                self.remaining_bytes -= size
                self.remaining_events -= 1
            else:
                self.forwarding_truncated = True
            self.pending[stream] = ''
            self.excerpt_truncated[stream] = False

    def finish(self):
        for name, decoder in self.decoders.items():
            self._append(name, decoder.decode(b'', final=True))
        self.flush()

    def summary(self):
        now = time.monotonic()
        return {'native_output_bytes': self.output_bytes,
                'output_idle_seconds': round(now - (self.last_output_at or self.started), 1),
                'latest_output': self.latest or None,
                'output_forwarding_truncated': self.forwarding_truncated}


def _diagnostic_excerpt(text, limit):
    """Retain causal lines before bounding captured output, including its middle."""
    if len(text) <= limit:
        return text
    marker = '\n[diagnostic output truncated]\n'
    budget = max(0, limit - len(marker) * 2)
    context, remaining = [], budget // 2
    pattern = r'(?im)^.*(?:Error|Exception|Warning:|Failed|Missing libraries|unexpected EOF|HTTP [45]\d\d|lib[\w.-]+\.so).*$'
    for match in re.finditer(pattern, text):
        line = text[max(0, match.start() - 160):match.end() + 320]
        context.append(line[:remaining])
        remaining -= min(len(line) + 1, remaining)
        if remaining <= 0:
            break
    middle = '\n'.join(context)[:budget // 2]
    edge = max(0, (budget - len(middle)) // 2)
    return text[:edge] + marker + middle + marker + text[-edge:] if edge else middle[:limit]


def _cgroup_resources(proc_root):
    limits = {}
    try:
        membership = {}
        for line in (proc_root / 'self/cgroup').read_text().splitlines():
            _, controllers, path = line.split(':', 2)
            for key in controllers.split(','):
                membership[key] = path
        for line in (proc_root / 'self/mountinfo').read_text().splitlines():
            mount, fs = line.split(' - ', 1)
            kind, _, flags = fs.split()[:3]
            if kind not in ('cgroup2', 'cgroup'):
                continue
            root, point = [Path(part.replace(r'\040', ' ')) for part in mount.split()[3:5]]
            for controller, names in (
                    ('pids', ('pids.current', 'pids.max', 'pids.peak', 'pids.events')),
                    ('memory', ('memory.current', 'memory.max', 'memory.peak', 'memory.events',
                                'memory.usage_in_bytes', 'memory.limit_in_bytes', 'memory.failcnt'))):
                if kind == 'cgroup' and controller not in flags.split(','):
                    continue
                path = membership.get('' if kind == 'cgroup2' else controller)
                if path is None or '..' in Path(path).parts:
                    continue
                # A cgroup namespace can present the mounted subtree as /.
                try:
                    directory = point / Path(path).relative_to(root)
                except ValueError:
                    directory = point / path.lstrip('/')
                for name in names:
                    try:
                        value = (directory / name).read_text().strip()
                        if name.endswith('.events'):
                            limits[name] = {k: int(v) for k, v in (s.split() for s in value.splitlines())}
                        else:
                            limits[name] = int(value) if value != 'max' else value
                    except (OSError, ValueError):
                        continue
    except (OSError, ValueError):
        pass
    return limits


def _resource_snapshot(proc_root=Path('/proc')):
    """Read local task counts without launching a subprocess under PID pressure."""
    limits = _cgroup_resources(proc_root)
    tasks = {}
    try:
        entries = list(proc_root.iterdir())
    except OSError:
        return {'available': False, 'cgroup': limits}, tasks
    for entry in entries:
        if not entry.name.isdigit():
            continue
        try:
            raw = (entry / 'stat').read_text(errors='replace')
            name, fields = raw[raw.index('(') + 1:].rsplit(')', 1)
            fields = fields.split()
            pid = int(entry.name)
            tasks[pid] = dict(pid=pid, name=name[:64], state=fields[0], parent=int(fields[1]),
                              group=int(fields[2]), threads=int(fields[17]), birth=int(fields[19]))
        except (OSError, ValueError, IndexError):
            continue
    counts = {}
    for item in tasks.values():
        group = counts.setdefault(item['name'], dict(processes=0, threads=0, zombies=0))
        group['processes'] += 1
        group['threads'] += item['threads']
        group['zombies'] += int(item['state'] == 'Z')
    by_threads = sorted(tasks.values(), key=lambda p: (-p['threads'], p['pid']))
    return {'available': bool(tasks), 'cgroup': limits, 'process_count': len(tasks),
            'thread_count': sum(p['threads'] for p in tasks.values()),
            'zombies': sum(g['zombies'] for g in counts.values()),
            'by_name': dict(sorted(counts.items(), key=lambda g: -g[1]['threads'])[:24]),
            'largest_processes': by_threads[:12]}, tasks


def _invocation_tasks(tasks, pid, invocation_id=None):
    owned = {p for p, row in tasks.items() if p == pid or row['group'] == pid}
    # Drivers may start their own session and become orphans before timeout.
    # Match the controller-generated invocation ID, without retaining the environment.
    if invocation_id:
        token = b'REPO_ENV_INVOCATION_ID=' + invocation_id.encode()
        for p, row in tasks.items():
            if row['parent'] == 1 and p not in owned:
                try:
                    with open('/proc/%s/environ' % p, 'rb') as stream:
                        if token in stream.read(1024 * 1024).split(b'\0'):
                            owned.add(p)
                except OSError:
                    continue
    while True:
        children = {p for p, row in tasks.items() if row['parent'] in owned}
        if children <= owned:
            return {p: tasks[p]['birth'] for p in owned}
        owned.update(children)


def command(argv: list[str], *, cwd: str | None = None,
            timeout: float = 300, env: dict[str, str] | None = None,
            on_progress=None, watchdog=None, output_limit: int = OUTPUT_LIMIT,
            on_output=None, on_timeout=None, phase_budget=None) -> dict:
    """Capture output without unbounded memory, killing the process group on timeout."""
    start = time.monotonic()
    buffers = {'stdout': bytearray(), 'stderr': bytearray()}
    truncated = {'stdout': False, 'stderr': False}
    try:
        proc = subprocess.Popen(argv, cwd=cwd, env=env, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, start_new_session=True)
    except OSError as exc:
        return {'returncode': None, 'timed_out': False, 'stdout': '',
                'stderr': str(exc), 'infrastructure_error': type(exc).__name__}

    timed_out = False
    deadline_failure = None
    phase_expired = None
    resources = {}
    owned = {}
    next_progress = PROGRESS_INTERVAL
    next_watchdog = 0.2
    exited_at = killed_at = None
    drain_truncated = False
    selector = selectors.DefaultSelector()
    for key in buffers:
        selector.register(getattr(proc, key), selectors.EVENT_READ, key)

    def terminate():
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except (ProcessLookupError, PermissionError, AttributeError):
            if proc.poll() is None:
                proc.kill()

    try:
        while selector.get_map() or proc.poll() is None:
            for key, _ in selector.select(timeout=0.05):
                # Read available bytes immediately: buffered read(8192) can
                # withhold a short traceback until every inheriting writer exits.
                data = os.read(key.fileobj.fileno(), 65536)
                if not data:
                    selector.unregister(key.fileobj)
                    continue
                if on_output is not None:
                    on_output(key.data, data)
                buffer = buffers[key.data]
                buffer.extend(data)
                if len(buffer) > output_limit:
                    truncated[key.data] = True
                    del buffer[:-output_limit]
            now = time.monotonic()
            elapsed = now - start
            if proc.poll() is not None and exited_at is None:
                exited_at = now
            if exited_at is None and killed_at is None:
                if elapsed >= next_watchdog and elapsed < timeout:
                    phase_expired = phase_budget.poll() if phase_budget else None
                    deadline_failure = watchdog() if watchdog and not phase_expired else None
                    next_watchdog = elapsed + 0.2
                if elapsed >= timeout or deadline_failure or phase_expired:
                    timed_out = True
                    if deadline_failure:
                        resources['before_cleanup'], tasks = _resource_snapshot()
                        owned = _invocation_tasks(tasks, proc.pid, (env or {}).get('REPO_ENV_INVOCATION_ID'))
                    if on_timeout is not None:
                        try:
                            on_timeout()
                        except Exception:
                            pass  # Advisory evidence cannot prevent termination.
                    terminate()
                    killed_at = time.monotonic()
                elif on_progress and elapsed >= next_progress:
                    on_progress(round(elapsed, 1))
                    next_progress = elapsed + PROGRESS_INTERVAL
            drain_started = killed_at if killed_at is not None else exited_at
            if drain_started is not None and time.monotonic() - drain_started >= 1:
                if not selector.get_map():
                    break
                terminate()
                if killed_at is None and proc.returncode:
                    # A failed wrapper can leave descendants holding its
                    # pipes. After killing the group, give the remaining
                    # bytes and EOF one bounded chance to arrive.
                    killed_at = time.monotonic()
                    continue
                drain_truncated = True
                break
    finally:
        selector.close()
        for key in buffers:
            getattr(proc, key).close()
        if proc.poll() is None:
            terminate()
        try:
            proc.wait(timeout=1)
        except subprocess.TimeoutExpired:
            drain_truncated = True
    if env and env.get('REPO_ENV_STARTUP_REPORTS'):
        _record_process_exit(Path(env['REPO_ENV_STARTUP_REPORTS']), proc.pid, os.getpid(), proc.returncode,
                             scope='invocation')
    if resources:
        # Allow init to reap adopted children. Never signal a PID by name.
        until = min(time.monotonic() + 1, start + timeout)
        while True:
            resources['after_cleanup'], tasks = _resource_snapshot()
            survivors = [row for p, row in tasks.items() if owned.get(p) == row['birth']]
            cgroup = resources['after_cleanup']['cgroup']
            saturated = isinstance(cgroup.get('pids.max'), int) and cgroup.get('pids.current', 0) >= cgroup['pids.max']
            if (not survivors and not saturated) or time.monotonic() >= until:
                break
            time.sleep(.05)
        resources.update(survivors=survivors[:24], survivor_count=len(survivors))
    return {'returncode': proc.returncode, 'timed_out': timed_out,
            **({'timeout_context': {'resources': resources}} if resources else {}),
            **({'invocation_pid': proc.pid} if env and env.get('REPO_ENV_INVOCATION_ID') else {}),
            **({'timeout_scope': 'test' if deadline_failure else
                'preparation' if phase_expired == 'native_setup' else 'suite'} if timed_out else {}),
            **({'timeout_reason': 'per_test', 'per_test_timed_out': True,
                'timeout_test': deadline_failure['active_test'],
                'timeout_session_key': deadline_failure.get('resume_key'),
                'timeout_python': deadline_failure.get('python_executable'),
                'timeout_environment': deadline_failure.get('python_prefix'),
                'timeout_session': copy.deepcopy(deadline_failure.get('native_session')),
                'test_timeout_seconds': deadline_failure['test_timeout_seconds'],
                'timeout_stack_path': deadline_failure.get('stack_path'),
                'timeout_stack_offset': deadline_failure.get('stack_offset', 0),
                'timeout_http_path': deadline_failure.get('http_snapshot_path'),
                'timeout_decision': copy.deepcopy(deadline_failure.get('timeout_decision', {})),
                'timeout_owner': {key: deadline_failure.get(key) for key in (
                    'active_test', 'active_test_started_at', 'active_test_phase', 'test_pid', 'resume_key')},
                'timeout_snapshot': deadline_failure['_aggregate_snapshot']}
               if deadline_failure else {'timeout_reason': 'phase', 'timeout_phase': phase_expired}
               if phase_expired else {'timeout_reason': 'total'} if timed_out else {}),
            **({'native_time_budget': phase_budget.snapshot()} if phase_budget else {}),
            'stdout': bytes(buffers['stdout']).decode('utf-8', 'replace'),
            'stderr': bytes(buffers['stderr']).decode('utf-8', 'replace'),
            'output_truncated': any(truncated.values()) or drain_truncated,
            'stdout_truncated': truncated['stdout'] or drain_truncated,
            'stderr_truncated': truncated['stderr'] or drain_truncated,
            'drain_truncated': drain_truncated,
            'duration_seconds': round(time.monotonic() - start, 3)}


class _ObservationLimitError(ValueError):
    def __init__(self, path, limit, observed):
        self.details = {'path': str(path), 'limit_bytes': limit,
                        'observed_bytes': observed, 'observed_bytes_at_least': True}
        super().__init__('observation file exceeds byte limit '
                         '(limit=' + str(limit) + ', observed_at_least=' + str(observed) + ')')


def _bounded_text(path, limit):
    """Read data only; oversized or non-file sources are explicitly unavailable."""
    if not path.is_file() or path.is_symlink():
        raise ValueError('not a regular observation file')
    with path.open('rb') as stream:
        data = stream.read(limit + 1)
    if len(data) > limit:
        raise _ObservationLimitError(path, limit, len(data))
    return data.decode('utf-8', 'replace')


def _distribution_modules(metadata):
    """Find import roots from this installation's declared modules or file manifest."""
    try:
        declared = _bounded_text(metadata / 'top_level.txt', 4096).splitlines()
        modules = [name for name in declared if name.isidentifier()]
        if modules:
            return modules
    except (OSError, ValueError):
        pass
    record = metadata / 'RECORD'
    try:
        info = record.lstat()
        if stat.S_ISREG(info.st_mode) and info.st_size <= 4_000_000:
            return list(_record_modules(record, (info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns)))
    except (OSError, ValueError, csv.Error):
        pass
    return []


@functools.lru_cache(maxsize=512)
def _record_modules(record, file_identity):
    """Reuse a parsed manifest across failures until the on-disk file changes."""
    modules = set()
    suffixes = sorted(importlib.machinery.all_suffixes(), key=len, reverse=True)
    for row in csv.reader(io.StringIO(_bounded_text(record, 4_000_000))):
        if not row:
            continue
        path = PurePosixPath(row[0])
        if path.is_absolute() or '..' in path.parts or '__pycache__' in path.parts:
            continue
        suffix = next((s for s in suffixes if path.name.endswith(s)), None)
        if not suffix:
            continue
        root = path.parts[0] if len(path.parts) > 1 else path.name[:-len(suffix)]
        if root.isidentifier():
            modules.add(root)
    return tuple(sorted(modules))


def local_archive_installation_receipt(metadata, *, capture=None, interpreter=None,
                                       store='/opt/env-agent-local-archives'):
    """Bind a successful native install to bytes observed before AND after it.

    The sidecar never edits installer metadata. Readers authenticate it against
    the current METADATA, RECORD and direct_url files; stale installs cannot
    borrow another environment's receipt. This function is also embedded in
    native preparation launchers, including Python 3.7 launchers.
    """
    import hashlib
    import json
    import os
    from pathlib import Path
    import re
    import stat
    import uuid
    from email.parser import BytesParser
    from urllib.parse import unquote, urlsplit

    metadata = Path(metadata).resolve()
    match = re.fullmatch(r'(.+)/lib/python[^/]+/site-packages/[^/]+\.dist-info', str(metadata))
    if not match:
        return None
    owner = match[1] + '/bin/python'
    if interpreter is not None and str(Path(interpreter).parent / 'python') != owner:
        raise ValueError('Archive installation interpreter mismatch')

    def read(path, limit):
        with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), 'rb') as stream:
            info = os.fstat(stream.fileno())
            if not stat.S_ISREG(info.st_mode) or info.st_size > limit:
                raise ValueError('Invalid archive installation evidence file')
            data = stream.read(limit + 1)
            after = os.fstat(stream.fileno())
            if len(data) > limit or (info.st_size, info.st_mtime_ns, info.st_ctime_ns) != (
                    after.st_size, after.st_mtime_ns, after.st_ctime_ns):
                raise ValueError('Archive installation evidence changed during observation')
            return data, {'sha256': hashlib.sha256(data).hexdigest(),
                          'bytes': len(data), 'mtime_ns': info.st_mtime_ns}

    store = Path(store)
    receipts = store / '.installations'
    key = hashlib.sha256(str(metadata).encode()).hexdigest() + '.json'
    target = receipts / key
    if capture is None and not target.exists():
        return None
    for parent in (store, receipts):
        if parent.is_symlink():
            raise ValueError('Archive receipt directory is a symlink')
    files, content = {}, {}
    for filename in ('METADATA', 'RECORD', 'direct_url.json'):
        content[filename], files[filename] = read(metadata / filename, 8 * 1024 * 1024)
    origin = json.loads(content['direct_url.json'])
    if (not isinstance(origin, dict) or not isinstance(origin.get('url'), str)
            or not isinstance(origin.get('archive_info'), dict)):
        raise ValueError('Invalid local archive installation metadata')
    url = urlsplit(origin.get('url', ''))
    path = unquote(url.path)
    if (url.scheme != 'file' or url.netloc or url.query or url.fragment
            or 'archive_info' not in origin or '..' in Path(path).parts):
        raise ValueError('Archive installation origin is not a local archive')
    parsed = BytesParser().parsebytes(content['METADATA'], headersonly=True)
    binding = {'interpreter': owner, 'metadata_path': str(metadata / 'METADATA'),
               'name': str(parsed.get('Name', '')), 'version': str(parsed.get('Version', '')),
               'path': path}
    if capture is not None:
        if (capture.get('path') != path or not re.fullmatch('[a-f0-9]{64}', capture.get('sha256', ''))
                or not binding['name'] or not binding['version']):
            raise ValueError('Installed archive does not match the captured input')
        receipt = {'schema_version': 1, **binding, 'sha256': capture['sha256'], 'files': files}
        declared = origin['archive_info'].get('hashes', {}).get('sha256')
        legacy = origin['archive_info'].get('hash', '')
        if not declared and legacy.startswith('sha256='):
            declared = legacy.split('=', 1)[1]
        if declared and declared != receipt['sha256']:
            raise ValueError('Installer hash conflicts with captured archive')
        receipts.mkdir(parents=True, exist_ok=True)
        temporary = receipts / ('.pending-' + uuid.uuid4().hex)
        try:
            with temporary.open('x') as stream:
                json.dump(receipt, stream, sort_keys=True)
            os.replace(temporary, target)
        finally:
            if temporary.exists():
                temporary.unlink()
    else:
        receipt = json.loads(read(target, 16384)[0])
        def same_files(expected):
            if not isinstance(expected, dict) or expected.keys() != files.keys():
                return False
            for name, actual in files.items():
                before = expected[name]
                if not isinstance(before, dict) or any(before.get(k) != actual[k] for k in ('sha256', 'bytes')):
                    return False
                stamp = before.get('mtime_ns')
                # OCI/Docker layer export truncates subsecond mtimes. Accept
                # only that exact precision loss, never different content or a
                # changed second. Hashes and installation ownership stay exact.
                if not isinstance(stamp, int) or actual['mtime_ns'] not in (stamp, stamp // 1000000000 * 1000000000):
                    return False
            return True
        if (not isinstance(receipt, dict) or receipt.get('schema_version') != 1 or not same_files(receipt.get('files'))
                or any(receipt.get(k) != v for k, v in binding.items())
                or not re.fullmatch('[a-f0-9]{64}', receipt.get('sha256', ''))):
            raise ValueError('Stale or mismatched archive installation receipt')
    declared = origin['archive_info'].get('hashes', {}).get('sha256')
    legacy = origin['archive_info'].get('hash', '')
    if not declared and legacy.startswith('sha256='):
        declared = legacy.split('=', 1)[1]
    if declared and declared != receipt['sha256']:
        raise ValueError('Installer hash conflicts with captured archive')
    return {'schema_version': 1, 'status': 'verified', **binding, 'sha256': receipt['sha256']}


def _distribution_origin(dist, budget=None):
    """Preserve PEP 610 source identity without importing or fetching anything."""
    location = getattr(dist, '_path', None)
    if not isinstance(location, Path) or not location.is_dir():
        return {'direct_url_status': 'unavailable'}
    path = location / 'direct_url.json'
    if not path.exists() and not path.is_symlink():
        return {'direct_url_status': 'absent'}
    try:
        if budget is not None and budget[0] <= 0:
            return {'direct_url_status': 'observation_limit'}
        text = _bounded_text(path, min(8192, budget[0]) if budget is not None else 8192)
        if budget is not None:
            budget[0] -= len(text.encode('utf-8'))
        value = json.loads(text)
        if not isinstance(value, dict) or not isinstance(value.get('url'), str):
            raise ValueError('Invalid direct URL metadata')
        result = {'direct_url': value, 'direct_url_status': 'recorded'}
        if 'archive_info' in value and value['url'].startswith('file:'):
            try:
                receipt = local_archive_installation_receipt(location)
                if receipt is not None:
                    result['archive_installation'] = receipt
            except (OSError, ValueError, TypeError, KeyError) as exc:
                result['archive_installation'] = {'status': 'unavailable', 'error': str(exc)[:500]}
        return result
    except (OSError, ValueError, TypeError, RecursionError) as exc:
        return {'direct_url_status': 'file_size_limit' if isinstance(exc, _ObservationLimitError) else 'unavailable',
                'direct_url_error': type(exc).__name__, 'direct_url_error_message': _http_redact(str(exc))[:500],
                'direct_url_error_details': getattr(exc, 'details', {'path': str(path)})}


def _pip_project_marker(directory):
    # setup.cfg alone can contain only test/lint configuration. Even a
    # declarative setuptools project needs a pip entry point for installation.
    return next((name for name in ('pyproject.toml', 'setup.py')
                 if (directory / name).is_file() and not (directory / name).is_symlink()), None)


def _source_project_root(metadata):
    """Observe the nearest packaging boundary without executing project code."""
    for directory in islice(metadata.absolute().parents, 32):
        if directory.name in ('site-packages', 'dist-packages'):
            return None  # An installed egg inside a repository venv is not source metadata.
        if _pip_project_marker(directory):
            return str(directory)
    return None


def _distribution_details(dist, budget=None, source_budget=None, *, metadata_limit=INVENTORY_METADATA_BYTES):
    """Observe installed metadata without importing the package or following URLs."""
    origin = _distribution_origin(dist, source_budget)
    if budget is not None and budget[0] <= 0:
        return {**origin, 'metadata_status': 'aggregate_observation_limit',
                'metadata_error_message': 'Aggregate budget for extracted metadata fields is exhausted.',
                'metadata_error_details': {'limit_bytes': metadata_limit, 'remaining_bytes': 0}}
    path = None
    try:
        # PathDistribution exposes this concrete metadata directory; other
        # providers (including zip distributions) remain explicitly unavailable.
        location = getattr(dist, '_path', None)
        if not isinstance(location, Path):
            return {**origin, 'metadata_status': 'unsupported_distribution_provider'}
        path = location / 'METADATA' if location.is_dir() else location
        if not path.is_file() and location.is_dir():
            path = location / 'PKG-INFO'
        parsed = Parser().parsestr(_bounded_text(path, INVENTORY_METADATA_FILE_BYTES), headersonly=True)
        requires = parsed.get_all('Requires-Dist', [])
        urls = parsed.get_all('Project-URL', [])
        # The file and aggregate byte budgets already bound this observation.
        # Per-field excerpts cannot prove editable metadata compatibility (or
        # dependency closure), even when two environments contain the same file.
        result = {**origin, 'name': str(parsed.get('Name', '')),
                  'version': str(parsed.get('Version', '')),
                  'metadata_path': str(path), 'install_location': str(dist.locate_file('')),
                  'requires_dist': [str(value) for value in requires],
                  'requires_python': str(parsed.get('Requires-Python', '')),
                  'project_urls': [str(value) for value in urls],
                  'homepage': str(parsed.get('Home-page', '')),
                  'metadata_fields_truncated': False}
        result['top_level'] = _distribution_modules(location)[:64]
        if location.name.endswith('.egg-info'):
            result['source_project_root'] = _source_project_root(location)
        size = len(_json_text(result).encode('utf-8'))
        if budget is not None:
            if size > budget[0]:
                remaining = budget[0]
                budget[0] = 0
                return {**origin, 'metadata_status': 'aggregate_observation_limit', 'metadata_path': str(path),
                        'metadata_error_message': 'Extracted metadata fields exceed the remaining aggregate budget.',
                        'metadata_error_details': {'limit_bytes': metadata_limit,
                                                   'remaining_bytes': remaining, 'required_bytes': size}}
            budget[0] -= size
        return result
    except (OSError, ValueError, TypeError) as exc:
        return {**origin, 'metadata_status': 'file_size_limit' if isinstance(exc, _ObservationLimitError) else 'unavailable',
                'metadata_error': type(exc).__name__, 'metadata_error_message': _http_redact(str(exc))[:500],
                'metadata_error_details': getattr(exc, 'details', {'path': str(path) if path is not None else None}),
                **({'metadata_path': str(path)} if path is not None else {})}


def declared_runtime_requirements(environment):
    """Known library adapters activated only by an explicit runtime declaration."""
    backend = environment.get('MPLBACKEND', '')
    toolkits = {'tkagg': 'tk', 'tkcairo': 'tk', 'qtagg': 'qt', 'qt5agg': 'qt',
                'qtcairo': 'qt', 'qt5cairo': 'qt', 'gtk3agg': 'gtk3',
                'gtk3cairo': 'gtk3', 'gtk4agg': 'gtk4', 'gtk4cairo': 'gtk4',
                'wxagg': 'wx', 'wxcairo': 'wx', 'wx': 'wx', 'macosx': 'macosx'}
    toolkit = toolkits.get(backend.lower()) if isinstance(backend, str) else None
    if not toolkit:
        return []  # Agg, file renderers and custom backends imply no GUI provider.
    return [{'capability': 'matplotlib_interactive_backend', 'requested': backend,
             'toolkit': toolkit, 'source': 'MPLBACKEND=' + backend,
             'requires': ['native toolkit libraries/bindings', 'working display or supported offscreen platform',
                          'GUI event-loop timer'],
             'lifecycle': 'Display plugins require real OS executables. Background processes from '
                          'image installation do not survive into fresh validation containers.'}]


def runtime_capability_inventory():
    """Inspect native prerequisites without importing a renderer before fixtures.

    Missing displays are advisory here: pytest plugins/runtime setup can supply
    them later. A failed toolkit import is concrete native dependency evidence.
    """
    observations = []
    for requirement in declared_runtime_requirements(os.environ):
        item = {**requirement, 'phase': 'inventory', 'status': 'unverified',
                'python': sys.executable, 'display_configured': bool(os.environ.get('DISPLAY')),
                'wayland_configured': bool(os.environ.get('WAYLAND_DISPLAY')),
                'executables': {name: shutil.which(name) for name in ('Xvfb', 'xauth')},
                'instruction': 'Verify the actual backend and event loop inside the test session after '
                               'its fixtures/plugins start. Installing a Python plugin is not proof '
                               'that its native executable or shared libraries exist.'}
        if requirement['toolkit'] == 'tk':
            # Native stdlib capability, independent of a repository module with
            # the same name or PYTHONPATH used for the authored tests.
            checked = command([sys.executable, '-I', '-c', 'import tkinter; print(tkinter.TkVersion)'], timeout=15)
            item['toolkit_import'] = checked
            if checked.get('returncode') not in (None, 0) and not checked.get('timed_out'):
                item['status'] = 'missing_native_prerequisite'
        observations.append(item)
    return observations


def _observe_runtime_capabilities():
    """Record already loaded GUI state; never import/switch a test's backend."""
    requirements = declared_runtime_requirements(os.environ)
    if not requirements:
        return
    mpl = sys.modules.get('matplotlib')
    pyplot = sys.modules.get('matplotlib.pyplot')
    backend_module = vars(pyplot).get('_backend_mod') if isinstance(pyplot, types.ModuleType) else None
    if backend_module is None or not isinstance(mpl, types.ModuleType):
        return
    params = vars(mpl).get('rcParams')
    actual = dict.get(params, 'backend') if isinstance(params, dict) else None
    if not isinstance(actual, str):
        return
    canvas = getattr(backend_module, 'FigureCanvas', None)
    timer = getattr(canvas, '_timer_cls', None)
    bases = sys.modules.get('matplotlib.backend_bases')
    base_timer = vars(bases).get('TimerBase') if isinstance(bases, types.ModuleType) else None
    timer_start = getattr(timer, '_timer_start', None)
    _REPORT['runtime_capabilities'] = [{**requirements[0], 'phase': 'test_session',
        'status': 'matched' if actual.lower() == requirements[0]['requested'].lower() else 'backend_mismatch',
        'effective_backend': actual, 'canvas': getattr(canvas, '__name__', None),
        'timer_class': getattr(timer, '__name__', None),
        'timer_start_implemented': (timer_start is not getattr(base_timer, '_timer_start', None)
                                    if timer_start is not None and base_timer is not None else None),
        'python': sys.executable, 'display_configured': bool(os.environ.get('DISPLAY')),
        'wayland_configured': bool(os.environ.get('WAYLAND_DISPLAY')),
        'nodeid': _REPORT.get('active_test'),
        'instruction': 'Passive observation of the test process. A mismatch can explain an event-loop '
                       'failure; check native libraries and display lifecycle before changing versions. '
                       'Repository code may deliberately switch backends; original test results remain authoritative.'}]


def project_distribution_observation(root=None, packages=None):
    """Separate source metadata from installed metadata without importing a project.

    An egg-info directory on sys.path can shadow an installed wheel's metadata
    just as source imports can shadow its modules. Keep both identities. Scan
    packaging boundaries, not arbitrary fixture/vendor trees; absence of source
    metadata does not imply that an application needs to be installed.
    """
    root = Path(root or os.environ.get('REPO_ENV_SOURCE_ROOT') or
                ('/workspace' if Path('/workspace').is_dir() else Path.cwd())).resolve()
    result = {'python': sys.executable, 'python_prefix': sys.prefix,
              'source_root': str(root), 'projects': [], 'truncated': False}
    normalize = lambda name: re.sub(r'[-_.]+', '-', name).lower()
    if packages is None:
        packages = []
        budget = [262144]
        origin_budget = [131072]
        for index, dist in enumerate(_FilesystemMetadata.distributions()):
            if index >= 20000:
                result['truncated'] = True
                break
            packages.append(_distribution_details(dist, budget, origin_budget))
    roots = {root}
    cwd = Path.cwd().resolve()
    if _is_relative_to(cwd, root):
        boundary = _source_project_root(cwd / '__metadata__')
        if boundary and _is_relative_to(Path(boundary), root):
            roots.add(Path(boundary))
    for package in packages:
        direct = package.get('direct_url') or {}
        if isinstance(direct.get('dir_info'), dict):
            try:
                url = urlsplit(direct.get('url', ''))
            except ValueError:
                continue
            if url.scheme == 'file' and url.netloc in ('', 'localhost'):
                local = Path(unquote(url.path))
                if not local.is_absolute() or '..' in local.parts or local.is_symlink():
                    continue
                try:
                    resolved = local.resolve()
                except (OSError, RuntimeError):
                    continue
                if _is_relative_to(resolved, root):
                    roots.add(resolved)
                    if local != resolved:
                        result.setdefault('local_directory_aliases', {})[str(local)] = str(resolved)
    budget = [131072]
    for project in sorted(roots)[:32]:
        marker = _pip_project_marker(project)
        if not marker:
            continue
        for folder in (project, project / 'src'):
            if folder.is_symlink() or not folder.is_dir():
                continue
            entries = list(islice(folder.iterdir(), 4097))
            result['truncated'] |= len(entries) > 4096
            for path in sorted(entries[:4096]):
                if not path.name.endswith('.egg-info') or path.is_symlink():
                    continue
                if len(result['projects']) >= 64:
                    result['truncated'] = True
                    break
                source = _distribution_details(_PathDistribution(path), budget)
                if not source.get('name') or not source.get('version'):
                    result.setdefault('unavailable_metadata', []).append(str(path))
                    continue
                # Do not let nested packaging boundaries claim a parent's egg-info.
                if source.get('source_project_root') != str(project):
                    continue
                source['source_project_marker'] = marker
                installed = [p for p in packages if p.get('name') and
                    normalize(p['name']) == normalize(source['name']) and
                    p.get('metadata_path') != source.get('metadata_path') and
                    not p.get('source_project_root')]
                if any(p.get('metadata_status') or not p.get('version') for p in installed):
                    result.setdefault('unavailable_metadata', []).append(source['name'] + ': installed metadata')
                result['projects'].append({'source': source, 'installed': installed})
    result['truncated'] |= len(roots) > 32
    return result


def environment_presence(pythons):
    """Observe exact interpreter identities; the controller supplies a fresh image."""
    if (not isinstance(pythons, list) or len(pythons) > 16 or
            any(not isinstance(p, str) or len(p) > 2048 or not p.startswith('/')
                or '..' in p.split('/') or any(ord(c) < 32 for c in p) for p in pythons)):
        raise ValueError('Invalid environment presence request')
    result = []
    program = 'import json,sys; print(json.dumps({"python": sys.executable, "prefix": sys.prefix}))'
    for python in dict.fromkeys(pythons):
        item = {'python': python, 'present': False, 'status': 'absent'}
        if Path(python).is_file():
            observed = command([python, '-I', '-c', program], timeout=5)
            item['status'] = 'identity_unverified'
            try:
                identity = json.loads(observed.get('stdout', '')) if observed.get('returncode') == 0 else {}
                prefix = re.sub(r'/bin/python[\d.]*$', '', python)
                if identity.get('prefix') == prefix:
                    item.update(present=True, status='present', observed_prefix=prefix)
            except (ValueError, TypeError, AttributeError):
                pass
        result.append(item)
    return {'kind': 'environment_presence', 'environments': result}


def inventory_limits(environment_bytes=INVENTORY_METADATA_BYTES, total_bytes=INVENTORY_METADATA_TOTAL_BYTES):
    if (type(environment_bytes) is not int or type(total_bytes) is not int
            or not 1 <= environment_bytes <= total_bytes <= INVENTORY_METADATA_MAX_BYTES):
        raise ValueError('Inventory limits require 1 <= environment_bytes <= total_bytes <= 268435456')
    return environment_bytes, total_bytes


class _InventoryObservation:
    """Account complete records per owner, independently of model/paging budgets."""
    def __init__(self, environment_bytes, total_bytes):
        self.environment_bytes, self.total_bytes = inventory_limits(environment_bytes, total_bytes)
        self.used = 0
        self.scopes = {}
        self.issues = []

    def collect(self, scope, distributions):
        records = []
        observation = {'limit_bytes': self.environment_bytes, 'used_bytes': 0,
                       'remaining_bytes': self.environment_bytes, 'package_count': 0, 'complete': True}
        self.scopes[scope] = observation
        # Never read dist.metadata for sorting/identity: it bypasses the bounded
        # reader (and used to re-read every large description several times).
        ordered = sorted(islice(distributions, INVENTORY_DISTRIBUTIONS + 1),
                         key=lambda dist: str(getattr(dist, '_path', '')))
        for index, dist in enumerate(ordered):
            path = str(getattr(dist, '_path', ''))
            if index == INVENTORY_DISTRIBUTIONS:
                observation['complete'] = False
                self.issues.append({'scope': scope, 'status': 'distribution_count_limit',
                    'details': {'limit_count': INVENTORY_DISTRIBUTIONS, 'observed_count_at_least': index + 1}})
                break
            record = _distribution_details(dist)
            if not record.get('name'):
                # This is a location label for an incomplete observation, never
                # proof of a package's identity/version or a replacement record.
                record.setdefault('metadata_status', 'unavailable')
                record.update(name=Path(path).name or '<unobserved distribution>', version=record.get('version', ''))
            size = len(_json_text(record).encode('utf-8'))
            local_remaining = self.environment_bytes - observation['used_bytes']
            total_remaining = self.total_bytes - self.used
            if size > min(local_remaining, total_remaining):
                total = size > total_remaining
                observation['complete'] = False
                self.issues.append({'scope': scope, 'name': record['name'], 'path': path,
                    'status': 'total_observation_limit' if total else 'environment_observation_limit',
                    'message': 'Complete metadata record exceeds the remaining collection budget; recollect with a larger controller limit.',
                    'details': {'limit_bytes': self.total_bytes if total else self.environment_bytes,
                                'remaining_bytes': total_remaining if total else local_remaining,
                                'required_bytes': size}})
                break
            self.used += size
            observation['used_bytes'] += size
            observation['remaining_bytes'] -= size
            observation['package_count'] += 1
            observation['complete'] &= not record.get('metadata_status') and record.get('direct_url_status') in (None, 'absent', 'recorded')
            records.append(record)
        return sorted(records, key=lambda record: (record['name'].lower(), record.get('version', ''), record.get('metadata_path', '')))

    def report(self):
        return {'limit_bytes': self.total_bytes, 'environment_limit_bytes': self.environment_bytes,
                'limit_scope': 'serialized_package_records', 'file_limit_bytes': INVENTORY_METADATA_FILE_BYTES,
                'used_bytes': self.used, 'remaining_bytes': self.total_bytes - self.used,
                'environments': self.scopes, 'issues': self.issues,
                'complete': not self.issues and all(value['complete'] for value in self.scopes.values())}


def write_inventory_archive(result, folder, total_bytes=INVENTORY_METADATA_TOTAL_BYTES):
    """Stream full inventory JSON into bounded, hash-addressed transport parts."""
    inventory_limits(1, total_bytes)
    folder.mkdir(parents=True, exist_ok=True)
    parts, pending, size = [], '', 0
    digest = hashlib.sha256()

    def retain(text):
        nonlocal size
        data = text.encode('utf-8')
        size += len(data)
        if size > total_bytes + INVENTORY_TRANSPORT_OVERHEAD:
            raise ValueError('Inventory transport exceeds the configured collection limit plus transport overhead')
        digest.update(data)
        name = 'inventory-' + str(len(parts)).zfill(5) + '.json'
        with (folder / name).open('xb') as stream:
            stream.write(data)
        parts.append({'name': name, 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()})

    encoder = json.JSONEncoder(ensure_ascii=False, sort_keys=True, separators=(',', ':'))
    for text in encoder.iterencode(result):
        # Preserve POSIX surrogate-escaped paths just like _json_text, before
        # choosing character boundaries (a surrogate becomes six ASCII bytes).
        text = text.encode('utf-8', 'backslashreplace').decode('utf-8')
        pending += text
        while len(pending) >= INVENTORY_CHUNK_CHARS:
            retain(pending[:INVENTORY_CHUNK_CHARS])
            pending = pending[INVENTORY_CHUNK_CHARS:]
    if pending:
        retain(pending)
    return {'kind': 'inventory', 'inventory_transport': {'schema_version': 1, 'parts': parts,
            'bytes': size, 'sha256': digest.hexdigest()}}


def system_package_inventory():
    """Keep command completeness separate from the observed package rows."""
    argv = ['dpkg-query', '-W', '-f=${Package}=${Version}\\n']
    result = command(argv, timeout=30) if shutil.which('dpkg-query') else {
        'returncode': None, 'infrastructure_error': 'package_manager_unavailable'}
    complete = result.get('returncode') == 0 and not any(result.get(key) for key in (
        'timed_out', 'infrastructure_error', 'output_truncated', 'drain_truncated'))
    return {'system_packages': sorted(result.get('stdout', '').splitlines())
                if result.get('returncode') == 0 else [],
            'system_package_observation': {'command': argv, 'complete': complete,
                **{key: result[key] for key in ('returncode', 'timed_out', 'infrastructure_error',
                    'output_truncated', 'drain_truncated', 'stderr') if key in result}}}


def _inventory_entries(path, issues, *, optional=True):
    """Do not let glob's suppressed filesystem errors prove an empty scope."""
    try:
        with os.scandir(path) as entries:
            values = list(islice(entries, MAX_ENTRIES + 1))
        if len(values) > MAX_ENTRIES:
            raise ValueError('Inventory directory entry limit exceeded')
        return sorted((Path(value.path) for value in values), key=str)
    except FileNotFoundError as exc:
        if not optional:
            issues.append({'path': str(path), 'error': type(exc).__name__})
    except (OSError, ValueError) as exc:
        issues.append({'path': str(path), 'error': type(exc).__name__, 'message': str(exc)[:500]})
    return []


def runtime_asset_inventory(wheels=None, profiles_root=None, runtime_file=None):
    wheels = Path(wheels or '/opt/env-agent-wheels')
    profiles_root = Path(profiles_root or '/opt/env-agent-profiles')
    runtime_file = Path(runtime_file or '/opt/env-agent-runtime.env')
    issues, assets, profiles = [], [], []
    paths = _inventory_entries(wheels, issues) + [runtime_file]
    for folder in _inventory_entries(profiles_root, issues):
        receipt = folder / 'profile.json'
        try:
            if folder.is_symlink():
                raise ValueError('Profile directory is a symlink')
            if not folder.is_dir():
                continue
            entries = _inventory_entries(folder, issues, optional=False)
            if receipt not in entries:
                continue
            profiles.append(json.loads(_bounded_text(receipt, INVENTORY_METADATA_FILE_BYTES)))
            paths.extend(entries)
        except (OSError, ValueError) as exc:
            issues.append({'path': str(receipt), 'error': type(exc).__name__, 'message': str(exc)[:500]})
    for path in sorted(set(paths)):
        try:
            if path.is_symlink():
                raise ValueError('Frozen asset is a symlink')
            if path == runtime_file and not path.exists():
                continue
            if not path.is_file():
                if not path.exists():
                    raise FileNotFoundError(str(path))
                continue
            sha = hashlib.sha256()
            with path.open('rb') as stream:
                before = os.fstat(stream.fileno())
                for chunk in iter(lambda: stream.read(1024 * 1024), b''):
                    sha.update(chunk)
                after = os.fstat(stream.fileno())
            if ((before.st_size, before.st_mtime_ns, before.st_ino) !=
                    (after.st_size, after.st_mtime_ns, after.st_ino)
                    or path.stat().st_ino != after.st_ino):
                raise ValueError('Asset changed during inventory')
            asset = {'path': str(path), 'bytes': after.st_size, 'sha256': sha.hexdigest()}
            if path.suffix == '.whl':
                asset['wheel_metadata'] = _wheel_asset_metadata(path)
            assets.append(asset)
        except (OSError, ValueError) as exc:
            issues.append({'path': str(path), 'error': type(exc).__name__, 'message': str(exc)[:500]})
    return {'runtime_assets': assets, 'dependency_profiles': profiles,
            'runtime_asset_observation': {'complete': not issues, 'issues': issues}}


def _inventory_environment_sites(context_roots, owners, *, main_prefix=None, issues=None,
                                 alias_evidence=None):
    """Observe physical sites without treating path spelling as identity.

    Directory identity is local to this observation, never compared across
    containers. Even shared physical sites retain separate interpreter owners.
    """
    sites = set()
    issues = issues if issues is not None else []
    prefixes = set()
    for root in sorted(context_roots):
        prefixes.update(path for path in _inventory_entries(root, issues) if path.is_dir())
    # The main interpreter must not appear as a new scope only after freezing
    # adds explicit restoration transactions to REPO_ENV_REPAIR_PACKAGES.
    if main_prefix is not None:
        prefixes.add(Path(main_prefix))
    if isinstance(owners, dict):
        if len(owners) > 64:
            issues.append({'error': 'environment_owner_limit', 'observed': len(owners), 'limit': 64})
        for owner in list(owners)[:64]:
            if not isinstance(owner, str):
                continue
            path = Path(owner)
            if (path.is_absolute() and '..' not in path.parts and len(owner) <= 2048
                    and not any(ord(c) < 32 for c in owner)):
                prefixes.add(path)
    for prefix in sorted(prefixes):
        for library in ('lib', 'lib64'):
            for version in _inventory_entries(prefix / library, issues):
                if version.name.startswith('python') and version.is_dir():
                    sites.update(path for path in _inventory_entries(version, issues, optional=False)
                                 if path.name == 'site-packages' and path.is_dir())
    aliases, physical = {}, {}
    alias_evidence = alias_evidence if alias_evidence is not None else {}
    for site in sorted(sites):
        prefix = site.parent.parent.parent
        try:
            info = site.stat()
            if not info.st_ino:
                continue  # No usable physical identity; retain the observation.
            physical.setdefault((prefix, info.st_dev, info.st_ino), []).append(site)
        except OSError as exc:
            issues.append({'path': str(site), 'error': type(exc).__name__,
                           'operation': 'directory_identity'})
    for (prefix, device, inode), group in physical.items():
        if len(group) < 2:
            continue
        try:
            # Prefer the physical target within this prefix, not a shortened
            # version alias. Fall back deterministically for bind-mounted sites.
            resolved_prefix = prefix.resolve(strict=True)
            def preference(site):
                native = resolved_prefix / site.relative_to(prefix)
                return (site.resolve(strict=True) != native,
                        site.parent.parent.name != 'lib', str(site))
            primary = min(group, key=preference)
            for site in group:
                if site == primary:
                    continue
                alias_stat, primary_stat = site.stat(), primary.stat()
                if (not stat.S_ISDIR(alias_stat.st_mode) or not stat.S_ISDIR(primary_stat.st_mode)
                        or (alias_stat.st_dev, alias_stat.st_ino) != (device, inode)
                        or not os.path.samestat(alias_stat, primary_stat) or not site.samefile(primary)):
                    raise ValueError('Directory identity changed during observation')
                aliases[str(site)] = str(primary)
                alias_evidence[str(site)] = {
                    'primary': str(primary), 'method': 'samefile',
                    'alias_stat': {'device': alias_stat.st_dev, 'inode': alias_stat.st_ino},
                    'primary_stat': {'device': primary_stat.st_dev, 'inode': primary_stat.st_ino},
                    'alias_realpath': str(site.resolve(strict=True)),
                    'primary_realpath': str(primary.resolve(strict=True))}
        except (OSError, ValueError, RuntimeError) as exc:
            # Partial alias proof must not suppress any member of this group.
            for site in group:
                aliases.pop(str(site), None)
                alias_evidence.pop(str(site), None)
            issues.append({'paths': [str(site) for site in group],
                           'operation': 'directory_alias', 'error': type(exc).__name__,
                           'message': str(exc)[:500]})
    return sorted(site for site in sites if str(site) not in aliases), aliases


def inventory(*, environment_bytes=INVENTORY_METADATA_BYTES, total_bytes=INVENTORY_METADATA_TOTAL_BYTES) -> dict:
    observation = _InventoryObservation(environment_bytes, total_bytes)
    scope_issues = []
    for entry in dict.fromkeys(sys.path):
        path = Path(entry or '.')
        try:
            if path.is_dir():
                _inventory_entries(path, scope_issues, optional=False)
        except OSError as exc:
            scope_issues.append({'path': str(path), 'error': type(exc).__name__})
    packages = observation.collect('main', _metadata.distributions())
    editable = []
    for package in packages:
        direct = package.get('direct_url', {})
        if isinstance(direct.get('dir_info'), dict) and direct['dir_info'].get('editable'):
            editable.append(package['name'])
    try:
        has_pip = importlib.util.find_spec('pip') is not None
    except (ValueError, ImportError):
        has_pip = False
    if has_pip:
        pip_check = {'available': True, 'method': 'target_pip',
                     'checked_python': sys.executable,
                     **command([sys.executable, '-m', 'pip', 'check'], timeout=90)}
    elif Path('/opt/tools/pip/bin/python').is_file():
        # uv sync may correctly remove pip from a locked target environment.
        # A separate pip checks that target without altering its package inventory.
        pip_check = {'available': True, 'method': 'isolated_pip',
                     'checked_python': sys.executable,
                     **command(['/opt/tools/pip/bin/python', '-m', 'pip',
                                '--python', sys.executable, 'check'], timeout=90)}
    else:
        pip_check = {'available': False, 'method': 'unavailable',
                     'checked_python': sys.executable, 'returncode': None,
                     'timed_out': False, 'stdout': '', 'stderr': ''}
    assets = runtime_asset_inventory()
    contexts = {}
    context_roots = {Path('/opt/tools'), Path('/workspace/.tox'), Path('/workspace/.nox'),
                     Path('/workspace/.pixi/envs')}
    # Also cover environments beside a nested Pixi manifest. sys.prefix is the
    # actual test interpreter, not a guessed project virtualenv location.
    prefix = Path(sys.prefix)
    if prefix.parent.name == 'envs' and prefix.parent.parent.name == '.pixi':
        context_roots.add(prefix.parent)
    # Literal repair recipients may live anywhere in the prepared image. Read
    # their metadata without invoking package code or guessing a runner layout.
    try:
        owners = json.loads(os.environ.get('REPO_ENV_REPAIR_PACKAGES', '{}'))
        if not isinstance(owners, dict):
            raise ValueError('Environment owners must be an object')
    except (ValueError, TypeError):
        owners = {}
        scope_issues.append({'error': 'invalid_environment_owners'})
    alias_evidence = {}
    context_sites, context_aliases = _inventory_environment_sites(
        context_roots, owners, main_prefix=sys.prefix, issues=scope_issues,
        alias_evidence=alias_evidence)
    for index, site in enumerate(context_sites):
        if index >= INVENTORY_ENVIRONMENTS - 1:
            observation.issues.append({'scope': 'inventory', 'status': 'environment_count_limit',
                'details': {'limit_count': INVENTORY_ENVIRONMENTS, 'observed_count_at_least': index + 2}})
            break
        entries = _inventory_entries(site, scope_issues, optional=False)
        contexts[str(site)] = observation.collect(str(site),
            (_PathDistribution(path) for path in entries if path.name.endswith(('.dist-info', '.egg-info'))))
    system = system_package_inventory()
    try:
        project_identity = {'project_distributions': [project_distribution_observation(packages=packages)]}
    except (OSError, ValueError, TypeError) as exc:
        project_identity = {'project_distribution_observation_error': type(exc).__name__}
    return {'schema_version': 2, 'kind': 'inventory',
            'marker_environment': {'python_version': '.'.join(platform.python_version().split('.')[:2]),
                'python_full_version': platform.python_version(), 'sys_platform': sys.platform,
                'os_name': os.name, 'platform_machine': platform.machine(),
                'platform_system': platform.system(), 'platform_release': platform.release(),
                'platform_version': platform.version(), 'platform_python_implementation': platform.python_implementation(),
                'implementation_name': getattr(sys.implementation, 'name', ''),
                'implementation_version': '.'.join(str(v) for v in sys.implementation.version[:3])},
            'python': {'version': platform.python_version(), 'executable': sys.executable,
                       'prefix': sys.prefix,
                       'implementation': platform.python_implementation()},
            'packages': packages, 'editable_packages': editable,
            **project_identity,
            'metadata_observation': observation.report(),
            'packages_truncated': any(item['status'].endswith('_count_limit') for item in observation.issues),
            'pip_check': pip_check, **assets,
            'inventory_scope_observation': {'complete': not scope_issues, 'issues': scope_issues,
                'directory_aliases': alias_evidence,
                'main': {'kind': 'interpreter_search_path', 'python': sys.executable,
                         'paths': [str(Path(value or '.').absolute()) for value in sys.path]},
                'environments': {site: {'kind': 'physical_site'} for site in contexts}},
            'executable_search_path': os.environ.get('PATH', ''),
            'environment_packages': contexts,
            'environment_package_aliases': context_aliases,
            'runtime_capabilities': runtime_capability_inventory(),
            'runtime_identity': {'uid': os.getuid(), 'gid': os.getgid(),
                                 'euid': os.geteuid(), 'egid': os.getegid(),
                                 'home': os.environ.get('HOME')},
            **system}


def _wheel_asset_metadata(path):
    """Read bounded wheel headers as data; never extract or import the archive."""
    import zipfile
    try:
        with zipfile.ZipFile(path) as archive:
            infos = archive.infolist()
            if len(infos) > 20000:
                raise ValueError('wheel entry observation limit')
            metadata = [entry for entry in infos if re.fullmatch(r'[^/]+\.dist-info/METADATA', entry.filename)]
            headers = [entry for entry in infos if re.fullmatch(r'[^/]+\.dist-info/WHEEL', entry.filename)]
            if (len(metadata) != 1 or len(headers) != 1
                    or metadata[0].filename.rsplit('/', 1)[0] != headers[0].filename.rsplit('/', 1)[0]):
                raise ValueError('wheel requires one matching metadata/header pair')
            parsed = []
            for entry in (metadata[0], headers[0]):
                if entry.file_size > 131072 or entry.flag_bits & 1:
                    raise ValueError('wheel header exceeds observation limit or is encrypted')
                with archive.open(entry) as stream:
                    text = stream.read(131073)
                if len(text) > 131072:
                    raise ValueError('wheel header observation limit')
                parsed.append(Parser().parsestr(text.decode('utf-8'), headersonly=True))
            tags = parsed[1].get_all('Tag', [])
            if len(tags) > 64 or any(len(str(tag)) > 256 for tag in tags):
                raise ValueError('wheel tag observation limit')
            name, version = str(parsed[0].get('Name', '')), str(parsed[0].get('Version', ''))
            if len(name) > 256 or len(version) > 256 or len(metadata[0].filename) > 512:
                raise ValueError('wheel identity observation limit')
            return {'status': 'recorded', 'name': name, 'version': version,
                    'tags': sorted(str(tag) for tag in tags),
                    'dist_info': metadata[0].filename.rsplit('/', 1)[0]}
    except (OSError, ValueError, KeyError, UnicodeError, zipfile.BadZipFile, RuntimeError) as exc:
        return {'status': 'unavailable', 'error': type(exc).__name__}


def _condition_guard_kind(node: ast.AST) -> str:
    """Classify conditional imports without ast.unparse (Python 3.8 compatible)."""
    dotted = set()
    names = set()
    for part in ast.walk(node):
        if isinstance(part, ast.Name):
            names.add(part.id)
            dotted.add(part.id)
        elif isinstance(part, ast.Attribute):
            attrs: list[str] = []
            current = part
            while isinstance(current, ast.Attribute):
                attrs.append(current.attr)
                current = current.value
            if isinstance(current, ast.Name):
                value = current.id + '.' + '.'.join(reversed(attrs))
                dotted.add(value)
                names.add(current.id)
    if 'TYPE_CHECKING' in names or any(value.endswith('.TYPE_CHECKING') for value in dotted):
        return 'type_checking'
    if any(
        value == 'sys.platform' or value == 'os.name' or value == 'sys.version_info'
        or value.startswith('platform.')
        for value in dotted
    ):
        return 'platform_or_python_version'
    return 'conditional'


class ImportVisitor(ast.NodeVisitor):
    def __init__(self, filename: str):
        self.filename = filename
        self.guards: list[str] = []
        self.imports: list[dict] = []
        self.from_edges = []
        self.truncated = False
        self.import_skip_roots: set[str] = set()

    def visit_Module(self, node):
        # Recognize only unconditional literal calls through an imported pytest
        # binding. A call in a function/branch or through a shadowed name does
        # not establish a module-level gate. Runtime skips still require repair.
        aliases = {}
        bound = set()
        for child in node.body:
            value = (child.value if isinstance(child, (ast.Expr, ast.Assign, ast.AnnAssign)) else None)
            gate = None
            if isinstance(value, ast.Call) and value.args:
                function = value.func
                known = (isinstance(function, ast.Name) and aliases.get(function.id) == 'importorskip'
                    or isinstance(function, ast.Attribute) and function.attr == 'importorskip'
                    and isinstance(function.value, ast.Name) and aliases.get(function.value.id) == 'pytest')
                argument = value.args[0]
                if known and isinstance(argument, ast.Constant) and isinstance(argument.value, str):
                    if re.fullmatch(r'[A-Za-z_]\w*(?:\.\w+)*', argument.value):
                        gate = argument.value.split('.')[0]
            if isinstance(child, ast.With):
                # A known contextlib binding and unshadowed exception names
                # establish a caught import, just like the existing try adapter.
                catches = False
                for item in child.items:
                    call = item.context_expr
                    function = call.func if isinstance(call, ast.Call) else None
                    known = (isinstance(function, ast.Name) and aliases.get(function.id) == 'suppress'
                        or isinstance(function, ast.Attribute) and function.attr == 'suppress'
                        and isinstance(function.value, ast.Name) and aliases.get(function.value.id) == 'contextlib')
                    catches |= bool(known and not call.keywords and '*' not in bound and any(
                        isinstance(arg, ast.Name) and arg.id not in bound and arg.id in
                        {'ImportError', 'ModuleNotFoundError', 'Exception', 'BaseException'} for arg in call.args))
                    self.visit(call)
                    if item.optional_vars is not None:
                        assigned = {part.id for part in ast.walk(item.optional_vars) if isinstance(part, ast.Name)}
                        bound.update(assigned)
                        for name in assigned:
                            aliases.pop(name, None)
                if catches:
                    self.visit_guarded(child.body, 'caught_import_error')
                else:
                    for statement in child.body:
                        self.visit(statement)
            else:
                self.visit(child)
            # Conservatively discard bindings touched by compound statements.
            for part in ast.walk(child):
                if isinstance(part, ast.Name) and isinstance(part.ctx, (ast.Store, ast.Del)):
                    aliases.pop(part.id, None)
                    bound.add(part.id)
                elif isinstance(part, ast.Attribute) and isinstance(part.ctx, (ast.Store, ast.Del)):
                    root = part.value
                    while isinstance(root, ast.Attribute):
                        root = root.value
                    if isinstance(root, ast.Name):
                        aliases.pop(root.id, None)
                elif isinstance(part, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                    aliases.pop(part.name, None)
                    bound.add(part.name)
                elif isinstance(part, ast.ExceptHandler) and part.name:
                    aliases.pop(part.name, None)
                    bound.add(part.name)
                elif isinstance(part, (ast.Import, ast.ImportFrom)):
                    for alias in part.names:
                        if alias.name == '*':
                            aliases.clear()
                            bound.add('*')
                        else:
                            name = alias.asname or alias.name.split('.')[0]
                            aliases.pop(name, None)
                            bound.add(name)
            if isinstance(child, ast.Import):
                for alias in child.names:
                    name = alias.asname or alias.name.split('.')[0]
                    aliases.pop(name, None)
                    if alias.name in {'pytest', 'contextlib'}:
                        aliases[name] = alias.name
            elif isinstance(child, ast.ImportFrom):
                if any(alias.name == '*' for alias in child.names):
                    aliases.clear()
                for alias in child.names:
                    name = alias.asname or alias.name
                    aliases.pop(name, None)
                    if child.level == 0 and child.module == 'pytest' and alias.name == 'importorskip':
                        aliases[name] = 'importorskip'
                    if child.level == 0 and child.module == 'contextlib' and alias.name == 'suppress':
                        aliases[name] = 'suppress'
            if gate:
                self.import_skip_roots.add(gate)

    def record(self, module: str, node: ast.AST):
        if len(self.imports) >= 5000:
            self.truncated = True
            return
        guards = list(self.guards)
        if module.split('.')[0] in self.import_skip_roots:
            guards.append('pytest_importorskip')
        self.imports.append({'module': module.split('.')[0], 'full_module': module,
                             'file': self.filename, 'line': node.lineno,
                             'optional': bool(guards), 'guards': guards})

    def visit_Import(self, node):
        for alias in node.names:
            self.record(alias.name, node)

    def visit_ImportFrom(self, node):
        guards = self.guards
        if not node.level and (node.module or '').split('.')[0] in self.import_skip_roots:
            guards = [*guards, 'pytest_importorskip']
        if not guards or guards == ['caught_import_error']:
            if len(self.from_edges) < 5000:
                self.from_edges.append((node, bool(guards)))
            else:
                self.truncated = True
        if node.level == 0 and node.module:
            self.record(node.module, node)

    def visit_FunctionDef(self, node):
        # Function bodies may never run. Runtime collection/execution, not a
        # whole-file AST walk, establishes whether their dependencies are needed.
        for decorator in node.decorator_list:
            self.visit(decorator)
        for default in [*node.args.defaults, *node.args.kw_defaults]:
            if default is not None:
                self.visit(default)
        self.visit_guarded(node.body, 'deferred_function')

    visit_AsyncFunctionDef = visit_FunctionDef

    def visit_guarded(self, nodes, guard):
        self.guards.append(guard)
        for node in nodes:
            self.visit(node)
        self.guards.pop()

    def visit_If(self, node):
        guard = _condition_guard_kind(node.test)
        self.visit(node.test)
        self.visit_guarded(node.body, guard)
        # Both branches are conditional; an unknown/negated guard is never assumed active.
        self.visit_guarded(node.orelse, guard)

    def visit_Try(self, node):
        catches = any(handler.type is None or any(
            isinstance(part, ast.Name) and part.id in
            {'ImportError', 'ModuleNotFoundError', 'Exception', 'BaseException'}
            for part in ast.walk(handler.type)) for handler in node.handlers)
        if catches:
            self.visit_guarded(node.body, 'caught_import_error')
        else:
            for child in node.body:
                self.visit(child)
        for handler in node.handlers:
            self.visit_guarded(handler.body, 'exception_fallback')
        self.visit_guarded(node.orelse, 'try_success')
        for child in node.finalbody:
            self.visit(child)

    # Python 3.11 exception groups, while preserving compatibility with Python 3.10.
    visit_TryStar = visit_Try


def _pytest_filename_matches(path, patterns):
    return any(fnmatch.fnmatchcase(
        path.as_posix() if '/' in pattern else path.name,
        ('*/' + pattern if '/' in pattern and not pattern.startswith('/') else pattern))
        for pattern in patterns)


def _python_files(repo: Path, document_patterns=()):
    """Bound directory entries as well as source count; never traverse symlinks."""
    stack = [(repo, 0)]
    visited = 0
    while stack:
        directory, depth = stack.pop()
        if depth > 30:
            yield None
            continue
        try:
            with os.scandir(directory) as entries:
                for entry in sorted(islice(entries, MAX_ENTRIES + 1), key=lambda item: item.name):
                    visited += 1
                    if visited > MAX_ENTRIES:
                        yield None
                        return
                    if entry.is_symlink():
                        continue
                    if entry.is_dir(follow_symlinks=False) and entry.name not in SKIP_DIRS:
                        stack.append((Path(entry.path), depth + 1))
                    elif (entry.name.endswith('.py') or _pytest_filename_matches(Path(entry.path), document_patterns)) and entry.is_file(follow_symlinks=False):
                        yield Path(entry.path)
        except OSError:
            yield None


def import_context(repo: Path, source: str = '', cwd: str = '.') -> dict:
    """Infer local search paths from a literal entry, without executing its code.

    Keep the existing repo/src layout fallbacks; never add arbitrary sibling
    directories just because they contain a package with a matching name.
    """
    repo = repo.absolute()
    relative = Path(cwd)
    if relative.is_absolute() or '..' in relative.parts:
        raise ValueError('Import working directory must stay inside repository')

    def safe(path):
        if not _is_relative_to(path, repo):
            return False
        return not any((repo / Path(*path.relative_to(repo).parts[:i])).is_symlink()
                       for i in range(1, len(path.relative_to(repo).parts) + 1))

    workdir = repo / relative
    if not safe(workdir) or not workdir.is_dir():
        raise ValueError('Import working directory must be an existing non-symlink directory')
    search = []
    provenance = []

    def add(path, reason):
        if safe(path) and path.is_dir() and path not in search:
            search.append(path)
            provenance.append({'path': str(path.relative_to(repo)), 'source': reason})

    entry = None
    mode = 'cwd_only' if not source else 'unresolved_command'
    literal = _literal_test_command(source)
    if literal is None and source:
        recipe = _django_recipe(source)
        if recipe:
            literal = _literal_test_command(_shell_join(recipe['commands'][recipe['test_index']]))
    assignments = {}
    if literal:
        tokens, assignments, start = literal
        covered = _coverage_target(tokens, start)
        tail = tokens[start:]
        if covered is not None:
            tail, _ = covered
        elif Path(tail[0]).name == 'coverage' or tail[1:3] == ['-m', 'coverage']:
            tail = []
        if tail and re.fullmatch(r'python(?:3(?:\.\d+)?)?', Path(tail[0]).name):
            args = tail[1:]
            # Only flags whose effects on sys.path we understand are skipped.
            while args and args[0] in {'-u', '-B', '-O', '-OO', '-W', '-X'}:
                args = args[2:] if args[0] in {'-W', '-X'} else args[1:]
            if args[:1] in (['-m'], ['-c']):
                mode = 'module' if args[0] == '-m' else 'inline'
            elif args and args[0] != '-' and not args[0].startswith('-'):
                candidate = Path(args[0])
                candidate = candidate if candidate.is_absolute() else workdir / candidate
                if '..' not in candidate.parts and safe(candidate) and candidate.is_file():
                    entry = str(candidate.relative_to(repo))
                    mode = 'script'
                    add(candidate.parent, 'python_script_directory')
    # Literal command-level PYTHONPATH is not present in the probe process.
    # Only existing in-repository paths are used for static source discovery.
    pythonpath = assignments.get('PYTHONPATH', os.environ.get('PYTHONPATH', ''))
    for value in pythonpath.split(os.pathsep) if pythonpath else []:
        path = Path(value)
        path = path if path.is_absolute() else workdir / path
        if '..' not in path.parts:
            add(path, 'pythonpath')
    add(workdir, 'test_working_directory')
    # Controller-materialized CI workspaces intentionally separate an installed
    # distribution from its checkout. Never add the archival source as a fallback.
    if not relative.parts or relative.parts[0] != '.repo-env-ci':
        add(repo, 'repository_layout_fallback')
        add(repo / 'src', 'src_layout_fallback')
    return {'cwd': str(relative), 'mode': mode, 'entry_script': entry,
            'search_paths': provenance}


def test_source_kind(path):
    """Static formats supported by L1, independent of the collecting plugin."""
    suffix = Path(path).suffix.lower()
    if suffix == '.py' or Path(path).name in {'lit.cfg', 'lit.site.cfg', 'lit.local.cfg'}:
        return 'python'
    if suffix == '.ipynb':
        return 'notebook'
    if suffix in {'.txt', '.rst', '.rest', '.md', '.markdown'}:
        return 'document'
    return 'unsupported'


def test_source_counts(paths):
    counts = dict.fromkeys(('python', 'document', 'unsupported'), 0)
    for path in paths:
        kind = test_source_kind(path)
        counts[kind] = counts.get(kind, 0) + 1
    return counts


class _DocumentParser(doctest.DocTestParser):
    """Parse observed option names without importing plugins or changing globals.

    Option bits are used only to validate syntax here, never to execute or skip
    examples. Unknown names still fail. The extra names come from L2's actual
    interpreter, not from a document, model proposal or package-name mapping.
    """
    def __init__(self, optionflags=()):
        if (not isinstance(optionflags, (list, tuple)) or len(optionflags) > 128
                or any(not isinstance(n, str) or not re.fullmatch(r'[A-Za-z_]\w{0,63}', n)
                       for n in optionflags) or len(set(optionflags)) != len(optionflags)):
            raise ValueError('Invalid observed doctest option names')
        self.flags = dict(doctest.OPTIONFLAGS_BY_NAME)
        for name in optionflags:
            if name not in self.flags:
                self.flags[name] = 1 << (max(self.flags.values(), default=0).bit_length())

    def _find_options(self, source, name, lineno):
        options = {}
        for match in self._OPTION_DIRECTIVE_RE.finditer(source):
            for option in match.group(1).replace(',', ' ').split():
                if option[:1] not in ('+', '-') or option[1:] not in self.flags:
                    raise ValueError('line %r of the doctest for %s has an invalid option: %r' %
                                     (lineno + 1, name, option))
                options[self.flags[option[1:]]] = option[0] == '+'
        if options and self._IS_BLANK_OR_COMMENT(source):
            raise ValueError('Doctest option directive has no example at line %s' % lineno)
        return options


def _document_code(text, markdown=False, optionflags=()):
    """Extract Python examples without executing directives or following includes.

    Offsets are zero-based original document lines. Mask literal/code blocks
    before parsing prose doctests so output and quoted prompts are not imports.
    External-source directives are handled by the bounded local-file closure.
    Unknown executable directives stay explicit coverage gaps.
    """
    lines = text.expandtabs().splitlines(keepends=True)
    prose = list(lines)
    blocks = []
    python = {'python', 'python3', 'py'}
    console = {'pycon', 'python-console', 'doctest'}
    index = 0
    while index < len(lines):
        line = lines[index]
        fence = re.match(r'^(\s*)(`{3,}|~{3,})([^\n]*)$', line.rstrip('\r\n'))
        if fence and not markdown and not fence.group(3).strip():
            fence = None  # RST section underlines are not Markdown fences.
        directive = re.match(r'^(\s*)\.\.\s+(code-block|sourcecode|code|invisible-code-block|doctest|testcode|testsetup|testcleanup|testoutput)::?\s*([^\n]*)', line)
        if fence:
            marker, info = fence.group(2), fence.group(3).strip()
            language = info.lower()
            # Extended fence attributes affect selection/execution; do not guess.
            if (language not in python | console and
                    re.search(r'\b(?:python\d*|pycon|doctest)\b', language)):
                raise ValueError('Unsupported Python fence attributes at line %d' % (index + 1))
            end = index + 1
            closing = re.compile(r'^\s*' + re.escape(marker[0]) + '{' + str(len(marker)) + r',}\s*$')
            while end < len(lines) and not closing.match(lines[end]):
                end += 1
            if end == len(lines):
                raise ValueError('Unclosed document code fence at line %d' % (index + 1))
            start, stop = index + 1, end + 1
        elif directive:
            name, language = directive.group(2), directive.group(3).strip().lower()
            if name in {'testcode', 'testsetup', 'testcleanup'}:
                language = 'python'
            elif name == 'doctest':
                language = 'doctest'
            elif name == 'testoutput':
                language = 'text'
            indent = len(directive.group(1))
            end = index + 1
            while end < len(lines) and (not lines[end].strip() or len(lines[end]) - len(lines[end].lstrip()) > indent):
                end += 1
            start = index + 1
            # Directive options precede the code and are not Python statements.
            while start < end and (not lines[start].strip() or lines[start].lstrip().startswith(':')):
                if re.match(r'\s*:(?:file|include):', lines[start]):
                    raise ValueError('Unsupported external code option at line %d' % (start + 1))
                start += 1
            stop = end
        else:
            if re.match(r'^\s*\.\.\s+(?:jupyter-execute|ipython)::', line):
                raise ValueError('Unsupported document source directive at line %d' % (index + 1))
            if re.match(r'^\s*\.\.\s+[\w-]+::?\s*(?:python\d*|pycon)\b', line):
                raise ValueError('Unsupported Python document directive at line %d' % (index + 1))
            index += 1
            continue
        code = textwrap.dedent(''.join(lines[start:end]))
        first_code = next((line.lstrip() for line in code.splitlines()
                           if line.strip() and not line.lstrip().startswith('#')), '')
        transcript = first_code.startswith('>>>')
        if language in python and not transcript:
            blocks.append((start, code))
        elif language in console or (language in python and transcript) or (
                not language and re.search(r'(?m)^\s*>>>', code)):
            blocks.extend((start + example.lineno, example.source)
                          for example in _DocumentParser(optionflags).get_examples(code))
        for offset in range(index, stop):
            prose[offset] = '\n'
        index = stop
    blocks.extend((example.lineno, example.source)
                  for example in _DocumentParser(optionflags).get_examples(''.join(prose)))
    if len(blocks) > MAX_IMPORT_RECORDS:
        raise ValueError('Document Python example limit exceeded')
    return sorted(blocks)


def _notebook_cell_tree(source, filename, cell):
    """Parse Python/IPython source without loading a kernel or running magics.

    Transform only an actual syntax-error line. Python strings/comments and
    valid multiline expressions containing ! or % are never rewritten.
    Code-bearing magics retain Python bodies; external/unknown cell languages
    remain explicit coverage gaps instead of being silently discarded.
    """
    lines = source.splitlines(keepends=True)
    magics = []
    for _ in range(min(len(lines) + 1, MAX_IMPORT_RECORDS + 1)):
        try:
            tree = ast.parse(''.join(lines), filename=filename)
            tree.notebook_cell = cell
            tree.notebook_magics = magics
            return tree
        except SyntaxError as exc:
            index = (exc.lineno or 0) - 1
            if not 0 <= index < len(lines):
                raise
            line = lines[index]
            indent = line[:len(line) - len(line.lstrip())]
            value = line.strip()
            match = re.fullmatch(r'(%%?)([A-Za-z_]\w*)(?:\s+(.*))?', value)
            if match:
                marker, name, args = match.groups()
                args = args or ''
                if marker == '%%':
                    if any(part.strip() for part in lines[:index]) or name not in {'time', 'timeit', 'capture', 'prun'}:
                        raise ValueError('Unsupported notebook cell magic: ' + name)
                    # A timeit header can itself contain setup Python. Only
                    # discard known non-code options; never hide that source.
                    if args and not (name == 'timeit' and re.fullmatch(
                            r'(?:(?:-[nrp]\s*\d+|-[qotc])(?:\s+|$))+', args + ' ')
                            or name == 'capture' and re.fullmatch(
                                r'(?:(?:--no-stdout|--no-stderr|--no-display|[A-Za-z_]\w*)(?:\s+|$))+', args + ' ')):
                        raise ValueError('Unsupported notebook cell magic options: ' + name)
                    replacement = ''  # The remaining body is still Python.
                elif name in {'run', 'load', 'loadpy', 'save', 'macro'}:
                    raise ValueError('Notebook magic requires external/dynamic Python source: ' + name)
                elif name in {'time', 'timeit', 'prun', 'debug'}:
                    # Options can carry setup code or change execution semantics.
                    # Preserve uncertainty until an adapter models those options.
                    if not args or args.startswith('-'):
                        raise ValueError('Unsupported notebook Python magic options: ' + name)
                    replacement = args
                elif name in {'load_ext', 'reload_ext'}:
                    if not re.fullmatch(r'[A-Za-z_]\w*(?:\.[A-Za-z_]\w*)*', args):
                        raise ValueError('Notebook extension is not a literal module')
                    replacement = 'import ' + args
                else:
                    # As with a normal run_line_magic call, dynamic behavior is
                    # checked by L3. Neither arguments nor generated code execute.
                    replacement = 'get_ipython().run_line_magic(%r, %r)' % (name, args)
                magics.append({'line': index + 1, 'name': marker + name})
            elif value.startswith('!') and not value.startswith('!='):
                replacement = 'get_ipython().system(%r)' % value.lstrip('!')
                magics.append({'line': index + 1, 'name': '!'})
            else:
                raise
            if value.endswith('\\'):
                raise ValueError('Unsupported continued notebook magic')
            lines[index] = indent + replacement + '\n'
    raise ValueError('Notebook magic limit exceeded')


def _notebook_trees(data, filename):
    notebook = json.loads(data.decode('utf-8-sig'))
    if not isinstance(notebook, dict) or notebook.get('nbformat') != 4:
        raise ValueError('Unsupported notebook schema; nbformat 4 is required')
    metadata = notebook.get('metadata', {})
    if not isinstance(metadata, dict):
        raise ValueError('Invalid notebook metadata')
    kernel, language_info = metadata.get('kernelspec', {}), metadata.get('language_info', {})
    if not isinstance(kernel, dict) or not isinstance(language_info, dict):
        raise ValueError('Invalid notebook language metadata')
    languages = [str(value).lower() for value in (kernel.get('language'), language_info.get('name')) if value]
    if not languages and re.fullmatch(r'python\d*', str(kernel.get('name', '')).lower()):
        languages = ['python']
    if not languages or any(value not in {'python', 'python3'} for value in languages):
        raise ValueError('Notebook Python language is not established')
    cells = notebook.get('cells')
    if not isinstance(cells, list) or len(cells) > MAX_IMPORT_RECORDS:
        raise ValueError('Invalid notebook cells or cell limit exceeded')
    trees = []
    for number, cell in enumerate(cells, 1):
        if not isinstance(cell, dict) or cell.get('cell_type') not in {'code', 'markdown', 'raw'}:
            raise ValueError('Invalid notebook cell %d' % number)
        if cell['cell_type'] != 'code':
            continue
        source = cell.get('source')
        if isinstance(source, list) and all(isinstance(line, str) for line in source):
            source = ''.join(source)
        if not isinstance(source, str):
            raise ValueError('Invalid notebook source in cell %d' % number)
        try:
            trees.append(_notebook_cell_tree(source, filename, number))
        except (SyntaxError, ValueError) as exc:
            raise ValueError('Notebook cell %d: %s' % (number, exc)) from exc
    return trees


def _document_skip_keys(data, observation):
    """Validate content-bound skip identities, never infer skips from RST text."""
    if observation is None:
        return set()
    if (not isinstance(observation, dict) or observation.get('schema_version') != 1
            or observation.get('sha256') != hashlib.sha256(data).hexdigest()
            or not isinstance(observation.get('examples'), list)
            or len(observation['examples']) > MAX_IMPORT_RECORDS):
        raise ValueError('Invalid or stale observed doctest skips')
    keys = set()
    for example in observation['examples']:
        if (not isinstance(example, dict) or type(example.get('line')) is not int or example['line'] < 1
                or not re.fullmatch(r'[a-f0-9]{64}', str(example.get('source_sha256', '')))):
            raise ValueError('Invalid observed doctest example identity')
        key = (example['line'], example['source_sha256'])
        if key in keys:
            raise ValueError('Duplicate observed doctest example identity')
        keys.add(key)
    return keys


def _sphinx_document_code(text, selected, optionflags):
    """Bind Sphinx's selected TestCode to the original lines before parsing it."""
    if not isinstance(selected, list) or len(selected) > MAX_IMPORT_RECORDS:
        raise ValueError('Missing or oversized Sphinx block selection')
    lines = text.expandtabs().splitlines()
    parser = _DocumentParser(optionflags)
    blocks = []
    for item in selected:
        if not isinstance(item, (list, tuple)) or len(item) != 4:
            raise ValueError('Invalid Sphinx block observation')
        anchor, count, kind, digest = item
        if (type(anchor) is not int or not 0 <= anchor <= len(lines)
                or type(count) is not int or not 0 < count <= len(lines)
                or kind not in ('doctest', 'testcode', 'testsetup', 'testcleanup')
                or not isinstance(digest, str) or not re.fullmatch('[a-f0-9]{64}', digest)):
            raise ValueError('Invalid Sphinx block location or identity')
        # A directive points to its header. A plain doctest node can point
        # to its first or last line, depending on the docutils parser.
        starts = []
        for header in (anchor, anchor - 1):
            if 0 <= header < len(lines) and lines[header].lstrip().startswith(('.. ', '```', '~~~', ':::')):
                start = header + 1
                while start < len(lines):
                    line = lines[start]
                    if line.lstrip().startswith(':'):
                        indent = len(line) - len(line.lstrip())
                        start += 1
                        while (start < len(lines) and lines[start].strip()
                               and len(lines[start]) - len(lines[start].lstrip()) > indent):
                            start += 1
                    elif not line.strip():
                        start += 1
                    else:
                        break
                starts.append(start)
        starts.extend((anchor - count + 1, anchor, anchor - count, anchor - 1))
        for start in dict.fromkeys(starts):
            if not 0 <= start <= len(lines) - count:
                continue
            code = textwrap.dedent('\n'.join(line.rstrip() for line in lines[start:start + count]))
            if hashlib.sha256(code.encode('utf-8')).hexdigest() == digest:
                break
        else:
            raise ValueError('Selected Sphinx block does not match source near line %d' % (anchor + 1))
        if kind == 'doctest':
            blocks.extend((start + example.lineno, example.source) for example in parser.get_examples(code))
        else:
            blocks.append((start, code))
    return blocks


def _source_trees(data, filename, document_parsers=None, optionflags=(), document_skips=None, sphinx_blocks=None):
    kind = test_source_kind(filename)
    if kind == 'python':
        return [ast.parse(data, filename=filename)]
    if kind == 'notebook':
        return _notebook_trees(data, filename)
    if kind != 'document':
        raise ValueError('Unsupported static test source format: ' + filename)
    parsers = document_parsers if document_parsers is not None else ['examples']
    if (not isinstance(parsers, list) or not parsers or
            any(parser not in ('doctest', 'examples', 'sphinx') for parser in parsers)):
        raise ValueError('Unsupported document parser observation')
    text = data.decode('utf-8-sig')
    blocks = []
    if 'sphinx' in parsers:
        blocks.extend(_sphinx_document_code(text, sphinx_blocks, optionflags))
    if 'examples' in parsers:
        blocks.extend(_document_code(text, markdown=Path(filename).suffix.lower() in {'.md', '.markdown'},
                                     optionflags=optionflags))
    if 'doctest' in parsers:
        # Pytest's built-in text collector reads the whole file with DocTestParser.
        # Markdown attributes, includes and non-prompt code are prose to this
        # collector. Do not execute them or impose a different document grammar.
        blocks.extend((example.lineno, example.source)
                      for example in _DocumentParser(optionflags).get_examples(text))
    if len(blocks) > MAX_IMPORT_RECORDS:
        raise ValueError('Document Python example limit exceeded')
    skipped = _document_skip_keys(data, document_skips)
    identities = {(offset + 1, hashlib.sha256(code.encode('utf-8')).hexdigest()) for offset, code in blocks}
    if not skipped <= identities:
        raise ValueError('Observed doctest skips do not match independently parsed source examples')
    trees = []
    for offset, code in sorted(set(blocks)):
        if (offset + 1, hashlib.sha256(code.encode('utf-8')).hexdigest()) in skipped:
            continue
        try:
            tree = ast.parse(code, filename=filename)
        except SyntaxError as exc:
            if exc.lineno is not None:
                exc.lineno += offset
            if getattr(exc, 'end_lineno', None) is not None:
                exc.end_lineno += offset
            raise
        ast.increment_lineno(tree, offset)
        trees.append(tree)
    return trees


def scoped_sources(repo: Path, modules: list[str], roots: list[str] | None = None,
                   search_paths: list[Path] | None = None, python_files: list[str] | None = None,
                   phases: dict | None = None, document_parsers: dict | None = None,
                   document_optionflags: dict | None = None, document_skips: dict | None = None,
                   source_files: set | None = None, external_source_files: set | None = None,
                   doctest_globs: list[str] | None = None, import_failure_only_files=(), sphinx_blocks=None):
    """Yield only test entries, conftests and their eager local import closure.

    Directory discovery lists names; unrelated Python files are never parsed.
    No imports or repository code execute while constructing this graph.
    """
    repo = repo.absolute()
    search = search_paths if search_paths is not None else [repo, repo / 'src']
    pending = deque()
    failure_roots = []
    caught_targets = set()
    caught_pending = deque()
    caught_source = False
    seen = {}
    phases = phases if phases is not None else {}
    parsed_bytes = 0

    def test_file(path):
        if path.suffix != '.py' and doctest_globs is not None:
            return _pytest_filename_matches(path, doctest_globs)
        if python_files is None:
            return path.name.startswith('test') or path.name.endswith('_test.py')
        # Pytest matches basenames for simple globs and the whole path for
        # globs containing a separator, including patterns like tests/*test*.py.
        return _pytest_filename_matches(path, python_files)

    def safe_file(path):
        try:
            relative = path.relative_to(repo)
            exists = path.is_file()
            linked = any((repo / Path(*relative.parts[:i])).is_symlink()
                         for i in range(1, len(relative.parts) + 1))
        except (OSError, ValueError):
            return False
        if source_files is not None:
            if relative.as_posix() not in source_files:
                if exists and relative.as_posix() not in (external_source_files or set()):
                    raise ValueError('Dependency import closure has no unique RECORD owner: ' + relative.as_posix())
                return False  # An independently owned distribution is an external import.
            if linked:
                raise ValueError('Dependency import closure traverses a symlink: ' + relative.as_posix())
        return exists and not linked

    def enqueue(path, deferred=False):
        queue = caught_pending if caught_source else pending
        (queue.append if deferred else queue.appendleft)((path, deferred))

    def resolve(module, deferred=False, local=None, *, caught=False):
        if caught and (not failure_roots or deferred or caught_source):
            return
        parts = module.split('.')
        if not all(part.isidentifier() for part in parts):
            return
        for base in ([local] if local is not None else []) + search:
            stem = base.joinpath(*parts)
            target = stem / '__init__.py' if safe_file(stem / '__init__.py') else stem.with_suffix('.py')
            if not safe_file(target):
                continue
            for i in range(1, len(parts)):
                init = base.joinpath(*parts[:i], '__init__.py')
                if safe_file(init):
                    if caught:
                        caught_targets.add(init)
                    else:
                        enqueue(init, deferred)
            if caught:
                caught_targets.add(target)
            else:
                enqueue(target, deferred)
            return

    for module in modules:
        resolve(module)
    for root in (['.'] if roots is None else roots):
        relative = Path(root.split('::', 1)[0])
        if relative.is_absolute() or '..' in relative.parts:
            raise ValueError('Import scan root must stay inside repository')
        target = repo / relative
        if not target.exists() or target.is_symlink():
            continue
        candidates = [target] if safe_file(target) else _python_files(target, doctest_globs or ())
        for path in candidates:
            if path is None:
                yield None
            elif safe_file(path) and (target.is_file() or path.name == 'conftest.py'
                                      or test_file(path)):
                if doctest_globs is not None and test_source_kind(path) == 'document' and document_parsers is not None:
                    # Pytest's text doctest collector uses prompt examples,
                    # not every fenced code block or RST include directive.
                    document_parsers.setdefault(path.relative_to(repo).as_posix(), ['doctest'])
                if root in import_failure_only_files and target == path:
                    failure_roots.append(path)
                else:
                    enqueue(path, test_source_kind(path) in {'document', 'notebook'})
                for parent in [path.parent, *path.parents]:
                    if not _is_relative_to(parent, repo):
                        break
                    for filename in ('__init__.py', 'conftest.py'):
                        ancestor = parent / filename
                        if safe_file(ancestor):
                            enqueue(ancestor)
    while pending or failure_roots or caught_pending:
        if not pending and failure_roots:
            # An importer observed failing is still scanned. Only an explicit
            # catch in the selected closure can make that diagnostic root optional.
            for path in failure_roots:
                (caught_pending if path in caught_targets else pending).append((path, False))
            failure_roots.clear()
        caught_source = not pending
        path, deferred = (caught_pending if caught_source else pending).popleft()
        if path in seen and (seen[path] is False or deferred or caught_source):
            continue
        seen[path] = deferred
        phases[path] = ('notebook_cell' if test_source_kind(path) == 'notebook' else
                        'document_example' if deferred else 'caught_import_error' if caught_source else 'collection')
        yield path
        if len(seen) >= MAX_FILES:
            if pending or failure_roots or caught_pending:
                yield None
            return
        try:
            size = path.stat().st_size
            if size > MAX_FILE_BYTES:
                continue
            parsed_bytes += size
            if parsed_bytes > MAX_SCAN_BYTES:
                yield None
                return
            data = path.read_bytes()
            parsers = (document_parsers or {}).get(path.relative_to(repo).as_posix())
            flags = (document_optionflags or {}).get(path.relative_to(repo).as_posix(), [])
            trees = _source_trees(data, str(path), parsers, flags,
                                  (document_skips or {}).get(path.relative_to(repo).as_posix()),
                                  (sphinx_blocks or {}).get(path.relative_to(repo).as_posix()))
        except (OSError, SyntaxError, ValueError, RecursionError):
            continue
        if test_source_kind(path) == 'document' and (parsers is None or 'examples' in parsers):
            for match in re.finditer(r'(?m)^\s*\.\.\s+(?:include|literalinclude)::\s*([^\r\n]+)',
                                     data.decode('utf-8-sig')):
                name = Path(match.group(1).strip())
                # Resolve parent segments lexically, preserving symlink checks.
                included = Path(os.path.abspath(str(path.parent / name)))
                lexical = path.parent / name
                if (name.is_absolute() or not safe_file(included) or
                        any(parent.is_symlink() for parent in (lexical, *lexical.parents))):
                    yield None
                else:
                    enqueue(included, deferred)
        # Independent examples share import resolution, but not Python syntax.
        tree = ast.Module(body=[node for part in trees for node in part.body])
        visitor = ImportVisitor(str(path))
        visitor.visit(tree)
        for item in visitor.imports:
            caught = item['guards'] == ['caught_import_error']
            if not item['optional'] or caught:
                resolve(item['full_module'], deferred, path.parent if deferred else None, caught=caught)
        # from package import module also imports that submodule when present.
        for node, caught in visitor.from_edges:
            prefix = node.module or ''
            if node.level:
                base = max((base for base in search if _is_relative_to(path, base)),
                           key=lambda base: len(base.parts), default=repo)
                package = list(path.relative_to(base).parts[:-1])
                if node.level > len(package):
                    continue
                prefix = '.'.join(package[:len(package) - node.level + 1] + ([prefix] if prefix else []))
                resolve(prefix, deferred, caught=caught)
            for alias in node.names:
                if alias.name != '*':
                    resolve(prefix + '.' + alias.name, deferred, path.parent if deferred and not node.level else None,
                            caught=caught)


def _static_import_spec(name):
    """Resolve dotted module paths without executing a package initializer.

    Missing paths remain hypotheses: __path__ mutations, custom finders and a
    native runner's other interpreter can supply them during real collection.
    Already initialized aliases (for example os.path) retain their real spec.
    """
    parts = name.split('.')
    if len(parts) > 32:
        return None
    spec = None
    for index in range(len(parts)):
        fullname = '.'.join(parts[:index + 1])
        loaded = sys.modules.get(fullname)
        loaded_spec = vars(loaded).get('__spec__') if isinstance(loaded, types.ModuleType) else None
        if loaded_spec is not None and not getattr(loaded_spec, '_initializing', False):
            spec = loaded_spec
        elif isinstance(loaded, types.ModuleType) and loaded_spec is None:
            # Executed scripts and dynamically supplied modules can be
            # importable from sys.modules without an importlib spec.
            spec = importlib.machinery.ModuleSpec(fullname, loader=None)
            if '__path__' in vars(loaded):
                spec.submodule_search_locations = vars(loaded)['__path__']
        elif index == 0:
            spec = importlib.util.find_spec(fullname)
        else:
            paths = spec.submodule_search_locations if spec is not None else None
            if paths is None:
                return None
            # Use the child basename with explicit paths. A dotted namespace
            # spec otherwise asks sys.modules for an unexecuted parent. We
            # only inspect its locations; this spec is never loaded/executed.
            spec = importlib.machinery.PathFinder.find_spec(parts[index], list(paths))
        if spec is None:
            return None
    return spec


def imports(repo: Path, modules: list[str], timeout: float = 20, roots: list[str] | None = None,
            source: str = '', cwd: str = '.', discovery: dict | None = None,
            runtime_context: dict | None = None) -> dict:
    if repo.is_symlink() or not repo.is_dir():
        raise ValueError('repo must be an existing non-symlink directory')
    repo = repo.absolute()
    context = import_context(repo, source, cwd)
    discovery = discovery or {'strategy': 'legacy_name_patterns'}
    patterns = discovery.get('python_files') if discovery.get('strategy') == 'pytest_python_files' else None
    if patterns is not None and discovery.get('doctest_modules'):
        # Built-in doctest collection imports ordinary modules as well as
        # python_files matches. Keep the declared test filename policy in the
        # receipt, but conservatively scan all Python modules in those roots.
        # Successful L2 observations later reconcile collector exclusions.
        patterns = list(dict.fromkeys([*patterns, '*.py']))
    search = [repo / item['path'] for item in context['search_paths']]
    if runtime_context is not None:
        if (runtime_context.get('python') != sys.executable or runtime_context.get('prefix') != sys.prefix
                or not isinstance(runtime_context.get('sys_path'), list)
                or len(runtime_context['sys_path']) > 256
                or any(not isinstance(p, str) or not Path(p).is_absolute() for p in runtime_context['sys_path'])):
            raise ValueError('Collection import context does not belong to this interpreter')
        context = {**runtime_context, 'mode': 'observed_test_interpreter', 'entry_script': None,
                   'search_paths': context['search_paths']}
        observed_search = []
        for name in discovery.get('source_search_paths', []):
            relative = Path(name)
            if relative.is_absolute() or '..' in relative.parts:
                raise ValueError('Source search path leaves repository')
            if repo / relative not in observed_search:
                observed_search.append(repo / relative)
        search = observed_search + [path for path in search if path not in observed_search]
    scan_roots = []
    for root in roots or ['.']:
        path = Path(root.split('::', 1)[0])
        if path.is_absolute() or '..' in path.parts:
            raise ValueError('Import scan root must stay inside repository')
        scan_roots.append(str(Path(cwd) / path))
    if discovery.get('strategy') == 'collected_test_sources' or (
            discovery.get('strategy') == 'pytest_python_files' and 'roots' in discovery):
        scan_roots = discovery['roots']
    document_parsers = discovery.get('document_parsers', {})
    document_optionflags = discovery.get('document_optionflags', {})
    document_skips = discovery.get('document_skips', {})
    sphinx_blocks = discovery.get('sphinx_blocks', {})
    if context['entry_script'] and context['entry_script'] not in scan_roots:
        scan_roots.append(context['entry_script'])
    findings = []
    syntax_errors = []
    skipped_files = []
    files = 0
    scanned_sources = []
    source_hashes = {}
    scanned_documents = []
    scanned_notebooks = []
    total_bytes = 0
    truncated = bool(discovery.get('diagnostics'))
    progress('imports', scanned_files=0, explicit_total=len(modules))
    last_progress = time.monotonic()
    phases = {}
    for path in scoped_sources(repo, modules, scan_roots, search, patterns, phases, document_parsers,
                               document_optionflags, document_skips,
                               set(discovery['source_files']) if 'source_files' in discovery else None,
                               set(discovery.get('external_source_files', [])),
                               discovery.get('doctest_globs') if discovery.get('strategy') == 'pytest_python_files' else None,
                               discovery.get('import_failure_only_files', ()), sphinx_blocks):
        if time.monotonic() - last_progress >= PROGRESS_INTERVAL:
            progress('imports', scanned_files=files, scanned_bytes=total_bytes)
            last_progress = time.monotonic()
        if path is None:
            truncated = True
            continue
        if files >= MAX_FILES:
            truncated = True
            break
        relative = str(path.relative_to(repo))
        try:
            size = path.lstat().st_size
            if size > MAX_FILE_BYTES or total_bytes + size > MAX_SCAN_BYTES:
                truncated = True
                if len(skipped_files) < 100:
                    skipped_files.append(relative)
                continue
            # O_NOFOLLOW closes the final-component symlink race in the scanner.
            fd = os.open(path, os.O_RDONLY | getattr(os, 'O_NOFOLLOW', 0))
            with os.fdopen(fd, 'rb') as source:
                data = source.read(MAX_FILE_BYTES + 1)
            if len(data) > MAX_FILE_BYTES:
                truncated = True
                continue
            total_bytes += len(data)
            files += 1
            parsers = document_parsers.get(relative)
            flags = document_optionflags.get(relative, [])
            trees = _source_trees(data, relative, parsers, flags, document_skips.get(relative),
                                  sphinx_blocks.get(relative))
            for tree in trees:
                visitor = ImportVisitor(relative)
                if phases.get(path) in {'document_example', 'notebook_cell'}:
                    # Like test-function bodies, examples and their imports run
                    # during L3, where failures and dependency skips stay fatal.
                    visitor.visit_guarded(tree.body, 'deferred_' + phases[path])
                elif phases.get(path) == 'caught_import_error':
                    visitor.guards.append('caught_import_error')
                    visitor.visit(tree)
                else:
                    visitor.visit(tree)
                if hasattr(tree, 'notebook_cell'):
                    for finding in visitor.imports:
                        finding['cell'] = tree.notebook_cell
                remaining = MAX_IMPORT_RECORDS - len(findings)
                findings.extend(visitor.imports[:remaining])
                if visitor.truncated or len(visitor.imports) > remaining:
                    truncated = True
            scanned_sources.append(relative)
            source_hashes[relative] = hashlib.sha256(data).hexdigest()
            if test_source_kind(relative) == 'document':
                scanned_documents.append({'file': relative, 'python_blocks': len(trees),
                                          'parsers': parsers if parsers is not None else ['examples'],
                                          'optionflags': flags,
                                          'skipped_examples': document_skips.get(relative, {}).get('examples', []),
                                          'sha256': hashlib.sha256(data).hexdigest()})
            elif test_source_kind(relative) == 'notebook':
                scanned_notebooks.append({'file': relative, 'code_cells': len(trees),
                    'cells': [{'cell': tree.notebook_cell, 'magics': tree.notebook_magics} for tree in trees],
                    'sha256': hashlib.sha256(data).hexdigest()})
        except (SyntaxError, UnicodeError, RecursionError, ValueError) as exc:
            if len(syntax_errors) < 100:
                syntax_errors.append({'file': relative, 'error': str(exc)[:1000],
                    **({'controller_support': 'document_parser'}
                       if test_source_kind(relative) == 'document' and isinstance(exc, ValueError) else {})})
        except OSError:
            truncated = True
    grouped: dict[str, list[dict]] = {}
    for finding in findings:
        name = finding['full_module']
        if name not in grouped and len(grouped) >= MAX_IMPORT_MODULES:
            truncated = True
            continue
        grouped.setdefault(name, []).append(finding)
    required_missing = []
    optional_missing = []
    spec_errors = []
    old_path = sys.path[:]
    location_budget = MAX_LOCAL_IMPORT_RESOLUTIONS
    if runtime_context is not None:
        sys.path[:] = runtime_context['sys_path']
    else:
        sys.path[:0] = [str(path) for path in search]
    try:
        for name, locations in sorted(grouped.items()):
            try:
                found = _static_import_spec(name) is not None
            except (ImportError, ValueError, AttributeError) as exc:
                spec_errors.append({'module': name, 'error': str(exc)[:1000]})
                continue
            if not found:
                optional = all(location['optional'] for location in locations)
                target = optional_missing if optional else required_missing
                # Pytest may prepend a test module's directory. Record sibling
                # helpers as candidates, without adding paths globally or
                # pretending that static existence proves runtime importability.
                local_candidates = []
                for location in locations:
                    parent = Path(location['file']).parent
                    for relative in (parent / (name + '.py'), parent / name / '__init__.py'):
                        path = repo / relative
                        if (path.is_file() and not any((repo / Path(*relative.parts[:i])).is_symlink()
                                for i in range(1, len(relative.parts) + 1))):
                            local_candidates.append(str(relative))
                # Reconciliation needs every required site, not an eight-site
                # preview. Bound the aggregate evidence and disclose any loss.
                limit = 8 if optional else location_budget
                retained = locations[:limit]
                if not optional:
                    location_budget -= len(retained)
                target.append({'module': name.split('.')[0], 'full_module': name,
                               'resolution_scope': 'static_module_path_not_executed', 'locations': retained,
                               'locations_truncated': len(locations) > len(retained),
                               'local_candidates': list(dict.fromkeys(local_candidates))[:8],
                               'runtime_confirmation_required': True})
    finally:
        sys.path[:] = old_path
    explicit = []
    for module in dict.fromkeys(modules):
        if not re.fullmatch(r'[A-Za-z_]\w*(?:\.[A-Za-z_]\w*)*', module):
            raise ValueError(f'invalid module name: {module!r}')
        # Explicit imports use the same local entry paths as static resolution.
        # Very small caller timeouts can otherwise expire during interpreter
        # startup before the import itself begins. Keep a small bounded startup
        # allowance; long-running imports still time out deterministically.
        import_timeout = max(float(timeout), 2.5)
        progress('imports', module=module, completed=len(explicit), total=len(modules))
        result = command([sys.executable, '-c',
                          'import importlib,json,sys; sys.path[:0] = json.loads(sys.argv[2]); '
                          'importlib.import_module(sys.argv[1])', module,
                          json.dumps([str(path) for path in search])],
                         cwd=str(repo / cwd), timeout=import_timeout,
                         on_progress=lambda elapsed: progress('imports', module=module, elapsed_seconds=elapsed))
        explicit.append({'module': module, **result})
    return {'schema_version': 1, 'kind': 'imports', 'scanned_files': files,
            'python_executable': sys.executable, 'python_prefix': sys.prefix,
            'scanned_sources': scanned_sources,
            'source_hashes': source_hashes,
            'scanned_documents': scanned_documents,
            'scanned_notebooks': scanned_notebooks,
            'source_phases': {str(path.relative_to(repo)): phase for path, phase in phases.items()},
            'scan_scope': 'selected_test_and_explicit_import_closure', 'roots': roots or [],
            'import_context': context,
            'source_discovery': discovery,
            'scanned_bytes': total_bytes, 'scan_truncated': truncated,
            'scan_limits': {'max_files': MAX_FILES, 'max_file_bytes': MAX_FILE_BYTES,
                            'max_scan_bytes': MAX_SCAN_BYTES},
            'unique_top_level_imports': len({name.split('.')[0] for name in grouped}),
            'unique_full_module_imports': len(grouped), 'syntax_errors': syntax_errors,
            'skipped_files': skipped_files, 'spec_errors': spec_errors,
            'required_missing': required_missing, 'optional_missing': optional_missing,
            'explicit': explicit,
            'limitations': ['Static checks resolve full module paths without executing package initializers.',
                            'Unresolved submodules may be supplied by runtime path changes or another interpreter; matching collection receipts are required.',
                            'Dynamic/relative imports, symbols and unexecuted branches are not fully checked.',
                            'Optional/conditional imports are diagnostic, not mandatory dependencies.',
                            'An import name is not necessarily its package distribution name.',
                            'Only explicitly requested modules are imported in isolated child processes.',
                            'Local paths follow literal Python/coverage entries, cwd and repo/src layout fallbacks.',
                            'Shell programs, runner path mutations and nested environments may add unresolved paths.',
                            'Passing these checks is evidence for the tested scope, not complete coverage.']}


# Pytest hook implementation: loaded from a private copy of this file by the child.
def _new_test_report():
    return {'collected': 0, 'passed': 0, 'failed': 0, 'errors': 0, 'skipped': 0,
            'xfailed': 0, 'xpassed': 0, 'deselected': 0, 'failures': [],
            'failures_truncated': False, 'completed': 0, 'report_complete': False,
            'active_test': None, 'skip_reasons': [], 'skip_reasons_truncated': False,
            'timed_out_tests': 0, 'timeouts': [], 'collection_errors': 0, 'collection_skipped': 0,
            'python_hash_seed': os.environ.get('PYTHONHASHSEED')}


_REPORT = _new_test_report()
_PYTEST_CONFIG = None
_PYTEST_PREVIOUS_OWNER = None
_IMPORT_OBSERVER = None
_HTTP_OBSERVER = None


def _http_redact(text):
    # No request headers/cookies are recorded. Redact common credentials in
    # response text and URLs too, before persistence or model-visible excerpts.
    text = re.sub(r'(?i)(https?://)[^/\s@]+@', r'\1[redacted]@', text)
    text = re.sub(r'(?i)(\b(?:authorization|cookie|set-cookie)\s*:\s*)[^\r\n]+',
                  r'\1[redacted]', text)
    text = re.sub(r'(?i)(\b(?:[\w-]*(?:token|password|secret|signature)|api[_-]?key|key|credential|auth)'
                  r'[\"\x27]?\s*[=:]\s*[\"\x27]?)[^\s&\"\x27<>,}]+', r'\1[redacted]', text)
    return text


def _http_fields(value):
    # Never evaluate response properties (requests.content/urllib3.data can
    # consume a stream). Only inspect a normal instance dictionary.
    descriptor = inspect.getattr_static(type(value), '__dict__', None)
    if isinstance(descriptor, types.GetSetDescriptorType):
        try:
            fields = object.__getattribute__(value, '__dict__')
        except AttributeError:
            return {}  # A type's metadata descriptor is not an instance dictionary.
        return fields if type(fields) is dict else {}
    return {}


def _http_url(value):
    # aiohttp stores yarl.URL objects. Convert only that known immutable type;
    # never evaluate an arbitrary response property or user-defined __str__.
    if type(value) is str:
        return value
    if type(value).__name__ == 'URL' and type(value).__module__ in {'yarl', 'yarl._url', 'httpx', 'httpx._urls'}:
        return str(value)
    return None


def _http_request_identity(value):
    """Bounded URL identity, omitting userinfo, every query value and fragments."""
    if type(value) is not str or len(value) > 16384:
        return None
    try:
        parsed = urlsplit(value)
        if parsed.scheme not in {'http', 'https'} or not parsed.hostname:
            return None
        host = parsed.hostname
        host = '[' + host + ']' if ':' in host else host
        if parsed.port is not None:
            host += ':' + str(parsed.port)
    except ValueError:
        return None
    query = '&'.join(part.split('=', 1)[0][:80] + ('=[redacted]' if '=' in part else '')
                     for part in parsed.query.split('&') if part)
    return _http_redact(parsed.scheme + '://' + host + parsed.path + ('?' + query if query else ''))[:4000]


def _http_coroutine_suspended(frame):
    # Legacy tracing reports an await suspension as a "return", and resumption
    # as another "call". Neither is a completed/failed HTTP operation.
    code = frame.f_code
    offset = frame.f_lasti
    if not code.co_flags & (inspect.CO_COROUTINE | inspect.CO_ITERABLE_COROUTINE) or not 0 <= offset < len(code.co_code):
        return False
    operation = dis.opname[code.co_code[offset]]
    # Legacy CPython (including 3.8) backs up f_lasti by one wordcode
    # instruction before reporting a suspended YIELD_FROM to the tracer.
    return (operation in {'YIELD_VALUE', 'YIELD_FROM'} or
            operation == 'LOAD_CONST' and offset + 2 < len(code.co_code)
            and dis.opname[code.co_code[offset + 2]] == 'YIELD_FROM')


def _http_transport(response, connection):
    """Read an existing response socket; never connect, read or retain it."""
    values = _http_fields(response)
    candidates = [_http_fields(connection).get('sock'),
                  _http_fields(values.get('_connection')).get('sock')]
    stream = values.get('fp')
    # http.client may have detached a closing connection before getresponse
    # returns. Its already-open response stream still owns that same socket.
    if type(stream) is io.BufferedReader:
        stream = stream.raw
    if type(stream) is socket.SocketIO:
        candidates.append(_http_fields(stream).get('_sock'))
    for sock in candidates:
        if type(sock) not in (socket.socket, ssl.SSLSocket):
            continue
        try:
            peer = socket.socket.getpeername(sock)
            if not isinstance(peer, tuple) or len(peer) < 2:
                continue
            address = str(ipaddress.ip_address(peer[0]))
            result = {'status': 'observed', 'source': 'same_response_socket',
                      'peer_address': address, 'peer_port': int(peer[1])}
            if isinstance(sock, ssl.SSLSocket):
                context = sock.context
                result['tls'] = {'certificate_verification': {
                    ssl.CERT_NONE: 'disabled', ssl.CERT_OPTIONAL: 'optional',
                    ssl.CERT_REQUIRED: 'required'}.get(context.verify_mode, 'unknown'),
                    'check_hostname': bool(context.check_hostname),
                    'server_hostname': _http_redact(str(sock.server_hostname or '')[:253])}
            return result
        except (OSError, ValueError, TypeError, AttributeError):
            continue
    return {'status': 'unavailable', 'reason': 'No observable connected socket at the client return'}


def _http_proxy_environment():
    return {'scope': 'same_test_process_at_client_return',
            'configured_keys': [key for key in ('HTTP_PROXY', 'HTTPS_PROXY', 'ALL_PROXY', 'NO_PROXY',
                'http_proxy', 'https_proxy', 'all_proxy', 'no_proxy') if os.environ.get(key)],
            'values_recorded': False, 'layer': 'application_environment',
            'routing_verified': False,
            'limitations': ['Empty variables do not exclude Docker Desktop, system or transparent proxies.',
                            'NO_PROXY and trust_env only affect clients that honor them.']}


def _http_proxy_messages(text):
    # Attribute only explicit diagnostic language. A 5xx or a peer IP alone
    # does not identify a proxy, nor prove which component produced a reply.
    records = []
    for match in re.finditer(r'(?i)(?:static system HTTP proxy|(?:HTTP|HTTPS|SOCKS) proxy)\s+https?://[^\s,;]+', text):
        quote = _http_redact(match.group(0))[:1000]
        records.append({'layer': 'host_system' if 'system' in quote.lower() else 'unspecified_proxy',
                        'source': 'explicit_runtime_message', 'quote': quote,
                        'routing_verified': False})
        if len(records) == 8:
            break
    return records


def _http_snapshot_path():
    destination = os.environ.get('REPO_ENV_PROBE_REPORT')
    return Path(destination).with_name(f'http-{os.getpid()}.json') if destination else None


_RUNTIME_PROVENANCE = None
_ACTIVE_UNITTEST = None


def _runtime_owner():
    parent = _REPORT.get('active_test')
    child = getattr(_ACTIVE_UNITTEST, '_subtest', None)
    return {'parent_nodeid': parent, 'nodeid': child.id() if child is not None else parent,
            'selection_sha256': _REPORT.get('selection_sha256'),
            'session': _REPORT.get('native_session'), 'python': sys.executable}


def _command_identity(value):
    if type(value) is str or type(value) in (list, tuple) and all(type(x) is str for x in value):
        return hashlib.sha256(json.dumps(value, ensure_ascii=True).encode()).hexdigest()
    return None


def _runtime_file_state(root, name, limit=1024 * 1024):
    try:
        with SourceTree(root) as tree:
            before = tree.stat(name)
            if not stat.S_ISREG(before.st_mode) or before.st_nlink != 1 or before.st_mode & 0o7000:
                raise ValueError('Special, linked or privileged file')
            data = tree.read_bytes(name, limit)
            after = tree.stat(name)
            identity = lambda value: (value.st_dev, value.st_ino, value.st_size, value.st_mtime_ns,
                                      value.st_ctime_ns, value.st_mode, value.st_nlink)
            if identity(before) != identity(after):
                raise ValueError('File changed during observation')
            return {'sha256': hashlib.sha256(data).hexdigest(), 'bytes': len(data),
                    'mode': stat.S_IMODE(after.st_mode)}
    except FileNotFoundError:
        return {'absent': True}
    except (OSError, ValueError):
        return {'unverified': True}


class _RuntimeProvenance:
    """Bounded process/file observations; never an authority to admit new code.

    Audit open events are requests, not successful writes. Completed pathlib
    writes have separate return receipts. Unsupported writers, file-descriptor
    paths, native writes and unmatched processes remain explicitly unknown.
    """
    def __init__(self, folder, root):
        self.folder, self.root, self.pid = Path(folder), Path(root).absolute(), os.getpid()
        self.busy = False
        self.remaining_bytes = 8_000_000
        self.fixture_budget = 32 * 1024 * 1024
        self.pending_fixtures = {}
        self.report = _REPORT
        self.owner = _runtime_owner
        self.owner_thread = threading.get_ident()
        self.path = self.folder / ('runtime-' + str(self.pid) + '-' + str(time.monotonic_ns()) + '.json')
        manifest = Path(__file__).with_name('source-manifest.json')
        self.manifest = json.loads(_bounded_text(manifest, 16_000_000)) if manifest.is_file() else {}
        self.record = {'schema_version': 1, 'process_instance': self.path.stem, 'pid': self.pid,
            'parent_pid': os.getppid(), 'invocation_id': os.environ.get('REPO_ENV_INVOCATION_ID'),
            'python': sys.executable, 'prefix': sys.prefix, 'source_root': str(self.root),
            'manifest_sha256': _ci_digest(self.manifest), 'started_at': time.monotonic(),
            'argv': _ChildProcessObserver.argv(getattr(sys, 'orig_argv', sys.argv)),
            'files': {}, 'launches': [], 'complete': True, 'file_observation_complete': True,
            'launch_observation_complete': True, 'exited': False,
            'limits': {'files': 256, 'operations_per_file': 32, 'launches': 512, 'source_read_bytes': 8_000_000},
            'limitations': ['Python audit requests do not prove successful writes.',
                'Native/other-thread writers and unsupported process trees remain unknown.',
                'File provenance does not authorize generated source or waive integrity checks.']}
        self.record['parent_birth'] = (_process_activity(os.getppid()) or {}).get('birth_ticks')
        sys.addaudithook(self.audit)
        self.install_writes()
        atexit.register(self.finish)
        self.save()

    def relative(self, name):
        if type(name) not in (str, bytes, type(self.root)):
            return None
        path = Path(os.path.abspath(os.fsdecode(name)))
        if not _is_relative_to(path, self.root):
            return None
        relative = path.relative_to(self.root).as_posix()
        if set(Path(relative).parts) & {'__pycache__', '.venv', 'venv', '.tox', '.nox', 'node_modules'}:
            return None
        return relative

    def state(self, name):
        if self.remaining_bytes <= 0:
            self.record['file_observation_complete'] = False
            return {'unverified': 'source_read_budget'}
        state = _runtime_file_state(self.root, name, min(1024 * 1024, self.remaining_bytes))
        self.remaining_bytes -= state.get('bytes', 0)
        if state.get('unverified'):
            self.record['file_observation_complete'] = False
        return state

    def producer(self):
        frame, sites = sys._getframe(2), []
        for _ in range(32):
            if frame is None or len(sites) >= 4:
                break
            name = self.relative(frame.f_code.co_filename)
            expected = self.manifest.get('files', {}).get(name, {})
            if name and expected.get('sha256'):
                state = self.state(name)
                sites.append({'path': name, 'line': frame.f_lineno, 'sha256': state.get('sha256'),
                    'manifest_match': state.get('sha256') == expected['sha256']})
            frame = frame.f_back
        return sites

    def entry(self, name):
        files = self.record['files']
        if name not in files:
            if len(files) >= 256:
                self.record['file_observation_complete'] = False
                return None
            files[name] = {'initial': self.state(name), 'operations': [], 'loads': [],
                           'protected_source': name in self.manifest.get('files', {})}
        return files[name]

    def operation(self, name, kind, **details):
        entry = self.entry(name)
        if entry is not None:
            if len(entry['operations']) >= 32:
                entry['operations_truncated'] = True
                self.record['file_observation_complete'] = False
                return
            if ((entry['protected_source'] and fixture_text_path(name))
                    or (not entry['protected_source'] and entry['initial'] == {'absent': True}
                        and Path(name).suffix.lower() in {'.yaml', '.yml'})):
                self.observe_fixture(name, kind, entry)
            if (kind == 'os.remove' and entry['protected_source'] and _fixture_directory(name)
                    and Path(name).suffix.lower() in _ARTIFACT_COMPRESSION_FORMATS):
                details['fixture_owner'] = self.fixture_owner(self.observed_owner())
            entry['operations'].append({'kind': kind, 'at': time.monotonic(),
                'thread': threading.get_ident(), 'owner': self.observed_owner(), 'producer': self.producer(), **details})

    def fixture_state(self, name):
        # Keep these before/after observations independent of diagnostic stack sampling.
        try:
            data, state = _artifact_file(self.root, name, min(self.fixture_budget, 1024 * 1024))
            self.fixture_budget -= len(data)
            if data.startswith(b'#!') or any(c < 32 and c not in (9, 10, 13) for c in data):
                return None
            data.decode('utf-8')
            return state
        except FileNotFoundError:
            return {'absent': True}
        except (OSError, ValueError):
            return None

    def observe_fixture(self, name, kind, entry):
        """Bind a data change to the interval in which an original test owned it."""
        if entry.get('fixture_observation_invalid'):
            return
        allowed = {'write_open_request', 'os.remove', 'write_text_entered', 'write_text_returned',
                   'write_bytes_entered', 'write_bytes_returned'}
        witness = self.fixture_owner(self.observed_owner()) if kind in allowed else None
        if witness is None:
            entry['fixture_observation_invalid'] = True
            return
        pending = self.pending_fixtures.get(name)
        if pending:
            if pending['nodeid'] != witness['nodeid']:
                entry['fixture_observation_invalid'] = True
            return
        spans = entry.setdefault('fixture_spans', [])
        if len(spans) >= 32:
            entry['fixture_observation_invalid'] = True
            return
        span = {**witness, 'before': self.fixture_state(name)}
        spans.append(span)
        self.pending_fixtures[name] = span

    def fixture_owner(self, owner):
        node = owner.get('nodeid')
        if not isinstance(node, str) or not owner.get('selection_sha256') or not self.fixture_budget:
            return None
        source = node.split('::', 1)[0]
        expected = self.manifest.get('files', {}).get(source, {}).get('sha256')
        if not expected or not source.endswith('.py'):
            return None
        frame = sys._getframe(1)
        for _ in range(64):
            if frame is None:
                return None
            if self.relative(frame.f_code.co_filename) == source:
                break
            frame = frame.f_back
        else:
            return None
        state = _runtime_file_state(self.root, source, min(self.fixture_budget, 1024 * 1024))
        self.fixture_budget -= state.get('bytes', 0)
        if state.get('sha256') == expected:
            return {'nodeid': node, 'selection_sha256': owner['selection_sha256'], 'source_sha256': expected}
        return None

    def finish_fixtures(self, node):
        self.busy = True
        try:
            for name, span in self.pending_fixtures.items():
                if span['nodeid'] == node:
                    span['after'] = self.fixture_state(name)
        finally:
            self.pending_fixtures.clear()
            self.busy = False

    def observed_owner(self):
        return self.owner() if threading.get_ident() == self.owner_thread else {'unverified_thread': True}

    def audit(self, event, args):
        if self.busy or os.getpid() != self.pid:
            return
        self.busy = True
        try:
            if event == 'open':
                path, mode, flags = args
                if (isinstance(flags, int) and flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC)
                        or isinstance(mode, str) and any(c in mode for c in 'wax+')):
                    name = self.relative(path)
                    if name:
                        self.operation(name, 'write_open_request', successful_write_verified=False)
            elif event in {'os.rename', 'os.remove', 'os.rmdir', 'os.symlink', 'os.link'}:
                for path in args[:2] if event in {'os.rename', 'os.symlink', 'os.link'} else args[:1]:
                    name = self.relative(path)
                    if name:
                        self.operation(name, event, successful_write_verified=False)
            elif event in {'compile', 'exec'}:
                name = self.relative(args[1] if event == 'compile' else getattr(args[0], 'co_filename', ''))
                entry = self.record['files'].get(name)
                if entry is not None:
                    if len(entry['loads']) >= 32:
                        self.record['file_observation_complete'] = False
                    else:
                        state = self.state(name)
                        source = args[0] if event == 'compile' else None
                        digest = None
                        if type(source) is bytes and len(source) <= self.remaining_bytes:
                            digest = hashlib.sha256(source).hexdigest()
                            self.remaining_bytes -= len(source)
                        elif type(source) is bytes:
                            self.record['file_observation_complete'] = False
                        entry['loads'].append({'kind': event, 'at': time.monotonic(),
                            'state': state, 'owner': self.observed_owner(),
                            'compiled_bytes_match': digest == state.get('sha256') if digest else None,
                            'scope': 'compile_input' if event == 'compile' else 'execution_filename'})
        except Exception:
            self.record['file_observation_complete'] = False
        finally:
            self.busy = False

    def install_writes(self):
        def wrap(original, method):
            @functools.wraps(original)
            def write(path, *args, **kwargs):
                observer = getattr(sys, '_repo_env_runtime_provenance', None)
                name = observer.relative(path) if observer and os.getpid() == observer.pid and not observer.busy else None
                if name:
                    observer.busy = True
                    try:
                        observer.operation(name, method + '_entered')
                    except Exception:
                        observer.record['file_observation_complete'] = False
                    finally:
                        observer.busy = False
                result = original(path, *args, **kwargs)
                if name:
                    observer.busy = True
                    try:
                        observer.operation(name, method + '_returned', successful_write_verified=True,
                            returned=result, state=observer.state(name))
                    except Exception:
                        observer.record['file_observation_complete'] = False
                    finally:
                        observer.busy = False
                return result
            write._repo_env_provenance = True
            return write
        for method in ('write_text', 'write_bytes'):
            original = getattr(Path, method)
            if not getattr(original, '_repo_env_provenance', False):
                setattr(Path, method, wrap(original, method))

    def save(self):
        if os.getpid() != self.pid:
            return
        previous, self.busy = self.busy, True
        try:
            temporary = self.path.with_suffix('.tmp')
            temporary.write_text(json.dumps(self.record, ensure_ascii=True))
            temporary.replace(self.path)
        except Exception:
            self.record['complete'] = False
        finally:
            self.busy = previous

    def finish(self):
        if os.getpid() != self.pid:
            return
        self.busy = True
        try:
            for name, entry in self.record['files'].items():
                entry['final'] = self.state(name)
            self.record.update(exited=True, ended_at=time.monotonic())
            self.record['source_bytes_observed'] = 8_000_000 - self.remaining_bytes
            self.save()
        finally:
            self.busy = False


def _start_runtime_provenance():
    global _RUNTIME_PROVENANCE
    folder = os.environ.get('REPO_ENV_STARTUP_REPORTS')
    root = os.environ.get('REPO_ENV_SOURCE_ROOT')
    if not folder or not root:
        return
    try:
        observer = getattr(sys, '_repo_env_runtime_provenance', None)
        if observer is None or observer.pid != os.getpid():
            observer = _RuntimeProvenance(folder, root)
            sys._repo_env_runtime_provenance = observer
        observer.report, observer.owner = _REPORT, _runtime_owner
        _RUNTIME_PROVENANCE = observer
    except Exception:
        pass  # Missing receipts never establish file or process ownership.


def _runtime_records(folder):
    records, complete, remaining = [], True, 16_000_000
    paths = list(islice(Path(folder).glob('runtime-*.json'), 1025))
    complete = len(paths) <= 1024
    for path in paths[:1024]:
        try:
            size = path.stat().st_size
            if path.is_symlink() or size > min(1_000_000, remaining):
                raise ValueError('Runtime provenance limit')
            remaining -= size
            value = json.loads(path.read_text())
            if (value.get('schema_version') != 1 or value.get('process_instance') != path.stem
                    or not isinstance(value.get('files'), dict) or not isinstance(value.get('launches'), list)
                    or any(not isinstance(item, dict) for item in value['launches'])
                    or any(not isinstance(item, dict) or not isinstance(item.get('operations'), list)
                           or not isinstance(item.get('loads'), list) for item in value['files'].values())):
                raise ValueError('Unbound runtime provenance')
            records.append(value)
            complete &= (value.get('complete') is True and value.get('exited') is True
                and value.get('file_observation_complete') is True and value.get('launch_observation_complete') is True)
        except (OSError, ValueError, TypeError, AttributeError):
            complete = False
    return records, bool(complete)


def _runtime_child_matches(record, child):
    if (not isinstance(record, dict) or not isinstance(child, dict)
            or not isinstance(record.get('invocation_id'), str) or not record['invocation_id']
            or child.get('invocation_id') != record['invocation_id']
            or any(type(item.get(key)) is not int or item[key] <= 0
                   for item in (record, child) for key in ('pid', 'parent_pid'))
            or any(type(value) not in (float, int) for value in (
                record.get('started_at'), record.get('ended_at'), child.get('started_at')))
            or not record['started_at'] <= child['started_at'] <= record['ended_at']):
        return False
    direct = child.get('pid') == record.get('pid') and child.get('parent_pid') == record.get('parent_pid')
    shell = (record.get('shell') is True and record.get('single_shell_command') is True
             and child.get('parent_pid') == record.get('pid')
             and (not record.get('process_birth_ticks') or child.get('parent_birth') == record['process_birth_ticks']))
    return direct or shell


def _runtime_provenance_result(folder, result, source_root):
    records, complete = _runtime_records(folder)
    launches = [launch for record in records for launch in record.get('launches', [])]
    root = Path(source_root).absolute()
    remaining_bytes = 16_000_000
    files = []
    for record in records:
        if record.get('source_root') != str(root):
            complete = False
            continue
        parents = [launch for launch in launches if _runtime_child_matches(launch, record)]
        owner = parents[0].get('owner') if len(parents) == 1 else None
        for path, entry in record.get('files', {}).items():
            if len(files) >= 4096:
                complete = False
                break
            if remaining_bytes <= 0:
                complete = False
                final = {'unverified': 'source_read_budget'}
            else:
                final = _runtime_file_state(root, path, min(1024 * 1024, remaining_bytes))
                remaining_bytes -= final.get('bytes', 0)
                if final.get('unverified'):
                    complete = False
            writes = [event for event in entry.get('operations', []) if event.get('successful_write_verified')]
            producer = bool(writes and all(event.get('producer') and
                all(site.get('manifest_match') is True for site in event['producer']) for event in writes))
            completed = bool(writes and writes[-1].get('state') == entry.get('final') == final and final.get('sha256'))
            loads = entry.get('loads', [])
            stable_loads = all(load.get('state') == final and load.get('compiled_bytes_match') is not False for load in loads)
            phase = ('test_execution' if owner or any(event.get('owner', {}).get('nodeid')
                     for event in entry.get('operations', [])) else 'outside_observed_test')
            verified = (record.get('complete') is True and record.get('exited') is True
                and record.get('file_observation_complete') is True
                and producer and completed and stable_loads and phase == 'test_execution'
                and not any(event.get('owner', {}).get('unverified_thread') for event in entry.get('operations', [])))
            files.append({'path': path, 'process_instance': record['process_instance'],
                'python': record.get('python'), 'pid': record.get('pid'),
                'manifest_sha256': record.get('manifest_sha256'),
                'inherited_test_owner': owner, 'process_complete': record.get('exited') is True,
                **entry, 'phase': phase, 'execution_end_state': final,
                'verification': {'status': 'verified_observation' if verified else 'partial',
                    'producer_bound': producer, 'completed_write_matches_final': completed,
                    'loads_match_final': stable_loads if loads else None, 'acceptance_waived': False}})
    result['generated_file_provenance'] = {'schema_version': 1, 'complete': complete,
        'completeness_scope': 'captured_python_receipts_not_all_filesystem_writers',
        'selection_sha256': result.get('selection_sha256'), 'files': files,
        'instruction': 'Requests, completed writes, compile inputs and final file identities are distinct observations. '
            'Unmatched writers and missing receipts remain unknown; these records do not authorize new source.'}


class _ChildProcessObserver:
    """Observe existing subprocess calls; never poll, wait, redirect or read pipes.

    The HTTP observer supplies Python-only callbacks on the owning test thread.
    Weak references cannot keep a Popen alive or change its cleanup behavior.
    A launch proves neither interpreter identity nor consumed configuration.
    """
    METHODS = {'_execute_child', '_handle_exitstatus', 'wait', 'poll', 'communicate'}
    LIMIT = 32

    def __init__(self, nodeid):
        self.nodeid, self.pid = nodeid, os.getpid()
        self.records, self.objects = [], {}
        self.command_observations = {}
        self.dropped = 0
        self.error = None

    @staticmethod
    def argv(value):
        if type(value) not in (list, tuple):
            return {'argv': [], 'argv_unavailable': 'Opaque command; no shell parsing or repr evaluation'}
        result, secret = [], False
        for arg in value[:64]:
            if type(arg) is not str:
                result.append('[non-string argument]')
                secret = False
                continue
            result.append('[redacted]' if secret else _http_redact(arg)[:1000])
            secret = bool(re.search(r'(?i)^--?(?:[\w-]*(?:token|password|secret|credential)|api[-_]?key|key|auth)$', arg))
            # Inline code and shell scripts can contain arbitrary credentials.
            if arg in {'-c', '-Command', '-EncodedCommand'}:
                secret = True
        return {'argv': result, 'argv_truncated': len(value) > 64 or
                any(type(arg) is str and len(arg) > 1000 for arg in value[:64])}

    def observe(self, frame, event, value):
        if os.getpid() != self.pid:
            return  # A fork must not inherit its parent's test attribution.
        local = frame.f_locals
        process = local.get('self')
        fields = _http_fields(process)
        method = frame.f_code.co_name
        entry = self.objects.get(id(process))
        record = entry[1] if entry and entry[0]() is process else None
        if method == '_execute_child' and event == 'call':
            raw_command = fields.get('args')
            single_shell = False
            if type(raw_command) is str and not re.search(r'[\n\r`$|;&<>(){}]', raw_command):
                try:
                    words = shlex.split(raw_command)
                    single_shell = bool(words and words[0] != '!')
                except ValueError:
                    pass
            record = {**self.argv(local.get('args')), 'parent_pid': self.pid,
                'owner': _runtime_owner(), 'command_sha256': _command_identity(fields.get('args')),
                'invocation_id': os.environ.get('REPO_ENV_INVOCATION_ID'),
                'cwd': _http_redact(local['cwd'])[:2000] if type(local.get('cwd')) is str else None,
                'cwd_source': 'explicit' if local.get('cwd') is not None else 'inherited',
                'shell': local.get('shell') is True, 'started_at': time.monotonic(),
                'single_shell_command': single_shell,
                'launch_status': 'entered', 'returncode': None}
            if local.get('cwd') is None:
                record['cwd'] = _http_redact(os.getcwd())[:2000]
            executable = local.get('executable')
            if type(executable) is str:
                record['requested_executable'] = _http_redact(executable)[:2000]
            env = local.get('env')
            record['environment'] = {'inherited': env is None, 'values_recorded': False}
            if type(env) is dict:
                keys = [k for k in env if type(k) is str]
                record['environment'].update(keys=sorted(keys)[:128], truncated=len(keys) > 128)
            self.records.append(record)
            key = (record.get('command_sha256'), record['owner'].get('nodeid'))
            if key in self.command_observations or len(self.command_observations) < 20000:
                self.command_observations[key] = self.command_observations.get(key, 0) + 1
            if _RUNTIME_PROVENANCE is not None:
                launches = _RUNTIME_PROVENANCE.record['launches']
                if len(launches) < 512:
                    launches.append(record)
                else:
                    _RUNTIME_PROVENANCE.record['launch_observation_complete'] = False
            self.objects[id(process)] = (weakref.ref(process), record)
            if len(self.records) > self.LIMIT:
                victim = self.records.pop(0)
                self.objects = {key: item for key, item in self.objects.items() if item[1] is not victim}
                self.dropped += 1
        if record is None or event != 'return':
            return
        pid, returncode = fields.get('pid'), fields.get('returncode')
        if type(pid) is int and pid > 0:
            record.update(pid=pid, launch_status='started')
            if method == '_execute_child':
                activity = _process_activity(pid)
                if activity is not None and activity['parent_pid'] == self.pid:
                    record['process_birth_ticks'] = activity['birth_ticks']
        elif method == '_execute_child':
            record['launch_status'] = 'no_child_pid_observed'
        if type(returncode) is int:
            record.update(returncode=returncode, returncode_source='observed_Popen_returncode')
            record.setdefault('ended_at', time.monotonic())
        if method == 'communicate' and type(value) is tuple and len(value) == 2:
            for name, output in zip(('stdout', 'stderr'), value):
                if type(output) not in (str, bytes):
                    continue
                excerpt = output[:4000]
                if type(excerpt) is bytes:
                    excerpt = excerpt.decode('utf-8', errors='replace')
                record[name] = {'text': _http_redact(excerpt), 'truncated': len(output) > 4000,
                                'source': 'already_consumed_communicate_result'}
        if _RUNTIME_PROVENANCE is not None:
            _RUNTIME_PROVENANCE.save()

    def snapshot(self, phase, *, backend=None, error=None, exception=None, nodeid=None):
        records = copy.deepcopy(self.records)
        if exception is not None:
            _observe_git_heads(records, nodeid or self.nodeid)
        for record in records:
            if record.get('process_birth_ticks') and record.get('returncode') is None:
                activity = _process_activity(record.get('pid'))
                if (activity and activity['parent_pid'] == self.pid and
                        activity['birth_ticks'] == record['process_birth_ticks']):
                    record['activity'] = activity
                    record['activity_observed_at'] = time.monotonic()
        attributed = []
        if isinstance(exception, subprocess.CalledProcessError):
            matches = [r for r in records if r.get('command_sha256')
                and r['command_sha256'] == _command_identity(exception.cmd)
                and r.get('returncode') == exception.returncode and exception.returncode != 0
                and r.get('owner', {}).get('nodeid') == (nodeid or self.nodeid)]
            unique = (len(matches) == 1 and self.command_observations.get(
                (matches[0]['command_sha256'], nodeid or self.nodeid)) == 1)
            if unique and _RUNTIME_PROVENANCE is not None:
                children, _ = _runtime_records(_RUNTIME_PROVENANCE.folder)
                launch = matches[0]
                for child in children:
                    if (_runtime_child_matches(launch, child) and child.get('exited') is True
                            and child.get('complete') is True and child.get('failure')):
                        cause = copy.deepcopy(child['failure'])
                        trace_path = _RUNTIME_PROVENANCE.folder / (child['process_instance'] + '.trace')
                        try:
                            if trace_path.is_symlink():
                                raise ValueError('Linked child traceback')
                            trace = _bounded_text(trace_path, 16_000_000)
                            if hashlib.sha256(trace.encode()).hexdigest() != cause.get('trace_file_sha256'):
                                raise ValueError('Child traceback identity changed')
                            diagnostic = _archive_failure(nodeid or self.nodeid, 'child_execution', 'failed', trace, [],
                                exception_tree=cause.get('exception_tree'), owner={
                                    'python': child['python'], 'environment': child.get('prefix'),
                                    'process_instance': child['process_instance'],
                                    'parent_nodeid': self.nodeid, 'error_ownership': 'observed_child_process'})
                            if diagnostic:
                                cause['diagnostic_id'] = diagnostic
                        except (OSError, ValueError):
                            cause['full_trace_unavailable'] = True
                        attributed.append({'relation': 'exception_in_failed_command',
                            'parent_nodeid': self.nodeid, 'nodeid': nodeid or self.nodeid,
                            'parent_python': sys.executable, 'python': child['python'],
                            'environment': child.get('prefix'), 'process_instance': child['process_instance'],
                            'pid': child['pid'], 'parent_pid': child['parent_pid'],
                            'command_sha256': launch['command_sha256'], 'command_returncode': launch['returncode'],
                            'invocation_id': launch.get('invocation_id'),
                            'binding': 'unique_observed_launch_and_child_lifetime',
                            'matching_launch_count': 1,
                            'process_identity': {key: child.get(key) for key in (
                                'pid', 'parent_pid', 'invocation_id', 'started_at', 'parent_birth', 'exited', 'complete')},
                            'failure': cause, 'packages': child.get('packages', {}),
                            'packages_complete': child.get('packages_complete', False)})
        return {'scope': 'test_thread_subprocess_calls', 'nodeid': self.nodeid, 'parent_nodeid': self.nodeid, 'phase': phase,
            'python': sys.executable, 'parent_pid': self.pid, 'processes': records,
            'attributed_failures': attributed,
            'dropped_processes': self.dropped, 'truncated': bool(self.dropped),
            'observation_backend': backend, 'observation_error': error or self.error,
            'limitations': ['Only subprocess calls observed on the test thread are attributed; other threads and grandchildren are unknown.',
                'Requested argv/environment do not prove the resolved interpreter, loaded configuration or successful readiness.',
                'No extra pipe reads or waits. Missing exit status/output is unknown; expected failing children are not test failures.']}


class _BrowserLinks:
    """Observe replies to existing Playwright commands; never query the browser."""
    MAX_LINKS = 256
    MAX_PAGES = 4
    LOCAL_CONTENT = {'fulfill', 'setContent', 'redirectNavigationRequest'}
    COMMANDS = {'goto', 'querySelectorAll', 'getAttribute'} | LOCAL_CONTENT

    def __init__(self):
        self.pages = []
        self.local_content = False
        self.frames = weakref.WeakKeyDictionary()
        self.elements = weakref.WeakKeyDictionary()
        self.pending = 0
        self.path_chars = 0
        self.incomplete = False

    @staticmethod
    def url_path(value):
        # Retain URL paths only, including for relative hrefs. Do not persist
        # credentials, query keys/values, fragments, or non-HTTP payloads.
        if type(value) is not str or len(value) > 4096:
            return None
        value = value.strip().split('#', 1)[0].split('?', 1)[0]
        parsed = urlsplit(value)
        if parsed.scheme or parsed.netloc:
            if parsed.scheme and parsed.scheme not in {'http', 'https'}:
                return None
            identity = _http_request_identity(value if parsed.scheme else 'https:' + value)
            return identity if parsed.scheme or identity is None else identity[len('https:'):]
        return _http_redact(value)

    def watch(self, observer, frame, callback):
        local = frame.f_locals
        method = local.get('method')
        if method not in self.COMMANDS or _REPORT.get('active_test_phase') != 'call':
            return
        if method in self.LOCAL_CONTENT:
            self.local_content = True
            return
        owner = local.get('object')
        fields = _http_fields(owner)
        params = local.get('params')
        if type(params) is not dict:
            return
        if method == 'getAttribute':
            if params.get('name') != 'href' or owner not in self.elements:
                return
        elif fields.get('_type') != 'Frame' or (method == 'querySelectorAll'
                and (owner not in self.frames or params.get('selector') not in ('a', 'a[href]'))):
            return
        future = _http_fields(callback).get('future')
        if future is None or self.pending >= self.MAX_LINKS:
            self.incomplete = True
            return
        sites = observer.sites(frame) if method != 'getAttribute' else []
        if not sites and method != 'getAttribute':
            # Sync Playwright switches greenlets. Its task retains the stack
            # captured at the original API call, before that switch.
            stack = getattr(local.get('task'), '__pw_stack__', None)
            if type(stack) is list and stack and isinstance(stack[0], inspect.FrameInfo):
                sites = observer.sites(stack[0].frame)
        if method == 'goto':
            if len(self.pages) >= self.MAX_PAGES:
                self.incomplete = True
                self.frames.pop(owner, None)
                return
            page = {'requested_url': self.url_path(params.get('url')), 'call_sites': sites,
                    'queries': [], 'status': None, 'main_frame': fields.get('_parent_frame', False) is None}
            page['navigation_url_redacted'] = page['requested_url'] != params.get('url')
            self.pages.append(page)
            self.frames[owner] = page
        elif method == 'querySelectorAll':
            page = self.frames[owner]
            if len(page['queries']) >= 2:
                self.incomplete = True
                return
            query = {'selector': params['selector'], 'document_url': self.url_path(fields.get('_url')),
                     'element_count': None, 'hrefs': {}, 'call_sites': sites}
            page['queries'].append(query)
        else:
            query, index = self.elements[owner]
        self.pending += 1

        def completed(done):
            self.pending -= 1
            if _HTTP_OBSERVER is not observer or _REPORT.get('active_test_phase') != 'call':
                self.incomplete = True
                return
            try:
                # Look only at a successful asyncio Future's stored result.
                # Calling exception()/result() can mark a failed future retrieved.
                reply = getattr(done, '_result', None)
                if type(reply) is not dict:
                    self.incomplete = True
                elif method == 'goto':
                    response = _http_fields(_http_fields(reply.get('response')).get('_object'))
                    meta = response.get('_initializer', {})
                    request = _http_fields(response.get('_request')).get('_initializer', {})
                    final = self.url_path(meta.get('url'))
                    page['navigation_url_redacted'] |= final != meta.get('url')
                    page.update(status=meta.get('status'), final_url=final,
                                method=request.get('method'), from_service_worker=meta.get('fromServiceWorker'))
                elif method == 'querySelectorAll':
                    elements = reply.get('elements')
                    if type(elements) is not list:
                        self.incomplete = True
                        return
                    query['element_count'] = len(elements)
                    if len(self.elements) + len(elements) > self.MAX_LINKS:
                        self.incomplete = True
                        return
                    for pos, channel in enumerate(elements):
                        element = _http_fields(channel).get('_object')
                        if element is None or element in self.elements:
                            self.incomplete = True
                            continue
                        self.elements[element] = (query, pos)
                else:
                    value = reply.get('value')
                    if value is not None and (type(value) is not str or len(value) > 4096):
                        self.incomplete = True
                    path = self.url_path(value)
                    reads = query['hrefs']
                    self.path_chars += len(path or '')
                    if self.path_chars > 32768:
                        self.incomplete = True
                        return
                    if index in reads and reads[index] != path:
                        self.incomplete = True
                    reads[index] = path
            except Exception:
                self.incomplete = True

        future.add_done_callback(completed)

    def snapshot(self):
        pages = copy.deepcopy(self.pages)
        for page in pages:
            for query in page['queries']:
                values = query.pop('hrefs')
                query.update(hrefs_read=len(values), href_paths=list(dict.fromkeys(values.values())))
        return {'backend': 'playwright_protocol_replies', 'phase': 'call', 'pages': pages,
                'incomplete': self.incomplete or bool(self.pending), 'local_content_observed': self.local_content}


_TEST_AUDIT_INSTALLED = False


def _test_audit(event, args):
    """One lifetime hook; only the current item's thread may receive receipts."""
    global _TEST_AUDIT_INSTALLED
    if event == 'repo_env_probe.test_audit_ready':
        _TEST_AUDIT_INSTALLED = True
        return
    # Existing debuggers, coverage and timed items can leave only audit events.
    # The frame is fetched only for a due sample on the executing thread.
    if event == 'sys._getframe':
        # On older CPython coverage owns the trace slot. Playwright takes a
        # traceback after creating its protocol future. Subscribe to that same
        # future, without replacing the tracer or any library method.
        observer = _HTTP_OBSERVER
        if (observer is not None and observer.audit_active and not observer.audit_busy
                and args and isinstance(args[0], types.FrameType) and args[0].f_globals is traceback.__dict__):
            caller = args[0].f_back
            if (caller is not None and caller.f_globals.get('__name__') == 'playwright._impl._connection'
                    and caller.f_code.co_name == '_send_message_to_server'
                    and threading.get_ident() == observer.thread and os.getpid() == observer.processes.pid
                    and _REPORT.get('active_test') == observer.nodeid):
                observer.audit_busy = True
                try:
                    observer.watch_browser(caller, caller.f_locals.get('callback'))
                finally:
                    observer.audit_busy = False
        return
    sampled = event in {'open', 'import', 'os.listdir', 'os.scandir', 'subprocess.Popen', 'socket.connect'}
    transport = event in {'subprocess.Popen', 'http.client.connect', 'http.client.send', 'urllib.Request'}
    if not transport and not (sampled and time.monotonic() >= _NEXT_STACK_SAMPLE):
        return
    observer = _HTTP_OBSERVER
    if (observer is None or not observer.audit_active or observer.audit_busy
            or os.getpid() != observer.processes.pid or threading.get_ident() != observer.thread
            or _REPORT.get('active_test') != observer.nodeid):
        return
    if sampled and time.monotonic() >= _NEXT_STACK_SAMPLE:
        _sample_test_stack()
    if not transport:
        return
    observer.audit_busy = True
    try:
        if event == 'subprocess.Popen':
            frame = sys._getframe(1)
            for _ in range(16):
                if frame is None:
                    break
                if frame.f_globals.get('__name__') == 'subprocess' and frame.f_code.co_name == '_execute_child':
                    observer.processes.observe(frame, 'call', None)
                    observer.persist(force=True)
                    break
                frame = frame.f_back
        else:
            # Never retain send() data, request bodies, headers or credentials.
            record = {'event': event, 'observed_at': time.monotonic(),
                      'observation': 'transport_attempt_not_response'}
            if event == 'urllib.Request':
                record['request_url'] = _http_request_identity(args[0])
            elif args:
                fields = _http_fields(args[0])
                host, port = fields.get('host'), fields.get('port')
                if type(host) is str:
                    record['host'] = _http_redact(host[:253])
                if type(port) is int:
                    record['port'] = port
            observer.audit_events.append(record)
            observer.audit_events = observer.audit_events[-16:]
            observer.audit_event_count += 1
            observer.persist()
    except Exception as exc:
        observer.audit_error = type(exc).__name__
    finally:
        observer.audit_busy = False


class _HTTPObserver:
    """Passive, bounded evidence from real client returns in one test item.

    No client monkeypatch, extra HTTP request, stream read, or changed return
    value. Never install a profile hook: on CPython it changes C-call argument
    reference counts even when the callback ignores that call. Python-only
    monitoring events (3.12+) or a cooperative trace hook avoid that effect.
    Existing debuggers/coverage take priority over the legacy trace fallback.
    """
    CLIENTS = ('urllib3.', 'requests.', 'http.client', 'urllib.request', 'httpx.', 'aiohttp.')
    RETURNS = {'urlopen', 'request', '_request', 'send', '_send_single_request',
               '_make_request', 'getresponse', 'putrequest', 'open', 'read', 'read1', 'start'}
    OBSERVED_METHODS = RETURNS | _ChildProcessObserver.METHODS | {'_send_message_to_server'}
    BODY_LIMIT = 4096
    RESPONSE_LIMIT = 24

    def __init__(self, item, *, test_callable=None):
        self.nodeid = item if isinstance(item, str) else item.nodeid
        config = getattr(item, 'config', None)
        self.root = Path(os.environ.get('REPO_ENV_SOURCE_ROOT') or
                         os.environ.get('REPO_ENV_NATIVE_REPO') or
                         getattr(config, 'rootpath', getattr(config, 'rootdir', Path.cwd()))).resolve()
        self.records = []
        self.objects = {}
        self.connections = {}
        self.truncated = False
        self.dropped_responses = 0
        self.sequence = 0
        self.pending = {}
        self.incomplete = []
        self.published_pending = None
        self.last_persist = 0.0
        self.error = None
        self.clients_seen = set()
        self.processes = _ChildProcessObserver(self.nodeid)
        self.browser = None
        self.active = False
        self.backend = None
        self.monitoring_id = None
        self.thread = threading.get_ident()
        self.hook = self.trace
        self.previous_trace = None
        self.site_paths = {}
        self.audit_active = False
        self.audit_backend = None
        self.audit_busy = False
        self.gc_callbacks = None
        self.audit_error = None
        self.audit_events = []
        self.audit_event_count = 0
        self.paused_import_observer = None
        if isinstance(test_callable, (types.MethodType, staticmethod, classmethod)):
            test_callable = test_callable.__func__
        attributes = vars(test_callable) if isinstance(test_callable, types.FunctionType) else {}
        if (attributes.get('is_hypothesis_test') is True
                and type(attributes.get('hypothesis')).__module__ == 'hypothesis.core'):
            # Hypothesis measures wall time in BOTH generation and execution.
            # A Python callback on every function call changes those measurements.
            # Keep launch/transport audit and normal test reports during this item.
            imports = _IMPORT_OBSERVER
            if imports is not None and imports.owns_trace and sys.gettrace() is imports.hook:
                imports.pause_tracing()
                self.paused_import_observer = imports
                limitations = imports.report.setdefault('local_import_observation_limitations', [])
                limitation = 'During timed Hypothesis items only passive import bindings supplement collection receipts.'
                if limitation not in limitations:
                    limitations.append(limitation)
            self.start_audit()
            self.backend = self.audit_backend
            return
        if sys.getprofile() is not None:
            self.error = 'HTTP observation unavailable: existing profiler'
            self.start_audit()
            return
        monitoring = getattr(sys, 'monitoring', None)
        if monitoring is not None:
            # Leave the conventional debugger/coverage/profiler/optimizer IDs
            # alone. A missing free slot is a capability gap, not permission
            # to take another tool's callbacks.
            for tool_id in (3, 4):
                try:
                    monitoring.use_tool_id(tool_id, 'repo-env-http-observer')
                except ValueError:
                    continue
                self.monitoring_id = tool_id
                try:
                    events = monitoring.events
                    monitoring.register_callback(tool_id, events.PY_START, self.monitor_call)
                    monitoring.register_callback(tool_id, events.PY_RETURN, self.monitor_return)
                    monitoring.register_callback(tool_id, events.PY_UNWIND, self.monitor_unwind)
                    self.active = True
                    self.backend = 'python_monitoring'
                    monitoring.set_events(tool_id, events.PY_START | events.PY_RETURN | events.PY_UNWIND)
                    return
                except Exception:
                    self.stop()
                    self.error = 'HTTP observation unavailable: Python monitoring setup failed'
                    self.start_audit()
                    return
        previous = sys.gettrace()
        if previous is not None and not (
                _IMPORT_OBSERVER is not None and _IMPORT_OBSERVER.active
                and previous is _IMPORT_OBSERVER.hook):
            self.error = 'HTTP observation unavailable: existing tracer; no independent Python monitoring slot'
            self.start_audit()
            return
        self.previous_trace = previous
        self.active = True
        self.backend = 'python_trace'
        sys.settrace(self.hook)

    def start_audit(self):
        # Audit events cover launch/transport entry only. They cannot replace
        # return events, prove readiness or authorize a transfer deadline lease.
        try:
            if not _TEST_AUDIT_INSTALLED:
                sys.addaudithook(_test_audit)
                sys.audit('repo_env_probe.test_audit_ready')
            self.audit_active = _TEST_AUDIT_INSTALLED
            if _gc_stack_sample not in gc.callbacks:
                gc.callbacks.append(_gc_stack_sample)
                self.gc_callbacks = gc.callbacks
            self.audit_backend = 'python_audit' if self.audit_active else None
            if not self.audit_active:
                self.audit_error = 'Audit hook registration was not observed'
        except Exception as exc:
            self.audit_error = type(exc).__name__

    def matches(self, frame):
        module = frame.f_globals.get('__name__', '')
        return (isinstance(module, str) and (
            module == 'playwright._impl._connection' and frame.f_code.co_name == '_send_message_to_server'
            or frame.f_code.co_name in self.RETURNS and module.startswith(self.CLIENTS)
            or module == 'subprocess' and frame.f_code.co_name in _ChildProcessObserver.METHODS))

    def monitor_call(self, code, offset):
        if self.active and time.monotonic() >= _NEXT_STACK_SAMPLE:
            _sample_test_stack()
        if self.active and threading.get_ident() == self.thread and code.co_name in self.OBSERVED_METHODS:
            self.observe(sys._getframe(1), 'call', None)

    def monitor_return(self, code, offset, value):
        if self.active and threading.get_ident() == self.thread and code.co_name in self.OBSERVED_METHODS:
            self.observe(sys._getframe(1), 'return', value)

    def monitor_unwind(self, code, offset, exception):
        if self.active and threading.get_ident() == self.thread and code.co_name in self.OBSERVED_METHODS:
            self.observe(sys._getframe(1), 'return', None)

    def trace(self, frame, event, arg):
        if not self.active or event != 'call':
            return None
        if time.monotonic() >= _NEXT_STACK_SAMPLE:
            _sample_test_stack(frame)
        previous = self.previous_trace(frame, event, arg) if self.previous_trace is not None else None
        if frame.f_code.co_name not in self.OBSERVED_METHODS or not self.matches(frame):
            return previous
        self.observe(frame, event, arg)
        if previous is None:
            frame.f_trace_lines = False

        def observe(frame, event, arg):
            nonlocal previous
            if previous is not None:
                previous = previous(frame, event, arg)
            if self.active:
                self.observe(frame, event, arg)
            return observe if self.active else previous
        return observe

    def sites(self, frame):
        sites = []
        while frame is not None and len(sites) < 6:
            filename = frame.f_code.co_filename
            if filename in self.site_paths:
                relative = self.site_paths[filename]
            else:
                relative = None
                if filename.startswith(str(self.root) + os.sep):
                    path = Path(filename).relative_to(self.root)
                    if not set(path.parts) & {'.tox', '.nox', '.pixi', '.venv', 'venv', 'env', 'site-packages', 'dist-packages'}:
                        relative = path.as_posix()
                # Cache only immutable path classification, never frames or
                # line numbers: nested HTTP wrappers revisit the same stack.
                if len(self.site_paths) < 2048:
                    self.site_paths[filename] = relative
            if relative is not None:
                sites.append({'path': relative, 'line': frame.f_lineno,
                              'function': frame.f_code.co_name})
            frame = frame.f_back
        return sites

    def record_for(self, value):
        entry = self.objects.get(id(value))
        return entry[1] if entry is not None and entry[0]() is value else None

    def persist(self, force=False):
        """Publish before blocking; the parent can read this after SIGKILL."""
        if _REPORT.get('active_test') != self.nodeid:
            return
        now = time.monotonic()
        # Publish new requests/redirect targets before they can block, but
        # coalesce nested wrappers for the same in-flight request. Tracking
        # every frame push/pop defeated the interval and repeatedly rendered
        # the complete evidence history in the client's synchronous hot path.
        first = next(iter(self.pending.items()), None)
        signature = ((first[0], first[1]['started_at'], first[1]['operation']),
                     frozenset((value.get('method'), tuple(value['request_urls']))
                               for value in self.pending.values())) if first else None
        if not force and now - self.last_persist < 0.25 and signature == self.published_pending:
            return
        target = _http_snapshot_path()
        if target is None:
            return
        payload = {'observed_at': now, 'owner': {key: _REPORT.get(key) for key in (
            'active_test', 'active_test_started_at', 'test_pid', 'resume_key')},
            'evidence': self.snapshot('timeout', source_context=False),
            'child_process_evidence': self.process_snapshot('timeout')}
        temporary = target.with_suffix('.tmp')
        temporary.write_text(json.dumps(payload, ensure_ascii=False), encoding='utf-8')
        temporary.replace(target)
        self.last_persist = now
        self.published_pending = signature

    def watch_browser(self, frame, callback):
        if callback is None or frame.f_locals.get('method') not in _BrowserLinks.COMMANDS:
            return
        if self.browser is None:
            self.browser = _BrowserLinks()
        try:
            self.browser.watch(self, frame, callback)
        except Exception:
            self.browser.incomplete = True

    def observe(self, frame, event, arg):
        if frame.f_code.co_name == '_send_message_to_server' and frame.f_globals.get('__name__') == 'playwright._impl._connection':
            if event == 'return':
                self.watch_browser(frame, arg)
            return
        if (frame.f_globals.get('__name__') == 'subprocess' and
                frame.f_code.co_name in _ChildProcessObserver.METHODS and event in {'call', 'return'}):
            try:
                self.processes.observe(frame, event, arg)
                self.persist(force=frame.f_code.co_name in {'_execute_child', '_handle_exitstatus', 'communicate'})
            except Exception as exc:
                self.processes.error = type(exc).__name__
            return
        if event not in {'call', 'return'} or frame.f_code.co_name not in self.RETURNS:
            return
        module = frame.f_globals.get('__name__', '')
        if not isinstance(module, str) or not module.startswith(self.CLIENTS):
            return
        if event == 'return' and _http_coroutine_suspended(frame):
            return
        try:
            self.clients_seen.add(module)
            local = frame.f_locals
            owner = local.get('self')
            fields = _http_fields(owner)
            url = _http_url(local.get('url', local.get('str_or_url')))
            method = local.get('method', fields.get('method'))
            if module.startswith('aiohttp.') and url is None:
                url = _http_url(fields.get('_url'))
            request = _http_fields(local.get('request', local.get('req')))
            if type(url) is not str:
                url = request.get('url', request.get('full_url'))
            if type(method) is not str:
                method = request.get('method')
            if type(url) is str and type(fields.get('host')) is str:
                scheme = fields.get('scheme') or ('https' if 'HTTPS' in type(owner).__name__ else 'http')
                host = fields['host']
                if ':' in host and not host.startswith('['):
                    host = '[' + host + ']'
                if type(fields.get('port')) is int:
                    host += ':' + str(fields['port'])
                url = urljoin(scheme + '://' + host, url)
            if module == 'http.client' and frame.f_code.co_name in {'request', 'putrequest'}:
                if event == 'call':
                    self.connections[id(owner)] = (weakref.ref(owner), url, method)
                    if len(self.connections) > self.RESPONSE_LIMIT:
                        self.connections.pop(next(iter(self.connections)))
            if module == 'http.client' and frame.f_code.co_name == 'getresponse':
                connection = self.connections.get(id(owner))
                if connection and connection[0]() is owner:
                    _, url, method = connection
            if event == 'call':
                saved = self.record_for(owner)
                if type(url) is not str and saved and saved['request_urls']:
                    url = saved['request_urls'][-1]
                if type(url) is str and urlsplit(url).scheme in {'http', 'https'}:
                    self.pending.setdefault(id(frame), {
                        'request_urls': [_http_redact(url[:4000])],
                        'method': method[:16] if type(method) is str else None,
                        'client': module, 'operation': frame.f_code.co_name,
                        'call_sites': self.sites(frame), 'started_at': time.monotonic(),
                        'proxy_environment': _http_proxy_environment()})
                    if len(self.pending) > 16:
                        self.pending.pop(next(iter(self.pending)))
                    self.persist()
                return
            pending = self.pending.pop(id(frame), None)
            if pending is not None and arg is None and frame.f_code.co_name in {
                    'urlopen', 'send', '_send_single_request', '_make_request', 'getresponse', 'open', '_request', 'start'}:
                self.incomplete.append({**pending, 'observation': 'client_returned_without_response'})
                self.incomplete = self.incomplete[-16:]
            if frame.f_code.co_name in {'read', 'read1'}:
                saved = self.record_for(owner)
                if (saved is not None and type(arg) is bytes and
                        saved.setdefault('read_owner', id(owner)) == id(owner)):
                    if module.startswith('aiohttp.'):
                        # ClientResponse.read returns its full cached body on
                        # every call. Re-reading it is not new transfer progress
                        # and must not earn another HTTP deadline extension.
                        saved['buffer_prefix'] = arg[:self.BODY_LIMIT]
                        saved['buffer_length'] = len(arg)
                    else:
                        saved['read_bytes'] += len(arg)
                        saved['read_prefix'] += arg[:max(0, self.BODY_LIMIT - len(saved['read_prefix']))]
                self.persist()
                return
            response_type = type(arg)
            if (response_type.__name__ not in {'HTTPResponse', 'Response', 'HTTPError', 'ClientResponse'} or
                    not response_type.__module__.startswith(self.CLIENTS + ('urllib.error',))):
                self.persist()
                return
            values = _http_fields(arg)
            status = values.get('status', values.get('status_code', values.get('code')))
            if type(status) is not int:
                return
            stored_url = _http_url(values.get('url', values.get('_request_url', values.get('_url'))))
            if type(url) is not str:
                url = stored_url if type(stored_url) is str else None
            saved = self.record_for(arg)
            # The wrappers expose the same response via plain stored fields.
            # Share its record instead of spending the entire budget on layers.
            if saved is None:
                for key in ('_original_response', 'raw', 'fp'):
                    original = self.record_for(values.get(key))
                    if original is not None and original['status'] == status:
                        saved = original
                        break
            new_response = saved is None
            if saved is None:
                if len(self.records) >= self.RESPONSE_LIMIT:
                    victim = next((record for record in self.records if record['status'] < 300), self.records[0])
                    self.records.remove(victim)
                    self.objects = {key: entry for key, entry in self.objects.items() if entry[1] is not victim}
                    self.truncated = True
                    self.dropped_responses += 1
                self.sequence += 1
                saved = {'id': 'http-' + str(self.sequence),
                         'status': status, 'client': response_type.__module__, 'clients': [],
                         'request_urls': [], 'method': None,
                         'call_sites': (pending or {}).get('call_sites') or self.sites(frame),
                         'read_prefix': b'', 'read_bytes': 0}
                self.records.append(saved)
            self.objects[id(arg)] = (weakref.ref(arg), saved)
            self.objects = {key: entry for key, entry in self.objects.items() if entry[0]() is not None}
            if response_type.__module__ not in saved['clients'] and len(saved['clients']) < 8:
                saved['clients'].append(response_type.__module__)
            reason = values.get('reason')
            if type(reason) is str:
                saved['reason'] = _http_redact(reason[:2000])
            if saved.get('transport', {}).get('status') != 'observed':
                connection = local.get('conn')
                saved['transport'] = _http_transport(arg, owner if connection is None else connection)
            saved['proxy_environment'] = _http_proxy_environment()
            # Retain only bounded copies, never the response or its socket/body.
            headers = values.get('headers', values.get('msg', values.get('_headers')))
            selected = {}
            if type(headers).__module__ in {'urllib3._collections', 'requests.structures', 'http.client', 'email.message', 'httpx._models',
                                           'multidict._multidict', 'multidict._multidict_py'}:
                for key in ('Content-Type', 'Location', 'Retry-After', 'Server'):
                    value = headers.get(key)
                    if type(value) is str:
                        selected[key.lower()] = _http_redact(value[:2000])
            saved.setdefault('headers', {}).update(selected)
            body = next((values[key] for key in ('_body', '_content')
                         if type(values.get(key)) in (bytes, str)), None)
            if body is not None:
                saved['buffer_prefix'] = body[:self.BODY_LIMIT]
                saved['buffer_length'] = len(body)
            if type(url) is str and urlsplit(url).scheme in {'http', 'https'}:
                url = _http_redact(url[:4000])
                if url not in saved['request_urls'] and len(saved['request_urls']) < 8:
                    saved['request_urls'].append(url)
            if type(method) is str:
                saved['method'] = method[:16]
            # A newly observed error is urgent; its urllib3/requests wrappers
            # share that record and do not each need another forced snapshot.
            self.persist(force=status >= 400 and new_response)
        except Exception as exc:
            # Never replace or suppress a repository exception/return value.
            self.error = type(exc).__name__

    def failure_requests(self, exception, tb=None):
        """Recover request identity after failure without touching an active tracer.

        Read only stored fields in recognized clients/exception tracebacks. No
        headers, credentials, request bodies, response reads or extra requests.
        These are call-chain observations, not server/transport attribution.
        """
        records, seen, pending, visited = [], set(), [(exception, tb)], set()
        frames_left = 256
        truncated = False
        while pending and len(visited) < 16:
            error, traceback = pending.pop(0)
            if error is None or id(error) in visited:
                continue
            visited.add(id(error))
            fields = _http_fields(error)
            candidates = []
            module = type(error).__module__
            if module.startswith(self.CLIENTS):
                request = _http_fields(fields.get('request', fields.get('_request')))
                candidates.append((module, request.get('url', request.get('_url', request.get('full_url'))),
                                   request.get('method', request.get('_method')), None))
            traceback = traceback if traceback is not None else error.__traceback__
            while traceback is not None and frames_left:
                frame = traceback.tb_frame
                traceback = traceback.tb_next
                frames_left -= 1
                module = frame.f_globals.get('__name__', '')
                if not isinstance(module, str) or not module.startswith(self.CLIENTS):
                    continue
                local = frame.f_locals
                owner = _http_fields(local.get('self'))
                request = _http_fields(local.get('request', local.get('req')))
                url = _http_url(local.get('url', local.get('str_or_url')))
                if url is None:
                    url = _http_url(request.get('url', request.get('_url', request.get('full_url'))))
                method = local.get('method', request.get('method', request.get('_method')))
                if method is None and frame.f_code.co_name in {'get', 'post', 'put', 'delete', 'patch', 'head', 'options'}:
                    method = frame.f_code.co_name.upper()
                if type(url) is str and url.startswith('/') and type(owner.get('host')) is str:
                    scheme = owner.get('scheme') or ('https' if 'HTTPS' in type(local.get('self')).__name__ else 'http')
                    host = owner['host']
                    if ':' in host and not host.startswith('['):
                        host = '[' + host + ']'
                    if type(owner.get('port')) is int:
                        host += ':' + str(owner['port'])
                    url = urljoin(scheme + '://' + host, url)
                candidates.append((module, url, method, frame))
            truncated |= traceback is not None
            for module, value, method, frame in candidates:
                url = _http_url(value)
                if type(url) is not str or len(url) > 16384:
                    continue
                try:
                    parsed = urlsplit(url)
                    if parsed.scheme not in {'http', 'https'} or not parsed.hostname:
                        continue
                    port = parsed.port
                except ValueError:
                    continue
                # Identity only: discard all query values, userinfo and fragment.
                host = parsed.hostname
                host = '[' + host + ']' if ':' in host else host
                if port is not None:
                    host += ':' + str(port)
                query = '&'.join(key + ('=[redacted]' if '=' in part else '')
                    for part in parsed.query.split('&') if part
                    for key in [part.split('=', 1)[0][:80]])
                sanitized = _http_redact(parsed.scheme + '://' + host + parsed.path + ('?' + query if query else ''))[:4000]
                method = method[:16].upper() if type(method) is str else None
                key = (sanitized, method)
                if key in seen:
                    if frame is not None:
                        for record in records:
                            if (record['request_urls'][0], record['method']) == key and not record['call_sites']:
                                record['call_sites'] = self.sites(frame)
                    continue
                seen.add(key)
                if len(records) == 16:
                    truncated = True
                    continue
                records.append({'request_urls': [sanitized], 'method': method, 'client': module,
                    'observation': 'stored_request_in_failure_chain',
                    'call_sites': self.sites(frame) if frame is not None else []})
            for child in (error.__cause__, error.__context__):
                if isinstance(child, BaseException):
                    pending.append((child, None))
        return {'requests': records, 'truncated': truncated or bool(pending),
                'source': 'failure_exception_and_traceback',
                'instruction': 'Stored request identity only; no HTTP response, routing, server acceptance or cause is inferred. '
                               'Query values, userinfo, fragments, headers and bodies are omitted.'}

    def failure_responses(self, exception, tb=None):
        """Copy stored responses retained in the failure chain, even under coverage.

        No tracing, imports, property access, retries or stream reads. Direct
        traceback locals only: an arbitrary object's attributes are not searched.
        Exact loaded client classes exclude user subclasses and lookalike types.
        """
        classes = []
        for module, name in (('requests.models', 'Response'), ('urllib3.response', 'HTTPResponse'),
                             ('httpx', 'Response'), ('aiohttp.client_reqrep', 'ClientResponse')):
            loaded = sys.modules.get(module)
            cls = vars(loaded).get(name) if isinstance(loaded, types.ModuleType) else None
            if isinstance(cls, type):
                classes.append(cls)
        records, seen, visited = [], set(), set()
        pending, frames_left, truncated = [(exception, tb)], 256, False

        def capture(value, frame):
            if type(value) not in classes or id(value) in seen:
                return
            seen.add(id(value))
            if self.record_for(value) is not None:
                return
            if len(records) >= self.RESPONSE_LIMIT:
                return
            fields = _http_fields(value)
            status = fields.get('status_code', fields.get('status'))
            if type(status) is not int:
                return
            request = _http_fields(fields.get('request', fields.get('_request')))
            url = _http_request_identity(_http_url(fields.get('url', fields.get('_request_url', fields.get('_url')))))
            if url is None:
                url = _http_request_identity(_http_url(request.get('url', request.get('_url'))))
            reason, method = fields.get('reason'), request.get('method', request.get('_method'))
            saved = {'id': 'failure-http-' + str(len(records) + 1), 'status': status,
                     'client': type(value).__module__, 'clients': [type(value).__module__],
                     'request_urls': [url] if url else [], 'method': method[:16] if type(method) is str else None,
                     'call_sites': self.sites(frame) if frame is not None else [],
                     'observation_source': 'failure_traceback_stored_response',
                     'read_prefix': b'', 'read_bytes': 0}
            if type(reason) is str:
                saved['reason'] = _http_redact(reason[:2000])
            # These headers help distinguish service failures. Never retain
            # cookies/authentication headers or call a user mapping's methods.
            headers = fields.get('headers', fields.get('_headers'))
            values = _http_fields(headers)
            pairs = values.get('_store', {}) if type(headers).__module__ == 'requests.structures' else {}
            selected = {}
            if type(pairs) in (dict, OrderedDict):
                for key in ('content-type', 'location', 'retry-after', 'server'):
                    pair = pairs.get(key)
                    if type(pair) is tuple and len(pair) == 2 and type(pair[1]) is str:
                        selected[key] = (_http_request_identity(pair[1]) if key == 'location'
                                         else _http_redact(pair[1][:2000]))
            saved['headers'] = {key: value for key, value in selected.items() if value is not None}
            body = next((fields[key] for key in ('_body', '_content')
                         if type(fields.get(key)) in (bytes, str)), None)
            if body is not None:
                saved.update(buffer_prefix=body[:self.BODY_LIMIT], buffer_length=len(body))
            records.append(saved)

        while pending and len(visited) < 16:
            error, traceback = pending.pop(0)
            if error is None or id(error) in visited:
                continue
            visited.add(id(error))
            capture(_http_fields(error).get('response'), None)
            traceback = traceback if traceback is not None else error.__traceback__
            while traceback is not None and frames_left:
                frame = traceback.tb_frame
                traceback = traceback.tb_next
                frames_left -= 1
                for index, value in enumerate(frame.f_locals.values()):
                    if index >= 128:
                        truncated = True
                        break
                    capture(value, frame)
            truncated |= traceback is not None
            for child in (error.__cause__, error.__context__):
                if isinstance(child, BaseException):
                    pending.append((child, None))
        return records, truncated or bool(pending) or len(seen) > self.RESPONSE_LIMIT

    def snapshot(self, phase, source_context=True, *, exception=None, tb=None):
        if self.active and self.backend == 'python_trace' and sys.gettrace() is not self.hook:
            self.error = 'HTTP observation interrupted by another tracer'
        if (self.active and self.monitoring_id is not None and
                sys.monitoring.get_tool(self.monitoring_id) != 'repo-env-http-observer'):
            self.error = 'HTTP observation interrupted by another monitoring tool'
        responses = []
        sources = {}
        recovered, recovery_truncated = self.failure_responses(exception, tb) if exception is not None else ([], False)
        for saved in [*self.records, *recovered]:
            record = {key: copy.deepcopy(saved[key]) for key in
                      ('id', 'status', 'client', 'clients', 'reason', 'request_urls', 'method', 'call_sites', 'headers',
                       'transport', 'proxy_environment', 'observation_source') if key in saved}
            body = saved.get('buffer_prefix')
            if body is None and saved['read_bytes']:
                body = saved['read_prefix']
                record['body_bytes_observed'] = saved['read_bytes']
                record['body_source'] = 'client_read_return'
            elif body is not None:
                record['body_source'] = 'already_buffered_response'
                record['body_bytes_observed'] = saved['buffer_length']
            if body is None:
                record.update(body_excerpt='', body_unavailable='Response body not buffered/read by the test')
            else:
                prefix = body[:self.BODY_LIMIT]
                text = prefix.decode('utf-8', errors='replace') if type(prefix) is bytes else prefix
                record['body_excerpt'] = _http_redact(text) if '\x00' not in text else '[binary body omitted]'
                record['body_truncated'] = record['body_bytes_observed'] > self.BODY_LIMIT
            responses.append(record)
            record['proxy_observations'] = _http_proxy_messages(
                record.get('reason', '') + '\n' + record.get('body_excerpt', ''))
        browser = self.browser.snapshot() if phase == 'call' and self.browser and self.browser.pages else None
        site_groups = [record['call_sites'] for record in responses]
        if browser:
            if self.error and self.backend in {'python_trace', 'python_monitoring'}:
                browser['incomplete'] = True
            # Prefer the project code that consumes DOM content.
            site_groups = [row['call_sites'] for page in browser['pages']
                           for row in [*page['queries'], page]] + site_groups
        for sites in site_groups if source_context else []:
            for site in sites:
                key = (site['path'], site['line'])
                if key not in sources and len(sources) < 8:
                    path = (self.root / site['path']).resolve()
                    if _is_relative_to(path, self.root) and path.is_file():
                        lines = _bounded_text(path, 512000).splitlines()
                        start = max(0, site['line'] - 12)
                        sources[key] = {'path': site['path'], 'start_line': start + 1,
                            'text': _http_redact('\n'.join(lines[start:site['line'] + 15]))[:3000]}
        failed_requests = self.failure_requests(exception, tb) if exception is not None else None
        return {'scope': 'same_test_process_passive', 'nodeid': self.nodeid, 'phase': phase,
                **({'browser_links': browser} if browser else {}),
                **({'failure_requests': failed_requests} if failed_requests is not None else {}),
                'python': sys.executable, 'responses': responses, 'truncated': self.truncated,
                'retention': 'bounded_recent_responses_errors_preferred',
                'dropped_responses': self.dropped_responses,
                'pending_requests': list(copy.deepcopy(self.pending).values()),
                'incomplete_requests': copy.deepcopy(self.incomplete),
                'source_context': list(sources.values()),
                'observation_backend': self.backend,
                'observation_error': self.error,
                'transport_audit': {'backend': self.audit_backend,
                    'events': copy.deepcopy(self.audit_events), 'event_count': self.audit_event_count,
                    'truncated': self.audit_event_count > len(self.audit_events), 'error': self.audit_error,
                    'scope': 'test_thread_attempts_only_not_responses_or_progress'},
                'failure_response_recovery': {'backend': 'stored_exception_and_traceback_fields',
                    'responses': len(recovered), 'truncated': recovery_truncated,
                    'scope': 'failure_chain_only_not_complete_request_history'},
                'observation_coverage': {
                    'supported_clients': list(self.CLIENTS), 'observed_clients': sorted(self.clients_seen),
                    'response_outcomes_recorded': bool(responses),
                    'empty_record_meaning': 'No response outcome was captured; this is not proof of no HTTP or endpoint failure.',
                    'reread_policy': 'Reading this execution again cannot recover outcomes that were not captured.'},
                'limitations': ['Supported Python clients on the test thread only; absence is not proof of no HTTP.',
                    'Only already buffered/consumed bodies are observed; no additional request or stream read.',
                    'Known wrappers share a response record; older successes are evicted before redirects/errors. Gaps remain explicit.',
                    'Pending requests have entered a client call; they do not imply an HTTP response or server acceptance.',
                    'Responses may include expected negative cases. Causality requires the failing assertion and call chain.',
                    'Socket peers identify the connected address, not endpoint ownership or official policy.',
                    'Proxy variable names describe process configuration, not whether a client used a proxy; values are omitted.']}

    def process_snapshot(self, phase, *, exception=None, nodeid=None):
        return self.processes.snapshot(phase,
                                       backend='python_audit_launch_only' if self.audit_backend else self.backend,
                                       error=self.audit_error if self.audit_backend else self.error,
                                       exception=exception, nodeid=nodeid)

    def stop(self):
        self.active = False
        self.audit_active = False
        if self.gc_callbacks is not None and _gc_stack_sample in self.gc_callbacks:
            self.gc_callbacks.remove(_gc_stack_sample)
        self.gc_callbacks = None
        if self.monitoring_id is not None:
            monitoring, tool_id = sys.monitoring, self.monitoring_id
            self.monitoring_id = None
            if monitoring.get_tool(tool_id) == 'repo-env-http-observer':
                monitoring.set_events(tool_id, 0)
                for event in (monitoring.events.PY_START, monitoring.events.PY_RETURN, monitoring.events.PY_UNWIND):
                    monitoring.register_callback(tool_id, event, None)
                monitoring.free_tool_id(tool_id)
        if sys.gettrace() is self.hook:
            previous = self.previous_trace
            if _IMPORT_OBSERVER is None or not _IMPORT_OBSERVER.active:
                previous = None
            sys.settrace(previous)
        imports = self.paused_import_observer
        self.paused_import_observer = None
        if imports is not None and imports is _IMPORT_OBSERVER and imports.active:
            if sys.gettrace() is None:
                imports.start_tracing()
            else:
                imports.trace_interrupted()


def normalize_argument_isolation(value):
    if not isinstance(value, str) or value not in {'none', 'pytest', 'unittest_collection'}:
        raise ValueError('test.argument_isolation must be none, pytest or unittest_collection')
    return value


_PYTEST_RUNNER_ARGV = None


def _bind_pytest_runner_arguments(config):
    """Bind only an actual pytest CLI, before repository conftests are loaded.

    Embedded pytest.main(args) does not own its host application's sys.argv.
    Neither xdist worker bootstrap arguments nor application-authored argv are
    eligible. No parsing, subcommand registration or test selection is changed.
    """
    global _PYTEST_RUNNER_ARGV
    _PYTEST_RUNNER_ARGV = None
    mode = normalize_argument_isolation(os.environ.get('REPO_ENV_AGENT_PYTEST_ARGUMENT_ISOLATION', 'none'))
    if mode != 'pytest':
        return
    argv = sys.argv
    entry = Path(argv[0]) if type(argv) is list and argv and all(type(a) is str for a in argv) else None
    cli = entry is not None and (entry.name in {'pytest', 'pytest.exe', 'py.test', 'py.test.exe'}
        or entry.name == '__main__.py' and entry.parent.name == 'pytest')
    invocation = getattr(getattr(config, 'invocation_params', None), 'args', None)
    # Older pytest exposes the same original CLI arguments as _origargs.
    if invocation is None:
        invocation = getattr(config, '_origargs', None)
    matched = cli and type(invocation) in (tuple, list) and list(invocation) == argv[1:]
    _REPORT['argument_isolation'] = {'mode': mode, 'eligible': bool(matched),
        'scope': 'pytest_runtest_protocol_after_collection', 'applied_tests': 0,
        'preserved_application_argv_tests': 0,
        'reason': 'runner_cli_bound' if matched else 'process_argv_not_owned_by_pytest_cli'}
    if matched:
        _PYTEST_RUNNER_ARGV = (argv, list(argv))
        _REPORT['argument_isolation'].update(
            runner_argv=argv[:64], runner_argv_truncated=len(argv) > 64,
            runner_argv_sha256=hashlib.sha256(_json_text(argv).encode()).hexdigest())


@contextmanager
def _isolated_pytest_arguments():
    binding = _PYTEST_RUNNER_ARGV
    if binding is None:
        yield
        return
    original, values = binding
    receipt = _REPORT['argument_isolation']
    if sys.argv is not original or not all(type(a) is str for a in original) or original != values:
        receipt['preserved_application_argv_tests'] += 1
        yield
        return
    receipt['applied_tests'] += 1
    with _without_runner_arguments(original):
        yield


@contextmanager
def _without_runner_arguments(original):
    program = original[0]
    isolated = [program]
    sys.argv = isolated
    try:
        yield
    finally:
        # Respect deliberate application changes, including in-place writes.
        # A monkeypatch fixture normally restores this exact temporary list.
        if sys.argv is isolated and len(isolated) == 1 and type(isolated[0]) is str and isolated[0] == program:
            sys.argv = original


def pytest_runtest_protocol(item, nextitem):
    global _HTTP_OBSERVER
    if _PYTEST_CONFIG is not item.config or _REPORT.get('session_role') == 'auxiliary_collection':
        yield
        return
    observer = None
    try:
        marker = getattr(item, 'get_closest_marker', None)
        function = getattr(item, 'obj', None) if callable(marker) and marker('hypothesis') is not None else None
        observer = _HTTP_OBSERVER = _HTTPObserver(item, test_callable=function)
    except Exception:
        _HTTP_OBSERVER = None  # Advisory instrumentation cannot fail a test.
    try:
        with _isolated_pytest_arguments():
            yield
    finally:
        change = getattr(item, '_repo_env_root_log_change', None) if 'pytest_root_log_isolation' in _REPORT else None
        if change is not None:
            logger, before, after = change
            del item._repo_env_root_log_change
            if logger.level == after:
                logger.setLevel(before)
                receipt = _REPORT['pytest_root_log_isolation']
                receipt['restored'] += 1
                if len(receipt['examples']) < 8:
                    receipt['examples'].append({'nodeid': item.nodeid, 'before': before, 'after': after})
        if observer is not None:
            observer.stop()
        _HTTP_OBSERVER = None


pytest_runtest_protocol.pytest_impl = {'hookwrapper': True, 'tryfirst': True}


def pytest_fixture_setup(fixturedef, request):
    if _PYTEST_CONFIG is not request.config or 'pytest_root_log_isolation' not in _REPORT:
        yield
        return
    import logging
    root = logging.getLogger()
    before = root.level
    yield
    if root.level != before:
        changes = vars(request.config).setdefault('_repo_env_fixture_log_levels', {})
        changes[fixturedef] = (before, root.level)


pytest_fixture_setup.pytest_impl = {'hookwrapper': True, 'tryfirst': True}


def pytest_fixture_post_finalizer(fixturedef, request):
    changes = getattr(request.config, '_repo_env_fixture_log_levels', None)
    if not changes or fixturedef not in changes:
        return
    import logging
    before, after = changes.pop(fixturedef)
    root = logging.getLogger()
    if root.level == after:
        root.setLevel(before)


def _call_root_log_level(item, level):
    # Cached wide-scope fixtures may still be alive when an unrelated test runs.
    # Preserve the policy of fixtures actually requested by this item and the
    # pytest/plugin policy if it has since superseded the observed change.
    changes = getattr(item.config, '_repo_env_fixture_log_levels', {})
    requested = getattr(getattr(item, '_request', None), '_fixture_defs', None)
    if requested is None:
        return level
    active = set(requested.values())
    for fixture, (before, after) in reversed(list(changes.items())):
        if after != level or fixture in active:
            break
        level = before
    return level


def pytest_runtest_call(item):
    owned = _PYTEST_CONFIG is item.config and _REPORT.get('active_test') == item.nodeid
    logger = None
    if owned:
        if 'pytest_root_log_isolation' in _REPORT:
            import logging
            logger = logging.getLogger()
            previous_level = logger.level
            call_level = _call_root_log_level(item, previous_level)
            if call_level != previous_level:
                logger.setLevel(call_level)
                receipt = _REPORT['pytest_root_log_isolation']
                receipt['fixture_isolated_calls'] = receipt.get('fixture_isolated_calls', 0) + 1
        _REPORT.update(active_test_phase='call', active_test_phase_started_at=time.monotonic())
        _flush_report(force=True)
    try:
        yield
    finally:
        if owned:
            if logger is not None:
                if logger.level != call_level:
                    item._repo_env_root_log_change = (logger, previous_level, logger.level)
                elif call_level != previous_level:
                    logger.setLevel(previous_level)
            _REPORT.pop('active_test_phase', None)
            _REPORT.pop('active_test_phase_started_at', None)
            _flush_report(force=True)


pytest_runtest_call.pytest_impl = {'hookwrapper': True, 'tryfirst': True}


def _observe_fixture_phase(item, phase):
    if (_PYTEST_CONFIG is item.config and _REPORT.get('active_test') == item.nodeid
            and _REPORT.get('test_timeout_seconds')):
        _REPORT.update(active_test_phase=phase, active_test_phase_started_at=time.monotonic())
        _flush_report(force=True)


def pytest_runtest_setup(item):
    _observe_fixture_phase(item, 'setup')


def pytest_runtest_teardown(item):
    _observe_fixture_phase(item, 'teardown')


pytest_runtest_setup.pytest_impl = {'tryfirst': True}
pytest_runtest_teardown.pytest_impl = {'tryfirst': True}


def pytest_timeout_set_timer(item, settings):
    """Observe pytest-timeout's resolved policy without replacing its timer.

    The plugin still owns CLI/ini/marker precedence, func_only and termination.
    A parent can bind an abrupt timeout exit to this exact item/session rather
    than guessing from a word in arbitrary test output.
    """
    if (_PYTEST_CONFIG is item.config and
            item.config.pluginmanager.is_registered(sys.modules.get('pytest_timeout'))):
        seconds = getattr(settings, 'timeout', None)
        method = getattr(settings, 'method', None)
        if type(seconds) in (int, float) and 0 < seconds <= 7200 and method == 'thread':
            _REPORT['repository_timeout'] = {
                'source': 'pytest-timeout', 'method': method, 'seconds': seconds,
                'func_only': bool(getattr(settings, 'func_only', False)),
                'nodeid': item.nodeid, 'started_at': time.monotonic(),
                'test_pid': os.getpid(), 'session_key': _REPORT.get('resume_key')}
            _observe_runtime_capabilities()
            _flush_report(force=True)
    yield


pytest_timeout_set_timer.pytest_impl = {'hookwrapper': True, 'tryfirst': True, 'optionalhook': True}


def pytest_timeout_cancel_timer(item):
    yield
    if _PYTEST_CONFIG is item.config:
        _REPORT.pop('repository_timeout', None)
        _flush_report(force=True)


pytest_timeout_cancel_timer.pytest_impl = {'hookwrapper': True, 'optionalhook': True}


class _ImportObserver:
    """Observe source import sites without wrapping imports or replacing a tracer.

    An import wrapper changes warnings.warn(stacklevel=...) attribution and can
    break the repository's warning filters. Opcode callbacks finish before the
    actual import runs, preserving its call stack. Existing debuggers/coverage
    tracers take priority. Completed modules can also prove direct top-level
    imports through their actual namespace bindings. This narrower fallback
    leaves guarded, deferred, star and rebound imports unresolved.
    """
    def __init__(self, root, report, trace=True):
        self.root = Path(root).resolve()
        self.source_mapper = _InstalledSourceMap(self.root, capture_generated=True)
        self.source_names = OrderedDict()
        self.source_prefix = str(self.root) + os.sep
        self.report = report
        self.records = report.setdefault('local_import_resolutions', [])
        self.external_records = report.setdefault('external_import_resolutions', [])
        self.failed_imports = report.setdefault('import_failures', [])
        self.failure_keys = set()
        self.failure_bytes = 0
        self.dependency_failures = []
        self.runtime = {'python': sys.executable, 'prefix': str(Path(sys.prefix).resolve()),
                        'base_prefix': str(Path(sys.base_prefix).resolve())}
        report['import_runtime'] = self.runtime
        self.seen = set()
        self.previous = builtins.__import__
        self.active = True
        self.code_sites = {}
        self.file_scope = OrderedDict()
        self.initial_modules = {name: id(module) for name, module in list(sys.modules.items())}
        self.binding_modules = set()
        self.binding_bytes = 0
        self.hook = self.trace
        self.tracing = False
        self.owns_trace = False
        if trace:
            self.start_tracing()

    def start_tracing(self):
        if not self.active or self.tracing:
            return
        self.tracing = True
        import_unchanged = builtins.__import__ is self.previous and inspect.isbuiltin(self.previous)
        self.owns_trace = sys.gettrace() is None and import_unchanged
        if self.owns_trace:
            # CPython 3.12 enables opcode events at settrace time only when
            # an existing frame requests them. Restore the flag immediately.
            frame = sys._getframe()
            previous_opcodes = frame.f_trace_opcodes
            try:
                frame.f_trace_opcodes = True
                sys.settrace(self.hook)
            finally:
                frame.f_trace_opcodes = previous_opcodes
                del frame
        elif not import_unchanged:
            self.report['local_import_observation_error'] = 'Import observation unavailable: existing tracer or import hook'
        else:
            limitations = self.report.setdefault('local_import_observation_limitations', [])
            message = 'Existing tracer retained; only completed module top-level bindings can supplement import evidence.'
            if message not in limitations:
                limitations.append(message)

    def capture_bindings(self):
        """Read already completed modules; never import/evaluate repository code.

        A newly loaded, fully initialized source module has executed its direct
        top-level imports. Require the resulting bindings to still identify the
        loaded modules/attributes; mere presence of a sibling file is not proof.
        This works with coverage, debuggers and native runners on pre-3.12 Python.
        """
        if not self.active or not inspect.isbuiltin(self.previous) or builtins.__import__ is not self.previous:
            return
        if self.owns_trace and sys.gettrace() is not self.hook:
            self.trace_interrupted()
        try:
            for name, module in list(sys.modules.items()):
                if not isinstance(module, types.ModuleType) or self.initial_modules.get(name) == id(module):
                    continue
                values = vars(module)
                filename = values.get('__file__')
                relative = self.relative(filename)
                if (relative is None or not relative.endswith('.py') or set(relative.split('/')) &
                        {'.tox', '.nox', '.pixi', '.venv', 'venv', 'env', 'site-packages', 'dist-packages'}):
                    continue
                spec = values.get('__spec__')
                if (spec is None or spec.name != name or getattr(spec, '_initializing', False)
                        or self.relative(spec.origin) != relative):
                    continue
                owner_builtins = values.get('__builtins__')
                if isinstance(owner_builtins, types.ModuleType):
                    owner_builtins = vars(owner_builtins)
                if not isinstance(owner_builtins, dict) or owner_builtins.get('__import__') is not self.previous:
                    continue
                key = (name, id(module))
                if key in self.binding_modules:
                    continue
                if len(self.binding_modules) >= MAX_LOCAL_IMPORT_RESOLUTIONS:
                    self.report['local_import_resolutions_truncated'] = True
                    break
                self.binding_modules.add(key)
                path = Path(filename)
                # Match the bounded static scanner's source size, without
                # treating an unreadable/changed file as successful evidence.
                try:
                    info = path.stat()
                    if not stat.S_ISREG(info.st_mode):
                        continue
                    size = info.st_size
                    if size > MAX_FILE_BYTES or self.binding_bytes + size > MAX_SCAN_BYTES:
                        self.report['local_import_resolutions_truncated'] = True
                        continue
                    with path.open('rb') as source:
                        data = source.read(MAX_FILE_BYTES + 1)
                    self.binding_bytes += len(data)
                    if len(data) > MAX_FILE_BYTES or self.binding_bytes > MAX_SCAN_BYTES:
                        self.report['local_import_resolutions_truncated'] = True
                        continue
                    tree = ast.parse(data, filename=filename)
                except (OSError, SyntaxError, ValueError):
                    continue
                for node in tree.body:
                    names = []
                    if isinstance(node, ast.Import):
                        for alias in node.names:
                            bound = alias.asname or alias.name.split('.')[0]
                            imported = sys.modules.get(alias.name if alias.asname else bound)
                            if isinstance(imported, types.ModuleType) and values.get(bound) is imported:
                                names.append(alias.name)
                    elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
                        imported = sys.modules.get(node.module)
                        if (isinstance(imported, types.ModuleType) and all(
                                alias.name != '*' and alias.name in vars(imported)
                                and (alias.asname or alias.name) in values
                                and values[alias.asname or alias.name] is vars(imported)[alias.name]
                                for alias in node.names)):
                            names.append(node.module)
                    for imported_name in names:
                        self.record(imported_name,
                            types.SimpleNamespace(f_code=types.SimpleNamespace(co_filename=filename), f_lineno=node.lineno),
                            evidence_kind='loaded_module_binding', importer_module=name)
        except Exception as exc:
            self.report['local_import_observation_error'] = type(exc).__name__ + ': ' + str(exc)[:500]
        self.capture_failures()

    def capture_failures(self):
        # Admission happens when the runner identifies selected source paths.
        # Keep earlier caught imports provisionally, then retain only failures
        # in those distributions. Unrelated installed modules cannot expand L1.
        pending_dependencies, self.dependency_failures = self.dependency_failures, []
        for failure in pending_dependencies:
            name = failure['importer']
            if any(name.startswith(namespace) for namespace in self.source_mapper.dependencies):
                try:
                    self.source_mapper.add(self.source_mapper.source_path(name), refresh=True)
                    self.failed_imports.append(failure)
                except (OSError, ValueError, TypeError) as exc:
                    self.source_mapper.dependency_capture_error = str(exc)
            else:
                self.dependency_failures.append(failure)
        if not self.failed_imports:
            return
        try:
            pending = {item['module'] for item in self.failed_imports if 'providers' not in item}
            providers = _import_failure_providers(pending) if pending else {}
            for item in self.failed_imports:
                if 'providers' not in item:
                    item['providers'] = providers.get(item['module'], [])
                module = sys.modules.get(item['full_module'])
                spec = vars(module).get('__spec__') if isinstance(module, types.ModuleType) else None
                item['resolved_after_failure'] = bool(item['operation'] == 'IMPORT_NAME'
                    and spec is not None and not getattr(spec, '_initializing', False))
        except Exception as exc:
            self.report['import_failure_observation_error'] = type(exc).__name__ + ': ' + str(exc)[:500]

    def failure(self, site, line, frame, exception):
        # Expected errors inside a test body do not diagnose discovery gates.
        if self.report.get('active_test') or not isinstance(exception[1], ImportError):
            return
        name, operation, symbol = site
        importer = self.relative(frame.f_code.co_filename)
        provisional = importer is None
        if provisional:
            importer = self.source_mapper.dependency_candidate(Path(frame.f_code.co_filename).absolute())
        if importer is None:
            return
        message = str(exception[1])
        key = (importer, line, name, operation, symbol, type(exception[1]).__name__, message)
        if key in self.failure_keys:
            return
        if len(self.failed_imports) + len(self.dependency_failures) >= 128 or self.failure_bytes >= 2 * 1048576:
            self.report['import_failures_truncated'] = True
            self.source_mapper.dependency_capture_error = 'Dependency discovery import observations were truncated'
            return
        trace = ''.join(traceback.format_exception(*exception))
        self.failure_keys.add(key)
        self.failure_bytes += len(trace.encode('utf-8'))
        (self.dependency_failures if provisional else self.failed_imports).append({'evidence_kind': 'failed_import', 'phase': 'collection',
            'module': name.split('.')[0], 'full_module': name, 'operation': operation, 'symbol': symbol,
            'importer': importer, 'line': line, 'python': sys.executable,
            'import_runtime': dict(self.runtime), 'session': self.report.get('native_session', {}),
            'exception_type': type(exception[1]).__name__, 'message': message[:4000],
            'traceback': trace[-16000:], 'traceback_truncated': len(trace) > 16000})

    def trace(self, frame, event, arg):
        if not self.active or not self.tracing or event != 'call':
            return None
        code = frame.f_code
        try:
            if dis.opmap['IMPORT_NAME'] not in code.co_code:
                return None  # No import instruction to observe, regardless of the owning file.
            filename = code.co_filename
            eligible = self.file_scope.get(filename)
            if eligible is None:
                prefix = self.source_prefix
                eligible = (filename.startswith(prefix) and not
                    set(filename[len(prefix):].split(os.sep)) &
                    {'.tox', '.nox', '.pixi', '.venv', 'venv', 'env', 'site-packages', 'dist-packages'})
                if not eligible and self.source_mapper.site(Path(filename).absolute()) is not None:
                    eligible = (self.relative(filename) is not None
                                or self.source_mapper.dependency_candidate(Path(filename).absolute()) is not None)
                # Cache exclusions separately, so third-party call volume does
                # not consume the source import-site observation budget.
                if len(self.file_scope) >= MAX_LOCAL_IMPORT_RESOLUTIONS:
                    self.file_scope.popitem(last=False)
                self.file_scope[filename] = eligible
            if not eligible:
                return None
            # Provisional dependency failures are discovery evidence only.
            # Do not opcode-trace unrelated libraries throughout test bodies.
            if self.report.get('active_test') and self.relative(filename) is None:
                return None
            if code not in self.code_sites:
                if len(self.code_sites) >= MAX_LOCAL_IMPORT_RESOLUTIONS:
                    self.report['local_import_resolutions_truncated'] = True
                    return None
                sites = {}
                if (self.relative(code.co_filename) is not None
                        or self.source_mapper.dependency_candidate(Path(code.co_filename).absolute()) is not None):
                    instructions = list(dis.get_instructions(code))
                    imported_name = None
                    for index, instruction in enumerate(instructions):
                        if instruction.opname == 'IMPORT_NAME':
                            imported_name = (instruction.argval if index >= 2
                                and instructions[index - 2].opname == 'LOAD_CONST'
                                and instructions[index - 2].argval == 0 else None)
                            if imported_name:
                                sites[instruction.offset] = (imported_name, 'IMPORT_NAME', None)
                        elif instruction.opname == 'IMPORT_FROM' and imported_name:
                            sites[instruction.offset] = (imported_name, 'IMPORT_FROM', instruction.argval)
                self.code_sites[code] = sites
            sites = self.code_sites[code]
            if not sites:
                return None
            frame.f_trace_opcodes = True
            frame.f_trace_lines = False
            pending = None

            def observe(frame, event, arg):
                nonlocal pending
                if not self.active or not self.tracing:
                    return None
                try:
                    if event == 'opcode':
                        if pending is not None:
                            site, line = pending
                            if site[1] == 'IMPORT_NAME':
                                self.record(site[0], types.SimpleNamespace(f_code=code, f_lineno=line))
                        pending = ((sites[frame.f_lasti], frame.f_lineno)
                                   if frame.f_lasti in sites and
                                   frame.f_builtins.get('__import__') is self.previous else None)
                    elif event == 'exception':
                        if pending is not None:
                            self.failure(pending[0], pending[1], frame, arg)
                        pending = None
                    elif event == 'return':
                        pending = None
                except Exception as exc:
                    self.report['local_import_observation_error'] = type(exc).__name__ + ': ' + str(exc)[:500]
                    pending = None
                return observe
            return observe
        except Exception as exc:
            self.report['local_import_observation_error'] = type(exc).__name__ + ': ' + str(exc)[:500]
            return None

    def relative(self, filename):
        if not isinstance(filename, str) or not filename or filename.startswith('<'):
            return None
        if filename in self.source_names:
            relative, epoch = self.source_names[filename]
            if relative is not None or epoch == len(self.source_mapper.dependencies):
                return relative
        path = Path(filename).absolute()
        if self.source_mapper.site(path) is not None:
            try:
                relative = self.source_mapper.add(path)
            except (OSError, ValueError, TypeError):
                relative = None
            # Retain the current working set. Freezing this cache at its
            # first discovery files repeats filesystem/RECORD checks in calls
            # from later-loaded libraries throughout timed test bodies.
            if filename not in self.source_names and len(self.source_names) >= MAX_LOCAL_IMPORT_RESOLUTIONS:
                self.source_names.popitem(last=False)
            self.source_names[filename] = (relative, len(self.source_mapper.dependencies))
            return relative
        # Avoid filesystem work for the many imports outside the checkout.
        if not str(path).startswith(str(self.root) + os.sep):
            return None
        path = path.resolve()
        return path.relative_to(self.root).as_posix() if _is_relative_to(path, self.root) else None

    def record(self, name, frame, evidence_kind='successful_import', importer_module=None):
        importer = self.relative(frame.f_code.co_filename)
        if importer is None or not isinstance(name, str):
            return
        module = sys.modules.get(name)
        if not isinstance(module, types.ModuleType):
            return
        values = vars(module)
        spec = values.get('__spec__')
        if spec is None or getattr(spec, '_initializing', False):
            return
        resolved = self.relative(values.get('__file__'))
        paths = []
        virtual = None
        if resolved is None and spec.origin is None:
            # Namespace packages have no __file__; their actual search
            # locations are the resolution evidence. Never add them to sys.path.
            locations = list(islice(values.get('__path__', ()), 33))
            if len(locations) > 32:
                return
            paths = [self.relative(path) for path in locations]
            if not paths or any(path is None for path in paths):
                paths = []
        external = resolved is None and not paths
        if external:
            # Only the owning interpreter's actual, initialized modules qualify.
            # Do not import anything or add search paths to manufacture receipts.
            if spec.name != name:
                return
            def runtime_path(value):
                if not isinstance(value, str) or not os.path.isabs(value):
                    return None
                path = Path(value).resolve()
                return str(path) if any(root != '/' and _is_relative_to(path, Path(root))
                    for root in (self.runtime['prefix'], self.runtime['base_prefix'])) else None
            if spec.origin is None:
                locations = list(islice(values.get('__path__', ()), 33))
                paths = [runtime_path(path) for path in locations]
                if not locations and values.get('__file__') is None and spec.loader is not None:
                    # Bind virtual submodules to their real loaded loader's
                    # source. This confirms an import site, not installation.
                    loader_name = type(spec.loader).__module__
                    loader_module = sys.modules.get(loader_name)
                    loader_file = vars(loader_module).get('__file__') if isinstance(loader_module, types.ModuleType) else None
                    local_loader, external_loader = self.relative(loader_file), runtime_path(loader_file)
                    if local_loader or external_loader:
                        virtual = {'name': name, 'loader_module': loader_name,
                                   'loader_origin': local_loader or external_loader,
                                   'loader_scope': 'repository' if local_loader else 'interpreter'}
                if not virtual and (not 1 <= len(paths) <= 32 or any(path is None for path in paths)):
                    return
            else:
                resolved = runtime_path(values.get('__file__'))
                if resolved is None or runtime_path(spec.origin) != resolved:
                    return
        records = self.external_records if external else self.records
        key = (importer, frame.f_lineno, name, resolved, tuple(paths))
        if key in self.seen:
            return
        if len(records) >= MAX_LOCAL_IMPORT_RESOLUTIONS:
            self.report[('external' if external else 'local') + '_import_resolutions_truncated'] = True
            return
        self.seen.add(key)
        record = {'module': name.split('.')[0], 'full_module': name,
                  'importer': importer, 'line': frame.f_lineno,
                  'evidence_kind': evidence_kind,
                  'python': sys.executable, 'session': self.report.get('native_session', {})}
        if evidence_kind == 'loaded_module_binding':
            record.update(binding_scope='module_top_level', binding_verified=True,
                          importer_module=importer_module)
        if external:
            record.update(resolution_scope='interpreter', initialization_complete=True,
                          import_runtime=dict(self.runtime))
        if resolved is not None:
            record['resolved_path'] = resolved
        elif virtual:
            record['resolved_virtual_module'] = virtual
        else:
            record['resolved_namespace_paths'] = paths
        records.append(record)

    def pause_tracing(self):
        if self.owns_trace and sys.gettrace() is self.hook:
            sys.settrace(None)
        elif self.owns_trace:
            self.trace_interrupted()
        self.owns_trace = False
        self.tracing = False

    def stop(self):
        self.active = False
        self.pause_tracing()

    def trace_interrupted(self):
        # Losing an observation channel does not invalidate completed receipts.
        # Unobserved sites stay pending; preserve the new tracer's ownership.
        limitations = self.report.setdefault('local_import_observation_limitations', [])
        message = 'Opcode import observation interrupted by another tracer; only completed module bindings supplement later sites.'
        if message not in limitations:
            limitations.append(message)


def _stop_import_observation():
    global _IMPORT_OBSERVER
    if _IMPORT_OBSERVER is not None:
        _IMPORT_OBSERVER.stop()
        _IMPORT_OBSERVER = None


def _import_failure_providers(modules):
    """Read installed module/distribution mappings, without importing providers.

    An import spelling is not a distribution name. Only top_level.txt or wheel
    RECORD paths can bind this diagnostic to a selected installation requirement.
    """
    result = {name: [] for name in modules}
    budget = [65536]
    for dist in islice(_FilesystemMetadata.distributions(), 512):
        metadata = getattr(dist, '_path', None)
        if not isinstance(metadata, Path) or not metadata.is_dir():
            continue
        names = modules.intersection(_distribution_modules(metadata))
        if not names:
            continue
        details = _distribution_details(dist, budget)
        if not details.get('name') or not details.get('version') or details.get('source_project_root'):
            continue
        for name in names:
            result[name].append({**details, 'python': sys.executable, 'environment': sys.prefix,
                'source': 'import_provider_metadata', 'module': name})
    return result


def _start_import_observation(root, trace=True):
    global _IMPORT_OBSERVER
    _stop_import_observation()
    _IMPORT_OBSERVER = _ImportObserver(root, _REPORT, trace=trace)


def _observe_test_imports(function):
    """Trace actual discovery/execution, never all native Python setup work.

    Native startup retains passive module bindings. Public runner entry points
    activate opcode observation before discovery imports, including custom
    unittest/nose2 programs, and release it when they return. A nested runner
    must not stop an outer pytest observer or replace an application's tracer.
    """
    @functools.wraps(function)
    def observed(*args, **kwargs):
        observer = _IMPORT_OBSERVER
        started = observer is not None and observer.active and not observer.tracing
        if started:
            observer.start_tracing()
        try:
            return function(*args, **kwargs)
        finally:
            if started:
                observer.capture_bindings()
                observer.pause_tracing()
    return observed


_LAST_FLUSH = 0.0
_WORKER = False
_XDIST_CONTROLLER = False
_FAILURE_KEYS = {}
_FAILURE_DIAGNOSTIC_GROUPS = {}
_SKIP_KEYS = {}
_TRACE_STREAM = None
_NEXT_STACK_SAMPLE = float('inf')
_STACK_SAMPLES = deque(maxlen=TEST_COMPUTATION_MAX_SAMPLES)
_CASE_REPORTS = {}
_RESUMED_NODEIDS = set()
_OUTCOME_KEYS = ('passed', 'skipped', 'xfailed', 'xpassed', 'failed', 'errors')
_COLLECTION_REPORTS = set()
_UNITTEST_SELECTION = []
_NOSE2_RUNNING = False
_SPHINX_RUNNING = False


def _close_trace_stream():
    global _TRACE_STREAM
    if _TRACE_STREAM is not None:
        _TRACE_STREAM.close()
        _TRACE_STREAM = None


import atexit
atexit.register(_close_trace_stream)
_REPORT_LOCK = threading.RLock()


def _report_limit_error(size):
    return {**_new_test_report(), 'controller_failure': True,
            'infrastructure_error': 'probe_report_size_limit',
            'error': f'Test report exceeds {TEST_REPORT_LIMIT} bytes (observed at least {size}); diagnostics are incomplete.',
            'report_truncated': True, 'failures_truncated': True, 'skip_reasons_truncated': True}


def _serialize_test_report(report):
    """Keep report counts and failure identities within the reader's byte budget."""
    serialized = _json_text(report)
    original_bytes = len(serialized.encode('utf-8'))
    if original_bytes <= TEST_REPORT_LIMIT:
        return serialized

    def shorten(value, limit, key=''):
        # These fields bind errors to a test/interpreter and must remain exact.
        if key in {'nodeid', 'python', 'python_executable', 'environment', 'session', 'traceback_sha256',
                   'reason'}:
            return value
        if isinstance(value, str) and len(value) > limit:
            half = max(1, (limit - 40) // 2)
            return value[:half] + '\n[report diagnostic text truncated]\n' + value[-half:]
        if isinstance(value, list):
            return [shorten(item, limit) for item in value]
        if isinstance(value, dict):
            result = {name: shorten(item, limit, name) for name, item in value.items()}
            if result.get('traceback') != value.get('traceback'):
                result['traceback_truncated'] = True
            if value.get('source') == 'observed_exception_object' and result != value:
                result['complete'] = False
                result['limitations'] = [*result.get('limitations', []), 'report_text_budget']
            return result
        return value

    for limit in (4096, 2048, 1024, 512, 256, 128):
        bounded = dict(report)
        for key in ('failures', 'skip_reasons', 'collection_adjustments', 'auxiliary_sessions'):
            if key in report:
                bounded[key] = shorten(report[key], limit)
        bounded.update(report_truncated=True, report_truncation={
            'reason': 'diagnostic_text_byte_budget', 'original_bytes': original_bytes,
            'byte_limit': TEST_REPORT_LIMIT, 'diagnostic_string_limit': limit})
        serialized = _json_text(bounded)
        if len(serialized.encode('utf-8')) <= TEST_REPORT_LIMIT:
            return serialized

    # Unexpected oversized identity/metadata must be an explicit controller
    # failure, never an apparently missing report or a successful empty suite.
    fallback = _report_limit_error(original_bytes)
    for key, default in _new_test_report().items():
        if type(default) is int and type(report.get(key)) is int:
            fallback[key] = report[key]
    for key in ('adapter', 'mode', 'selection_sha256'):
        if isinstance(report.get(key), str) and len(report[key]) <= 128:
            fallback[key] = report[key]
    for key in ('parallel', 'native_process_complete', 'report_available'):
        if type(report.get(key)) is bool:
            fallback[key] = report[key]
    if report.get('report_complete') is not True:
        for key in ('session_pid', 'test_pid'):
            if type(report.get(key)) is int and 0 < report[key] < 2 ** 31:
                fallback[key] = report[key]
    if report.get('session_role') == 'auxiliary_collection':
        fallback['session_role'] = 'auxiliary_collection'
    if type(report.get('active_native_sessions')) is int:
        fallback['active_native_sessions'] = report['active_native_sessions']
    if isinstance(report.get('native_sessions'), list):
        fallback.update(native_sessions=[], native_sessions_truncated=True,
                        native_session_count=len(report['native_sessions']))
    return _json_text(fallback)


def _flush_report(force=False):
    global _LAST_FLUSH
    destination = os.environ.get('REPO_ENV_PROBE_REPORT')
    if not destination:
        return
    if _REPORT.get('report_complete') is True and 'repair_dependency_observation' not in _REPORT:
        _REPORT['repair_dependency_observation'] = {
            'python': sys.executable, 'environment': sys.prefix,
            'packages': repair_dependency_evidence(), 'policy': resolver_policy_observation()}
    if _REPORT.get('report_complete') is True and _IMPORT_OBSERVER is not None:
        _IMPORT_OBSERVER.capture_bindings()
        if 'project_distributions' not in _REPORT:
            try:
                _REPORT['project_distributions'] = [project_distribution_observation(_IMPORT_OBSERVER.root)]
            except (OSError, ValueError, TypeError) as exc:
                _REPORT['project_distribution_observation_error'] = type(exc).__name__
    with _REPORT_LOCK:
        now = time.monotonic()
        if not force and now - _LAST_FLUSH < 0.25:
            return
        target = Path(destination)
        if _WORKER:
            # Each xdist worker publishes its own active test/deadline. Only
            # the controller writes aggregate counts into report.json.
            target = target.with_name(f'worker-{os.getpid()}.json')
        temporary = target.with_suffix('.tmp')
        serialized = _serialize_test_report(_REPORT)
        temporary.write_text(serialized, encoding='utf-8')
        temporary.replace(target)
        # Native runners can delete their temporary report directories while
        # unwinding. Keep the latest atomic per-process snapshot outside them
        # so the controller can export it after cancellation, before docker rm.
        diagnostic = os.environ.get('REPO_ENV_DIAGNOSTIC_DIR')
        if diagnostic:
            try:
                checkpoint = Path(diagnostic + '-progress')
                checkpoint.mkdir(parents=True, exist_ok=True)
                mirror = checkpoint / f'report-{os.getpid()}.json'
                pending = mirror.with_suffix('.tmp')
                pending.write_text(serialized, encoding='utf-8')
                pending.replace(mirror)
            except OSError as exc:
                _REPORT['progress_checkpoint_error'] = type(exc).__name__ + ': ' + str(exc)[:500]
        _LAST_FLUSH = now


def _selection(ids):
    ids = sorted(ids)
    digest = hashlib.sha256()
    for nodeid in ids:
        digest.update(nodeid.encode('utf-8') + b'\0')
    _REPORT['selection_sha256'] = digest.hexdigest()
    destination = os.environ.get('REPO_ENV_PROBE_COLLECTION')
    if destination:
        target = Path(destination)
        temporary = target.with_suffix(f'.{os.getpid()}.tmp')
        temporary.write_text(json.dumps(ids, ensure_ascii=False), encoding='utf-8')
        temporary.replace(target)


def _parameter_value(value, root, files, depth=0, budget=None):
    """Encode observed values without repr, pickle, or executing user methods.

    Unknown objects remain unproved. Indices alone cannot distinguish a changed
    parameter value at the same position. Only digests leave this process.
    """
    if budget is None:
        budget = [10000, MAX_FILE_BYTES]
    budget[0] -= 1
    cls = type(value)
    budget[1] -= (len(value) * 4 if cls in (str, bytes) else
                  value.bit_length() if cls is int else 32)
    if depth > 16 or min(budget) < 0:
        raise ValueError('Parameter nesting exceeds evidence limit')
    if cls in (str, bytes, list, tuple, dict, set, frozenset) and len(value) > 10000:
        raise ValueError('Parameter value exceeds observation limit')
    if value is None or cls in (bool, int, str):
        return [cls.__name__, value]
    if cls is float:
        return ['float', value.hex()]
    if cls is bytes:
        return ['bytes', value.hex()]
    if cls in (list, tuple, set, frozenset):
        values = [_parameter_value(v, root, files, depth + 1, budget) for v in value]
        if cls in (set, frozenset):
            values.sort(key=lambda v: json.dumps(v, sort_keys=True))
        return [cls.__name__, values]
    if cls is dict:
        # Dict insertion order can affect the test; do not normalize it away.
        return ['dict', [[_parameter_value(k, root, files, depth + 1, budget),
                          _parameter_value(v, root, files, depth + 1, budget)] for k, v in value.items()]]
    if cls.__module__ == 'builtins' and issubclass(cls, BaseException):
        state = {'args': value.args, **vars(value)}
        if isinstance(value, OSError):
            state.update({k: getattr(value, k, None) for k in
                          ('errno', 'strerror', 'filename', 'filename2', 'winerror')})
        return ['exception', cls.__name__, _parameter_value(state, root, files, depth + 1, budget)]
    # Repository dataclasses are common parameter records. Require ordinary
    # stored fields and bind their type to immutable source, never just a name.
    import dataclasses
    if dataclasses.is_dataclass(cls) and cls.__getattribute__ is object.__getattribute__:
        path = inspect.getsourcefile(cls)
        source = _parameter_source(path, root, files)
        fields = vars(value)
        names = [field.name for field in dataclasses.fields(cls)]
        if set(fields) != set(names):
            raise ValueError('Unobserved dataclass state')
        return ['dataclass', cls.__module__, cls.__qualname__, source,
                [[name, _parameter_value(fields[name], root, files, depth + 1, budget)] for name in names]]
    raise ValueError('Unsupported parameter type')


def _parameter_source(filename, root, files):
    path = Path(filename).absolute()
    relative = path.relative_to(root)
    if '..' in relative.parts or any((root / Path(*relative.parts[:i])).is_symlink()
                                     for i in range(len(relative.parts) + 1)):
        raise ValueError('Unverified parameter source')
    if path not in files:
        if path.stat().st_size > MAX_FILE_BYTES:
            raise ValueError('Parameter source exceeds limit')
        files[path] = [relative.as_posix(), hashlib.sha256(path.read_bytes()).hexdigest()]
    return files[path]


def _write_parameter_identities(items, root):
    """Keep display IDs intact and separately attest parameter assignments."""
    destination = os.environ.get('REPO_ENV_PROBE_COLLECTION')
    if not destination:
        return
    from _pytest.python import Function
    records, files = [], {}
    for item in items:
        try:
            if type(item) is not Function or not getattr(item, 'callspec', None):
                continue
            if not item.originalname or not item.originalname.isidentifier():
                continue
            params = item.callspec.params
            if not params or not all(type(k) is str for k in params):
                continue
            budget = [10000, MAX_FILE_BYTES]
            payload = [_parameter_source(str(item.path), root, files),
                       item.parent.nodeid, item.originalname,
                       [[name, _parameter_value(params[name], root, files, budget=budget)] for name in sorted(params)]]
            # Pytest also changed callspec.indices across versions. They are
            # collection bookkeeping, not parameter values. Repeated equal
            # assignments are preserved by the controller's multiset counts.
            encoded = json.dumps(payload, ensure_ascii=True, separators=(',', ':')).encode()
            if len(encoded) > MAX_FILE_BYTES:
                continue
            records.append([hashlib.sha256(item.nodeid.encode()).hexdigest(),
                            hashlib.sha256(encoded).hexdigest()])
        except (ValueError, TypeError, AttributeError, KeyError, OSError, RecursionError):
            continue
    receipt = {'schema_version': 1, 'selection_sha256': _REPORT.get('selection_sha256'),
               'records': records}
    if (_REPORT.get('resume_key') and _REPORT.get('parallel') is False
            and not os.environ.get('REPO_ENV_NATIVE_REPORTS')):
        # Preserve order and every parameter value for which the existing
        # source observer has a stable identity, including on a resumed run.
        digest = hashlib.sha256()
        for item in items:
            digest.update(item.nodeid.encode() + b'\0')
        digest.update(_json_text(records).encode())
        _REPORT['crash_collection_sha256'] = digest.hexdigest()
        expected = os.environ.get('REPO_ENV_CRASH_COLLECTION')
        if expected and expected != digest.hexdigest():
            import pytest
            _observation_error(_REPORT, 'Pytest collection order or parameter bindings changed during crash continuation.')
            _flush_report(force=True)
            pytest.exit(_REPORT['observation_error'], returncode=3)
    target = Path(destination).with_name('parameter-identities.json')
    temporary = target.with_suffix(f'.{os.getpid()}.tmp')
    temporary.write_text(json.dumps(receipt), encoding='utf-8')
    temporary.replace(target)


def _read_parameter_identities(collection_path, ids):
    """An absent/partial receipt never weakens the ordinary exact-ID check."""
    try:
        path = collection_path.with_name('parameter-identities.json')
        if path.stat().st_size > 16_000_000:
            return {}
        receipt = json.loads(path.read_text())
        digest = hashlib.sha256(b''.join(n.encode() + b'\0' for n in sorted(ids))).hexdigest()
        keys = {hashlib.sha256(n.encode()).hexdigest() for n in ids}
        records = receipt['records']
        if (receipt.get('schema_version') != 1 or receipt.get('selection_sha256') != digest
                or not isinstance(records, list) or len(records) > len(keys)
                or any(not isinstance(r, list) or len(r) != 2 or r[0] not in keys
                       or not isinstance(r[1], str) or not re.fullmatch('[a-f0-9]{64}', r[1])
                       for r in records) or len(dict(records)) != len(records)):
            return {}
        return dict(records)
    except (OSError, ValueError, TypeError, KeyError):
        return {}


def _native_parameter_identities(folder, sessions, ids):
    """Retain session identity when joining child collection receipts."""
    wanted = {(json.dumps(s.get('native_session', {}), sort_keys=True), s.get('selection_sha256'))
              for s in sessions}
    records, conflicts = {}, set()
    for report_path in islice(folder.glob('process-*/report.json'), 512):
        report = _read_test_report(report_path) or {}
        if report.get('session_role') == 'auxiliary_collection':
            continue
        identity = json.dumps(report.get('native_session', {}), sort_keys=True)
        if (identity, report.get('selection_sha256')) not in wanted:
            continue
        path = report_path.with_name('collection.json')
        try:
            if path.stat().st_size > 16_000_000:
                continue
            local_ids = json.loads(path.read_text())
            receipts = _read_parameter_identities(path, local_ids)
            for node in local_ids:
                key = hashlib.sha256(node.encode()).hexdigest()
                if key not in receipts:
                    continue
                global_key = hashlib.sha256((identity + '::' + node).encode()).hexdigest()
                value = hashlib.sha256((identity + '\0' + receipts[key]).encode()).hexdigest()
                if global_key in records and records[global_key] != value:
                    conflicts.add(global_key)
                records[global_key] = value
        except (OSError, ValueError, TypeError):
            continue
    keys = {hashlib.sha256(n.encode()).hexdigest() for n in ids}
    return {k: v for k, v in records.items() if k in keys and k not in conflicts}


_TEST_BUDGETS = {}
_TIMEOUT_SOURCE_CACHE = {}
_UNKNOWN_TIMEOUT_VALUE = object()


class _TimeoutReceiver:
    """Symbolic receiver only: no repository constructor is executed."""
    def __init__(self, api, declarations=()):
        self.api, self.declarations = api, declarations


class _OperationTimeoutDeclarations:
    """Bounded source declarations reachable from a selected Python test.

    Resolve loaded API identities, literals, arguments and repository helpers;
    never evaluate expressions, descriptors, imports or timeout callbacks. A
    declaration is not proof of an executed operation or a whole-test duration.
    API adapters describe units/scope, not repository names or expected results.
    """
    CONSTRUCTORS = {'nbclient.client.NotebookClient',
                    'nbconvert.preprocessors.execute.ExecutePreprocessor',
                    'subprocess.Popen', 'requests.sessions.Session'}
    CALLS = {'subprocess.run': ('timeout', None, 'process_wait'),
             'asyncio.tasks.wait_for': ('timeout', 1, 'awaitable'),
             'asyncio.timeouts.timeout': ('delay', 0, 'async_context'),
             'nbclient.client.execute': ('timeout', None, 'notebook_cell')}
    for _method in ('get', 'post', 'put', 'patch', 'delete', 'head', 'options', 'request'):
        CALLS['requests.api.' + _method] = ('timeout', None, 'http_connect_read')

    def __init__(self, root):
        self.root = Path(root).resolve()
        self.records, self.stack = [], set()
        self.complete = True
        self.functions = self.nodes = 0

    def identity(self, value):
        if value is None or value is _UNKNOWN_TIMEOUT_VALUE:
            return None
        for qualified in self.CONSTRUCTORS | self.CALLS.keys():
            module, name = qualified.rsplit('.', 1)
            loaded = sys.modules.get(module)
            if isinstance(loaded, types.ModuleType) and vars(loaded).get(name) is value:
                declared_module = (value.__module__ if type(value) is types.FunctionType else
                                   type.__getattribute__(value, '__module__') if isinstance(value, type) else None)
                if declared_module != module:
                    continue  # A repository monkeypatch does not retain the library's contract.
                # A repository module named like a client is not that API.
                origin = vars(loaded).get('__file__')
                if type(origin) is str and _is_relative_to(Path(origin).resolve(), self.root):
                    parts = Path(origin).resolve().relative_to(self.root).parts
                    if not set(parts) & (SKIP_DIRS | {'site-packages', 'dist-packages'}):
                        continue
                return qualified
        return None

    def declaration(self, api, unit, value, filename, node):
        valid = value is None or (type(value) in (int, float) and math.isfinite(value)
                                  and (value >= 0 or unit == 'notebook_cell' and value == -1))
        if unit == 'http_connect_read':
            valid = value is None or (type(value) in (int, float) and math.isfinite(value) and value > 0)
            if type(value) is tuple and len(value) == 2:
                valid = all(v is None or type(v) in (int, float) and math.isfinite(v) and v > 0 for v in value)
        return {'scope': 'operation', 'unit': unit, 'api': api,
                'value': value if valid else None, 'status': 'declared' if valid else 'unresolved',
                'path': str(Path(filename).relative_to(self.root)), 'line': node.lineno,
                'source': 'reachable_source_declaration_not_execution_receipt'}

    def expression(self, node, names, globals_, filename):
        self.nodes += 1
        unknown = _UNKNOWN_TIMEOUT_VALUE
        if node is None or self.nodes > 4096:
            self.complete &= self.nodes <= 4096
            return unknown
        if isinstance(node, ast.Constant) or (sys.version_info < (3, 8) and
                isinstance(node, (ast.Num, ast.Str, ast.NameConstant))):
            value = ast.literal_eval(node)
            return value if value is None or type(value) in (bool, int, float, str) else unknown
        if isinstance(node, ast.Name):
            return names.get(node.id, globals_.get(node.id, unknown))
        if isinstance(node, ast.Attribute):
            owner = self.expression(node.value, names, globals_, filename)
            if isinstance(owner, types.ModuleType):
                return vars(owner).get(node.attr, unknown)
            if isinstance(owner, _TimeoutReceiver):
                return (owner, node.attr)
            return unknown
        if isinstance(node, (ast.Tuple, ast.List)) and len(node.elts) <= 16:
            return tuple(self.expression(n, names, globals_, filename) for n in node.elts)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
            value = self.expression(node.operand, names, globals_, filename)
            return (-value if isinstance(node.op, ast.USub) else value) if type(value) in (int, float) else unknown
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub, ast.Mult, ast.Div)):
            left = self.expression(node.left, names, globals_, filename)
            right = self.expression(node.right, names, globals_, filename)
            if all(type(v) in (int, float) and math.isfinite(v) and abs(v) <= 1e9 for v in (left, right)):
                if isinstance(node.op, ast.Add): return left + right
                if isinstance(node.op, ast.Sub): return left - right
                if isinstance(node.op, ast.Mult): return left * right
                if right: return left / right
            return unknown
        if isinstance(node, ast.Call):
            function = self.expression(node.func, names, globals_, filename)
            args = [self.expression(n, names, globals_, filename) for n in node.args]
            kwargs = {n.arg: self.expression(n.value, names, globals_, filename) for n in node.keywords if n.arg}
            api = self.identity(function)
            if api in self.CONSTRUCTORS:
                declarations = []
                if api.startswith(('nbclient.', 'nbconvert.')):
                    for key, unit in (('timeout', 'notebook_cell'), ('startup_timeout', 'kernel_startup')):
                        if key in kwargs:
                            value = kwargs[key]
                            if key == 'timeout' and kwargs.get('timeout_func') is not None:
                                value = unknown  # A callback supersedes the constant; do not execute it.
                            declarations.append(self.declaration(api + '.' + key, unit, value, filename, node))
                return _TimeoutReceiver(api, declarations)
            contract = self.CALLS.get(api)
            if type(function) is tuple and len(function) == 2 and isinstance(function[0], _TimeoutReceiver):
                owner, method = function
                api = owner.api + '.' + method
                if owner.api.startswith(('nbclient.', 'nbconvert.')) and method in {
                        'preprocess', 'execute', 'async_execute', 'execute_cell', 'async_execute_cell'}:
                    self.records.extend({**d, 'consumer_line': node.lineno} for d in owner.declarations)
                elif owner.api == 'subprocess.Popen' and method in {'wait', 'communicate'}:
                    contract = ('timeout', 0 if method == 'wait' else 1, 'process_wait')
                elif owner.api == 'requests.sessions.Session' and method in {
                        'get', 'post', 'put', 'patch', 'delete', 'head', 'options', 'request'}:
                    contract = ('timeout', None, 'http_connect_read')
            if contract:
                key, position, unit = contract
                if key in kwargs or position is not None and len(args) > position:
                    value = kwargs.get(key, args[position] if position is not None and len(args) > position else unknown)
                    self.records.append(self.declaration(api, unit, value, filename, node))
            elif isinstance(function, (types.FunctionType, types.MethodType)):
                self.function(function, args, kwargs)
            if len(self.records) > 32:
                self.records = self.records[:32]
                self.complete = False
            return unknown
        # Examine nested calls (await, comprehensions, etc.), not lambda bodies.
        if not isinstance(node, (ast.Lambda, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            for child in ast.iter_child_nodes(node):
                self.expression(child, names, globals_, filename)
        return unknown

    def statements(self, statements, names, globals_, filename):
        unknown = _UNKNOWN_TIMEOUT_VALUE
        for node in statements:
            if self.nodes > 4096:
                self.complete = False
                break
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                names[node.name] = unknown
            elif isinstance(node, (ast.Assign, ast.AnnAssign, ast.AugAssign)):
                value = self.expression(node.value, names, globals_, filename)
                if isinstance(node, ast.AugAssign):
                    value = unknown  # An update is not the right-hand value or the old binding.
                targets = node.targets if isinstance(node, ast.Assign) else [node.target]
                for target in targets:
                    if isinstance(target, ast.Attribute):
                        owner = self.expression(target.value, names, globals_, filename)
                        if isinstance(owner, _TimeoutReceiver) and owner.api.startswith(('nbclient.', 'nbconvert.')):
                            units = {'timeout': 'notebook_cell', 'startup_timeout': 'kernel_startup'}
                            if target.attr in units:
                                api = owner.api + '.' + target.attr
                                owner.declarations = [d for d in owner.declarations if d['api'] != api] + [
                                    self.declaration(api, units[target.attr], value, filename, node)]
                            elif target.attr in {'config', 'timeout_func'}:
                                owner.declarations = [{**d, 'status': 'unresolved', 'value': None}
                                                      for d in owner.declarations]
                            continue
                    for part in ast.walk(target):
                        if isinstance(part, ast.Name):
                            names[part.id] = value if isinstance(target, ast.Name) else unknown
            elif isinstance(node, (ast.Import, ast.ImportFrom)):
                for alias in node.names:
                    module = node.module if isinstance(node, ast.ImportFrom) else alias.name
                    loaded = sys.modules.get(module)
                    value = vars(loaded).get(alias.name, unknown) if isinstance(node, ast.ImportFrom) and isinstance(loaded, types.ModuleType) else loaded
                    if isinstance(node, ast.Import) and not alias.asname:
                        value = sys.modules.get(alias.name.split('.')[0])
                    names[alias.asname or alias.name.split('.')[0]] = value if value is not None else unknown
            elif isinstance(node, ast.If):
                condition = self.expression(node.test, names, globals_, filename)
                branches = [node.body if condition else node.orelse] if type(condition) is bool else [node.body, node.orelse]
                for branch in branches:
                    self.statements(branch, dict(names), globals_, filename)
                # Conditional assignments must not leave an earlier constant bound.
                for child in ast.walk(node):
                    if isinstance(child, ast.Name) and isinstance(child.ctx, ast.Store):
                        names[child.id] = unknown
            elif isinstance(node, (ast.For, ast.AsyncFor, ast.While, ast.With, ast.AsyncWith, ast.Try)):
                # Scope declarations may repeat, but they are never multiplied
                # into an invented test duration or renewed on loop iterations.
                for field, value in ast.iter_fields(node):
                    if type(value) is list and value and isinstance(value[0], ast.stmt):
                        self.statements(value, dict(names), globals_, filename)
                    elif isinstance(value, ast.AST):
                        self.expression(value, names, globals_, filename)
                    elif type(value) is list:
                        for child in value:
                            if isinstance(child, ast.withitem):
                                self.expression(child.context_expr, names, globals_, filename)
                            elif isinstance(child, ast.ExceptHandler):
                                self.statements(child.body, dict(names), globals_, filename)
                for child in ast.walk(node):
                    if isinstance(child, ast.Name) and isinstance(child.ctx, ast.Store):
                        names[child.id] = unknown
            else:
                self.expression(node, names, globals_, filename)
                if isinstance(node, (ast.Return, ast.Raise)):
                    break

    def function(self, function, args=(), kwargs=None):
        if isinstance(function, types.MethodType):
            function, args = function.__func__, [_UNKNOWN_TIMEOUT_VALUE, *args]
        if type(function) is not types.FunctionType:
            return
        path = Path(function.__code__.co_filename).resolve()
        if not _is_relative_to(path, self.root) or set(path.relative_to(self.root).parts) & SKIP_DIRS:
            return
        if id(function) in self.stack or len(self.stack) >= 8 or self.functions >= 32:
            self.complete = False
            return
        self.functions += 1
        try:
            if path not in _TIMEOUT_SOURCE_CACHE:
                if len(_TIMEOUT_SOURCE_CACHE) >= 128:
                    _TIMEOUT_SOURCE_CACHE.clear()
                source = _bounded_text(path, 262144)
                _TIMEOUT_SOURCE_CACHE[path] = ast.parse(source, filename=str(path))
            tree = _TIMEOUT_SOURCE_CACHE[path]
            node = next(n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
                        and min([n.lineno] + [d.lineno for d in n.decorator_list]) == function.__code__.co_firstlineno)
        except (OSError, ValueError, SyntaxError, StopIteration, RecursionError):
            self.complete = False
            return
        parameters = [a.arg for a in [*getattr(node.args, 'posonlyargs', []), *node.args.args]]
        names = {n: _UNKNOWN_TIMEOUT_VALUE for n in function.__code__.co_varnames}
        defaults = function.__defaults__ or ()
        if defaults:
            names.update(zip(parameters[-len(defaults):], defaults))
        names.update(function.__kwdefaults__ or {})
        names.update(zip(parameters, args))
        names.update(kwargs or {})
        self.stack.add(id(function))
        try:
            self.statements(node.body, names, function.__globals__, str(path))
        finally:
            self.stack.remove(id(function))

    def collect(self, function, parameters=None):
        self.function(function, kwargs=parameters)
        unique = {json.dumps(r, sort_keys=True): r for r in self.records}
        return {'declarations': list(unique.values())[:32], 'complete': self.complete,
                'source': 'bounded_selected_test_call_graph',
                'limitations': 'Only recognized loaded APIs and statically resolved arguments/helpers. '
                    'Dynamic configuration, arbitrary methods and unexecuted imports remain unknown. '
                    'Operation limits never establish a whole-test duration.'}


def _pytest_test_timeout(item, config):
    marker = item.get_closest_marker('timeout')
    module = sys.modules.get('pytest_timeout')
    reader = vars(module).get('_get_item_settings') if isinstance(module, types.ModuleType) else None
    if callable(reader) and config.pluginmanager.is_registered(module):
        try:
            settings = reader(item)
            seconds = settings.timeout
            if type(seconds) in (int, float) and math.isfinite(seconds) and seconds >= 0:
                return {'source': 'repository_pytest_timeout', 'scope': 'test_call' if settings.func_only else 'test',
                        'seconds': seconds, 'enforcement': 'pytest-timeout',
                        'declaration': 'marker' if marker else 'resolved_cli_env_or_ini'}
        except Exception:
            return {'source': 'repository_pytest_timeout', 'status': 'unresolved'}
    if marker is not None:
        seconds = marker.kwargs.get('timeout', marker.args[0] if marker.args else None)
        if type(seconds) in (int, float) and math.isfinite(seconds) and seconds >= 0:
            func_only = marker.kwargs.get('func_only', marker.args[2] if len(marker.args) > 2 else False)
            return {'source': 'repository_pytest_timeout_marker', 'scope': 'test_call' if func_only is True else 'test',
                    'seconds': seconds, 'enforcement': 'controller', 'declaration': 'marker'}
        return {'source': 'repository_pytest_timeout_marker', 'status': 'unresolved'}
    return None


def _pytest_session_timeout(config):
    """Keep a runner's between-test session timer distinct from a hard wall cap."""
    module = sys.modules.get('pytest_timeout')
    if not isinstance(module, types.ModuleType) or not config.pluginmanager.is_registered(module):
        return None
    try:
        seconds = config.stash[vars(module)['SESSION_TIMEOUT_KEY']]
        if type(seconds) in (int, float) and math.isfinite(seconds) and seconds > 0:
            return {'source': 'pytest-timeout', 'scope': 'pytest_session', 'seconds': seconds,
                    'enforcement': 'runner_between_tests',
                    'controller_suite_budget': 'independent_shared_hard_cap'}
    except (AttributeError, KeyError, TypeError):
        pass
    return None


def _extendible_test_deadline(seconds, policy):
    return (seconds == DEFAULT_TEST_TIMEOUT and not policy.get('explicit')
            and policy.get('source', 'controller_default_or_explicit') == 'controller_default_or_explicit')


def _resolve_test_budget(default, repository=None, operations=None, *, explicit=False, slow=False):
    """Only limits with the same scope compete; outer hard budgets still apply."""
    repository, operations = repository or {}, operations or {}
    declarations = operations.get('declarations', [])
    policy = {'source': 'controller_default_or_explicit', 'scope': 'test', 'seconds': default,
              'explicit': explicit, 'controller_default_seconds': default,
              'repository': repository, 'operations': operations,
              'suite_and_total_deadlines_retained': True}
    if explicit or default == 0:
        policy['resolution'] = 'explicit_controller_limit' if explicit else 'controller_watchdog_disabled'
    elif repository and repository.get('status') != 'unresolved':
        delegated = repository['enforcement'] != 'controller'
        policy.update(source='repository_test_timeout', scope=repository['scope'],
                      seconds=0 if delegated else repository['seconds'],
                      resolution='repository_timer' if delegated else 'repository_declared_test_limit')
    elif any(d.get('status') == 'declared' for d in declarations):
        policy.update(source='repository_operation_timeouts', scope='operation', seconds=0,
                      resolution='operation_limits_and_suite_deadline')
    elif slow:
        policy.update(source='controller_slow_marker_policy', seconds=max(600, default),
                      resolution='slow_marker_fallback')
    if explicit and default > 0:
        larger = [d for d in declarations if d.get('status') == 'declared'
                  and type(d.get('value')) in (int, float) and d['value'] > default]
        if larger or type(repository.get('seconds')) in (int, float) and repository['seconds'] > default:
            policy['conflict'] = 'explicit_controller_cap_shorter_than_repository_declaration'
    return policy


def _test_budget_summary(policy):
    return {**{k: policy[k] for k in ('source', 'scope', 'seconds', 'resolution', 'explicit', 'conflict') if k in policy},
            'repository': policy.get('repository', {}),
            'operation_declarations': len(policy.get('operations', {}).get('declarations', [])),
            'suite_and_total_deadlines_retained': True}


def _start_test(nodeid):
    global _TRACE_STREAM, _NEXT_STACK_SAMPLE
    _start_runtime_provenance()
    if _RUNTIME_PROVENANCE is not None:
        _RUNTIME_PROVENANCE.owner_thread = threading.get_ident()
    if _REPORT.get('test_pid') != os.getpid():
        _REPORT['test_pid'] = os.getpid()
        _REPORT.pop('test_process_birth', None)
        if sys.platform.startswith('linux'):
            try:
                _REPORT['test_process_birth'] = _linux_process_identity(os.getpid())[1]
            except (OSError, ValueError, IndexError):
                pass  # An unavailable identity must not be invented.
        try:
            _close_trace_stream()
            trace = Path(os.environ['REPO_ENV_PROBE_REPORT']).with_name(f'traceback-{os.getpid()}.log')
            _TRACE_STREAM = trace.open('w', encoding='utf-8')
            _REPORT['stack_scope'] = 'cooperative_test_thread'
            _REPORT['stack_path'] = str(trace)
        except (AttributeError, OSError, RuntimeError, ValueError, KeyError):
            if _TRACE_STREAM:
                _TRACE_STREAM.close()
                _TRACE_STREAM = None
    # Timeout diagnostics read only samples belonging to this invocation.
    _REPORT.pop('stack_offset', None)
    if _TRACE_STREAM is not None:
        _REPORT['stack_offset'] = os.fstat(_TRACE_STREAM.fileno()).st_size
    _REPORT['active_test'] = str(nodeid)
    _REPORT['active_invocation_id'] = os.environ.get('REPO_ENV_INVOCATION_ID')
    _REPORT['active_thread_ident'] = threading.get_ident()
    _REPORT['active_test_started_at'] = time.monotonic()
    if _HTTP_OBSERVER is not None and _HTTP_OBSERVER.nodeid == str(nodeid):
        # Only the executing item's observer produces this snapshot. Advertise
        # it before writing so a real write failure still blocks incomplete
        # evidence; absent instrumentation must not promise a nonexistent file.
        path = _http_snapshot_path()
        if path is not None:
            _REPORT['http_snapshot_path'] = str(path)
        try:
            _HTTP_OBSERVER.persist(force=True)
        except (OSError, ValueError):
            pass
    policy = _TEST_BUDGETS.get(str(nodeid)) or _resolve_test_budget(
        float(os.environ.get('REPO_ENV_PER_TEST_TIMEOUT', '0')),
        explicit=os.environ.get('REPO_ENV_TEST_TIMEOUT_FIXED') == '1')
    _REPORT['test_timeout_seconds'] = policy['seconds']
    _REPORT['active_test_budget'] = policy
    _REPORT.pop('active_test_phase', None)
    _REPORT.pop('active_test_phase_started_at', None)
    _record_test_thread()
    _STACK_SAMPLES.clear()
    _NEXT_STACK_SAMPLE = (_REPORT['active_test_started_at'] + TEST_ACTIVITY_INTERVAL
                          if _REPORT.get('test_thread') else float('inf'))
    if _REPORT.get('test_thread') and _HTTP_OBSERVER is not None and _HTTP_OBSERVER.nodeid == str(nodeid):
        # Use events from the observer already in place. Adding a Python
        # profile callback can resynchronize a caller's locals() on C calls.
        _REPORT['test_thread']['sampling_backend'] = _HTTP_OBSERVER.backend or _HTTP_OBSERVER.audit_backend
    # A fast collection/skip followed by a native-code stall must not leave
    # the parent reading the old empty snapshot for the entire suite timeout.
    _flush_report(force=True)


def _stop_test():
    global _NEXT_STACK_SAMPLE
    _NEXT_STACK_SAMPLE = float('inf')
    observer = getattr(sys, '_repo_env_runtime_provenance', None)
    if observer and observer.pid == os.getpid() and observer.pending_fixtures:
        observer.finish_fixtures(_REPORT.get('active_test'))
    _REPORT['active_test'] = None
    _REPORT.pop('repository_timeout', None)
    _REPORT.pop('active_test_started_at', None)
    _REPORT['completed'] += 1
    _flush_report(force=True)


def pytest_runtest_logstart(nodeid, location):
    if _REPORT.get('session_role') == 'auxiliary_collection' or _XDIST_CONTROLLER:
        # xdist forwards worker logstart events to its controller. That process
        # aggregates outcomes but does not execute the item or own its stack,
        # HTTP observer or deadline. Workers publish their own process reports.
        return
    _start_test(nodeid)


def pytest_runtest_logfinish(nodeid, location):
    if _REPORT.get('session_role') == 'auxiliary_collection':
        return
    record = _CASE_REPORTS.get(nodeid)
    if record is None:
        record = _CASE_REPORTS[nodeid] = _new_test_report()
    if record.get('_rerun_pending'):
        _REPORT['active_test'] = None
        _REPORT.pop('active_test_started_at', None)
        return
    if record.get('_finished'):
        return  # Replayed transport events are not another selected item.
    record['_finished'] = True
    record['completed'] = 1
    if not any(record.get(key) for key in _OUTCOME_KEYS):
        _observation_error(_REPORT, 'A finished pytest item has no terminal outcome: ' + str(nodeid))
    if not _WORKER and os.environ.get('REPO_ENV_PYTEST_LEDGER'):
        record.update(nodeid=nodeid)
        _append_case(Path(os.environ['REPO_ENV_PYTEST_LEDGER']), _REPORT['resume_key'], record)
    _stop_test()


def _observation_error(report, reason):
    report.update(controller_failure=True, infrastructure_error='test_observation_error',
                  observation_error=reason)


def _check_test_counts(report):
    if (report.get('mode') == 'run' and report.get('report_available')
            and (report.get('returncode') == 0 or report.get('crashed_tests') and report.get('report_complete'))
            and not report.get('timed_out') and not report.get('controller_failure')):
        outcomes = sum(report.get(key, 0) for key in _OUTCOME_KEYS)
        outcomes -= report.get('collection_errors', 0) + report.get('collection_skipped', 0)
        outcomes += report.get('timed_out_tests', 0)
        if report.get('completed') != report.get('collected') or outcomes != report.get('collected'):
            _observation_error(report, 'Runner completion disagrees with observed selected-item outcomes: '
                               + str({'collected': report.get('collected'), 'completed': report.get('completed'),
                                      'outcomes': outcomes}))
            report['report_complete'] = False
    return report


def _pytest_case_outcome(record):
    signals = record.get('_signals', set())
    # One outcome per selected node, even when plugins emit extra call reports.
    # A passing parent must never erase a failing subtest or teardown.
    for key in ('errors', 'failed', 'xpassed'):
        if key in signals:
            return key
    primary = record.get('_primary_outcome')
    if primary:
        return primary
    return next((key for key in ('xfailed', 'skipped', 'passed') if key in signals), None)


def _update_pytest_case(record):
    outcome = _pytest_case_outcome(record)
    for key in _OUTCOME_KEYS:
        value = int(key == outcome)
        _REPORT[key] += value - record.get(key, 0)
        record[key] = value


def _reset_pytest_case(record):
    # pytest-rerunfailures marks unsuccessful attempts as ``rerun``. Only its
    # eventual terminal attempt belongs to the selected-item result/ledger.
    for key in (*_OUTCOME_KEYS, 'completed'):
        _REPORT[key] -= record.get(key, 0)
    record.clear()
    record.update(_new_test_report())


def _finalize_pytest_diagnostics():
    # Retry diagnostics remain archived, but are not current terminal failures.
    for field in ('failures', 'skip_reasons'):
        items = [item for item in _REPORT[field] if item.get('phase') in {'collect', 'internal'}]
        items.extend(item for record in _CASE_REPORTS.values() if record.get('_finished')
                     for item in record[field])
        _REPORT[field] = _merge_skip_reasons(items) if field == 'skip_reasons' else _sample_failures(items)
        _REPORT[field + '_truncated'] = (field != 'skip_reasons' and len(items) > 100) or any(
            record.get(field + '_truncated') for record in _CASE_REPORTS.values() if record.get('_finished'))
    _record_test_outcomes(_REPORT, [{**record, 'nodeid': node}
                                   for node, record in _CASE_REPORTS.items() if record.get('_finished')])


def _record_test_outcomes(report, records):
    """Bounded final per-item evidence, never inferred from aggregate counts."""
    outcomes = {}
    complete = len(records) <= 20000
    size = 0
    for record in records[:20000]:
        node = record.get('nodeid')
        keys = [key for key in _OUTCOME_KEYS if record.get(key) == 1]
        if (not isinstance(node, str) or node in outcomes or len(keys) != 1
                or record.get('completed') != 1 or record.get('timed_out_tests')):
            complete = False
            continue
        size += len(node.encode()) + 32
        if size > 2000000:
            complete = False
            break
        outcomes[node] = keys[0]
    report['test_outcomes'] = {'complete': complete and len(outcomes) == report.get('collected'),
                               'selection_sha256': report.get('selection_sha256'), 'items': outcomes}


def dependency_api_evidence(nodeid: str, traceback: str) -> list[dict]:
    """Inspect already-loaded callables implicated by an unexpected keyword.

    Never import a guessed module or invoke the failing callable. Run inside the
    actual test interpreter, including Tox/Nox workers, so versions and signatures
    describe the failed environment rather than the controller or project venv.
    """
    mismatch = re.search(r"TypeError: ([\w.]+)\(\) got an unexpected keyword argument ['\"](\w+)['\"]", traceback)
    if not mismatch:
        return []
    callable_name, parameter = mismatch.groups()
    parts = callable_name.split('.')
    filenames = [str(nodeid).split('::')[0]]
    filenames += re.findall(r"(?:File ['\"]([^'\"]+\.py)['\"], line|(?m:^)([^\n:]+\.py):\d+:)", traceback)
    paths = set()
    for item in filenames:
        for name in (item if isinstance(item, tuple) else (item,)):
            if name:
                paths.add(os.path.abspath(name))
    candidates = []
    for module in list(sys.modules.values()):
        if not isinstance(module, types.ModuleType):
            continue
        filename = vars(module).get('__file__')
        if not isinstance(filename, str) or os.path.abspath(filename) not in paths:
            continue
        for value in list(vars(module).values())[:1000]:
            if isinstance(value, types.ModuleType):
                value = vars(value).get(parts[0])
            if (inspect.isclass(value) or inspect.isfunction(value)) and value.__name__ == parts[0]:
                if not any(value is prior for prior in candidates):
                    candidates.append(value)
    records = []
    for owner in candidates[:3]:
        target = owner
        try:
            for attribute in parts[1:]:
                target = inspect.getattr_static(target, attribute)
            signature = str(inspect.signature(target))
        except (AttributeError, TypeError, ValueError):
            continue
        documentation = inspect.getdoc(owner) or ''
        if target is not owner:
            documentation += '\n' + (inspect.getdoc(target) or '')
        lines = documentation.splitlines()
        relevant = set()
        for index, line in enumerate(lines):
            if parameter in line:
                relevant.update(range(max(0, index - 3), min(len(lines), index + 4)))
        module_name = owner.__module__
        distributions = []
        for name in _packages_distributions().get(module_name.split('.')[0], [])[:5]:
            try:
                distributions.append({'name': name, 'version': _metadata.version(name)})
            except _metadata.PackageNotFoundError:
                pass
        records.append({'callable': callable_name, 'unexpected_keyword': parameter,
                        'module': module_name, 'signature': signature[:1500],
                        'documentation': '\n'.join(lines[i] for i in sorted(relevant))[:4000],
                        'distributions': distributions, 'python': sys.executable,
                        'source': 'loaded_callable_in_failing_test_interpreter'})
    return records


def _installed_source_excerpts(dist, terms, locations, budget):
    """Search only wheel-recorded Python source; never load executable objects."""
    metadata = getattr(dist, '_path', None)
    if not isinstance(metadata, Path) or not metadata.is_dir() or budget['excerpts'] <= 0:
        return []
    root = Path(dist.locate_file('')).resolve()
    try:
        record = _bounded_text(metadata / 'RECORD', 262144)
    except (OSError, ValueError):
        return []
    paths = []
    for row in islice(csv.reader(record.splitlines()), 4096):
        if not row or not row[0].endswith('.py'):
            continue
        relative = Path(row[0])
        if relative.is_absolute() or '..' in relative.parts:
            continue
        path = root / relative
        resolved = path.resolve()
        if _is_relative_to(resolved, root) and not path.is_symlink():
            paths.append(resolved)
        if len(paths) >= 256:
            break
    paths.sort(key=lambda path: (str(path) not in locations, str(path)))
    candidates = []
    for path in paths[:128]:
        if budget['bytes'] <= 0 or budget['files'] <= 0:
            break
        budget['files'] -= 1
        try:
            size = min(path.stat().st_size, 65537)
            if size > budget['bytes']:
                continue
            budget['bytes'] -= size
            source = _bounded_text(path, 65536)
        except (OSError, ValueError):
            continue
        lines = source.splitlines()
        hits = [(locations[str(path)], [], True)] if str(path) in locations else []
        for index, text in enumerate(lines, 1):
            matches = [term for term in terms if re.search(r'(?<!\w)' + re.escape(term) + r'(?!\w)', text)]
            if matches:
                hits.append((index, matches, False))
            if len(hits) >= 32:
                break
        for line, matches, exact in hits:
            if line < 1 or line > len(lines):
                continue
            start, end = max(1, line - 6), min(len(lines), line + 12)
            text = '\n'.join(lines[start - 1:end])
            # Prefer defaults and behavioral branches over an earlier type
            # declaration. Otherwise alphabetical traversal can hide the actual
            # configuration definition behind several uses of its name.
            score = (100 if exact else 0) + (20 if re.search(r'\bdefault\s*=', text) else 0)
            score += 3 if re.search(r'\b(?:if|return|raise)\b', text) else 0
            candidates.append((score, {'path': str(path), 'start_line': start, 'end_line': end,
                               'text': text[:2000], 'truncated': len(text) > 2000,
                               'matched_terms': matches, 'source': 'installed_distribution_record'}))
        # Retain a bounded candidate pool while finishing the source scan.
        candidates.sort(key=lambda item: -item[0])
        candidates = candidates[:24]
    result = []
    for _, candidate in candidates:
        if budget['excerpts'] <= 0 or len(result) >= 3:
            break
        if any(item['path'] == candidate['path'] and
               item['start_line'] <= candidate['end_line'] and candidate['start_line'] <= item['end_line']
               for item in result):
            continue
        result.append(candidate)
        budget['excerpts'] -= 1
    return result


def logged_environment_metadata(captured_sections, *, root='/workspace'):
    """Read metadata of existing venvs named in captured child command lines.

    Never launch the child or import its packages. Filesystem observations are
    explicitly weaker than an interpreter inventory and retain their own owner.
    """
    allowed = (Path(root).resolve(), Path(tempfile.gettempdir()).resolve())
    candidates, metadata_seen, records, budget = set(), set(), [], [65536]
    for _, content in list(captured_sections or [])[:4]:
        for line in str(content)[:OUTPUT_LIMIT].splitlines():
            line = line[:8192]
            tokens = []
            if re.search(r'\b(?:cmd|command):', line) or re.search(r'(?:^|\s)[\w.:-]{1,120}>\s+/', line):
                try:
                    tokens = shlex.split(line)
                except ValueError:
                    pass
            # Other runners print absolute child interpreter/site paths in
            # tracebacks rather than tox-style command headers. A path alone
            # remains unverified ownership, never an executed interpreter.
            tokens += re.findall(r'(/[^\s\"\'<>:,]+/(?:bin/python[\d.]*|lib(?:64)?/python[\d.]+/site-packages))', line)
            for token in tokens[:64]:
                token = re.sub(r'/(?:bin/python[\d.]*|lib(?:64)?/python[\d.]+/site-packages)$', '', token)
                if not token.startswith('/') or len(token) > 2000 or token in candidates:
                    continue
                if len(candidates) >= 24 or len(records) >= 64:
                    return records
                candidates.add(token)
                folder = Path(token)
                resolved = folder.resolve()
                if (resolved == Path(sys.prefix).resolve() or not any(_is_relative_to(resolved, p) for p in allowed)
                        or not (folder / 'pyvenv.cfg').is_file()):
                    continue
                sites = [(site, 'environment_site') for site in islice(folder.glob('lib*/python*/site-packages'), 4)]
                # Fixtures can unpack artifacts elsewhere and add literal .pth
                # paths. Inspect their metadata without executing .pth code or
                # pretending an install in the reporter changes those artifacts.
                for site, _ in list(sites):
                    for pth in islice(site.glob('*.pth'), 16):
                        if pth.is_symlink():
                            continue
                        try:
                            lines = _bounded_text(pth, 4096).splitlines()
                        except (OSError, ValueError):
                            continue
                        for value in lines[:16]:
                            value = value.strip()
                            if not value or value.startswith(('#', 'import ', 'import\t')):
                                continue
                            linked = (site / value).resolve()
                            if linked.is_dir() and any(_is_relative_to(linked, p) for p in allowed):
                                sites.append((linked, 'linked_artifact'))
                            if len(sites) >= 32:
                                break
                        if len(sites) >= 32:
                            break
                for site, scope in sites[:32]:
                    for metadata in islice(site.glob('*.dist-info'), 64):
                        physical = metadata.resolve()
                        identity = (str(folder), physical)
                        if not any(_is_relative_to(physical, p) for p in allowed) or identity in metadata_seen:
                            continue
                        metadata_seen.add(identity)
                        details = _distribution_details(_metadata.PathDistribution(metadata), budget)
                        if not details.get('name') or not details.get('version'):
                            continue
                        records.append({**details, 'python': str(folder / 'bin/python'), 'environment': str(folder),
                            'source': 'logged_child_environment_metadata', 'relation': 'environment_named_in_process_output',
                            'metadata_scope': scope, 'provider_path': str(site),
                            'observed_after_failure': True, 'execution_identity_verified': False,
                            'environment_inventory_complete': False,
                            'creator_log_line': line[:2000], 'causality': 'unconfirmed'})
                        if len(records) >= 64:
                            return records
    return records


def dependency_distribution_evidence(nodeid: str, traceback: str, captured_sections=None,
                                     *, root: str = '/workspace', exception_tree=None) -> list[dict]:
    """Record relevant installed dependencies in the interpreter that failed.

    Static test imports and names appearing in the observed output select roots;
    one Requires-Dist edge adds transitive context. These are relevance hints,
    never proof of causality or of versions in a child virtual environment.
    """
    project = Path(root).resolve()
    trace = (traceback[:24000] + '\n' + '\n'.join(str(text)[:4000]
             for _, text in list(captured_sections or [])[:4]))
    locations = re.findall(r"File ['\"]([^'\"]+\.py)['\"], line (\d+)", trace)
    locations += re.findall(r'(?m)^\s*([^\s:]+\.py):(\d+):', trace)
    locations = {str((project / path).resolve()): int(line) for path, line in locations[:32]}
    imports, terms = set(), []
    # Pytest may hide helper frames from its rendered traceback. Start at
    # the test frame so runner/plugin callers cannot displace the dependency
    # that actually raised. Keep the innermost installed modules first.
    frame_modules = []
    if (exception_tree and exception_tree.get('source') == 'observed_exception_object'
            and exception_tree.get('python') == sys.executable):
        test_file = str(nodeid).partition('::')[0]
        for node in exception_tree.get('nodes', []):
            frames = node.get('frames', [])
            start = next((i for i, frame in enumerate(frames)
                          if frame['file'] == test_file or frame['file'].endswith('/' + test_file)), None)
            if start is None:
                continue
            for frame in reversed(frames[start:]):
                path = frame['file']
                match = re.search(r'/(?:site-packages|dist-packages)/([A-Za-z_]\w*)(?:/|\.py$)', path)
                if match and match[1] not in frame_modules:
                    frame_modules.append(match[1])
                if match:
                    locations.setdefault(path, frame['line'])
    test_path = (project / str(nodeid).split('::')[0]).resolve()
    if _is_relative_to(test_path, project):
        try:
            test_source = _bounded_text(test_path, 65536)
            tree = ast.parse(test_source)
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    imports.update(alias.name.split('.')[0] for alias in node.names)
                elif isinstance(node, ast.ImportFrom) and node.module and not node.level:
                    imports.add(node.module.split('.')[0])
            function_name = str(nodeid).split('::')[-1].split('[')[0]
            function = next((node for node in ast.walk(tree)
                             if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
                             and node.name == function_name), None)
            if function:
                trace += '\n' + (_source_segment(test_source, function) or '')[:16000]
        except (OSError, ValueError, SyntaxError):
            pass
    for term in re.findall(r'\b[A-Za-z]\w*_[A-Za-z]\w*\b', trace):
        if not term.startswith(('test_', 'assert_', '__')) and term not in terms:
            terms.append(term)
        if len(terms) >= 12:
            break
    imports.update(re.findall(r'/(?:site-packages|dist-packages)/([A-Za-z_]\w*)', trace))
    normalize = lambda value: re.sub(r'[-_.]+', '-', value).lower()
    distributions, relevant = {}, []
    frame_priority = {}
    metadata_limit = 65536
    metadata_budget = [metadata_limit]
    # Forensics must still work when the test has removed/reloaded metadata
    # finders. Read on-disk wheel/egg metadata without calling those finders.
    # This is a bounded filesystem observation, not proof of importability.
    for dist in islice(_FilesystemMetadata.distributions(), 512):
        metadata = getattr(dist, '_path', None)
        if not isinstance(metadata, Path):
            continue
        # Wheel directory names encode the normalized distribution name. Do
        # not call dist.metadata here: that reads arbitrary-sized metadata for
        # every installed package before we know whether it is relevant.
        suffix = '.dist-info' if metadata.name.endswith('.dist-info') else '.egg-info'
        stem = metadata.name[:-len(suffix)] if metadata.name.endswith(suffix) else metadata.name
        name = stem.rsplit('-', 1)[0][:256]
        if not name:
            continue
        key = normalize(name)
        distributions.setdefault(key, []).append(dist)
        aliases = {name.replace('-', '_')}
        aliases.update(_distribution_modules(metadata))
        ranks = [i for i, module in enumerate(frame_modules) if module in aliases]
        if ranks:
            frame_priority[key] = min(frame_priority.get(key, len(frame_modules)), min(ranks))
        if ranks or aliases & imports or re.search(r'(?<![\w.-])' + re.escape(name) + r'(?![\w.-])', trace, re.I):
            if key not in relevant:
                relevant.append(key)
    records = []
    # Give packages identified by an installed traceback path priority over
    # generic test framework imports before spending the shared source budget.
    path_modules = {normalize(name) for name in
                    re.findall(r'/(?:site-packages|dist-packages)/([A-Za-z_]\w*)', trace)}
    relevant.sort(key=lambda key: (frame_priority.get(key, len(frame_modules)), key not in path_modules))
    source_budget = {'bytes': 2 * 1048576, 'files': 512, 'excerpts': 6}
    pending = [(key, None) for key in relevant[:12]]
    seen = set()
    for key, parent in pending:
        if key in seen or key not in distributions or len(records) >= 24:
            continue
        seen.add(key)
        for dist in distributions[key]:
            if len(records) >= 24:
                break
            details = _distribution_details(dist, metadata_budget, metadata_limit=metadata_limit)
            item = {'name': key, 'version': None,
                    'python': sys.executable, 'environment': sys.prefix,
                    'source': 'installed_metadata_in_failing_interpreter',
                    'discovery_method': 'filesystem_metadata', 'environment_inventory_complete': False,
                    'relation': 'requires_dist' if parent else 'mentioned_in_failure_or_test_imports',
                    'causality': 'unconfirmed', **details}
            if details.get('source_project_root'):
                item['source'] = 'source_project_metadata_in_failing_interpreter'
            if parent:
                item['required_by'] = parent
            else:
                excerpts = _installed_source_excerpts(dist, terms, locations, source_budget)
                if excerpts:
                    item['source_excerpts'] = excerpts
                for requirement in details.get('requires_dist', []):
                    dependency = re.match(r'\s*([A-Za-z0-9][A-Za-z0-9._-]*)', requirement)
                    if dependency:
                        # Markers/extras are deliberately not evaluated: the raw
                        # requirement remains visible, not claimed to be active.
                        pending.append((normalize(dependency[1]), item['name']))
            records.append(item)
    return records + logged_environment_metadata(
        [('traceback', traceback), *list(captured_sections or [])[:3]], root=root)


def stdlib_dependency_evidence(traceback: str, *, root: str = '/workspace') -> list[dict]:
    """Observe stdlib bases through loaded project bindings, without imports.

    An assertion stack normally ends in a test helper, after the implementation
    returned. Follow its already-loaded module/class/function references to find
    implementation dependencies that disappeared from that stack. This is a
    bounded advisory graph, not proof that a base class caused the failure.
    """
    import sysconfig
    from types import ModuleType, FunctionType
    project = Path(root).resolve()
    stdlib = Path(sysconfig.get_path('stdlib')).resolve()
    modules = {name: module for name, module in list(sys.modules.items())
               if isinstance(module, ModuleType)}
    paths = set(re.findall(r"File ['\"]([^'\"]+\.py)['\"], line", traceback))
    paths.update(re.findall(r'(?m)^\s*([^\s:]+\.py):\d+:', traceback))
    paths = {str((project / name).resolve()) for name in paths}

    def local_path(module):
        name = vars(module).get('__file__')
        if not isinstance(name, str):
            return None
        path = Path(name).resolve()
        return path if (_is_relative_to(path, project) and
                        not {'site-packages', 'dist-packages'} & set(path.parts)) else None

    pending = deque((name, 0) for name, module in modules.items()
                    if local_path(module) is not None and str(local_path(module)) in paths)
    seen, records, keys = set(), [], set()
    while pending and len(seen) < 64 and len(records) < 8:
        name, depth = pending.popleft()
        if name in seen or depth > 6:
            continue
        seen.add(name)
        module = modules.get(name)
        path = local_path(module) if module is not None else None
        if path is None:
            continue
        for value in list(vars(module).values())[:1000]:
            reference = None
            if isinstance(value, ModuleType):
                reference = vars(value).get('__name__')
            elif isinstance(value, (type, FunctionType)):
                reference = value.__module__
            if reference in modules and reference not in seen:
                if local_path(modules[reference]):
                    pending.append((reference, depth + 1))
            if not isinstance(value, type) or value.__module__ != name:
                continue
            for base in value.__bases__:
                base_module = base.__module__
                if (hasattr(sys, 'stdlib_module_names') and
                        base_module.split('.')[0] not in sys.stdlib_module_names):
                    continue
                # Test harness inheritance does not identify code under test.
                if base_module.startswith(('unittest', 'builtins')):
                    continue
                try:
                    origin = Path(inspect.getfile(base)).resolve()
                except (TypeError, OSError):
                    # A project may load a stdlib module under an alias via
                    # module_from_spec. Its classes keep the original module
                    # name, which need not be registered in sys.modules.
                    owner = next((m for m in modules.values()
                                  if vars(m).get('__name__') == base_module and
                                  vars(m).get(base.__name__) is base), None)
                    filename = vars(owner).get('__file__') if owner else None
                    if not isinstance(filename, str):
                        continue
                    origin = Path(filename).resolve()
                if (not _is_relative_to(origin, stdlib) or
                        {'site-packages', 'dist-packages'} & set(origin.parts)):
                    continue
                key = (str(path), value.__name__, base_module, base.__name__)
                if key in keys or len(records) >= 8:
                    continue
                keys.add(key)
                records.append({'source_file': path.relative_to(project).as_posix(),
                    'class': value.__name__, 'stdlib_module': base_module,
                    'stdlib_class': base.__name__, 'stdlib_file': str(origin),
                    'python_version': platform.python_version(),
                    'implementation': platform.python_implementation(),
                    'source': 'loaded_project_class_base_in_failing_interpreter',
                    'relation': 'reachable_from_failure_module; causality_unconfirmed'})
    return records


def _publish_diagnostic(folder, name, data):
    """Publish complete objects atomically, including with concurrent workers."""
    target = folder / name
    if target.exists():
        return
    # Capacity exhaustion is evidence loss, not permission to keep a prefix.
    if shutil.disk_usage(str(folder)).free < len(data) + 8_000_000:
        raise OSError('Insufficient free space for complete failure evidence')
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(dir=str(folder), prefix='.writing-', delete=False) as handle:
            temporary = handle.name
            handle.write(data)
        os.replace(temporary, str(target))
    finally:
        if temporary and os.path.exists(temporary):
            os.unlink(temporary)


def _diagnostic_chunks(pieces):
    """Bound transport objects, never the total original diagnostic text."""
    pending, size = [], 0
    for piece in pieces:
        for start in range(0, len(piece), 1_000_000):
            text = piece[start:start + 1_000_000]
            available = 1_000_000 - size
            pending.append(text[:available])
            size += min(len(text), available)
            if size == 1_000_000:
                yield ''.join(pending)
                pending, size = [text[available:]], len(text[available:])
    if size:
        yield ''.join(pending)


def _archive_failure(nodeid, phase, outcome, traceback, captured_sections, *, source_complete=True,
                     destination=None, owner=None, original_parts=None, exception_tree=None):
    """Keep original test evidence separately from the bounded JSON report."""
    destination = destination or os.environ.get('REPO_ENV_DIAGNOSTIC_DIR')
    if not destination:
        return None
    folder = Path(destination)
    try:
        folder.mkdir(parents=True, exist_ok=True)
        context = dict(nodeid=str(nodeid), phase=phase, outcome=outcome,
                       python=sys.executable, environment=sys.prefix, command=list(sys.argv),
                       session=os.environ.get('NOX_CURRENT_SESSION') or os.environ.get('TOX_ENV_NAME')
                               or _REPORT.get('native_session'))
        if original_parts is None:
            original_parts = [str(traceback)]
            for name, content in captured_sections or []:
                original_parts.extend(['\n\n--- ' + str(name) + ' ---\n', str(content)])
        if exception_tree is not None:
            # This is a bounded, supplemental observation. Its limits describe
            # the summary, not loss of the runner's original traceback/output.
            # Keep those limits visible without invalidating a complete archive.
            original_parts = [*original_parts, '\n\n--- Observed exception object graph ---\n',
                              _json_text(exception_tree)]
        if captured_sections or re.search(r'(?m)^\s*(?:E\s+)?(?:cmd|command|cwd):\s*\S', str(traceback)):
            context['error_ownership'] = 'unverified'
            context['reporter_python'] = sys.executable
        if owner is not None:
            # Parent-generated timeouts can belong to another tox/nox interpreter.
            # Never label them with the watchdog's interpreter or command.
            context.update(owner)
        identity_hash = hashlib.sha256((_json_text(context) + str(bool(source_complete))).encode('utf-8', errors='replace'))
        parts, digest, total = [], hashlib.sha256(), 0
        # Stream complete source ranges into content-addressed chunks before
        # publishing their descriptor. Read/write failures still mark the
        # archive incomplete; a bounded report is never used as a substitute.
        for text in _diagnostic_chunks(original_parts):
            data = text.encode('utf-8', errors='replace')
            sha = hashlib.sha256(data).hexdigest()
            _publish_diagnostic(folder, 'blob-' + sha + '.gz', gzip.compress(data))
            parts.append({'sha256': sha, 'bytes': len(data)})
            digest.update(data)
            identity_hash.update(data)
            total += len(data)
        if not parts:
            sha = hashlib.sha256(b'').hexdigest()
            _publish_diagnostic(folder, 'blob-' + sha + '.gz', gzip.compress(b''))
            parts.append({'sha256': sha, 'bytes': 0})
        identity = identity_hash.hexdigest()
        # Record expected identities before publication: a lost descriptor is
        # detectable even when it was outside the 100-detail preview.
        descriptor = os.open(str(folder / ('records-' + str(os.getpid()) + '.jsonl')),
                             os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
        try:
            if os.write(descriptor, (identity + '\n').encode('ascii')) != 65:
                raise OSError('Incomplete diagnostic identity ledger write')
        finally:
            os.close(descriptor)
        target = folder / ('failure-' + identity + '.json')
        payload = dict(schema_version=2, diagnostic_id=identity, context=context,
                       source_complete=bool(source_complete), parts=parts,
                       text_sha256=digest.hexdigest(), text_bytes=total)
        _publish_diagnostic(folder, target.name, _json_text(payload).encode('utf-8'))
        if not source_complete:
            raise ValueError('Runner supplied incomplete original failure evidence')
        return identity
    except Exception as exc:
        _REPORT['diagnostic_archive_complete'] = False
        _REPORT['diagnostic_archive_error'] = type(exc).__name__ + ': ' + str(exc)[:500]
        try:
            (folder / 'incomplete.json').write_text(_json_text({'error': _REPORT['diagnostic_archive_error']}))
        except OSError:
            pass
        return None


def import_state_evidence():
    """Read finder identities without importing modules or invoking finder hooks."""
    finders, identities = [], {}
    for position, finder in enumerate(list(sys.meta_path)[:32]):
        cls = finder if isinstance(finder, type) else type(finder)
        module_name = type.__getattribute__(cls, '__module__')
        qualname = type.__getattribute__(cls, '__qualname__')
        namespace = vars(sys.modules[module_name]) if module_name in sys.modules else {}
        bound = namespace.get(qualname) if '.' not in qualname else None
        key = (module_name, qualname)
        identity = identities.setdefault(key, [])
        if not any(cls is other for other in identity):
            identity.append(cls)
        generation = next(i for i, other in enumerate(identity) if cls is other)
        finders.append({'position': position, 'module': module_name, 'class': qualname,
            'class_generation': generation, 'module_loaded': bool(namespace),
            'module_file': namespace.get('__file__'),
            'find_distributions_declared': inspect.getattr_static(finder, 'find_distributions', None) is not None,
            'matches_loaded_class': bound is cls if bound is not None else None})
    return {'python': sys.executable, 'python_version': platform.python_version(),
            'scope': 'reporting_process_at_failure', 'meta_path': finders,
            'prefix': sys.prefix, 'base_prefix': getattr(sys, 'base_prefix', sys.prefix),
            'search_path': [path for path in list(sys.path)[:128]
                            if isinstance(path, str) and len(path) <= 4096],
            'search_path_complete': len(sys.path) <= 128 and all(
                isinstance(path, str) and len(path) <= 4096 for path in sys.path),
            'search_path_scope': 'Observed entries only; no path resolution, imports or finder calls.',
            'distinct_class_generations': [{'module': key[0], 'class': key[1], 'count': len(classes)}
                                           for key, classes in identities.items() if len(classes) > 1],
            'truncated': len(sys.meta_path) > 32}


def _failure_diagnostic_group(nodeid, phase, trace):
    # Parametrized siblings must not consume all source-observation slots before
    # another file or exception type is seen. This only budgets advisory detail;
    # the independent original archive reports its own completeness/resource limit.
    exceptions = re.findall(r'(?m)^(?:E\s+)?(?:[\w.]+\.)?(\w*(?:Error|Exception|Exit|Interrupt|Warning))(?::|\s*$)', trace)
    # Pytest may render only "E assert ..."; its location footer still names
    # AssertionError. Do not spend the generic/unknown quota on these failures.
    footers = re.findall(r'(?m)^\S+\.py:\d+: (?:[\w.]+\.)?(\w*(?:Error|Exception|Exit|Interrupt|Warning))\s*$', trace)
    exceptions += footers
    kind = exceptions[-1] if exceptions else 'unknown'
    return (str(nodeid).split('::')[0], phase, kind)


def _failure_sample_group(item):
    """Budget detail across test functions and owners, never merge outcomes."""
    node = str(item.get('nodeid', ''))
    function = node.split('[', 1)[0]
    kind = _failure_diagnostic_group(node, item.get('phase'), str(item.get('traceback', '')))[-1]
    owner = item.get('python') or item.get('python_executable') or item.get('environment')
    # Unknown ownership must not combine observations from separate tests.
    # Same function/exception does not establish the same diagnostic content.
    # Hash the FULL trace and captured output before their preview is shortened.
    variant = item.get('diagnostic_variant') or hashlib.sha256(
        _json_text([item.get('traceback', ''), item.get('captured_sections', [])]).encode('utf-8')).hexdigest()
    return (function, item.get('phase'), kind, owner or node,
            _json_text(item.get('session')), variant)


def _failure_sample_slot(records, item, limit=100):
    if len(records) < limit:
        return len(records)
    groups = {}
    for index, record in enumerate(records):
        groups.setdefault(_failure_sample_group(record), []).append(index)
    incoming = _failure_sample_group(item)
    largest = max(groups.values(), key=len)
    # Keep at least one example of every represented group. Later independent
    # failures replace redundant parameter cases, not another group's only fact.
    if len(largest) <= max(1, len(groups.get(incoming, []))):
        return None
    return largest[-1]


def _sample_failures(records, limit=100):
    """Use the same bounded sampling when combining workers/native sessions."""
    records = list(records)
    if len(records) <= limit:
        return records
    owners = {}
    for item in records:
        key = (item.get('python') or item.get('python_executable') or item.get('environment'),
               _json_text(item.get('session')))
        owners.setdefault(key, deque()).append(item)
    pending = deque(owners.values())
    selected = []
    while pending:
        group = pending.popleft()
        item = group.popleft()
        if group:
            pending.append(group)
        slot = _failure_sample_slot(selected, item, limit)
        if slot == len(selected):
            selected.append(item)
        elif slot is not None:
            selected[slot] = item
    return selected


def _record_failure(nodeid, phase, outcome, traceback, captured_sections=None, *, source_complete=True,
                    in_process_sections=(), exception_tree=None):
    # A common assertion footer is not a failure identity. Preserve the actual
    # test and interpreter, and include the complete cause chain in the key.
    diagnostic_id = _archive_failure(nodeid, phase, outcome, traceback, captured_sections,
                                     source_complete=source_complete, exception_tree=exception_tree)
    traceback = re.sub(r'\x1b\[[0-?]*[ -/]*[@-~]', '', traceback)
    sections, remaining = [], 24000
    ordered_sections = sorted(captured_sections or [], key=lambda section: section[0] not in in_process_sections)
    for name, content in ordered_sections[:12]:
        content = re.sub(r'\x1b\[[0-?]*[ -/]*[@-~]', '', str(content))
        limit = min(12000, remaining)
        sections.append({'name': str(name), 'content': _diagnostic_excerpt(content, limit) if limit else '',
                         'chars': len(content), 'truncated': len(content) > limit})
        if name in in_process_sections:
            sections[-1].update(origin='in_process_exception', python=sys.executable)
        remaining -= min(limit, len(content))
    session = os.environ.get('NOX_CURRENT_SESSION') or os.environ.get('TOX_ENV_NAME')
    trace_digest = hashlib.sha256(traceback.encode('utf-8', errors='replace')).hexdigest()
    key = (phase, str(nodeid), sys.executable, session, trace_digest,
           hashlib.sha256(_json_text([sections, exception_tree]).encode()).hexdigest())
    if key in _FAILURE_KEYS:
        _FAILURE_KEYS[key]['occurrences'] += 1
        return _FAILURE_KEYS[key]
    excerpt = _diagnostic_excerpt(traceback, 12000)
    item = dict(nodeid=str(nodeid)[:1000], phase=phase, outcome=outcome,
                diagnostic_variant=hashlib.sha256(_json_text([traceback, captured_sections or [], exception_tree]).encode('utf-8')).hexdigest(),
                traceback=excerpt, traceback_sha256=trace_digest,
                traceback_truncated=len(traceback) > 12000, traceback_chars=len(traceback),
                python=sys.executable, python_executable=sys.executable, python_version=platform.python_version(),
                environment=sys.prefix, command=[str(arg)[:1000] for arg in sys.argv[:32]],
                session=session or _REPORT.get('native_session'), occurrences=1)
    if exception_tree is not None:
        item['exception_tree'] = exception_tree
    slot = _failure_sample_slot(_REPORT['failures'], item)
    if len(_REPORT['failures']) >= 100:
        _REPORT['failures_truncated'] = True
        _REPORT['failure_sampling'] = {'strategy': 'test_function_owner_diagnostic_content_diversity',
            'limit': 100, 'complete': False,
            'instruction': 'Bounded preview only, not complete cause coverage. All originals are in the '
                           'independent diagnostic archive/catalog. Original outcome counts are unchanged.'}
    if slot is None:
        return
    if diagnostic_id:
        item['diagnostic_id'] = diagnostic_id
    if not source_complete:
        item['diagnostic_archive_complete'] = False
    if sections:
        item['captured_sections'] = sections
        item['captured_sections_truncated'] = len(captured_sections) > len(sections) or any(s['truncated'] for s in sections)
    item['resolver_policy_environment'] = resolver_policy_observation()
    item['dependency_distribution_evidence'] = repair_dependency_evidence()
    group = _failure_diagnostic_group(nodeid, phase, traceback)
    representative = _FAILURE_DIAGNOSTIC_GROUPS.get(group)
    same_kind = [key for key in _FAILURE_DIAGNOSTIC_GROUPS if key[1:] == group[1:]]
    # Repeated lint/import failures across different files must leave room for
    # later assertions and subprocess failures. Both limits bound source reads.
    if representative is None and len(_FAILURE_DIAGNOSTIC_GROUPS) < 12 and len(same_kind) < 3:
        _FAILURE_DIAGNOSTIC_GROUPS[group] = str(nodeid)
        item['diagnostic_sampling'] = {'status': 'collected', 'group': list(group)}
        try:
            item['import_state_evidence'] = import_state_evidence()
        except Exception as exc:
            item['import_state_observation_error'] = type(exc).__name__
        try:
            distributions = dependency_distribution_evidence(str(nodeid), traceback, captured_sections,
                                                               exception_tree=exception_tree)
            if distributions:
                item['dependency_distribution_evidence'].extend(distributions)
        except Exception as exc:
            item['dependency_distribution_observation_error'] = type(exc).__name__
        try:
            api = dependency_api_evidence(str(nodeid), traceback)
            if api:
                item['dependency_api_evidence'] = api
            if 'AssertionError' in traceback:
                dependencies = stdlib_dependency_evidence(traceback)
                if dependencies:
                    item['stdlib_dependency_evidence'] = dependencies
        except Exception as exc:
            # Advisory observation must never replace the original test result.
            item['dependency_api_observation_error'] = type(exc).__name__
    else:
        status = ('shared_group' if representative else 'exception_budget_exhausted'
                  if len(same_kind) >= 3 else 'group_budget_exhausted')
        item['diagnostic_sampling'] = {'status': status,
                                       'group': list(group), 'representative_nodeid': representative}
    if slot == len(_REPORT['failures']):
        _REPORT['failures'].append(item)
    else:
        evicted = _REPORT['failures'][slot]
        for old_key in [k for k, value in _FAILURE_KEYS.items() if value is evicted]:
            del _FAILURE_KEYS[old_key]
        _REPORT['failures'][slot] = item
    _FAILURE_KEYS[key] = item
    return item


def _failure(report, phase):
    failure = _record_failure(report.nodeid, phase, report.outcome, str(report.longrepr),
                           getattr(report, 'sections', []),
                           source_complete=getattr(report, 'repo_env_process_evidence_complete', True),
                           in_process_sections=getattr(report, 'repo_env_in_process_sections', ()),
                           exception_tree=getattr(report, 'repo_env_exception_tree', None))
    if failure is not None and hasattr(report, 'repo_env_http_evidence'):
        failure['http_evidence'] = copy.deepcopy(report.repo_env_http_evidence)
    if failure is not None and hasattr(report, 'repo_env_child_process_evidence'):
        failure['child_process_evidence'] = copy.deepcopy(report.repo_env_child_process_evidence)
    if failure is not None and hasattr(report, 'repo_env_runtime_settings'):
        failure['runtime_settings'] = copy.deepcopy(report.repo_env_runtime_settings)
    if failure is not None and hasattr(report, 'repo_env_returned_execution_error'):
        failure['returned_execution_error'] = dict(report.repo_env_returned_execution_error)
    if failure is not None:
        if hasattr(report, 'repo_env_declared_skip_sha256'):
            failure['declared_skip_sha256'] = report.repo_env_declared_skip_sha256
        if hasattr(report, 'repo_env_resources'):
            failure['resources'] = report.repo_env_resources
        if hasattr(report, 'repo_env_timeout_budget'):
            failure['timeout_budget'] = copy.deepcopy(report.repo_env_timeout_budget)
        failure['proxy_observations'] = _http_proxy_messages(str(report.longrepr))
        expectations = getattr(report, 'repo_env_result_expectations', ())
        if expectations:
            failure['test_expectations'] = expectations
    return failure


def _stored_result_fields(value):
    """Inspect instance storage without evaluating runner properties."""
    descriptor = inspect.getattr_static(value, '__dict__', None)
    if type(descriptor) not in (types.GetSetDescriptorType, types.MemberDescriptorType):
        return None
    fields = object.__getattribute__(value, '__dict__')
    return fields if type(fields) is dict else None


_CONCRETE_PATH_TYPE = type(Path())


def _failed_comparison(item, call):
    """Locate the one failing comparison in the collected test file."""
    if call.excinfo is None or type(call.excinfo.value) is not AssertionError:
        return None
    tb = call.excinfo.value.__traceback__
    while tb is not None and tb.tb_next is not None:
        tb = tb.tb_next
    if tb is None or Path(tb.tb_frame.f_code.co_filename).resolve() != Path(str(item.path)).resolve():
        return None
    if not any(isinstance(v, BaseException) or
               (type(v) in (list, tuple) and v and type(v[0]) is _CONCRETE_PATH_TYPE)
               for v in tb.tb_frame.f_locals.values()):
        return None
    source = _bounded_text(Path(str(item.path)), 131072)
    assertions = [node.test for node in ast.walk(ast.parse(source)) if isinstance(node, ast.Assert)
                  and node.lineno <= tb.tb_lineno <= (getattr(node, 'end_lineno', None) or node.lineno)]
    if len(assertions) != 1 or not isinstance(assertions[0], ast.Compare):
        return None
    return tb, assertions[0]


def _asserted_paths(tb, test):
    """Read only concrete path lists named by len() in the failed comparison."""
    frame = tb.tb_frame
    if len(test.ops) != 1 or frame.f_locals.get('len', frame.f_globals.get('len', frame.f_builtins.get('len'))) is not len:
        return []
    operands, remaining = [], 8192
    for side in [test.left] + test.comparators:
        if (not isinstance(side, ast.Call) or not isinstance(side.func, ast.Name) or side.func.id != 'len'
                or side.keywords or len(side.args) != 1 or not isinstance(side.args[0], ast.Name)):
            continue
        name = side.args[0].id
        values = frame.f_locals.get(name)
        if type(values) not in (list, tuple) or not values:
            continue
        paths = []
        for path in values[:64]:
            if type(path) is not _CONCRETE_PATH_TYPE:
                break
            text = str(path)
            if len(text) > remaining:
                break
            paths.append(_http_redact(text))
            remaining -= len(text)
        if paths:
            operands.append({'operand': name, 'collection_length': len(values),
                             'observed_paths': paths, 'complete': len(paths) == len(values)})
    return operands


def _asserted_execution_error(tb, test):
    """Read a returned execution error only when it is the failed assertion's operand."""
    if len(test.ops) != 1 or not isinstance(test.ops[0], ast.Is):
        return None
    operand, other = test.left, test.comparators[0]
    if not isinstance(operand, ast.Name):
        operand, other = other, operand
    if not isinstance(operand, ast.Name) or getattr(other, 'value', False) is not None:
        return None
    error = tb.tb_frame.f_locals.get(operand.id)
    if not isinstance(error, BaseException):
        return None
    fields = _stored_result_fields(error) or {}
    name, message, trace = (fields.get(key) for key in ('ename', 'evalue', 'traceback'))
    if (type(name) is not str or not re.fullmatch(r'[\w.]{1,200}', name) or
            type(message) is not str or type(trace) is not str or not trace):
        return None
    # The execution backend may have a different interpreter. These strings
    # are evidence from its error reply, never frames of the pytest process.
    return {'type': name, 'message': message[:2000], 'message_truncated': len(message) > 2000,
            'operand': operand.id, 'line': tb.tb_lineno, 'traceback_truncated': len(trace) > 12000}, trace[-12000:]


def _stored_exception_result(value):
    """Retain exceptions caught by in-process runners, including CLI test runners.

    A real exception and traceback are required; printed errors are still child
    output with unverified ownership. Never evaluate stdout/stderr properties,
    dump frame locals or change the runner's exception handling.
    """
    fields = _stored_result_fields(value)
    if fields is None:
        return None
    exc, info = fields.get('exception'), fields.get('exc_info')
    if not isinstance(exc, BaseException):
        return None
    if info is not None and (type(info) is not tuple or len(info) != 3
            or info[0] is not type(exc) or info[1] is not exc
            or type(info[2]) is not types.TracebackType):
        return None
    tb = info[2] if info is not None else BaseException.__traceback__.__get__(exc)
    if type(tb) is not types.TracebackType:
        return None
    chain, seen, complete = [], set(), True
    while exc is not None and id(exc) not in seen:
        if len(seen) == 8:
            complete = False
            break
        seen.add(id(exc))
        frames, frame = 0, tb
        while frame is not None:
            frames += 1
            frame = frame.tb_next
        complete = complete and frames <= 64
        rendered = ''.join(traceback.format_exception(type(exc), exc, tb, limit=-64, chain=False))
        complete = complete and len(rendered) <= 12000
        chain.append(_diagnostic_excerpt(rendered, 12000))
        cause = BaseException.__cause__.__get__(exc)
        context = BaseException.__context__.__get__(exc)
        suppressed = BaseException.__suppress_context__.__get__(exc)
        following = cause if cause is not None else context if not suppressed else None
        if following is None or id(following) in seen:
            break
        if cause is not None:
            chain.append('\nThe above exception was the direct cause of the following exception:\n\n')
        elif context is not None and not suppressed:
            chain.append('\nDuring handling of the above exception, another exception occurred:\n\n')
        exc = following
        tb = BaseException.__traceback__.__get__(exc)
    content = ''.join(reversed(chain))
    complete = complete and len(content) <= 12000
    if not complete:
        content = '[stored exception traceback truncated]\n' + _diagnostic_excerpt(content, 12000)
    return content, complete


def _stored_process_result(value):
    """Read only stored fields of common process-result protocols, never properties."""
    fields = _stored_result_fields(value)
    if fields is None:
        return None
    for command, code, out, err in (('args', 'returncode', 'stdout', 'stderr'),
                                    ('cmd', 'code', 'out', 'err')):
        if type(fields.get(code)) is not int:
            continue
        argv = fields.get(command)
        if type(argv) is not str and not (type(argv) in (list, tuple) and len(argv) <= 64
                                         and all(type(a) is str for a in argv)):
            continue
        streams = [fields.get(out), fields.get(err)]
        if any(s is not None and type(s) not in (str, bytes) for s in streams):
            continue
        if not any(streams):
            continue
        argv = argv if type(argv) is str else _shell_join(argv)
        cwd = fields.get('cwd')
        header = 'cmd: ' + argv[:8000] + '\nreturncode: ' + str(fields[code])
        if type(cwd) is str:
            header += '\ncwd: ' + cwd[:2000]
        complete = len(argv) <= 8000 and (type(cwd) is not str or len(cwd) <= 2000)
        for name, stream in zip(('stdout', 'stderr'), streams):
            if stream is not None:
                complete = complete and len(stream) <= OUTPUT_LIMIT
                part = stream[:OUTPUT_LIMIT]
                if type(part) is bytes:
                    part = part.decode('utf-8', errors='replace')
                header += '\n--- ' + name + ' ---\n' + part
                if len(stream) > OUTPUT_LIMIT:
                    header += '\n[process output truncated]\n'
        return header, complete
    return None


def _result_exit_expectations(frame, name):
    """Read explicit exit assertions for this result even with pytest --tb=short."""
    path = Path(frame.f_code.co_filename)
    source = _bounded_text(path, 131072)
    tree = ast.parse(source)
    function = next((node for node in ast.walk(tree)
                     if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
                     and node.name == frame.f_code.co_name
                     and min([node.lineno] + [d.lineno for d in node.decorator_list])
                     == frame.f_code.co_firstlineno), None)
    if function is None:
        return []
    result, pending = [], list(function.body)
    while pending and len(result) < 8:
        node = pending.pop()
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda)):
            continue
        pending.extend(ast.iter_child_nodes(node))
        if not isinstance(node, ast.Assert) or not isinstance(node.test, ast.Compare):
            continue
        compare = node.test
        if (len(compare.ops) != 1 or not isinstance(compare.left, ast.Attribute)
                or not isinstance(compare.left.value, ast.Name)
                or compare.left.value.id != name
                or compare.left.attr not in {'exit_code', 'returncode', 'code', 'ret'}):
            continue
        try:
            expected = ast.literal_eval(compare.comparators[0])
        except (ValueError, TypeError, SyntaxError):
            continue
        if type(expected) is not int or not (
                isinstance(compare.ops[0], ast.Eq) and expected != 0
                or isinstance(compare.ops[0], ast.NotEq) and expected == 0):
            continue
        text = _source_segment(source, node) or ''
        result.append({'kind': 'expected_process_failure', 'file': str(path), 'line': node.lineno,
                       'source': text[:700], 'source_truncated': len(text) > 700})
    return result


def _failed_test_process_sections(item, call):
    """Retain stored failures without confusing runner exceptions with child output."""
    sections, seen, complete, in_process, expectations = [], set(), True, [], []
    tb = call.excinfo.value.__traceback__ if call.excinfo is not None else None
    while tb is not None:
        frame = tb.tb_frame
        if Path(frame.f_code.co_filename).resolve() == Path(str(item.path)).resolve():
            for name, value in list(frame.f_locals.items())[:256]:
                if id(value) in seen:
                    continue
                result = _stored_exception_result(value)
                origin = 'in-process exception' if result is not None else 'process result'
                if result is None:
                    result = _stored_process_result(value)
                if result is None:
                    continue
                seen.add(id(value))
                if len(sections) >= 4:
                    complete = False
                    continue
                content, captured = result
                title = 'Captured ' + origin + ' ' + name[:120]
                # Identical variable names in different test frames must not
                # accidentally give printed child output exception ownership.
                title += ' #' + str(len(sections) + 1)
                sections.append((title, content))
                if origin == 'in-process exception':
                    in_process.append(title)
                    try:
                        expectations.extend(_result_exit_expectations(frame, name))
                    except (OSError, ValueError, SyntaxError):
                        complete = False
                complete = complete and captured
            complete = complete and len(frame.f_locals) <= 256
        tb = tb.tb_next
    return sections, complete, in_process, expectations[:8]


def _failure_runtime_settings(tb):
    """Bounded operational settings from stored instance data in failed frames.

    Never evaluate properties, arbitrary locals, connection keys or config files.
    Traitlets stores its already-resolved values separately from __dict__.
    These are observations at failure, not proof of where a value came from.
    """
    names = {'transport', 'ip', 'host', 'port', 'protocol', 'timeout', 'startup_timeout',
             'shutdown_timeout', 'cwd', 'executable', 'kernel_name', 'connection_file',
             'shell_port', 'iopub_port', 'stdin_port', 'hb_port', 'control_port',
             'config_file', 'config_file_name', 'config_dir'}
    frames, seen, records = deque(maxlen=16), set(), []
    count = 0
    while tb is not None and count < 128:
        frames.append(tb)
        count += 1
        tb = tb.tb_next
    for entry in reversed(frames):
        frame = entry.tb_frame
        obj = frame.f_locals.get('self')
        if obj is None or id(obj) in seen:
            continue
        seen.add(id(obj))
        stored = _http_fields(obj)
        values = {}
        for origin, fields in [('instance_dict', stored), ('trait_values', stored.get('_trait_values'))]:
            if type(fields) is not dict:
                continue
            for name in sorted(names & fields.keys()):
                value = fields[name]
                if value is None or type(value) in (str, int, float, bool):
                    if type(value) is float and not math.isfinite(value):
                        continue
                    values[name] = {'value': _http_redact(value)[:1000] if type(value) is str else value,
                                    'storage': origin, 'truncated': type(value) is str and len(value) > 1000}
        if values:
            records.append({'module': str(frame.f_globals.get('__name__', ''))[:256],
                'function': frame.f_code.co_name[:256], 'file': frame.f_code.co_filename[:2000],
                'line': entry.tb_lineno, 'settings': values})
    return {'source': 'stored_operational_settings_in_failure_frames', 'python': sys.executable,
        'records': records, 'truncated': count > 16 or tb is not None,
        'instruction': 'Stored values at failure, not inferred defaults or configuration-file contents. '
            'Match the owning consumer and its loading/precedence code before attributing configuration effects.'}


def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if _PYTEST_CONFIG is item.config:
        _observe_runtime_capabilities()
    if report.skipped:
        reason = str(report.longrepr[2]) if isinstance(report.longrepr, tuple) else str(report.longrepr)
        if report.when == 'setup' and list(item.iter_markers('skip')):
            report.repo_env_skip_origin = 'explicit_marker'
        elif any(str(mark.kwargs.get('reason', '')) and
                 re.sub(r'^Skipped: ', '', reason) == str(mark.kwargs['reason'])
                 for mark in item.iter_markers('skipif')):
            report.repo_env_skip_origin = 'conditional_marker'
        else:
            report.repo_env_skip_origin = 'runtime_condition'
    if report.failed and _PYTEST_CONFIG is item.config:
        if report.when == 'setup' and hasattr(item, '_rea_unittest_skip_reason'):
            reason = item._rea_unittest_skip_reason
            report.repo_env_declared_skip_sha256 = hashlib.sha256(reason.encode('utf-8', 'surrogatepass')).hexdigest()
        report.repo_env_resources = _resource_snapshot()[0]
        report.repo_env_timeout_budget = copy.deepcopy(_TEST_BUDGETS.get(item.nodeid, {}))
        if call.excinfo is not None:
            report.repo_env_exception_tree = _exception_evidence(call.excinfo.value)
            try:
                report.repo_env_runtime_settings = _failure_runtime_settings(call.excinfo.value.__traceback__)
            except Exception:
                pass
        if _HTTP_OBSERVER is not None:
            try:
                report.repo_env_http_evidence = _HTTP_OBSERVER.snapshot(
                    report.when, exception=call.excinfo.value if call.excinfo is not None else None)
                report.repo_env_child_process_evidence = _HTTP_OBSERVER.process_snapshot(report.when,
                    exception=call.excinfo.value if call.excinfo is not None else None, nodeid=report.nodeid)
            except Exception as exc:
                report.repo_env_http_evidence = {'scope': 'same_test_process_passive',
                    'nodeid': item.nodeid, 'phase': report.when, 'responses': [],
                    'observation_error': type(exc).__name__}
        try:
            sections, complete, in_process, expectations = _failed_test_process_sections(item, call)
            report.sections.extend(sections)
            report.repo_env_process_evidence_complete = complete
            report.repo_env_in_process_sections = in_process
            report.repo_env_result_expectations = expectations
        except Exception:
            # Observation must not change the repository's test outcome.
            report.repo_env_process_evidence_complete = False
        try:
            comparison = _failed_comparison(item, call)
            if comparison:
                paths = _asserted_paths(*comparison)
                if paths:
                    report.repo_env_exception_tree['nodes'][0]['path_operands'] = paths
            returned = _asserted_execution_error(*comparison) if comparison else None
            if returned:
                observation, trace = returned
                report.repo_env_returned_execution_error = observation
                if observation['traceback_truncated']:
                    trace = '[stored execution traceback tail]\n' + trace
                report.sections.insert(0, ('Returned execution error', trace))
        except Exception:
            # This supplemental observation is independent of the original report.
            pass


pytest_runtest_makereport.pytest_impl = {'hookwrapper': True, 'tryfirst': True}


def _add_skip_record(records, index, record):
    """Aggregate exact reasons without merging distinct reporters or sessions.

    Reason/owner coverage has no item-count cap. Only representative test IDs
    are bounded; report serialization enforces the total byte budget explicitly.
    """
    metadata = {key: value for key, value in record.items()
                if key not in {'occurrences', 'examples', 'examples_truncated'}}
    key = json.dumps(metadata, sort_keys=True, ensure_ascii=True)
    item = index.get(key)
    if item is None:
        item = {**metadata, 'occurrences': 0, 'examples': []}
        index[key] = item
        records.append(item)
    count = record.get('occurrences', 1)
    item['occurrences'] += count if type(count) is int and count > 0 else 1
    for example in record.get('examples', []):
        if example in item['examples']:
            continue
        if len(item['examples']) < 5:
            item['examples'].append(dict(example))
        else:
            item['examples_truncated'] = True
    if record.get('examples_truncated'):
        item['examples_truncated'] = True
    return item


def _merge_skip_reasons(records):
    merged, index = [], {}
    for record in records:
        _add_skip_record(merged, index, record)
    return merged


def _record_skip(nodeid, phase, reason, *, outcome='skipped', location=None, origin=None):
    record = {'phase': phase, 'outcome': outcome, 'reason': str(reason),
              'python': sys.executable, 'environment': sys.prefix, 'occurrences': 1,
              'examples': [{'nodeid': str(nodeid)}]}
    if origin:
        record['origin'] = origin
    if location:
        record['examples'][0].update(path=str(location[0]), line=location[1])
    return _add_skip_record(_REPORT['skip_reasons'], _SKIP_KEYS, record)


def _skip(report, phase):
    expected = hasattr(report, 'wasxfail')
    location = report.longrepr if isinstance(report.longrepr, tuple) else None
    reason = report.wasxfail if expected else location[2] if location else str(report.longrepr)
    return _record_skip(report.nodeid, phase, reason,
                        outcome='xfailed' if expected else 'skipped', location=location,
                        origin=getattr(report, 'repo_env_skip_origin', None))


class _XdistReport:
    def pytest_testnodedown(self, node, error):
        # A killed worker cannot clear its own active-test file. The master's
        # lifecycle event is authoritative even while its PID is still a zombie.
        worker_id = node.gateway.id
        inactive = _REPORT.setdefault('inactive_workers', [])
        if worker_id not in inactive:
            inactive.append(worker_id)
        _flush_report(force=True)

    def pytest_handlecrashitem(self, crashitem, report, sched):
        # Observe the runner's crash report after retry plugins have decided
        # its outcome. Do not reschedule the item or change failure semantics.
        yield
        report.repo_env_worker_crash = True

    # Older xdist releases report worker loss without exposing this hookspec.
    pytest_handlecrashitem.pytest_impl = {'hookwrapper': True, 'tryfirst': True, 'optionalhook': True}

    def pytest_configure_node(self, node):
        # Only workers launched by an observed controller belong to its suite.
        # A test may launch another pytest/xdist instance with intentional errors.
        node.workerinput['repo_env_probe'] = {
            key: os.environ[key] for key in ('REPO_ENV_PYTEST_OWNER',
                'REPO_ENV_PROBE_REPORT', 'REPO_ENV_PROBE_COLLECTION', 'REPO_ENV_PYTEST_LEDGER',
                'REPO_ENV_PYTEST_SESSION_KEY', 'REPO_ENV_DIAGNOSTIC_DIR',
                'REPO_ENV_REPAIR_PACKAGES') if key in os.environ}
        # Replacements must collect the same item positions as the original
        # workers. Reading the live ledger would remove tests completed since
        # session start and corrupt xdist's index-based scheduler.
        node.workerinput['repo_env_resumed_nodeids'] = sorted(_RESUMED_NODEIDS)

    def pytest_xdist_node_collection_finished(self, node, ids):
        # Workers each collect the same suite. Do not sum it once per worker.
        collection = os.environ.get('REPO_ENV_PROBE_COLLECTION')
        if collection and Path(collection).is_file():
            ids = json.loads(Path(collection).read_text())
        _REPORT['collected'] = max(_REPORT['collected'], len(ids))
        _selection(ids)
        _flush_report(force=True)


def _collecting_tests():
    return os.environ.get('REPO_ENV_PROBE_MODE', os.environ.get('REPO_ENV_NATIVE_MODE')) == 'collect'


def _pytest_session_options(config):
    """Observe authored discovery options before L2 changes pytest's options.

    Parsed options include CLI arguments, PYTEST_ADDOPTS and repository addopts.
    Tool names, environment names and zero outcomes do not identify a session's
    purpose. The same flags on an embedded pytest.main call have the same meaning.
    """
    options = getattr(config, 'known_args_namespace', None) or config.option
    return {name: bool(getattr(options, name, False)) for name in
            ('collectonly', 'showfixtures', 'show_fixtures_per_test', 'setupplan')}


def _begin_pytest_session(config):
    global _PYTEST_CONFIG, _PYTEST_PREVIOUS_OWNER, _WORKER, _XDIST_CONTROLLER, _LAST_FLUSH
    if _PYTEST_CONFIG is config:
        return True
    owner = os.environ.get('REPO_ENV_PYTEST_OWNER')
    worker = getattr(config, 'workerinput', None)
    receipt = worker.get('repo_env_probe', {}) if isinstance(worker, dict) else {}
    nested = os.environ.get('REPO_ENV_LIT_OWNER') or _NOSE2_RUNNING or _SPHINX_RUNNING or bool(os.environ.get('REPO_ENV_NOSE2_OWNER') or os.environ.get('REPO_ENV_SPHINX_OWNER')) or _PYTEST_CONFIG is not None or (owner and owner != str(os.getpid()) and
             receipt.get('REPO_ENV_PYTEST_OWNER') != owner)
    if nested:
        # Unregister from this Config only: nested pytest.main shares the module
        # with its outer session, whose hooks and active-test deadline survive.
        config.pluginmanager.unregister(sys.modules[__name__])
        return False
    _PYTEST_CONFIG = config
    _PYTEST_PREVIOUS_OWNER = owner
    if receipt:
        os.environ.update(receipt)
    else:
        os.environ['REPO_ENV_PYTEST_OWNER'] = str(os.getpid())
    _WORKER = worker is not None
    _XDIST_CONTROLLER = bool(getattr(config.option, 'numprocesses', None)) and not _WORKER
    _close_trace_stream()
    _stop_import_observation()
    _REPORT.clear()
    _REPORT.update(_new_test_report())
    _REPORT.update(python_executable=sys.executable, python_prefix=sys.prefix,
                   python_version=platform.python_version())
    original_options = _pytest_session_options(config)
    _REPORT.update(mode=('collect' if _collecting_tests() or any(original_options.values()) else 'run'),
                   pytest_original_options=original_options,
                   session_role=('auxiliary_collection' if os.environ.get('REPO_ENV_NATIVE_REPORTS')
                                 and any(original_options.values()) else 'test'))
    if os.environ.get('REPO_ENV_AGENT_PYTEST_ROOT_LOG_ISOLATION') == '1':
        _REPORT['pytest_root_log_isolation'] = {'restored': 0, 'examples': []}
    if _WORKER:
        _REPORT['worker_id'] = worker.get('workerid')
    _FAILURE_KEYS.clear()
    _FAILURE_DIAGNOSTIC_GROUPS.clear()
    _SKIP_KEYS.clear()
    _CASE_REPORTS.clear()
    _COLLECTION_REPORTS.clear()
    _RESUMED_NODEIDS.clear()
    _LAST_FLUSH = 0.0
    _bind_pytest_runner_arguments(config)
    root = os.environ.get('REPO_ENV_NATIVE_REPORTS')
    if root:
        if not _WORKER:
            folder = Path(tempfile.mkdtemp(prefix='process-', dir=root))
            os.environ['REPO_ENV_PROBE_REPORT'] = str(folder / 'report.json')
            os.environ['REPO_ENV_PROBE_COLLECTION'] = str(folder / 'collection.json')
        _native_session_identity()
    _start_import_observation(os.environ.get('REPO_ENV_SOURCE_ROOT') or
                             os.environ.get('REPO_ENV_NATIVE_REPO') or getattr(config, 'rootpath', getattr(config, 'rootdir', Path.cwd())))
    # Initial conftest imports run before pytest_configure. Persist their real
    # reporter now, and restore hooks even if pytest never configures a session.
    config.add_cleanup(lambda: pytest_unconfigure(config))
    _flush_report(force=True)
    return True


def pytest_load_initial_conftests(early_config, parser, args):
    owner = os.environ.get('REPO_ENV_PYTEST_OWNER')
    # xdist attaches workerinput after argument parsing. Defer admission in
    # inherited processes until configure; never alter a nested test's options.
    if owner and owner != str(os.getpid()):
        yield
        return
    if not _begin_pytest_session(early_config):
        yield
        return
    expected_cwd = os.environ.get('REPO_ENV_AGENT_EXPECTED_TEST_CWD')
    if expected_cwd:
        location = runtime_location(expected_cwd)
        _REPORT['runtime_location'] = location
        if not location['ok']:
            _REPORT.update(errors=1, collection_errors=1, report_complete=False)
            _record_failure('<runtime-location>', 'collect', 'failed', location['reason'])
            _flush_report(force=True)
            import pytest
            raise pytest.UsageError(location['reason'])
    # Plugins such as pytest-cov retain known_args_namespace before configure.
    # Changing only config.option later leaves their copy in execution mode.
    if _collecting_tests() and _REPORT.get('session_role') != 'auxiliary_collection':
        options = ['--collect-only']
        early_config.known_args_namespace.collectonly = True
        if hasattr(early_config.known_args_namespace, 'no_cov'):
            options.append('--no-cov')
            early_config.known_args_namespace.no_cov = True
            _REPORT.setdefault('collection_adjustments', []).append({
                'kind': 'deferred_coverage_measurement', 'tool': 'pytest-cov',
                'reason': 'L2 enumerates tests without executing them; original coverage options apply in L3.'})
        boundary = args.index('--') if '--' in args else len(args)
        args[boundary:boundary] = options
    outcome = yield
    if outcome.excinfo is not None:
        # Observe the original exception without consuming or replacing it.
        # There is no completed collection/selection when initialization aborts.
        try:
            exc = outcome.excinfo[1]
            _REPORT['errors'] += 1
            _REPORT['collection_errors'] += 1
            failure = _record_failure(str(getattr(exc, 'path', '<initial_conftests>')),
                'collect', 'failed', ''.join(traceback.format_exception(*outcome.excinfo)),
                exception_tree=_exception_evidence(exc))
            if failure is not None:
                failure['initialization_stage'] = 'initial_conftests'
        except Exception as exc:
            _REPORT['initialization_observation_error'] = type(exc).__name__
        finally:
            try:
                _flush_report(force=True)
            except Exception:
                pass  # Instrumentation must not replace pytest's original error.


# Run before other plugins snapshot their initial options; no pytest dependency
# is needed when this file is used as a standalone inventory/import probe.
pytest_load_initial_conftests.pytest_impl = {'hookwrapper': True, 'tryfirst': True}


def pytest_xdist_auto_num_workers(config):
    """Bound xdist's host CPU discovery by the quota of this test container."""
    outcome = yield
    if (config is not _PYTEST_CONFIG or outcome.excinfo is not None
            or config.option.numprocesses not in ('auto', 'logical')
            or 'PYTEST_XDIST_AUTO_NUM_WORKERS' in os.environ):
        return
    try:
        quota = float(os.environ.get('REPO_ENV_AGENT_PROJECT_CPUS', ''))
    except ValueError:
        return
    if not 0 < quota <= 256:
        return
    # A repository or third-party plugin can own the automatic worker policy.
    # Leave its result alone, including wrappers around xdist's default.
    implementations = config.hook.pytest_xdist_auto_num_workers.get_hookimpls()
    if any(impl.function is not pytest_xdist_auto_num_workers
           and getattr(impl.function, '__module__', None) != 'xdist.plugin' for impl in implementations):
        return
    detected = outcome.get_result()
    limit = max(1, int(quota))
    if type(detected) is int and detected > limit:
        outcome.force_result(limit)
        _REPORT.setdefault('execution_adjustments', []).append({
            'kind': 'xdist_container_cpu_quota', 'mode': config.option.numprocesses,
            'detected_workers': detected, 'project_cpus': quota, 'auto_workers': limit})


pytest_xdist_auto_num_workers.pytest_impl = {'hookwrapper': True, 'optionalhook': True}


def pytest_configure(config):
    global _WORKER, _XDIST_CONTROLLER
    if not _begin_pytest_session(config):
        return
    if _REPORT.get('session_role') == 'auxiliary_collection':
        # Observe diagnostics, but do not add execution/continuation semantics
        # to an invocation whose author requested only discovery or inspection.
        _flush_report(force=True)
        return
    if _collecting_tests():
        config.option.collectonly = True
    fixture_plugin = Path(__file__).with_name('_rea_fixture_replay.py')
    if fixture_plugin.is_file() and not fixture_plugin.is_symlink() and not config.option.collectonly:
        spec = importlib.util.spec_from_file_location('_rea_fixture_replay', fixture_plugin)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        config.pluginmanager.register(module, '_rea_fixture_replay')
    _WORKER = hasattr(config, 'workerinput')
    _XDIST_CONTROLLER = bool(getattr(config.option, 'numprocesses', None)) and not _WORKER
    _REPORT['parallel'] = _XDIST_CONTROLLER
    if (os.environ.get('REPO_ENV_DIRECT_CRASH_LEDGER') and
            (_WORKER or _XDIST_CONTROLLER or getattr(config.option, 'maxfail', 0))):
        # With deadlines disabled, preserve the runner's original stop policy.
        os.environ.pop('REPO_ENV_PYTEST_LEDGER', None)
    if os.environ.get('REPO_ENV_CRASH_RESUME_SCOPE') and (
            _WORKER or _XDIST_CONTROLLER or not os.environ.get('REPO_ENV_PYTEST_LEDGER')):
        import pytest
        _observation_error(_REPORT, 'Serial pytest session unavailable during crash continuation.')
        _flush_report(force=True)
        pytest.exit(_REPORT['observation_error'], returncode=3)
    if os.environ.get('REPO_ENV_PYTEST_LEDGER'):
        if getattr(config.option, 'maxfail', 0):
            _REPORT.setdefault('execution_adjustments', []).append({'kind': 'continue_full_pytest_selection',
                'original_maxfail': config.option.maxfail,
                'reason': 'L3 accounts for individual failures/timeouts and executes every selected pytest item.'})
            config.option.maxfail = 0
        identity = [str(Path.cwd()), sys.prefix, list(config.invocation_params.args),
                    _REPORT.get('native_session')]
        key = (os.environ.get('REPO_ENV_PYTEST_SESSION_KEY') if _WORKER else None) or hashlib.sha256(
            _json_text(identity).encode()).hexdigest()
        if os.environ.get('REPO_ENV_NATIVE_REPORTS') and not _WORKER:
            # Distinct invocations of an identical command are separate test
            # sessions. Their occurrence index is reset for each continuation.
            order = Path(os.environ['REPO_ENV_PYTEST_LEDGER']) / ('attempt-' + os.environ.get('REPO_ENV_CONTINUATION_ATTEMPT', '0'))
            order.mkdir(parents=True, exist_ok=True)
            occurrence = 0
            while True:
                try:
                    fd = os.open(order / f'{key}-{occurrence}', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
                    os.close(fd)
                    break
                except FileExistsError:
                    occurrence += 1
            key = hashlib.sha256(f'{key}:{occurrence}'.encode()).hexdigest()
            folder = Path(os.environ['REPO_ENV_NATIVE_REPORTS']) / ('process-' + key)
            folder.mkdir(exist_ok=True)
            # Initial-conftest evidence already exists. Move that report when
            # the continuation key becomes known; leaving it behind would add
            # a phantom incomplete session to the native aggregate.
            previous = Path(os.environ['REPO_ENV_PROBE_REPORT'])
            if previous != folder / 'report.json' and previous.is_file():
                previous.replace(folder / 'report.json')
            os.environ['REPO_ENV_PROBE_REPORT'] = str(folder / 'report.json')
            os.environ['REPO_ENV_PROBE_COLLECTION'] = str(folder / 'collection.json')
        _REPORT['resume_key'] = key
        os.environ['REPO_ENV_PYTEST_SESSION_KEY'] = key
        if _WORKER:
            _RESUMED_NODEIDS.update(config.workerinput.get('repo_env_resumed_nodeids', []))
        else:
            _RESUMED_NODEIDS.update(_read_cases(Path(os.environ['REPO_ENV_PYTEST_LEDGER']), key))
    _flush_report(force=True)
    if _XDIST_CONTROLLER:
        config.pluginmanager.register(_XdistReport(), 'repo-env-xdist-report')


pytest_configure.pytest_impl = {'tryfirst': True}


def pytest_collectstart(collector):
    """Use the same GC boundary before Python module discovery in L2 and L3.

    Slotted class decorators can leave unreachable predecessor classes in
    __subclasses__() until cyclic GC runs. Clear those remnants before module
    imports evaluate dynamic parametrization. Never deduplicate items or change
    GC enablement/thresholds; reachable classes and authored repeats survive.
    """
    if _PYTEST_CONFIG is not collector.config or _REPORT.get('session_role') == 'auxiliary_collection':
        return
    from _pytest.python import Module
    if not isinstance(collector, Module):
        return
    gc.collect()
    adjustments = _REPORT.setdefault('collection_adjustments', [])
    adjustment = next((a for a in adjustments if a.get('kind') == 'collect_garbage_before_python_module'), None)
    if adjustment is None:
        adjustment = {'kind': 'collect_garbage_before_python_module', 'modules': 0,
            'reason': 'L2 and L3 collect unreachable cyclic objects before each Python test module; '
                      'test items, parameters and GC settings are preserved.'}
        adjustments.append(adjustment)
    adjustment['modules'] += 1


pytest_collectstart.pytest_impl = {'tryfirst': True}


@functools.lru_cache(maxsize=1)
def _unittest_skip_wrapper_codes():
    # Compare with the wrappers produced by this interpreter, including versions
    # of unittest that provide a separate wrapper for coroutine functions.
    async def async_test():
        pass
    return {unittest.skip('')(fn).__code__ for fn in (lambda: None, async_test)}


def _declared_unittest_skip_reason(item, root):
    """Observe an active stdlib skip on an ordinary repository pytest function."""
    import pytest
    if not isinstance(item, pytest.Function):
        return None
    fn = item.obj
    if inspect.ismethod(fn):
        fn = fn.__func__
    if (not inspect.isfunction(fn) or vars(fn).get('__unittest_skip__') is not True
            or fn.__code__ not in _unittest_skip_wrapper_codes()
            or (isinstance(item.cls, type) and issubclass(item.cls, unittest.TestCase))):
        return None
    reason = vars(fn).get('__unittest_skip_why__')
    try:
        original = inspect.unwrap(fn)
        if (type(reason) is str and inspect.isfunction(original) and original is not fn
                and root in Path(original.__code__.co_filename).resolve().parents
                and inspect.getclosurevars(fn).nonlocals.get('reason') == reason):
            return reason
    except (OSError, RuntimeError, TypeError, ValueError):
        pass
    return None


def pytest_collection_modifyitems(session, config, items):
    # After the repository's selection hooks: continuation is bookkeeping of
    # already executed tests, not a new test scope or user-visible deselection.
    yield
    if _PYTEST_CONFIG is not config or _REPORT.get('session_role') == 'auxiliary_collection':
        return
    _TEST_BUDGETS.clear()
    _TIMEOUT_SOURCE_CACHE.clear()
    session_budget = _pytest_session_timeout(config)
    if session_budget:
        _REPORT['repository_suite_timeout'] = session_budget
    root = Path(os.environ.get('REPO_ENV_SOURCE_ROOT') or getattr(config, 'rootpath', config.rootdir))
    default = float(os.environ.get('REPO_ENV_PER_TEST_TIMEOUT', '0'))
    explicit = os.environ.get('REPO_ENV_TEST_TIMEOUT_FIXED') == '1'
    for item in items:
        reason = _declared_unittest_skip_reason(item, root)
        if reason is not None:
            item._rea_unittest_skip_reason = reason
        markers = sorted({m.name for m in item.iter_markers()})[:32]
        reader = _OperationTimeoutDeclarations(root)
        try:
            reader.function(getattr(item, 'obj', None), kwargs=getattr(getattr(item, 'callspec', None), 'params', {}))
            fixtures = getattr(getattr(item, '_fixtureinfo', None), 'name2fixturedefs', {}) or {}
            for definitions in fixtures.values():
                if definitions:
                    reader.function(definitions[-1].func)
            operations = reader.collect(None)
        except Exception as exc:
            operations = {'declarations': [], 'complete': False, 'error': type(exc).__name__}
        repository = _pytest_test_timeout(item, config)
        policy = _resolve_test_budget(default, repository, operations, explicit=explicit, slow='slow' in markers)
        policy['markers'] = markers
        if repository or operations.get('declarations') or not operations.get('complete') or 'slow' in markers:
            _TEST_BUDGETS[item.nodeid] = policy
    if _TEST_BUDGETS:
        _REPORT['repository_test_budgets'] = {'count': len(_TEST_BUDGETS),
            'examples': dict(list(_TEST_BUDGETS.items())[:20]),
            'examples_truncated': len(_TEST_BUDGETS) > 20,
            'explicit_controller_override': os.environ.get('REPO_ENV_TEST_TIMEOUT_FIXED') == '1',
            'suite_and_total_deadlines_retained': True}
    if not _collecting_tests() and os.environ.get('REPO_ENV_PYTEST_LEDGER'):
        ids = [item.nodeid for item in items]
        _selection(ids)
        _REPORT['collected'] = len(items)
        expected = os.environ.get('REPO_ENV_CRASH_RESUME_SCOPE')
        unique = len(set(ids)) == len(ids)
        scope = _REPORT['resume_key'] + ':' + _REPORT['selection_sha256']
        if expected and (scope != expected or not unique or not _RESUMED_NODEIDS.issubset(ids)):
            import pytest
            _observation_error(_REPORT, 'Pytest selection or session changed during crash continuation.')
            _flush_report(force=True)
            pytest.exit(_REPORT['observation_error'], returncode=3)
        if not unique and os.environ.get('REPO_ENV_DIRECT_CRASH_LEDGER'):
            os.environ.pop('REPO_ENV_PYTEST_LEDGER', None)
            _REPORT.pop('resume_key', None)
            return
        _REPORT['unique_test_ids'] = unique
        _REPORT['resumed_tests'] = sum(item.nodeid in _RESUMED_NODEIDS for item in items)
        if _REPORT['resumed_tests']:
            config._repo_env_full_selection = list(items)
        items[:] = [item for item in items if item.nodeid not in _RESUMED_NODEIDS]
        _flush_report(force=True)


pytest_collection_modifyitems.pytest_impl = {'hookwrapper': True, 'tryfirst': True}


def pytest_unconfigure(config):
    global _PYTEST_CONFIG, _PYTEST_RUNNER_ARGV
    if _PYTEST_CONFIG is config:
        _stop_import_observation()
        if _PYTEST_PREVIOUS_OWNER is None:
            os.environ.pop('REPO_ENV_PYTEST_OWNER', None)
        else:
            os.environ['REPO_ENV_PYTEST_OWNER'] = _PYTEST_PREVIOUS_OWNER
        _PYTEST_CONFIG = None
        _PYTEST_RUNNER_ARGV = None
        _close_trace_stream()


def _generated_source_state(root, name):
    """Hash a declared output without importing it or following filesystem links."""
    relative = Path(name)
    if (relative.is_absolute() or '..' in relative.parts or relative.as_posix() != name
            or any((root / Path(*relative.parts[:i])).is_symlink()
                   for i in range(len(relative.parts) + 1))):
        raise ValueError('Generated source leaves the repository')
    path = root / relative
    before = path.stat()
    if (not stat.S_ISREG(before.st_mode) or before.st_nlink != 1
            or before.st_mode & 0o7000 or before.st_size > MAX_FILE_BYTES):
        raise ValueError('Generated source is special, linked or exceeds the scan limit')
    with path.open('rb') as stream:
        data = stream.read(MAX_FILE_BYTES + 1)
    after = path.stat()
    identity = lambda s: (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns, s.st_mode, s.st_nlink)
    if len(data) > MAX_FILE_BYTES or identity(before) != identity(after):
        raise ValueError('Generated source changed while being observed')
    return {**{algorithm: hashlib.new(algorithm, data).hexdigest()
               for algorithm in ('sha256', 'sha384', 'sha512')},
            'bytes': len(data), 'mode': stat.S_IMODE(before.st_mode)}


DEPENDENCY_SOURCE_PREFIX = '@dependency/'
DEPENDENCY_SOURCE_LIMIT = 8_000_000


def _dependency_source_data(data):
    packed = zlib.compress(data)
    compressed = len(packed) < len(data)
    return {'data': base64.b64encode(packed if compressed else data).decode('ascii'),
            **({'encoding': 'zlib+base64'} if compressed else {})}


def _decode_dependency_data(state, limit):
    """Bound both encoded input and decompression; hashes always cover raw bytes."""
    if (not isinstance(state, dict) or not isinstance(state.get('data'), str)
            or len(state['data']) > (limit + 2) // 3 * 4
            or state.get('encoding') not in (None, 'zlib+base64')):
        raise ValueError('Dependency snapshot has invalid or oversized bytes')
    try:
        data = base64.b64decode(state['data'], validate=True)
        if state.get('encoding') == 'zlib+base64':
            decoder = zlib.decompressobj()
            data = decoder.decompress(data, limit + 1)
            if not decoder.eof or decoder.unused_data or decoder.unconsumed_tail:
                raise ValueError('Dependency snapshot compression is truncated or exceeds its limit')
    except (ValueError, TypeError, zlib.error) as exc:
        raise ValueError('Dependency snapshot has invalid encoding') from exc
    if len(data) > limit or hashlib.sha256(data).hexdigest() != state.get('sha256'):
        raise ValueError('Dependency snapshot content hash mismatch')
    return data


def _dependency_source_namespace(receipt):
    """An interpreter/distribution identity, never a repository pathname."""
    identity = {key: receipt[key] for key in ('python', 'prefix', 'package_root', 'distribution')}
    identity['metadata'] = {name: value.get('sha256') for name, value in receipt['metadata'].items()}
    return DEPENDENCY_SOURCE_PREFIX + _ci_digest(identity) + '/'


def _local_install_directory(distribution):
    """Validate the local origin and return the source directory for directory installs."""
    direct = distribution.get('direct_url', {})
    url = urlsplit(direct.get('url', ''))
    origin = Path(unquote(url.path))
    if (url.scheme != 'file' or url.netloc not in ('', 'localhost') or '..' in origin.parts
            or not origin.is_absolute()):
        raise ValueError('Installed source has no local build origin')
    return origin if isinstance(direct.get('dir_info'), dict) else None


def _matches_record_path(source, record):
    return source == record or source.endswith('/' + record)


def _owns_relocated_source(source, known_project, directory, source_roots):
    # A cached wheel can contain identical files. For a relocated path require
    # an independently observed project identity or its actual source directory.
    return known_project or directory is not None and any(
        _is_relative_to(directory, root) and _is_relative_to(root / source, directory)
        for root in source_roots)


def _dependency_project_overlap(records, manifest, root, distribution):
    # A changed project wheel must not escape immutable repository checks by
    # being relabelled as a dependency. This also works without egg-info.
    origin = urlsplit(distribution.get('direct_url', {}).get('url', ''))
    if origin.scheme == 'file' and _is_relative_to(Path(unquote(origin.path)), Path(root)):
        return True
    names = set(manifest.get('files', {})) | set(manifest.get('generated_paths', []))
    names |= set(manifest.get('generated_copies', {}))
    return any(name == record or name.endswith('/' + record)
               for record in records for name in names)


def _installed_source_bytes(path, base, limit=MAX_FILE_BYTES):
    _InstalledSourceMap.regular(path, base)
    before = path.stat()
    if not stat.S_ISREG(before.st_mode) or before.st_nlink != 1 or before.st_size > limit:
        raise ValueError('Installed source/metadata is linked, special or exceeds its byte limit')
    fd = os.open(path, os.O_RDONLY | getattr(os, 'O_NOFOLLOW', 0))
    with os.fdopen(fd, 'rb') as stream:
        data = stream.read(limit + 1)
    after = path.stat()
    identity = lambda s: (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns)
    if len(data) > limit or identity(before) != identity(after):
        raise ValueError('Installed source/metadata changed while being observed')
    return data


def _only_runtime_additions(post):
    added = post.get('added')
    return (isinstance(added, list) and bool(added) and not post.get('error')
            and set(post.get('changed', [])) == set(added) and not any('.git' in Path(name).parts for name in added))


def _session_preparation(root, manifest, configurations):
    contract = native_preparation_contract(manifest)
    if os.environ.get('REPO_ENV_CONTINUATION_ATTEMPT', '0') != '0':
        # The previous process already ran tests in this writable layer.
        # Only its original pre-discovery ledger can identify preparation.
        path = Path(os.environ['REPO_ENV_NATIVE_REPORTS']) / 'initial-native-preparation.json'
        raw = _bounded_text(path, 16000000)
        if hashlib.sha256(raw.encode()).hexdigest() != os.environ.get('REPO_ENV_INITIAL_PREPARATION_SHA256'):
            raise ValueError('Native continuation lacks the original verified preparation ledger')
        ledger = json.loads(raw)
        if not isinstance(ledger, dict) or ledger.get('completed_steps') != 1:
            raise ValueError('Incomplete native continuation preparation ledger')
        expected = ci_artifact_manifest(manifest, contract, ledger)
        post = verify_tree(root, _tox_configuration_manifest(expected, configurations))
        if not post['ok'] and not _only_runtime_additions(post):
            raise ValueError('Native continuation changed protected preparation inputs or outputs')
        return ledger
    audit = audit_ci_artifacts(root, manifest, contract, None, 0, temporary_configurations=configurations)
    if audit.get('ok') is not True:
        raise ValueError('Native preparation changed protected source: ' + str(audit.get('changed', []))[:1000])
    return audit['ledger']


class _InstalledSourceMap:
    """Bind installed sources to immutable bytes, never to a guessed venv prefix.

    RECORD owns the installed pathname. Project bytes must match the controller
    manifest; selected third-party bytes must match a pre-discovery RECORD and
    are retained separately. Versions alone cannot establish either binding.
    Ambiguous, transformed and unrecorded sources stay unresolved.
    """
    def __init__(self, root, capture_generated=False):
        import site
        self.root = Path(root).absolute()
        self.sites = [Path(p).absolute() for p in site.getsitepackages()
                      if Path(p).is_dir()]
        self.bindings, self.owners = {}, {}
        self.project_metadata_paths = set()
        self.manifest = {}
        self.manifest_file_sha256 = None
        self.index = {}
        self.loaded = False
        self.dependency_catalog, self.dependencies = {}, {}
        self.dependency_capture_error = None
        self.before_discovery = capture_generated
        self.generated, self.generated_error = {}, None
        self.preparation_ledger = None
        self.temporary_configurations = []
        manifest = Path(__file__).with_name('source-manifest.json')
        if manifest.is_file() and not manifest.is_symlink():
            text = _bounded_text(manifest, 16_000_000)
            self.manifest = json.loads(text)
            self.manifest_file_sha256 = hashlib.sha256(text.encode('utf-8')).hexdigest()
        for name, value in self.manifest.get('files', {}).items():
            if isinstance(value, dict) and value.get('sha256') and test_source_kind(name) != 'unsupported':
                self.index.setdefault(value['sha256'], []).append(name)
        # This opt-in is used only at runner admission, before test discovery.
        # A mapper created later must never authorize newly observed outputs.
        if capture_generated:
            try:
                names = list(self.manifest.get('generated_paths', []))
                if self.manifest.get('native_preparation') and os.environ.get('REPO_ENV_NATIVE_REPORTS'):
                    self.temporary_configurations = _capture_tox_configurations(self.root, self.manifest)
                    self.preparation_ledger = _session_preparation(self.root, self.manifest, self.temporary_configurations)
                    names.extend(self.preparation_ledger['files'])
                if len(names) > MAX_FILES:
                    raise ValueError('Generated source declarations exceed the scan limit')
                total = 0
                for name in names:
                    if (name in self.manifest.get('files', {})
                            or name in self.manifest.get('generated_copies', {})
                            or test_source_kind(name) == 'unsupported'):
                        continue
                    try:
                        state = _generated_source_state(self.root, name)
                    except FileNotFoundError:
                        continue  # Unused, absent declared outputs are not required.
                    total += state['bytes']
                    if total > 8_000_000:
                        raise ValueError('Generated source observation exceeds its byte limit')
                    self.generated[name] = state
                    self.index.setdefault(state['sha256'], []).append(name)
            except (OSError, ValueError, TypeError) as exc:
                self.generated_error = str(exc)
        if capture_generated:
            # Freeze RECORD and identity metadata BEFORE any repository test
            # discovery. Lazily reading them after an import is not evidence.
            try:
                self._load_records()
            except (OSError, ValueError, TypeError) as exc:
                self.dependency_capture_error = str(exc)

    def generated_receipt(self, names):
        if self.generated_error:
            raise ValueError(self.generated_error)
        _verify_tox_configurations(self.root, self.manifest, self.temporary_configurations)
        declared = set(self.manifest.get('generated_paths', [])) | set((self.preparation_ledger or {}).get('files', {}))
        used = set(names) & (declared
                            - set(self.manifest.get('files', {}))
                            - set(self.manifest.get('generated_copies', {})))
        for name in used:
            if name not in self.generated:
                raise ValueError('Generated source was not captured before test discovery: ' + name)
            if _generated_source_state(self.root, name) != self.generated[name]:
                raise ValueError('Generated source changed during test discovery: ' + name)
        return {'schema_version': 1, 'phase': 'before_test_discovery',
            'manifest_sha256': _ci_digest(self.manifest), 'source_root': str(self.root),
            'manifest_file_sha256': self.manifest_file_sha256,
            'python': sys.executable, 'prefix': sys.prefix,
            'selection_sha256': _REPORT.get('selection_sha256'),
            'files': {name: self.generated[name] for name in sorted(used)},
            **({'native_preparation': self.preparation_ledger} if self.preparation_ledger is not None else {}),
            **({'temporary_configurations': self.temporary_configurations} if self.temporary_configurations else {}),
            'verified_after_discovery': True, 'verified_after_session': False}

    @staticmethod
    def regular(path, base):
        relative = path.relative_to(base)
        if ('..' in relative.parts or not path.is_file() or any(
                (base / Path(*relative.parts[:i])).is_symlink() for i in range(len(relative.parts) + 1))):
            raise ValueError('Source/metadata path is absent or traverses a symlink')
        return relative.as_posix()

    def site(self, path):
        return next((base for base in self.sites if _is_relative_to(path, base)), None)

    def _load_records(self):
        if self.loaded:
            return
        self.loaded = True
        budget, records, snapshot_budget = 32_000_000, 0, 32_000_000
        packages = []
        for number, dist in enumerate(_FilesystemMetadata.distributions(path=[str(p) for p in self.sites])):
            if number >= 4096:
                raise ValueError('Installed distribution observation limit exceeded')
            record = dist._path / 'RECORD'
            if not record.is_file():
                continue
            base = dist._path.parent.absolute()
            self.regular(record, base)
            data = _bounded_text(record, min(budget, 4_000_000))
            budget -= len(data.encode('utf-8'))
            if budget <= 0:
                raise ValueError('Installed RECORD byte limit exceeded')
            details = _distribution_details(dist)
            packages.append(details)
            snapshot = {'schema_version': 1, 'phase': 'before_test_discovery',
                'python': sys.executable, 'prefix': sys.prefix, 'package_root': str(base),
                'distribution': {k: details[k] for k in ('name', 'version', 'metadata_path', 'direct_url') if k in details},
                'metadata': {}, 'records': {}, 'files': {}}
            if self.before_discovery:
                try:
                    for name in ('RECORD', 'METADATA', 'direct_url.json'):
                        path = dist._path / name
                        if name == 'direct_url.json' and not path.exists() and not path.is_symlink():
                            snapshot['metadata'][name] = {'absent': True}
                            continue
                        raw = _installed_source_bytes(path, base, 4_000_000 if name == 'RECORD' else 131072)
                        snapshot_budget -= len(raw)
                        if snapshot_budget < 0:
                            raise ValueError('Pre-discovery dependency metadata byte limit exceeded')
                        snapshot['metadata'][name] = {'sha256': hashlib.sha256(raw).hexdigest(),
                            **_dependency_source_data(raw)}
                    snapshot['namespace'] = _dependency_source_namespace(snapshot)
                    if _decode_dependency_data(snapshot['metadata']['RECORD'], 4_000_000).decode('utf-8') != data:
                        raise ValueError('RECORD changed during admission')
                except (OSError, ValueError, TypeError, UnicodeError) as exc:
                    snapshot['error'] = str(exc)
                self.dependency_catalog[str(dist._path / 'METADATA')] = snapshot
            for row in csv.reader(io.StringIO(data)):
                records += 1
                if records > 200000:
                    raise ValueError('Installed RECORD entry limit exceeded')
                if len(row) != 3:
                    raise ValueError('Invalid installed RECORD entry')
                relative = PurePosixPath(row[0])
                if relative.is_absolute() or '..' in relative.parts or relative.as_posix() != row[0]:
                    continue  # Console scripts may legitimately be outside site-packages.
                if test_source_kind(row[0]) == 'unsupported':
                    continue
                path = base / row[0]
                self.owners.setdefault(str(path), []).append((base, row, details))
                snapshot['records'][row[0]] = row
        projects = project_distribution_observation(self.root, packages)['projects']
        self.project_metadata_paths = {p['metadata_path'] for project in projects
                                      for p in project['installed'] if p.get('metadata_path')}

    def _project_owned(self, snapshot):
        if 'project_owned' not in snapshot:
            distribution = snapshot['distribution']
            snapshot['project_owned'] = (distribution.get('metadata_path') in self.project_metadata_paths or
                _dependency_project_overlap(snapshot['records'], self.manifest, self.root, distribution))
        return snapshot['project_owned']

    def add(self, path, refresh=False, dependency=False):
        path = Path(path).absolute()
        if self.site(path) is None:
            return self.regular(path, self.root)
        key = str(path)
        if key in self.bindings and not refresh:
            return self.bindings[key]['source']
        self._load_records()
        owners = self.owners.get(key, [])
        if len(owners) != 1:
            raise ValueError('Installed test source has no unique RECORD owner')
        base, row, distribution = owners[0]
        self.regular(path, base)
        if not distribution.get('name') or not distribution.get('version'):
            raise ValueError('Installed source distribution metadata is unavailable')
        metadata = distribution.get('metadata_path')
        snapshot = self.dependency_catalog.get(metadata)
        if snapshot and (dependency or snapshot.get('namespace') in self.dependencies):
            if not self._project_owned(snapshot):
                return self.add_dependency(path, base, row, snapshot)
        known_project = metadata in self.project_metadata_paths
        if self.project_metadata_paths and not known_project:
            raise ValueError('Installed source disagrees with observed distribution identity')
        directory = _local_install_directory(distribution)
        with path.open('rb') as stream:
            data = stream.read(MAX_FILE_BYTES + 1)
        if len(data) > MAX_FILE_BYTES:
            raise ValueError('Installed source exceeds byte limit')
        digest = hashlib.sha256(data).hexdigest()
        algorithm, separator, expected_hash = row[1].partition('=')
        if algorithm not in {'sha256', 'sha384', 'sha512'} or not separator:
            raise ValueError('Installed source RECORD has no supported content hash')
        encoded = base64.urlsafe_b64encode(hashlib.new(algorithm, data).digest()).decode().rstrip('=')
        if expected_hash != encoded or row[2] != str(len(data)):
            raise ValueError('Installed source does not match its RECORD hash/size')
        candidates = self.index.get(digest, [])
        if len(candidates) != 1 or not _owns_relocated_source(candidates[0], known_project, directory, (self.root,)):
            candidates = [p for p in candidates if _matches_record_path(p, row[0])]
        if len(candidates) != 1:
            raise ValueError('Installed source has no unique immutable content match')
        source = candidates[0]
        self.regular(self.root / source, self.root)
        if hashlib.sha256((self.root / source).read_bytes()).hexdigest() != digest:
            raise ValueError('Repository source changed after the manifest was captured')
        self.bindings[key] = {'path': key, 'source': source, 'sha256': digest,
            'bytes': len(data), 'record_path': row[0], 'record_hash': row[1],
            'python': sys.executable, 'prefix': sys.prefix, 'package_root': str(base),
            'distribution': {k: distribution[k] for k in ('name', 'version', 'metadata_path', 'direct_url')}}
        return source

    def dependency_candidate(self, path):
        """Name an import-site observation without admitting/scanning its owner."""
        owners = self.owners.get(str(path), [])
        if len(owners) != 1:
            return None
        _, row, distribution = owners[0]
        snapshot = self.dependency_catalog.get(distribution.get('metadata_path'))
        if not snapshot or snapshot.get('error') or self.dependency_capture_error:
            return None
        return None if self._project_owned(snapshot) else snapshot['namespace'] + row[0]

    def add_dependency(self, path, base, row, snapshot):
        if self.dependency_capture_error or snapshot.get('error') or not self.before_discovery:
            raise ValueError('Dependency has no complete pre-discovery metadata snapshot: ' +
                             str(self.dependency_capture_error or snapshot.get('error', 'late admission')))
        namespace = snapshot['namespace']
        if any(name.startswith(DEPENDENCY_SOURCE_PREFIX) for name in self.manifest.get('files', {})):
            raise ValueError('Dependency source namespace collides with repository source')
        if len(self.dependencies) >= 128 and namespace not in self.dependencies:
            raise ValueError('Dependency source distribution limit exceeded')
        if namespace not in self.dependencies:
            self.verify_dependency_metadata(snapshot)
        data = _installed_source_bytes(path, base)
        algorithm, sep, expected = row[1].partition('=')
        if algorithm not in {'sha256', 'sha384', 'sha512'} or not sep:
            raise ValueError('Dependency source RECORD has no supported content hash')
        actual = base64.urlsafe_b64encode(hashlib.new(algorithm, data).digest()).decode().rstrip('=')
        if actual != expected or row[2] != str(len(data)):
            raise ValueError('Dependency source does not match its pre-discovery RECORD hash/size')
        source = namespace + row[0]
        state = {'sha256': hashlib.sha256(data).hexdigest(), 'bytes': len(data),
                 'record_hash': row[1], **_dependency_source_data(data)}
        if source in snapshot['files'] and snapshot['files'][source] != state:
            raise ValueError('Dependency source changed after admission')
        snapshot['files'][source] = state
        self.dependencies[namespace] = snapshot
        if (sum(s['bytes'] for d in self.dependencies.values() for s in d['files'].values()) > DEPENDENCY_SOURCE_LIMIT
                or sum(len(d['files']) for d in self.dependencies.values()) > MAX_FILES):
            raise ValueError('Dependency source snapshot exceeds its byte/file limit')
        self.bindings[str(path)] = {'kind': 'dependency', 'path': str(path), 'source': source,
            'sha256': state['sha256'], 'bytes': len(data), 'record_path': row[0], 'record_hash': row[1],
            'python': sys.executable, 'prefix': sys.prefix, 'package_root': str(base),
            'distribution': snapshot['distribution']}
        return source

    def verify_dependency_metadata(self, snapshot):
        base = Path(snapshot['package_root'])
        directory = Path(snapshot['distribution']['metadata_path']).parent
        for name, state in snapshot['metadata'].items():
            path = directory / name
            if state.get('absent'):
                if path.exists() or path.is_symlink():
                    raise ValueError('Dependency metadata appeared after admission')
            elif hashlib.sha256(_installed_source_bytes(path, base,
                    4_000_000 if name == 'RECORD' else 131072)).hexdigest() != state['sha256']:
                raise ValueError('Dependency metadata changed after admission')

    def source_path(self, name):
        for namespace, snapshot in self.dependencies.items():
            if name.startswith(namespace):
                return Path(snapshot['package_root']) / name[len(namespace):]
        if name.startswith(DEPENDENCY_SOURCE_PREFIX):
            raise ValueError('Dependency source has no admitted owner')
        return self.root / name

    def dependency_receipts(self):
        receipts = []
        for snapshot in self.dependencies.values():
            self.verify_dependency_metadata(snapshot)
            for source in list(snapshot['files']):
                self.add(self.source_path(source), refresh=True)
            receipts.append({k: copy.deepcopy(v) for k, v in snapshot.items() if k not in {'records', 'project_owned'}})
            receipts[-1].update(selection_sha256=_REPORT.get('selection_sha256'), source_root=str(self.root),
                manifest_sha256=_ci_digest(self.manifest), manifest_file_sha256=self.manifest_file_sha256,
                verified_after_discovery=True, verified_after_session=False)
        return receipts

    def verify_closure(self, scanned):
        # A selected test can import a modified installed helper. Compare every
        # RECORD member corresponding to the parsed local closure as well.
        owners = {b['distribution']['metadata_path'] for b in self.bindings.values()}
        search = set()
        for binding in list(self.bindings.values()):
            if binding.get('kind') == 'dependency':
                continue
            source, record = binding['source'], binding['record_path']
            if source == record or source.endswith('/' + record):
                search.add(source[:-len(record)].rstrip('/') or '.')
        for path, records in self.owners.items():
            for _, row, dist in records:
                if dist.get('metadata_path') not in owners:
                    continue
                if any((PurePosixPath(base) / row[0]).as_posix() in scanned for base in search):
                    self.add(Path(path), refresh=True)
        return sorted(search)


def _observed_source_search(root, mapper):
    """Retain runner-added local module roots without scanning environment trees."""
    search = []
    for value in sys.path:
        if not isinstance(value, str):
            continue
        path = Path(value or '.').absolute()
        if (not _is_relative_to(path, Path(root)) or mapper.site(path) is not None
                or _is_relative_to(path, Path(sys.prefix))):
            continue
        name = path.relative_to(root).as_posix()
        if '..' not in Path(name).parts and name not in search:
            search.append(name)
    return search + [name for name in mapper.verify_closure(set()) if name not in search]


def _scan_collected_source_groups(request):
    """Scan repository and RECORD-owned dependency closures without imports."""
    result = None
    for group in request['groups']:
        discovery = group['discovery']
        if group.get('namespace'):
            discovery['external_source_files'] = request['installed_sources'].get(group['root'], [])
        scan = imports(Path(group['root']), [], discovery=discovery, runtime_context=request['context'])
        namespace = group.get('namespace', '')
        if namespace:
            # Only source identities change; module names and interpreter paths
            # retain the actual runtime semantics used to resolve imports.
            for key in ('scanned_sources', 'skipped_files'):
                scan[key] = [namespace + name for name in scan[key]]
            for key in ('source_hashes', 'source_phases'):
                scan[key] = {namespace + name: value for name, value in scan[key].items()}
            for key in ('syntax_errors', 'scanned_documents', 'scanned_notebooks'):
                for item in scan[key]:
                    item['file'] = namespace + item['file']
            for key in ('required_missing', 'optional_missing'):
                for item in scan[key]:
                    for location in item.get('locations', []):
                        location['file'] = namespace + location['file']
                    item['local_candidates'] = [namespace + name for name in item.get('local_candidates', [])]
        if result is None:
            result = scan
            continue
        for key in ('scanned_sources', 'skipped_files', 'syntax_errors', 'spec_errors',
                    'scanned_documents', 'scanned_notebooks', 'required_missing', 'optional_missing'):
            result[key].extend(scan[key])
        for key in ('source_hashes', 'source_phases'):
            result[key].update(scan[key])
        result['scan_truncated'] |= scan['scan_truncated']
        for key in ('scanned_files', 'scanned_bytes', 'unique_top_level_imports', 'unique_full_module_imports'):
            result[key] += scan[key]
    if result is None:
        raise ValueError('No selected source groups to scan')
    result['source_discovery'] = request['discovery']
    result['scan_truncated'] |= result['scanned_files'] > MAX_FILES or result['scanned_bytes'] > MAX_SCAN_BYTES
    return result


def _collection_source_scan(root, sources, mapper):
    """Independent AST scan in the actual collector's interpreter and sys.path.

    The child loads only the controller probe; repository modules and collector
    plugins are never imported to manufacture L1 evidence.
    """
    if not sources.get('complete') or not sources.get('files'):
        return set()
    discovery = {'strategy': 'collected_test_sources', 'roots': list(sources['files']),
        'import_failure_only_files': sources.get('import_failure_only_files', []),
        'document_parsers': sources.get('document_parsers', {}),
        'document_optionflags': sources.get('document_optionflags', {}),
        'sphinx_blocks': sources.get('sphinx_blocks', {}),
        'document_skips': sources.get('document_skips', {}),
        'source_search_paths': _observed_source_search(root, mapper)}
    context = {'python': sys.executable, 'prefix': sys.prefix, 'cwd': str(Path.cwd()),
               'sys_path': [str(Path(p or '.').absolute()) for p in sys.path if isinstance(p, str)]}
    groups = []
    installed_sources = {}
    local = [name for name in sources['files'] if not name.startswith(DEPENDENCY_SOURCE_PREFIX)]
    if local:
        groups.append({'root': str(root), 'discovery': {**discovery, 'roots': local}})
    for namespace, snapshot in mapper.dependencies.items():
        selected = [name for name in sources['files'] if name.startswith(namespace)]
        if not selected:
            continue
        dependency = {'strategy': 'collected_test_sources',
            'roots': [name[len(namespace):] for name in selected],
            'import_failure_only_files': [name[len(namespace):] for name in sources.get('import_failure_only_files', [])
                                          if name.startswith(namespace)],
            'source_files': sorted(snapshot['records'])}
        for key in ('document_parsers', 'document_optionflags', 'document_skips', 'sphinx_blocks'):
            dependency[key] = {name[len(namespace):]: value for name, value in sources.get(key, {}).items()
                               if name.startswith(namespace)}
        groups.append({'root': snapshot['package_root'], 'namespace': namespace, 'discovery': dependency})
        base = snapshot['package_root']
        if base not in installed_sources:
            installed_sources[base] = sorted(records[0][1][0] for records in mapper.owners.values()
                                            if len(records) == 1 and str(records[0][0]) == base)
    with tempfile.TemporaryDirectory(prefix='rea-collected-imports-') as folder:
        request, response = Path(folder) / 'request.json', Path(folder) / 'response.json'
        request.write_text(_json_text({'groups': groups, 'discovery': discovery, 'context': context,
                                     'installed_sources': installed_sources}), encoding='utf-8')
        program = ('import importlib.util,json,pathlib,sys; '
            'spec=importlib.util.spec_from_file_location("rea_static_scan",sys.argv[1]); '
            'probe=importlib.util.module_from_spec(spec); spec.loader.exec_module(probe); '
            'request=json.loads(pathlib.Path(sys.argv[2]).read_text()); '
            'result=probe._scan_collected_source_groups(request); '
            'pathlib.Path(sys.argv[3]).write_text(json.dumps(result))')
        executed = command([sys.executable, '-I', '-c', program, str(Path(__file__).absolute()),
                            str(request), str(response)], timeout=120)
        if executed.get('returncode') != 0 or executed.get('timed_out') or not response.is_file():
            raise ValueError('Collection-derived static scan failed: ' + str(executed.get('stderr', ''))[-1000:])
        scan = json.loads(_bounded_text(response, 8_000_000))
    mapper.verify_closure(set(scan.get('scanned_sources', [])))
    for name in scan.get('scanned_sources', []):
        if name.startswith(DEPENDENCY_SOURCE_PREFIX):
            mapper.add(mapper.source_path(name), refresh=True)
            if mapper.bindings[str(mapper.source_path(name))]['sha256'] != scan['source_hashes'][name]:
                raise ValueError('Dependency changed between independent scan and content observation')
    sources['import_scans'] = [{'python': sys.executable, 'prefix': sys.prefix,
        'selection_sha256': _REPORT.get('selection_sha256'), 'files': list(sources['files']),
        'scan': scan}]
    return set(scan.get('scanned_sources', []))


def _rebind_collected_project_sources(mapper):
    """Re-read L2-selected bytes and RECORD in the current execution environment."""
    path = Path(__file__).with_name('installed-source-rechecks.json')
    if not path.is_file():
        return
    owner = (sys.executable, sys.prefix, _REPORT.get('selection_sha256'))
    for scope in json.loads(_bounded_text(path, 16_000_000)):
        if (scope['python'], scope['prefix'], scope['selection_sha256']) != owner:
            continue
        for raw in scope['paths']:
            target = Path(raw)
            if not target.is_absolute() or '..' in target.parts or mapper.site(target) is None:
                raise ValueError('Collection requested an installed source outside the execution site')
            # Already observed bindings are refreshed above and at session end.
            mapper.add(target)


def _finish_collection_sources(root, sources, mapper):
    sources['schema_version'] = 9
    try:
        if _IMPORT_OBSERVER is not None and _IMPORT_OBSERVER.source_mapper is mapper:
            _IMPORT_OBSERVER.capture_bindings()
        entry = Path(sys.argv[0]).absolute() if sys.argv else None
        if (entry is not None and entry.suffix == '.py' and _is_relative_to(entry, Path(root))
                and mapper.site(entry) is None):
            source = mapper.add(entry)
            if source not in sources['files']:
                sources['files'].append(source)
        for binding in list(mapper.bindings.values()):
            mapper.add(Path(binding['path']), refresh=True)
        # Successful guarded/dynamic imports may be absent from the required
        # AST closure. Their observed installed copies still need independent
        # scanning and, for generated modules, a pre-discovery content receipt.
        observed = {binding['source'] for binding in mapper.bindings.values()}
        # Empty guarded modules added by the import observer are source paths.
        sources['files'] = sorted({mapper.add(mapper.source_path(name)) for name in set(sources['files']) | observed})
        closure = set(sources['files'])
        if _collecting_tests() or mapper.dependencies:
            closure = _collection_source_scan(root, sources, mapper)
        elif mapper.bindings or mapper.generated:
            search = [Path(root) / p for p in _observed_source_search(root, mapper)] + [Path(root), Path(root) / 'src']
            closure = set()
            for path in scoped_sources(Path(root), [], sources['files'], search,
                    document_parsers=sources.get('document_parsers'),
                    document_optionflags=sources.get('document_optionflags'),
                    document_skips=sources.get('document_skips'), sphinx_blocks=sources.get('sphinx_blocks')):
                if path is None:
                    raise ValueError('Execution source closure exceeds static scan limits')
                closure.add(path.relative_to(root).as_posix())
            mapper.verify_closure(closure)
        if not _collecting_tests():
            _rebind_collected_project_sources(mapper)
        sources['generated_sources'] = [mapper.generated_receipt(closure)]
        sources['dependency_sources'] = mapper.dependency_receipts()
    except (OSError, ValueError, TypeError) as exc:
        sources['complete'] = False
        sources['unresolved_items'] = sources.get('unresolved_items', 0) + 1
        sources.setdefault('unresolved_details', []).append({'nodeid': '<source-binding>', 'reason': str(exc)[:1000]})
    sources['installed_bindings'] = list(mapper.bindings.values())[:MAX_FILES]
    sources['installed_bindings_truncated'] = len(mapper.bindings) > MAX_FILES
    sources['complete'] = sources['complete'] and not sources['installed_bindings_truncated']
    sources['kinds'] = test_source_counts(sources['files'])
    sources['scopes'] = [{'python': sys.executable, 'prefix': sys.prefix,
        'source_root': str(root), 'selection_sha256': _REPORT.get('selection_sha256'),
        'files': list(sources['files']),
        'document_skips': sources.get('document_skips', {}),
        'sphinx_blocks': sources.get('sphinx_blocks', {}),
        'installed_paths': sorted(b['path'] for b in mapper.bindings.values()
                                  if b['source'] in sources['files'])}]


def _observe_coverage_save(config, mapper):
    """Observe the installed pytest-cov controller's final combined save in L3."""
    policy = mapper.manifest.get('coverage_output')
    if not policy or _REPORT.get('mode') != 'run' or _collecting_tests():
        return
    actual = list(config.invocation_params.args)
    if actual[:4] == ['-p', '_repo_env_probe_plugin', '--color=no', '--tb=short']:
        actual = actual[4:]
    if (actual != policy['pytest_args'] or Path(config.invocation_params.dir) != mapper.root / policy['cwd']
            or getattr(config.option, 'no_cov', False)):
        return
    plugin = config.pluginmanager.getplugin('_cov')
    modules = [sys.modules.get(n) for n in ('pytest_cov.plugin', 'pytest_cov.engine', 'coverage.control')]
    if any(not getattr(m, '__file__', None) or not mapper.site(Path(m.__file__).resolve()) for m in modules):
        return
    plugins, engines, coverage = modules
    engine = getattr(plugin, 'cov_controller', None)
    combined = getattr(engine, 'combining_cov', None)
    if (type(plugin) is not getattr(plugins, 'CovPlugin', None)
            or type(engine) not in (getattr(engines, 'Central', None), getattr(engines, 'DistMaster', None))
            or type(combined) is not getattr(coverage, 'Coverage', None) or getattr(plugin, '_disabled', False)
            or getattr(combined.save, '__func__', None) is not coverage.Coverage.save
            or Path(combined.config.data_file) != mapper.root / policy['path']):
        return
    finish, save = engine.finish, combined.save
    runtestloop = plugins.CovPlugin.pytest_runtestloop
    for function, module in ((runtestloop, plugins), (getattr(finish, '__func__', None), engines),
                             (save.__func__, coverage)):
        if (not isinstance(function, types.FunctionType) or function.__globals__ is not vars(module)
                or Path(function.__code__.co_filename).resolve() != Path(module.__file__).resolve()):
            return
    path = policy['path']

    def combine_input():
        try:
            return _coverage_database(mapper.root, path)
        except FileNotFoundError:
            # pytest-cov erases the previous database at startup unless
            # --cov-append is active. Observe that state before tests execute.
            if engine.cov_append:
                raise
            return None

    try:
        initial = combine_input()
    except (ValueError, OSError):
        return
    if initial is not None and initial != policy['before']:
        return

    def observed_finish(*args, **kwargs):
        states = []

        def observed_save(*args, **kwargs):
            result = save(*args, **kwargs)
            try:
                if engine.cov is combined and Path(combined.get_data().data_filename()) == mapper.root / path:
                    states.append(_coverage_database(mapper.root, path))
            except (OSError, ValueError, TypeError, AttributeError):
                pass
            return result

        # Publish evidence only after the library save AND the plugin's finish
        # return normally. Never consume an exception from the test command.
        if (sys._getframe(1).f_code is not runtestloop.__code__
                or combined.save != save):
            return finish(*args, **kwargs)
        # combine() may load an existing database. A test-written input
        # cannot acquire library provenance merely by being saved again.
        try:
            original_input = combine_input() == initial
        except (OSError, ValueError):
            original_input = False
        if not original_input:
            return finish(*args, **kwargs)
        combined.save = observed_save
        try:
            result = finish(*args, **kwargs)
        finally:
            del combined.save
        if len(states) == 1:
            _REPORT['coverage_save'] = {'writer': 'pytest-cov', 'operation': 'coverage.Coverage.save',
                'path': path, 'policy_sha256': _ci_digest(policy), 'after': states[0]}
        return result

    engine.finish = observed_finish
    config.add_cleanup(lambda: delattr(engine, 'finish'))


def _recheck_installed_sources():
    """Execution must not leave modified installed copies behind as valid evidence."""
    sources = _REPORT.get('test_sources', {})
    bindings = sources.get('installed_bindings', [])
    generated = sources.get('generated_sources', [])
    dependencies = sources.get('dependency_sources', [])
    if not bindings and not generated and not dependencies:
        return
    try:
        root = sources['scopes'][0]['source_root']
        save = _REPORT.get('coverage_save')
        original = (_InstalledSourceMap(root).manifest if save or any(
            r.get('native_preparation') is not None for r in generated) else {})
        policy = original.get('coverage_output')
        for receipt in generated:
            if (save and policy and _REPORT.get('mode') == 'run' and save['policy_sha256'] == _ci_digest(policy)
                    and save['path'] == policy['path'] and _coverage_database(Path(root), policy['path']) == save['after']
                    and save['after']['mode'] == policy['before']['mode']):
                receipt['coverage_save'] = save
            if receipt.get('native_preparation') is not None:
                expected = ci_artifact_manifest(original, native_preparation_contract(original), receipt['native_preparation'])
                configurations = receipt.get('temporary_configurations', [])
                _verify_tox_configurations(Path(root), original, configurations)
                expected = _tox_configuration_manifest(expected, configurations)
                post = verify_tree(Path(root), expected)
                # Added test outputs do not change the identities of preparation
                # inputs/outputs. Keep additions in raw integrity validation;
                # this receipt proves only the protected preparation scope.
                additions_only = _REPORT.get('mode') == 'run' and _only_runtime_additions(post)
                coverage_only = (receipt.get('coverage_save') and not post.get('error')
                                 and post['changed'] == [save['path']] and post['added'] == [])
                if not post['ok'] and not additions_only and not coverage_only:
                    raise ValueError('Native preparation outputs changed during test discovery or execution')
                receipt['post_session_tree'] = {'protected_sources_unchanged': not bool(coverage_only),
                    **({'verified_coverage_output': save['path']} if coverage_only else {}),
                    'additional_paths': list(post.get('added', [])), 'acceptance_waived': False}
            for name, state in receipt['files'].items():
                if _generated_source_state(Path(root), name) != state:
                    raise ValueError('Generated source changed during test execution: ' + name)
        mapper = _InstalledSourceMap(root, capture_generated=True)
        for binding in bindings:
            path = binding['path']
            mapper.add(Path(path), dependency=binding.get('kind') == 'dependency')
            if mapper.bindings[path] != binding:
                raise ValueError('Installed source identity changed during test execution')
        for receipt in generated:
            receipt['verified_after_session'] = True
        observed = {r['namespace']: r for r in mapper.dependency_receipts()}
        for receipt in dependencies:
            current = observed.get(receipt['namespace'])
            if current != {**receipt, 'verified_after_session': False}:
                raise ValueError('Dependency source snapshot changed during test discovery or execution')
            receipt['verified_after_session'] = True
    except (OSError, ValueError, TypeError, KeyError, IndexError) as exc:
        sources['complete'] = False
        sources['unresolved_items'] = sources.get('unresolved_items', 0) + 1
        sources.setdefault('unresolved_details', []).append(
            {'nodeid': '<execution-source-binding>', 'reason': str(exc)[:1000]})


def _project_item_source(item, root, directory):
    """Observe a directory-backed item's actual Python entry point, without running it.

    A project check has a directory as its pytest path. That is an observed
    scope, not a missing source file. Local implementations join L1's import
    closure; installed implementations remain explicitly owned by the runner.
    Missing, generated or foreign entry points never qualify by node ID alone.
    """
    method = getattr(item, 'runtest', None)
    function = getattr(method, '__func__', method)
    code = getattr(function, '__code__', None)
    module = sys.modules.get(getattr(function, '__module__', ''))
    if not isinstance(code, types.CodeType) or module is None:
        raise ValueError('Project item has no observable Python runtest implementation')
    path = Path(code.co_filename).absolute()
    origin = getattr(module, '__file__', None)
    if (not origin or Path(origin).absolute() != path or not path.is_file()
            or path.suffix != '.py' or getattr(function, '__globals__', None) is not vars(module)):
        raise ValueError('Project item implementation is not bound to a loaded source module')
    size = path.stat().st_size
    if size > MAX_FILE_BYTES:
        raise ValueError('Project item implementation exceeds source limit')
    # A tox environment may itself live under the repository. Resolve runner
    # ownership first so its site-packages never become repository scan roots.
    import site
    prefixes = [Path(sys.prefix).absolute(), Path(sys.base_prefix).absolute()]
    owner = next(((base, packages) for base in prefixes
        for packages in map(lambda name: Path(name).absolute(), site.getsitepackages([str(base)]))
        if packages != base and _is_relative_to(packages, base)
        and _is_relative_to(path, packages) and not _is_relative_to(root, packages)), None)
    implementation = {'module': module.__name__, 'qualname': function.__qualname__,
                      'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}
    if owner is not None:
        implementation.update(scope='environment', path=str(path), prefix=str(owner[0]),
                              package_root=str(owner[1]),
                              python=sys.executable)
    else:
        relative = path.relative_to(root)
        if '..' in relative.parts or any((root / Path(*relative.parts[:i])).is_symlink()
                                         for i in range(len(relative.parts) + 1)):
            raise ValueError('Project item implementation leaves immutable repository source')
        implementation.update(scope='repository', path=relative.as_posix())
    return {'nodeid': item.nodeid, 'directory': directory.relative_to(root).as_posix(),
            'implementation': implementation}


def _observe_document_skips(item, path, observations, *, source=None):
    """Read effective SKIP from the actual runner, including plugin decisions.

    Multiple items may share a document. An active copy of an example wins;
    an unobservable collector prevents using skip exemptions for that file.
    Only hashes and original line numbers cross into the independent scanner.
    """
    state = observations.setdefault(source if source is not None else path,
                                    {'examples': {}, 'unsupported': False})
    test, runner = getattr(item, 'dtest', None), getattr(item, 'runner', None)
    if not isinstance(test, doctest.DocTest) or not isinstance(runner, doctest.DocTestRunner):
        state['unsupported'] = True
        return
    if (not test.filename or Path(test.filename).absolute() != path
            or type(test.lineno) is not int or test.lineno < 0
            or type(runner.optionflags) is not int or len(test.examples) > MAX_IMPORT_RECORDS):
        raise ValueError('Doctest skip observation has no bounded source identity')
    data = path.read_bytes() if path.stat().st_size <= MAX_FILE_BYTES else None
    if data is None:
        raise ValueError('Doctest skip source exceeds scan limit')
    digest = hashlib.sha256(data).hexdigest()
    if state.get('sha256', digest) != digest:
        raise ValueError('Doctest source changed between collected items')
    state['sha256'] = digest
    for example in test.examples:
        if (not isinstance(example, doctest.Example) or type(example.lineno) is not int
                or example.lineno < 0 or not isinstance(example.source, str)):
            raise ValueError('Doctest example has no original source position')
        key = (test.lineno + example.lineno + 1, hashlib.sha256(example.source.encode('utf-8')).hexdigest())
        skip = example.options.get(doctest.SKIP, bool(runner.optionflags & doctest.SKIP))
        if type(skip) is not bool:
            raise ValueError('Doctest SKIP option is not boolean')
        state['examples'][key] = state['examples'].get(key, True) and skip
    if sum(len(value['examples']) for value in observations.values()) > MAX_IMPORT_RECORDS:
        raise ValueError('Doctest example observation limit exceeded')


def pytest_collection_finish(session):
    if os.environ.get('REPO_ENV_CRASH_RESUME_SCOPE') and _REPORT.get('observation_error'):
        # Pytest can invoke this hook while unwinding a rejected collection.
        return
    if _IMPORT_OBSERVER is not None:
        _IMPORT_OBSERVER.capture_bindings()
    _REPORT['collected'] = max(_REPORT['collected'], len(session.items))
    if 'selection_sha256' not in _REPORT:
        _selection([item.nodeid for item in session.items])
    if _collecting_tests() or os.environ.get('REPO_ENV_PROBE_MODE') == 'run':
        # Item paths are authoritative even for custom collectors, rootdir
        # overrides, nested cwd and parametrized IDs containing separators.
        root = Path(os.environ.get('REPO_ENV_SOURCE_ROOT') or
                    getattr(session.config, 'rootpath', session.config.rootdir)).absolute()
        mapper = _IMPORT_OBSERVER.source_mapper if _IMPORT_OBSERVER is not None else _InstalledSourceMap(root)
        if mapper.manifest.get('coverage_output'):
            _observe_coverage_save(session.config, mapper)
        selected = vars(session.config).pop('_repo_env_full_selection', session.items)
        _write_parameter_identities(selected, root)
        files, unresolved = set(), 0
        project_items, unresolved_details = [], []
        document_parsers = {}
        document_optionflags = {}
        document_observations = {}
        for item in selected:
            try:
                observed = getattr(item, 'path', None) or getattr(item, 'fspath', None)
                if observed is None:
                    raise ValueError('Missing test source')
                path = Path(str(observed)).absolute()
                relative = (Path(mapper.add(path, dependency=True)) if path.is_file() else path.relative_to(root))
                if ('..' in relative.parts or
                        any((root / Path(*relative.parts[:i])).is_symlink()
                            for i in range(len(relative.parts) + 1))):
                    raise ValueError('Unverified test source')
                if path.is_dir():
                    project = _project_item_source(item, root, path)
                    project_items.append(project)
                    implementation = project['implementation']
                    if implementation['scope'] == 'repository':
                        files.add(implementation['path'])
                    # Project-level hooks may be defined in ancestor conftests,
                    # even when no ordinary test module was collected.
                    for parent in (path, *path.parents):
                        if not _is_relative_to(parent, root):
                            break
                        conftest = parent / 'conftest.py'
                        if conftest.is_symlink():
                            raise ValueError('Project conftest traverses a symlink')
                        if conftest.is_file():
                            files.add(conftest.relative_to(root).as_posix())
                    continue
                if not path.is_file():
                    raise ValueError('Test source is not a file or directory')
                files.add(relative.as_posix())
                # A repository-defined subclass may inherit every test method
                # from a dependency. The collector path alone misses that code.
                implementation = inspect.unwrap(getattr(item, 'obj', None))
                implementation = getattr(implementation, '__func__', implementation)
                if isinstance(implementation, types.FunctionType):
                    implementation_path = Path(implementation.__code__.co_filename).absolute()
                    files.add(mapper.add(implementation_path, dependency=True))
                if test_source_kind(path) == 'document':
                    from _pytest.doctest import DoctestItem, DoctestTextfile
                    parser = ('doctest' if type(item) is DoctestItem and
                              type(item.parent) is DoctestTextfile else 'examples')
                    document_parsers.setdefault(relative.as_posix(), set()).add(parser)
                    # Observe the active registry after collection plugins ran.
                    # Names alone never authorize skips. Effective runner skips
                    # are separately bound to source bytes and this session.
                    flags = sorted(doctest.OPTIONFLAGS_BY_NAME)
                    if (len(flags) > 128 or any(not re.fullmatch(r'[A-Za-z_]\w{0,63}', n) for n in flags)):
                        raise ValueError('Doctest option registry exceeds observation contract')
                    document_optionflags[relative.as_posix()] = flags
                    _observe_document_skips(item, path, document_observations, source=relative.as_posix())
            except (OSError, ValueError) as exc:
                unresolved += 1
                if len(unresolved_details) < 100:
                    unresolved_details.append({'nodeid': str(item.nodeid)[:2000],
                        'path': str(getattr(item, 'path', None) or getattr(item, 'fspath', None))[:2000],
                        'reason': str(exc)[:1000]})
        # Path observation is independent of whether L1 supports its syntax.
        # Unknown formats remain visible and are rejected by static discovery.
        document_skips = {}
        for source, state in document_observations.items():
            examples = [{'line': line, 'source_sha256': digest}
                        for (line, digest), skip in sorted(state['examples'].items()) if skip]
            if examples and not state['unsupported']:
                document_skips[source] = {
                    'schema_version': 1, 'sha256': state['sha256'], 'examples': examples}
        _REPORT['test_sources'] = {'schema_version': 5, 'files': sorted(files)[:MAX_FILES],
            'project_items': project_items[:MAX_FILES],
            'project_items_truncated': len(project_items) > MAX_FILES,
            'unresolved_details': unresolved_details,
            'unresolved_details_truncated': unresolved > len(unresolved_details),
            'document_parsers': {name: sorted(document_parsers[name])
                                 for name in sorted(document_parsers)[:MAX_FILES]},
            'document_optionflags': {name: document_optionflags[name]
                                     for name in sorted(document_optionflags)[:MAX_FILES]},
            'document_skips': document_skips,
            'kinds': test_source_counts(files),
            'complete': not unresolved and len(files) <= MAX_FILES and len(project_items) <= MAX_FILES
                and len(selected) == _REPORT['collected'],
            'unresolved_items': unresolved, 'collected': len(selected)}
        _include_import_failure_sources(_REPORT['test_sources'])
        _finish_collection_sources(root, _REPORT['test_sources'], mapper)
    _flush_report(force=True)


def pytest_deselected(items):
    _REPORT['deselected'] += len(items)


def pytest_collectreport(report):
    identity = (report.nodeid, report.outcome, str(report.longrepr))
    if identity in _COLLECTION_REPORTS:
        return
    _COLLECTION_REPORTS.add(identity)
    if report.failed:
        _REPORT['errors'] += 1
        _REPORT['collection_errors'] += 1
        _failure(report, 'collect')
    elif report.skipped:
        _REPORT['skipped'] += 1
        _REPORT['collection_skipped'] += 1
        _skip(report, 'collect')
    _flush_report()


def pytest_runtest_logreport(report):
    if _REPORT.get('session_role') == 'auxiliary_collection':
        return
    case = _CASE_REPORTS.get(report.nodeid)
    if case is None:
        case = _CASE_REPORTS[report.nodeid] = _new_test_report()
    attempt = getattr(report, 'rerun', None)
    if (attempt is not None and case.get('_attempt') not in (None, attempt)
            or case.get('_rerun_pending') and report.when == 'setup'):
        _reset_pytest_case(case)
    case['_attempt'] = attempt
    identity = (report.when, report.outcome, str(report.longrepr),
                str(getattr(report, 'wasxfail', '')), str(getattr(report, 'context', '')))
    seen = case.setdefault('_seen', set())
    if identity in seen:
        return
    seen.add(identity)
    if report.outcome == 'rerun':
        case['_rerun_pending'] = True
        return
    if case.get('_finished'):
        _observation_error(_REPORT, 'Conflicting reports after pytest item completion: ' + str(report.nodeid))
        return
    key = None
    crash = bool(getattr(report, 'repo_env_worker_crash', False))
    if report.failed:
        key = 'failed' if report.when == 'call' or crash else 'errors'
        failure = _failure(report, 'crash' if crash else report.when)
        if failure:
            failure = copy.deepcopy(failure)
            failure['occurrences'] = 1
            case['failures'].append(failure)
        else:
            case['failures_truncated'] = True
    elif report.skipped:
        key = 'xfailed' if hasattr(report, 'wasxfail') else 'skipped'
        skipped = _skip(report, report.when)
        if skipped:
            skipped = copy.deepcopy(skipped)
            skipped.update(occurrences=1, examples=[{'nodeid': report.nodeid}])
            skipped.pop('examples_truncated', None)
            case['skip_reasons'].append(skipped)
        else:
            case['skip_reasons_truncated'] = True
    elif (report.when == 'call' or crash) and report.passed:
        key = 'xpassed' if hasattr(report, 'wasxfail') else 'passed'
    if key:
        case.setdefault('_signals', set()).add(key)
        # Subtest reports carry their context; their failures contribute to the
        # parent, while a skipped subtest does not make a passing parent skipped.
        if not hasattr(report, 'context'):
            case['_primary_outcome'] = key
        _update_pytest_case(case)
    if crash:
        # xdist synthesizes logreport for a lost worker, but cannot emit that
        # worker's logfinish. Commit its terminal result exactly once so the
        # continuation ledger and final diagnostics cannot erase the crash.
        pytest_runtest_logfinish(report.nodeid, report.location)
    if report.failed or report.skipped or report.when == 'call':
        _flush_report(force=True)


def pytest_internalerror(excrepr, excinfo):
    """Archive runner failures without suppressing pytest or inventing test outcomes."""
    if _PYTEST_CONFIG is None:
        return
    _REPORT.update(pytest_internal_error=True, report_complete=False)
    try:
        if excinfo.type.__name__ == 'PluginValidationError' and excinfo.type.__module__.split('.')[0] == 'pluggy':
            plugin = getattr(excinfo.value, 'plugin', None)
            if plugin is not None and (plugin is sys.modules[__name__] or type(plugin).__module__ == __name__):
                _observation_error(_REPORT, 'pytest rejected the controller observation plugin: ' + str(excinfo.value))
        # Use the original exception object, not pytest's decorated console
        # tail. Existing archival binds this to the actual child interpreter.
        trace = ''.join(traceback.format_exception(excinfo.type, excinfo.value, excinfo.tb))
        failure = _record_failure('<pytest-internal>', 'internal', 'error', trace,
                                  exception_tree=_exception_evidence(excinfo.value, excinfo.tb))
        if failure is not None:
            failure['origin'] = 'pytest_internalerror'
    except Exception as exc:
        _REPORT['internal_error_observation_error'] = type(exc).__name__
    finally:
        try:
            _flush_report(force=True)
        except Exception:
            pass  # Observation cannot replace or suppress the original error.


pytest_internalerror.pytest_impl = {'tryfirst': True}


def _xdist_session_sources(directory, controller):
    """Workers collect the whole selection independently and recheck their own installed files."""
    expected = set(controller['inactive_workers'])
    common = None
    for path in directory.glob('worker-*.json'):
        worker = _read_test_report(path) or {}
        worker_id = worker.get('worker_id')
        sources = worker.get('test_sources') or {}
        if (worker_id not in expected or worker.get('report_complete') is not True
                or sources.get('complete') is not True or sources.get('collected') != controller['collected']
                or any(worker.get(k) != controller.get(k) for k in
                       ('collected', 'selection_sha256', 'resume_key', 'python_executable', 'python_prefix', 'native_session'))):
            raise ValueError('Incomplete or mismatched source observation from xdist worker ' + str(worker_id))
        expected.remove(worker_id)
        if 'pytest_root_log_isolation' in controller and 'pytest_root_log_isolation' in worker:
            receipt = controller['pytest_root_log_isolation']
            worker_log = worker['pytest_root_log_isolation']
            receipt['restored'] += worker_log['restored']
            receipt['examples'].extend(worker_log['examples'][:8 - len(receipt['examples'])])
            if worker_log.get('fixture_isolated_calls'):
                receipt['fixture_isolated_calls'] = (receipt.get('fixture_isolated_calls', 0)
                                                   + worker_log['fixture_isolated_calls'])
        # RECORD traversal order is local to the worker. Compare the receipts themselves.
        for field in ('installed_bindings', 'dependency_sources'):
            if field in sources:
                sources[field] = sorted(sources[field], key=lambda value: json.dumps(value, sort_keys=True))
        if common is None:
            common = sources
        elif common != sources:
            raise ValueError('Source observations differ between xdist workers')
    if expected or common is None:
        raise ValueError('Missing final source observations from xdist workers')
    return common


def pytest_sessionfinish(session, exitstatus):
    if _XDIST_CONTROLLER and _REPORT.get('inactive_workers'):
        try:
            directory = Path(os.environ['REPO_ENV_PROBE_REPORT']).parent
            _REPORT['test_sources'] = _xdist_session_sources(directory, _REPORT)
        except (KeyError, OSError, ValueError, TypeError) as exc:
            _REPORT['test_sources'] = {'complete': False, 'collected': _REPORT['collected'],
                'unresolved_items': 1, 'unresolved_details': [{'nodeid': '<xdist>', 'reason': str(exc)}]}
    else:
        _recheck_installed_sources()
    if (int(exitstatus) == 5 and _RESUMED_NODEIDS and _REPORT['collected'] > 0
            and len(_RESUMED_NODEIDS) == _REPORT['collected']):
        # No new items in this already-accounted session. Let a native wrapper
        # reach its next command; the parent retains every original failure.
        session.exitstatus = exitstatus = 0
    _finalize_pytest_diagnostics()
    _REPORT['report_complete'] = not bool(_REPORT.get('infrastructure_error') or _REPORT.get('pytest_internal_error'))
    _REPORT['active_test'] = None
    _REPORT['pytest_exitstatus'] = int(exitstatus)
    # Worker files are separate and must clear their active deadline on exit.
    _flush_report(force=True)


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


def python_module_argv(argv):
    """Classification-only module argv; callers execute the original prefix."""
    parsed = python_invocation(argv)
    return [parsed['target'], *parsed['args']] if parsed and parsed['kind'] == 'module' else None


def _django_command(tokens):
    """Return the management subcommand position for conventional Django CLIs."""
    if not tokens:
        return None
    executable = Path(tokens[0]).name
    if executable in {'manage.py', 'django-admin', 'django-admin.py'}:
        return 1
    parsed = python_invocation(tokens)
    if parsed:
        if parsed['kind'] == 'script' and Path(parsed['target']).name == 'manage.py':
            return parsed['end']
        if parsed['kind'] == 'module' and parsed['target'] in {'manage', 'django'}:
            return parsed['end']
    return None


def _django_recipe(source):
    # Only literal, success-chained Django checks and coverage commands. A
    # general shell program still has no independent collection adapter.
    lexer = shlex.shlex(source, posix=True, punctuation_chars=';&|<>()')
    lexer.whitespace_split = True
    try:
        tokens = list(lexer)
    except ValueError:
        return None
    commands, current = [], []
    for token in tokens:
        if token == '&&':
            if not current:
                return None
            commands.append(current)
            current = []
        elif token and all(c in ';&|<>()' for c in token):
            return None
        else:
            current.append(token)
    if not current or not commands:
        return None
    commands.append(current)
    selected = []
    for index, argv in enumerate(commands):
        invocation = parse_test_invocation(_shell_join(argv))
        if invocation and invocation.get('django'):
            selected.append((index, invocation))
            continue
        position = _django_command(argv)
        args = argv[position:] if position is not None else []
        if args[:1] == ['check'] or (args[:1] == ['makemigrations'] and '--dry-run' in args and '--check' in args):
            continue
        module = python_module_argv(argv)
        coverage = module[1:] if module and module[0] == 'coverage' else argv[1:] if Path(argv[0]).name == 'coverage' else []
        if coverage[:1] in (['report'], ['html']):
            continue
        return None
    if len(selected) != 1:
        return None
    index, invocation = selected[0]
    # Collection runs the same checks and Django entry point, but coverage
    # postprocessing requires tests to have actually executed.
    return {**invocation, 'commands': commands, 'test_index': index}


def runner_mode(argv):
    """Distinguish test execution from runner inspection and environment setup."""
    argv = list(argv)
    for _ in range(16):
        while argv and (argv[0] in {'env', '/usr/bin/env', 'sudo', '-n'} or
                        re.fullmatch(r'[A-Za-z_]\w*=.*', argv[0])):
            argv.pop(0)
        if not argv:
            return None
        parsed = python_invocation(argv)
        if parsed and parsed['kind'] == 'inspect':
            return 'inspect'
        module = python_module_argv(argv)
        if module is not None:
            argv = module
        wrapped = _manager_run_arguments(argv)
        if wrapped is None:
            break
        argv = wrapped
    else:
        return None
    if not argv:
        return None
    executable, args = Path(argv[0]).name, argv[1:]
    if executable in {'tox', 'nox'}:
        # Inspect only runner options. Values and arguments after `--` belong
        # to the selected environment/session and may themselves look like
        # query flags. Recognize bundles only of known value-free options.
        values = ({'-c', '--conf', '-e', '--env', '--envlist', '--workdir', '--root',
                   '--runner', '--colored', '--stderr-color', '--exit-and-dump-after',
                   '-x', '--override', '--pdm', '--result-json'}
                  if executable == 'tox' else
                  {'-s', '--sessions', '-p', '--python', '-t', '--tags', '-k', '--keywords',
                   '-f', '--noxfile', '--envdir', '--default-venv-backend', '--force-venv-backend'})
        optional_values = {'-p', '--parallel', '--no-provision'} if executable == 'tox' else set()
        flags = {'--verbose', '--quiet', '--recreate', '--no-recreate-provision',
                 '--notest', '--install-only', '--parallel-live', '--parallel-no-spinner', '-r'}
        options, index, subcommand, command_possible = [], 0, None, True
        while index < len(args):
            word = args[index]
            if word == '--':
                break
            key = word.split('=', 1)[0]
            if key in values:
                index += 1 if '=' in word else 2
                continue
            if key in optional_values:
                index += 1
                if '=' not in word and index < len(args) and not args[index].startswith('-'):
                    index += 1
                continue
            if word.startswith('-') and not word.startswith('--') and word[:2] in values and len(word) > 2:
                index += 1  # An attached short-option operand, e.g. -eall.
                continue
            if re.fullmatch(r'-[vqlah]+', word):
                options.extend('-' + flag for flag in word[1:])
            else:
                options.append(word)
                if not word.startswith('-') and command_possible:
                    subcommand = word
                    command_possible = False
                elif word not in flags:
                    # An unknown option may take an operand named `list` or
                    # `config`. It cannot establish a query subcommand.
                    command_possible = False
            index += 1
        args = options
    if executable in {'make', 'gmake', 'just'}:
        target = r'(?:(?:unit|basic)[-_:])?(?:test|tests|doctest|doctests|check|checks|verify|verification|ci)(?:[-_:].*)?'
        if executable == 'just':
            # After a recipe name the rest are recipe arguments (e.g. pytest
            # -n), not just's own dry-run or selection options.
            arguments = iter(args)
            for arg in arguments:
                if arg in {'-n', '--dry-run', '-l', '--list', '--summary', '--show', '--dump', '-h', '--help', '--version'}:
                    return 'inspect'
                if arg in {'-f', '--justfile', '-d', '--working-directory', '--shell', '--shell-arg', '--color', '--set'}:
                    next(arguments, None)
                    if arg == '--set':
                        next(arguments, None)
                elif arg == '--':
                    return 'test' if re.fullmatch(target, next(arguments, ''), re.I) else None
                elif not arg.startswith('-') and '=' not in arg:
                    return 'test' if re.fullmatch(target, arg, re.I) else None
            return None
        if any(arg in {'-n', '--dry-run', '--just-print', '-q', '--question', '--list', '--summary', '--help'} for arg in args):
            return 'inspect'
        return 'test' if any(re.fullmatch(target, arg, re.I) for arg in args if not arg.startswith('-')) else None
    if executable in {'lit', 'llvm-lit', 'lit.py'}:
        return ('inspect' if any(arg in {'--show-suites', '--show-tests', '--show-used-features',
                                         '--no-execute', '--help', '-h', '--version'} for arg in args)
                else 'test')
    if executable in {'sphinx-build', 'sphinx'}:
        if any(arg in {'-h', '--help', '--version'} for arg in args):
            return 'inspect'
        builder = 'html'
        for index, arg in enumerate(args):
            if arg in {'-b', '-M'} and index + 1 < len(args):
                builder = args[index + 1]
            elif arg.startswith(('-b', '-M')) and len(arg) > 2:
                builder = arg[2:]
        return 'test' if builder == 'doctest' else None
    if executable not in {'tox', 'nox', 'pytest', 'py.test', 'unittest', 'unittest-parallel', 'unittest_parallel', 'testflo', 'nose2'}:
        return None
    if any(arg in {'-h', '--help', '--version'} for arg in args):
        return 'inspect'
    if executable == 'testflo' and any(arg in {'--dryrun', '--dry-run', '--dry'} for arg in args):
        return 'inspect'
    if executable == 'nose2' and '--collect-only' in args:
        return 'inspect'
    if executable in {'tox', 'nox'}:
        if any(arg in {'-l', '-a', '--list', '--list-sessions', '--listenvs', '--listenvs-all', '--showconfig'} for arg in args):
            return 'inspect'
        if executable == 'tox' and subcommand in {'list', 'l', 'config', 'c', 'quickstart', 'q', 'depends', 'de', 'schema', 'man'}:
            return 'inspect'
        if '--notest' in args or '--install-only' in args or (executable == 'tox' and subcommand in {'devenv', 'd'}):
            return 'prepare'
    if executable in {'pytest', 'py.test'} and any(arg in {'--collect-only', '--co'} for arg in args):
        return 'inspect'
    return 'test'


def _manager_run_arguments(argv):
    """Locate a manager's command without dropping its execution prefix.

    This is recognition only: callers retain the original command, options and
    environment. Unknown option arities remain unknown, rather than guessing
    that an option operand is an executable.
    """
    argv = python_module_argv(argv) or argv
    if not argv or PurePosixPath(argv[0]).name not in {
            'poetry', 'pdm', 'uv', 'pipenv', 'hatch', 'conda', 'micromamba', 'pixi'}:
        return None
    try:
        index = argv.index('run') + 1
    except ValueError:
        return None
    values = {'--group', '-G', '--only-group', '--no-group', '--extra', '--no-extra',
              '--package', '--python', '-p', '--with', '--with-editable', '--with-requirements',
              '--directory', '--project', '--index', '--index-url', '--extra-index-url',
              '--name', '-n', '--prefix', '--environment', '-e', '--manifest-path', '--cwd',
              '--platform', '--channel', '-c', '--env-file'}
    flags = {'--all-groups', '--all-extras', '--no-default-groups', '--no-dev', '--dev',
             '--locked', '--frozen', '--no-sync', '--isolated', '--active', '--no-project',
             '--no-editable', '--no-managed-python', '--managed-python', '--no-python-downloads',
             '--offline', '--no-capture-output', '--live-stream', '--no-banner', '--no-install',
             '--clean-env', '--no-deps', '--quiet', '-q', '--verbose', '-v'}
    while index < len(argv):
        word = argv[index]
        if word == '--':
            return argv[index + 1:]
        if not word.startswith('-'):
            return argv[index:]
        key, equals, _ = word.partition('=')
        if key in values:
            index += 1 if equals else 2
        elif word in flags:
            index += 1
        else:
            return None
    return []


def _literal_test_command(source):
    """Share conservative shell/wrapper parsing between L1 and native runners."""
    if not source or any(char in source for char in '\n\r$`'):
        return None
    try:
        lexer = shlex.shlex(source, posix=True, punctuation_chars=';&|<>()')
        lexer.whitespace_split = True
        tokens = list(lexer)
    except ValueError:
        return None
    if not tokens:
        return None
    if any(token and all(c in ';&|<>()' for c in token) for token in tokens):
        return None
    assignments = {}
    if tokens[0] in ('env', '/usr/bin/env'):
        tokens.pop(0)
    while tokens and re.fullmatch(r'[A-Za-z_]\w*=.*', tokens[0]):
        key, value = tokens.pop(0).split('=', 1)
        assignments[key] = value
    # Recognition never removes the selected manager/environment from execution.
    start = 0
    module = python_module_argv(tokens)
    if tokens and (module[0] if module else Path(tokens[0]).name) in {'poetry', 'pdm', 'pipenv', 'uv', 'hatch', 'conda', 'micromamba', 'pixi'}:
        tail = _manager_run_arguments(tokens)
        if not tail:
            return None
        start = len(tokens) - len(tail)
    return (tokens, assignments, start) if tokens[start:] else None


def _coverage_run_options(tokens, start):
    """Locate coverage's target, including a valid omitted configured target."""
    tail = tokens[start:]
    if not tail:
        return None
    coverage_start = start
    parsed = python_invocation(tail)
    if parsed and parsed['kind'] == 'module' and parsed['target'] == 'coverage':
        coverage_start += parsed['end']
    elif Path(tail[0]).name == 'coverage':
        coverage_start += 1
    if coverage_start != start:
        if tokens[coverage_start:coverage_start + 1] != ['run']:
            return None
        index = coverage_start + 1
        rcfile = None
        while index < len(tokens) and tokens[index].startswith('-') and tokens[index] not in {'-m', '--module'}:
            option = tokens[index]
            if option == '--':
                index += 1
                break
            elif option in {'--source', '--include', '--omit', '--rcfile', '--data-file', '--context', '--concurrency'}:
                if index + 1 >= len(tokens):
                    return None
                if option == '--rcfile':
                    rcfile = tokens[index + 1]
                index += 2
            elif option in {'--branch', '--parallel-mode', '--append', '-a', '-p', '-b'} or option.startswith(('--source=', '--include=', '--omit=', '--rcfile=', '--data-file=', '--context=', '--concurrency=')):
                if option.startswith('--rcfile='):
                    rcfile = option.split('=', 1)[1]
                index += 1
            else:
                return None
        return {'target_index': index, 'rcfile': rcfile}
    return None


def _coverage_target(tokens, start):
    """Return an explicit Python target; configured targets need source evidence."""
    tail = tokens[start:]
    if not tail:
        return None
    if Path(tail[0]).name == 'coverage' or (python_module_argv(tail) or [])[:1] == ['coverage']:
        options = _coverage_run_options(tokens, start)
        if options is None or options['target_index'] >= len(tokens):
            return None
        index = options['target_index']
        args = tokens[index:]
        if args[:1] == ['--module']:
            args = ['-m', *args[1:]]
        return ['python', *args], index
    return tail, None


def script_workflow_command(spec):
    return _shell_join(['/usr/local/bin/python', '/opt/env-agent/probe.py',
                        'script-workflow', '--spec', json.dumps(spec, sort_keys=True, separators=(',', ':'))])


def script_workflow_spec(source):
    """Parse a controller-compiled contract; runtime also requires its manifest binding."""
    try:
        argv = shlex.split(source)
    except ValueError:
        return None
    if argv[:4] != ['/usr/local/bin/python', '/opt/env-agent/probe.py', 'script-workflow', '--spec']:
        return None
    if len(argv) != 5 or len(source) > 16000:
        raise ValueError('Invalid script workflow command')
    spec = json.loads(argv[4])
    if (not isinstance(spec, dict) or spec.get('schema_version') != 1
            or spec.get('protocol') != 'ci_script_workflow'
            or not isinstance(spec.get('sources'), dict) or not spec['sources']
            or not isinstance(spec.get('stages'), list) or not spec['stages']
            or source != script_workflow_command(spec)):
        raise ValueError('Invalid script workflow specification')
    def relative(value):
        return (isinstance(value, str) and bool(value) and not PurePosixPath(value).is_absolute()
                and '..' not in PurePosixPath(value).parts and str(PurePosixPath(value)) == value)
    def environment(value):
        return isinstance(value, dict) and all(isinstance(k, str) and re.fullmatch(r'[A-Za-z_]\w*', k)
            and not k.startswith('REPO_ENV_') and k not in {'BASH_ENV', 'ENV'}
            and isinstance(v, str) and '\0' not in v and '${{' not in v for k, v in value.items())
    if spec.get('file') not in spec['sources'] or any(not relative(path)
            or not re.fullmatch(r'[a-f0-9]{64}', str(digest)) for path, digest in spec['sources'].items()):
        raise ValueError('Invalid script workflow source binding')
    identities = []
    for stage in spec['stages']:
        if (not isinstance(stage, dict) or not re.fullmatch(r'step-[1-9]\d*', str(stage.get('id')))
                or not relative(stage.get('cwd')) or not environment(stage.get('env'))
                or stage.get('shell') not in {'sh', 'bash'}
                or not isinstance(stage.get('command'), str) or not stage['command'].strip()
                or not isinstance(stage.get('scripts'), list) or len(stage['scripts']) > 128):
            raise ValueError('Invalid script workflow stage')
        identities.append(stage['id'])
        for scan in stage['scripts']:
            if (scan.get('path') not in spec['sources'] or not relative(scan.get('cwd'))
                    or not environment(scan.get('env')) or not isinstance(scan.get('python'), list)
                    or not scan['python'] or not all(isinstance(v, str) for v in scan['python'])
                    or not python_invocation(scan['python'] + ['source.py'])):
                raise ValueError('Invalid script interpreter/source binding')
    if len(identities) != len(set(identities)) or not any(s['scripts'] for s in spec['stages']):
        raise ValueError('Empty or duplicate script workflow scope')
    return spec


def _script_workflow_sources(root, spec, manifest):
    if not manifest or manifest.get('script_workflow') != spec:
        raise ValueError('Script workflow has no independently source-bound manifest')
    for name, expected in spec['sources'].items():
        path = root / name
        if (any((root / Path(*Path(name).parts[:i])).is_symlink() for i in range(1, len(Path(name).parts) + 1))
                or not path.is_file() or path.stat().st_size > MAX_FILE_BYTES
                or hashlib.sha256(path.read_bytes()).hexdigest() != expected
                or manifest.get('files', {}).get(name, {}).get('sha256') != expected):
            raise ValueError('Script workflow source differs: ' + name)


def _script_workflow_imports(root, spec, deadline):
    """Independent closure scans in each authored Python/context, without running scripts."""
    receipts, seen = [], set()
    for stage in spec['stages']:
        for scan in stage['scripts']:
            key = _ci_digest(scan)
            if key in seen:
                continue
            seen.add(key)
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise TimeoutError('Script workflow source scan exceeded its deadline')
            env = test_process_environment()
            env.update({'GITHUB_WORKSPACE': str(root), **scan['env']})
            argv = [*scan['python'], str(Path(__file__).absolute()), 'script-imports', '--repo', str(root),
                    '--scan', json.dumps(scan)]
            observed = command(argv, cwd=str(root / scan['cwd']), env=env, timeout=remaining)
            if observed.get('timed_out'):
                raise TimeoutError('Script workflow source scan timed out')
            if observed.get('returncode') != 0 or observed.get('stdout_truncated'):
                raise ValueError('Script interpreter scan failed: ' + str(observed.get('stderr', ''))[-2000:])
            data = json.loads(observed['stdout'])
            if data.get('kind') != 'imports' or data.get('error') or data.get('infrastructure_error'):
                raise ValueError('Script interpreter scan produced no import evidence: ' + str(data.get('error', '')))
            receipts.append({'binding': scan, 'scan': data})
    return receipts


def run_script_workflow(repo, mode, native_command, timeout, collection_output=None, source_root=None, manifest=None):
    """L2 inventories CI steps; L3 records their real exit outcomes in authored order.

    Counts are explicitly CI steps, never pytest/unittest cases. A fresh probe
    rebinds the full command and source hashes in both phases. No training or
    inference script runs during L2. All L3 stages share one writable workspace.
    """
    started = time.monotonic()
    spec = script_workflow_spec(native_command)
    if spec is None:
        raise ValueError('Missing script workflow contract')
    root = Path(source_root or repo).absolute()
    _script_workflow_sources(root, spec, manifest)
    digest = _ci_digest(spec)
    identities = ['ci-script::' + digest + '::' + s['id'] for s in spec['stages']]
    selection = hashlib.sha256(b''.join(i.encode() + b'\0' for i in sorted(identities))).hexdigest()
    result = {'schema_version': 1, 'kind': 'ci_script_workflow', 'adapter': 'ci_script_workflow',
              'mode': mode, 'native_command': True, 'command': native_command,
              'count_unit': 'ci_step', 'collection_kind': 'source_declared_ci_steps',
              'workflow_sha256': digest, 'selection_sha256': selection,
              'collected': len(identities), 'completed': 0, 'passed': 0, 'failed': 0,
              'errors': 0, 'skipped': 0, 'report_available': True, 'report_complete': False,
              'returncode': 0, 'workflow_steps': [], 'failures': [],
              'source_verified': True, 'reason': 'Source-authored CI step validation; counts describe CI steps, not test cases.'}
    deadline = started + timeout
    try:
        result['script_imports'] = _script_workflow_imports(root, spec, deadline)
    except TimeoutError as exc:
        result.update(returncode=None, timed_out=True, timeout_phase=mode, reason=str(exc))
        return result
    except (OSError, ValueError) as exc:
        result.update(returncode=1, errors=1, reason=str(exc), stderr=str(exc))
        return result
    if mode == 'run':
        for stage, identity in zip(spec['stages'], identities):
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                result.update(returncode=None, timed_out=True, timeout_phase='run')
                break
            env = test_process_environment()
            env.update({'GITHUB_WORKSPACE': str(root), **stage['env']})
            shell = ['sh', '-e'] if stage['shell'] == 'sh' else ['bash', '-eo', 'pipefail']
            observed = command([*shell, '-c', stage['command']], cwd=str(root / stage['cwd']),
                env=env, timeout=remaining,
                on_progress=lambda elapsed: progress('run', ci_stage=stage['id'], count_unit='ci_step',
                    completed=result['completed'], collected=len(identities), elapsed_seconds=elapsed))
            receipt = {'id': stage['id'], 'command_sha256': hashlib.sha256(stage['command'].encode()).hexdigest(),
                       'cwd': stage['cwd'], 'env': stage['env'], 'shell': stage['shell'],
                       'observation': 'controller_parent_wait', **observed}
            result['workflow_steps'].append(receipt)
            succeeded = observed.get('returncode') == 0 and not observed.get('timed_out')
            result['completed'] += int(type(observed.get('returncode')) is int and not observed.get('timed_out'))
            result['passed' if succeeded else 'failed'] += 1
            if not succeeded:
                result.update(returncode=observed.get('returncode'), timed_out=bool(observed.get('timed_out')),
                              stdout=observed.get('stdout', ''), stderr=observed.get('stderr', ''))
                for key in ('output_truncated', 'stdout_truncated', 'stderr_truncated', 'drain_truncated'):
                    result[key] = bool(observed.get(key))
                if observed.get('infrastructure_error'):
                    result['infrastructure_error'] = observed['infrastructure_error']
                result['failures'].append({'nodeid': identity, 'phase': 'ci_step', 'outcome': 'failed',
                    'command': stage['command'], 'returncode': observed.get('returncode'),
                    'traceback_truncated': bool(observed.get('output_truncated')),
                    'traceback': observed.get('stdout', '') + '\n' + observed.get('stderr', '')})
                break
    result['report_complete'] = result['returncode'] == 0 and not result.get('timed_out') and (
        mode == 'collect' or result['completed'] == result['collected'])
    result['duration_seconds'] = round(time.monotonic() - started, 3)
    if collection_output is not None:
        collection_output.write_text(json.dumps({
            'schema_version': 3, 'protocol': 'ci_script_workflow', 'count_unit': 'ci_step',
            'command': native_command, 'nodeids': identities,
            'selection_complete': result['report_complete'], 'workflow_sha256': digest,
            'collected': len(identities), 'selection_sha256': selection}))
    return result


def parse_test_invocation(source, *, for_path_check=False):
    """Recognize literal pytest/unittest entries without interpreting shell programs.

    The returned prefix includes wrappers; insertion happens before pytest's
    options/``--``. The path preflight may inspect unexpanded arguments, but
    executable plans must preserve the shell for pathname expansion.
    """
    if not source:
        return None
    workflow = script_workflow_spec(source)
    if workflow is not None:
        return {'runner': 'pytest', 'script_workflow': workflow, 'orchestrated': False,
                'parallel': False, 'prefix': [], 'args': [], 'env': {}, 'direct': False}
    literal = _literal_test_command(source)
    if literal is None:
        if any(char in source for char in '\n\r$`'):
            return _native_invocation(source)
        try:
            lexer = shlex.shlex(source, posix=True, punctuation_chars=';&|<>()')
            lexer.whitespace_split = True
            tokens = list(lexer)
        except ValueError:
            return None
        # Keep inspection/setup rejection ahead of native shell fallback.
        if runner_mode(tokens) in {'inspect', 'prepare'}:
            return None
        if any(token and all(c in ';&|<>()' for c in token) for token in tokens):
            return _django_recipe(source) or _native_invocation(source)
        return None
    tokens, assignments, start = literal
    if runner_mode(tokens) in {'inspect', 'prepare'}:
        return None
    coverage = _coverage_target(tokens, start)
    if coverage is None:
        return None
    tail, index = coverage
    if runner_mode(tail) in {'inspect', 'prepare'}:
        return None
    covered = index is not None
    django_end = _django_command(tail)
    end = (index - 1 if covered else start) + django_end if django_end is not None else None
    if end is not None and tokens[end:end + 1] == ['test']:
        args = tokens[end + 1:]
        if any('*' in token or '?' in token for token in args):
            return None
        # Django replays worker events into the controller's result object.
        # Counting both worker callbacks and replayed events would double-count.
        return {'runner': 'unittest', 'django': True, 'parallel': False,
                'prefix': tokens[:end + 1], 'args': args, 'env': assignments, 'direct': False}
    if covered:
        # coverage run -m <runner> preserves its full native prefix. The
        # synthetic Python token above has no corresponding token in argv.
        if tail[1:3] not in (['-m', 'pytest'], ['-m', 'unittest']):
            return _native_invocation(_shell_join(tail))
        start = index - 1
    executable = Path(tail[0]).name
    if executable in {'pytest', 'py.test', 'unittest-parallel'}:
        runner = 'unittest' if executable == 'unittest-parallel' else 'pytest'
        end = start + 1
    elif (python_module_argv(tail) or [])[:1] in (['pytest'], ['unittest'], ['unittest_parallel']):
        parsed = python_invocation(tail)
        runner = 'pytest' if parsed['target'] == 'pytest' else 'unittest'
        end = start + parsed['end']
    else:
        # Recognition uses the already parsed target, while run_native_suite
        # executes the untouched source, including its manager/env prefix.
        return _native_invocation(_shell_join(tail))
    # Wildcards require shell expansion and can't be replayed as literal argv.
    if not for_path_check and any('*' in token or '?' in token or re.search(r'\[[^]]+\]', token.partition('::')[0])
                                  for token in tokens[end:]):
        return None
    return {'runner': runner, 'parallel': executable == 'unittest-parallel' or (python_module_argv(tail) or [])[:1] == ['unittest_parallel'],
            'prefix': tokens[:end], 'args': tokens[end:], 'env': assignments,
            'direct': not covered and start == 0 and tail[0] in {'pytest', 'py.test', 'python', 'python3'}}


def _native_invocation(source):
    """Commands whose Python children can be observed without rewriting scope."""
    if not isinstance(source, str) or len(source) > 24000:
        return None
    try:
        tokens = shlex.split(source)
    except ValueError:
        return None
    if not tokens:
        return None
    known = {'make', 'gmake', 'just', 'tox', 'nox', 'bash', 'sh', 'pytest', 'py.test', 'testflo', 'nose2', 'sphinx-build', 'lit', 'llvm-lit', 'lit.py'}
    first = Path(tokens[0]).name
    shell_script = (tokens[0].endswith(('.sh', '.bash'))
                    and not re.search(r'[$`*?\[\]\n\r]', tokens[0])
                    and not tokens[0].startswith('-'))
    parsed = python_invocation(tokens)
    supported = first in known or shell_script or (parsed and (
        parsed['kind'] == 'script' and parsed['target'].endswith('.py') or
        parsed['kind'] == 'module' and parsed['target'] in {'tox', 'nox', 'pytest', 'unittest', 'testflo', 'nose2', 'sphinx'}))
    if not supported:
        return None
    return {'runner': 'pytest', 'orchestrated': True, 'parallel': False,
            'prefix': [], 'args': [], 'env': {}, 'direct': False}


def parse_pytest_invocation(source):
    invocation = parse_test_invocation(source)
    return invocation if invocation and invocation['runner'] == 'pytest' else None


def _read_test_report(path):
    if path.is_file() and not path.is_symlink():
        with path.open('rb') as stream:
            data = stream.read(TEST_REPORT_LIMIT + 1)
        if len(data) > TEST_REPORT_LIMIT:
            return _report_limit_error(len(data))
        try:
            result = json.loads(data)
            if isinstance(result, dict):
                if path.name == 'report.json' and result.get('adapter') == 'unittest':
                    return _aggregate_unittest_reports(path, result)
                return result
        except (ValueError, UnicodeError):
            pass
    return None


def _merge_report_diagnostics(aggregate, reports):
    identities = {_json_text(item): item for report in [aggregate, *reports]
                  for item in report.get('project_distributions', [])}
    if identities:
        aggregate['project_distributions'] = list(identities.values())[:128]
    if len(identities) > 128 or any(r.get('project_distributions_truncated') for r in reports):
        aggregate['project_distributions_truncated'] = True
    errors = [r['project_distribution_observation_error'] for r in reports
              if r.get('project_distribution_observation_error')]
    if errors:
        aggregate['project_distribution_observation_error'] = '; '.join(sorted(set(errors)))
    for report in reports:
        if report.get('runtime_location', {}).get('ok') is False:
            aggregate['runtime_location'] = report['runtime_location']
            break
    capabilities = []
    seen_capabilities = set()
    for report in [aggregate, *reports]:
        for item in report.get('runtime_capabilities', []):
            identity = _json_text(item)
            if identity not in seen_capabilities:
                seen_capabilities.add(identity)
                capabilities.append(item)
    if capabilities:
        aggregate['runtime_capabilities'] = capabilities[:128]
    if len(capabilities) > 128 or any(r.get('runtime_capabilities_truncated') for r in reports):
        aggregate['runtime_capabilities_truncated'] = True
    if reports and any('test_sources' in report for report in reports):
        sources = [report.get('test_sources', {}) for report in reports]
        files = sorted({path for source in sources for path in source.get('files', [])})
        document_parsers = {}
        document_optionflags = {}
        for source in sources:
            for name in source.get('files', []):
                if test_source_kind(name) == 'document':
                    document_parsers.setdefault(name, set()).update(
                        source.get('document_parsers', {}).get(name, ['examples']))
                    if name in source.get('document_optionflags', {}):
                        document_optionflags.setdefault(name, set()).update(source['document_optionflags'][name])
        projects = [{**item, 'session': report.get('native_session', {})}
                    for source, report in zip(sources, reports) for item in source.get('project_items', [])]
        unresolved = [{**item, 'session': report.get('native_session', {})}
                      for source, report in zip(sources, reports) for item in source.get('unresolved_details', [])]
        aggregate['test_sources'] = {'schema_version': (9 if all(s.get('schema_version', 1) >= 9 for s in sources)
            else 8 if all(s.get('schema_version', 1) >= 8 for s in sources)
            else 7 if all(s.get('schema_version', 1) >= 7 for s in sources)
            else 6 if all(s.get('schema_version', 1) >= 6 for s in sources)
            else 5 if all(s.get('schema_version', 1) >= 5 for s in sources)
            else 4 if all(s.get('schema_version', 1) >= 4 for s in sources) else 3),
            'files': files[:MAX_FILES],
            'project_items': projects[:MAX_FILES],
            'project_items_truncated': len(projects) > MAX_FILES or any(s.get('project_items_truncated') for s in sources),
            'unresolved_details': unresolved[:100],
            'unresolved_details_truncated': len(unresolved) > 100 or any(s.get('unresolved_details_truncated') for s in sources),
            'document_parsers': {name: sorted(document_parsers[name])
                                 for name in sorted(document_parsers)[:MAX_FILES]},
            'document_optionflags': {name: sorted(document_optionflags[name])
                                     for name in sorted(document_optionflags)[:MAX_FILES]},
            'kinds': test_source_counts(files),
            'unresolved_items': sum(source.get('unresolved_items', 0) for source in sources),
            'complete': len(files) <= MAX_FILES and len(projects) <= MAX_FILES
                and not any(s.get('project_items_truncated') for s in sources)
                and all(len(v) <= 128 for v in document_optionflags.values()) and all(
                source.get('complete') is True and not source.get('unresolved_items', 0)
                and (source.get('schema_version', 1) < 4 or
                     set(source.get('document_optionflags', {})) ==
                     {name for name in source.get('files', []) if test_source_kind(name) == 'document'})
                and source.get('collected') == report.get('collected')
                for source, report in zip(sources, reports)),
            'collected': aggregate.get('collected', 0)}
        bindings = {_json_text(b): b for s in sources for b in s.get('installed_bindings', [])}
        scans = [scan for s in sources for scan in s.get('import_scans', [])]
        scopes = [scope for s in sources for scope in s.get('scopes', [])]
        generated = [receipt for s in sources for receipt in s.get('generated_sources', [])]
        dependencies = list({_json_text(receipt): receipt for s in sources
                             for receipt in s.get('dependency_sources', [])}.values())
        aggregate['test_sources'].update(installed_bindings=list(bindings.values())[:MAX_FILES],
            installed_bindings_truncated=len(bindings) > MAX_FILES or any(s.get('installed_bindings_truncated') for s in sources),
            import_scans=scans[:128], import_scans_truncated=len(scans) > 128 or any(s.get('import_scans_truncated') for s in sources),
            scopes=scopes[:128], scopes_truncated=len(scopes) > 128 or any(s.get('scopes_truncated') for s in sources),
            generated_sources=generated[:128],
            generated_sources_truncated=len(generated) > 128 or any(s.get('generated_sources_truncated') for s in sources),
            dependency_sources=dependencies[:128],
            dependency_sources_truncated=len(dependencies) > 128 or any(s.get('dependency_sources_truncated') for s in sources))
        if aggregate['test_sources']['installed_bindings_truncated'] or aggregate['test_sources']['import_scans_truncated']:
            aggregate['test_sources']['complete'] = False
        if aggregate['test_sources']['scopes_truncated']:
            aggregate['test_sources']['complete'] = False
        if aggregate['test_sources']['generated_sources_truncated']:
            aggregate['test_sources']['complete'] = False
        if aggregate['test_sources']['dependency_sources_truncated']:
            aggregate['test_sources']['complete'] = False
    resolutions, seen = [], set()
    for report in [aggregate, *reports]:
        for item in report.get('local_import_resolutions', []):
            key = json.dumps(item, sort_keys=True)
            if key not in seen:
                seen.add(key)
                resolutions.append(item)
    if resolutions:
        aggregate['local_import_resolutions'] = resolutions[:MAX_LOCAL_IMPORT_RESOLUTIONS]
    if len(resolutions) > MAX_LOCAL_IMPORT_RESOLUTIONS or any(r.get('local_import_resolutions_truncated') for r in reports):
        aggregate['local_import_resolutions_truncated'] = True
    # Keep external receipts in a separate bounded channel so third-party
    # imports cannot evict local helper observations from their existing budget.
    external = {}
    external_truncated = False
    for report in [aggregate, *reports]:
        for item in report.get('external_import_resolutions', []):
            key = _json_text(item)
            if key in external:
                continue
            if len(external) >= MAX_LOCAL_IMPORT_RESOLUTIONS:
                external_truncated = True
                break
            external[key] = item
        if external_truncated:
            break
    if external:
        aggregate['external_import_resolutions'] = list(external.values())[:MAX_LOCAL_IMPORT_RESOLUTIONS]
    if external_truncated or any(r.get('external_import_resolutions_truncated') for r in reports):
        aggregate['external_import_resolutions_truncated'] = True
    failed_imports = {}
    for report in [aggregate, *reports]:
        for item in report.get('import_failures', []):
            if len(failed_imports) >= 128 and _json_text(item) not in failed_imports:
                aggregate['import_failures_truncated'] = True
                break
            failed_imports[_json_text(item)] = item
    if failed_imports:
        aggregate['import_failures'] = list(failed_imports.values())
    if any(r.get('import_failures_truncated') for r in reports):
        aggregate['import_failures_truncated'] = True
    import_errors = [r['import_failure_observation_error'] for r in reports
                     if r.get('import_failure_observation_error')]
    if import_errors:
        aggregate['import_failure_observation_error'] = '; '.join(sorted(set(import_errors)))[:1000]
    observation_errors = [r['local_import_observation_error'] for r in reports if r.get('local_import_observation_error')]
    if observation_errors:
        aggregate['local_import_observation_error'] = '; '.join(observation_errors)[:1000]
    limitations = sorted({value for report in reports
        for value in report.get('local_import_observation_limitations', [])})
    if limitations:
        aggregate['local_import_observation_limitations'] = limitations[:16]
    if any(report.get('report_truncated') for report in reports):
        aggregate['report_truncated'] = True
    errors = [report for report in reports if report.get('infrastructure_error')]
    if errors:
        observation_errors = [report for report in errors if report['infrastructure_error'] == 'test_observation_error']
        if observation_errors:
            _observation_error(aggregate, '; '.join(str(report.get('observation_error') or
                                                       'Invalid selected-item reports')
                                                   for report in observation_errors[:8]))
        else:
            aggregate.update(controller_failure=True, infrastructure_error='child_probe_report_failure',
                             error='; '.join(str(report.get('error') or report['infrastructure_error'])
                                             for report in errors[:8]))


def _unittest_cases(result):
    if not hasattr(result, '_repo_env_cases'):
        result._repo_env_cases = {}
    return result._repo_env_cases


def _unittest_start(result, test):
    global _HTTP_OBSERVER, _ACTIVE_UNITTEST
    _ACTIVE_UNITTEST = test
    record = _unittest_cases(result)[test.id()] = {'_subtests': {}, '_subtests_complete': True}
    # The same lifecycle covers direct unittest, native unittest, nose2 and
    # Django. Nested runners must never replace another item's observer.
    if _HTTP_OBSERVER is None:
        try:
            function = inspect.getattr_static(type(test), getattr(test, '_testMethodName', ''), None)
            record['_http_observer'] = _HTTP_OBSERVER = _HTTPObserver(test.id(), test_callable=function)
        except Exception:
            _HTTP_OBSERVER = None
    try:
        method = inspect.getattr_static(type(test), test._testMethodName, None)
        root = os.environ.get('REPO_ENV_SOURCE_ROOT') or os.environ.get('REPO_ENV_NATIVE_REPO') or os.getcwd()
        operations = _OperationTimeoutDeclarations(root).collect(method)
        _TEST_BUDGETS[test.id()] = _resolve_test_budget(
            float(os.environ.get('REPO_ENV_PER_TEST_TIMEOUT', '0')), operations=operations,
            explicit=os.environ.get('REPO_ENV_TEST_TIMEOUT_FIXED') == '1')
    except Exception:
        _TEST_BUDGETS.pop(test.id(), None)
    _start_test(test.id())


def _unittest_subtest(result, test, subtest, outcome):
    """Record actual subtest callbacks separately from selected parent counts."""
    record = _unittest_cases(result).get(test.id())
    if record is None:
        result._repo_env_subtests_incomplete = True
        return
    items = record.setdefault('_subtests', {})
    node = subtest.id()
    count = getattr(result, '_repo_env_subtest_count', 0) + 1
    size = getattr(result, '_repo_env_subtest_bytes', 0) + len(node.encode()) + 32
    result._repo_env_subtest_count, result._repo_env_subtest_bytes = count, size
    if node in items or count > 20000 or size > 2000000:
        record['_subtests_complete'] = False
        return  # Duplicate identities or bounded observations cannot prove progress.
    items[node] = outcome


def _publish_unittest_outcomes(result):
    records = _unittest_cases(result)
    _record_test_outcomes(_REPORT, [{**record, 'nodeid': node, 'completed': 1}
                                   for node, record in records.items() if record.get('_finished')])
    parents = {node: {'outcome': _pytest_case_outcome(record),
                     'items': dict(record.get('_subtests', {}))}
               for node, record in records.items() if record.get('_finished')}
    _REPORT['subtest_outcomes'] = {'schema_version': 1,
        'selection_sha256': _REPORT.get('selection_sha256'), 'parents': parents,
        'complete': (_REPORT['test_outcomes']['complete']
            and not getattr(result, '_repo_env_subtests_incomplete', False)
            and all(record.get('_subtests_complete', False) for record in records.values()))}


def _unittest_outcome(result, test, outcome):
    # nose2 function/parameter wrappers also have test_case, which may be a
    # function. Only unittest subtests refer to a parent selected item here.
    parent = test.test_case if isinstance(test, unittest.case._SubTest) else test
    if parent is not test and outcome == 'skipped':
        _unittest_subtest(result, parent, test, 'skipped')
    records = _unittest_cases(result)
    record = records.get(parent.id())
    if record is None:
        # unittest emits fixture skips without startTest/stopTest for the
        # affected selected items. Account for those items, retaining the
        # fixture's original diagnostic separately.
        fixture = re.fullmatch(r'(?:setUpClass|setUpModule) \((.+)\)', test.id())
        affected = [node for node in _UNITTEST_SELECTION if fixture and
                    node.startswith(fixture[1] + '.') and node not in records]
        if outcome == 'skipped' and affected:
            for node in affected:
                records[node] = {'_finished': True, 'skipped': 1}
            _REPORT['skipped'] += len(affected)
            _REPORT['completed'] += len(affected)
        else:
            # Module/class fixture errors are diagnostics outside an executed
            # test case; no parent pass can hide them.
            _REPORT[outcome] += 1
        return
    record.setdefault('_signals', set()).add(outcome)
    if parent is test:
        record['_primary_outcome'] = outcome
    _update_pytest_case(record)


def _unittest_stop(result, test):
    global _HTTP_OBSERVER, _ACTIVE_UNITTEST
    record = _unittest_cases(result).get(test.id(), {})
    if record.get('_finished'):
        return
    record['_finished'] = True
    if not any(record.get(key) for key in _OUTCOME_KEYS):
        _observation_error(_REPORT, 'A finished unittest item has no terminal outcome: ' + test.id())
    observer = record.pop('_http_observer', None)
    if observer is not None:
        try:
            observer.stop()
        except Exception:
            pass
        finally:
            if _HTTP_OBSERVER is observer:
                _HTTP_OBSERVER = None
    _publish_unittest_outcomes(result)
    _stop_test()
    _ACTIVE_UNITTEST = None


def _record_unittest_failure(test, phase, text, tb=None, exception=None):
    evidence = processes = None
    parent = test.test_case if isinstance(test, unittest.case._SubTest) else test
    if _HTTP_OBSERVER is not None and _HTTP_OBSERVER.nodeid == parent.id():
        try:
            evidence = _HTTP_OBSERVER.snapshot(phase, exception=exception, tb=tb)
            evidence['nodeid'] = test.id()
            processes = _HTTP_OBSERVER.process_snapshot(phase, exception=exception, nodeid=test.id())
            processes['nodeid'] = test.id()
        except Exception:
            pass  # Optional observation must never change the test outcome.
    failure = _record_failure(test.id(), phase, 'failed', text,
                              exception_tree=_exception_evidence(exception, tb))
    if failure is not None and evidence:
        failure['http_evidence'] = evidence
    if failure is not None and processes:
        failure['child_process_evidence'] = processes
    if failure is not None and tb is not None:
        try:
            failure['runtime_settings'] = _failure_runtime_settings(tb)
        except Exception:
            pass


def _aggregate_unittest_reports(path, report):
    if report.get('mode') != 'run':
        return report
    report = dict(report)
    workers = []
    if report.get('parallel'):
        workers = [data for data in map(_read_test_report, islice(path.parent.glob('worker-*.json'), 256))
                   if data is not None]
        for key in ('passed', 'failed', 'errors', 'skipped', 'xfailed', 'xpassed', 'completed'):
            report[key] = report.get(key, 0) + sum(worker.get(key, 0) for worker in workers)
        for key in ('failures', 'skip_reasons'):
            records = report.get(key, []) + [item for worker in workers for item in worker.get(key, [])]
            report[key] = _merge_skip_reasons(records) if key == 'skip_reasons' else _sample_failures(records)
            report[key + '_truncated'] = (key != 'skip_reasons' and len(records) > 100
                or bool(report.get(key + '_truncated')) or any(worker.get(key + '_truncated') for worker in workers))
        _merge_report_diagnostics(report, workers)
    finished = report.get('completed', 0) == report.get('collected', 0)
    # Failfast and failing class/module fixtures may leave cases unexecuted.
    # They are complete failure reports, never successful environment evidence.
    failed = any(report.get(key, 0) for key in ('failed', 'errors', 'xpassed'))
    report['report_complete'] = bool(report.get('native_process_complete') and (finished or failed)
                                   and not report.get('infrastructure_error'))
    return json.loads(_serialize_test_report(report))


def _unittest_collection_failures(cases, errors=()):
    """Archive every discovery error before applying the common preview limits.

    Native runners can pass a suite without exposing their loader. FailedTest
    placeholders retain those import errors; bind their actual IDs when present.
    Loader-only errors still retain their complete original text.
    """
    remaining = {}
    for error in errors:
        text = str(error)
        remaining[text] = remaining.get(text, 0) + 1
    count = 0
    for case in cases:
        if not isinstance(case, unittest.loader._FailedTest):
            continue
        text = str(case._exception)
        _record_failure(case.id(), 'collect', 'failed', text,
                        exception_tree=_exception_evidence(case._exception))
        count += 1
        if remaining.get(text):
            remaining[text] -= 1
    for text, occurrences in remaining.items():
        for _ in range(occurrences):
            _record_failure('discovery', 'collect', 'failed', text)
            count += 1
    return count


def _include_import_failure_sources(sources):
    # A module whose dependency guard suppressed every test still belongs to
    # observed discovery. These paths come from executed import instructions,
    # not node ID parsing or a repository-wide filename search.
    files = set(sources['files'])
    failed = {item['importer'] for item in _REPORT.get('import_failures', [])
              if item.get('phase') == 'collection'}
    sources['import_failure_only_files'] = sorted(failed - files)[:MAX_FILES]
    files.update(failed)
    sources['files'] = sorted(files)[:MAX_FILES]
    sources['kinds'] = test_source_counts(files)
    sources['complete'] = sources['complete'] and len(files) <= MAX_FILES


class _UnittestSources:
    """Observe loader modules (including empty ones) and selected implementations.

    Node IDs never authorize source paths. A guarded class may not exist at all,
    so selected methods alone cannot describe what discovery actually inspected.
    """
    def __init__(self, root):
        self.root = Path(root).absolute()
        self.mapper = (_IMPORT_OBSERVER.source_mapper if _IMPORT_OBSERVER is not None
                       and _IMPORT_OBSERVER.root == self.root else _InstalledSourceMap(self.root, capture_generated=True))
        self.files = set()
        self.unresolved = []
        self.unresolved_count = 0
        self.documents = {}

    def add(self, filename, subject, *, selected=True):
        try:
            if not isinstance(filename, str) or not filename or filename.startswith('<'):
                raise ValueError('No file-backed test implementation')
            path = Path(filename).absolute()
            if not _is_relative_to(path, self.root) and not selected and self.mapper.site(path) is None:
                return  # Installed loader helpers are not repository test sources.
            relative = Path(self.mapper.add(path, dependency=True))
            if len(self.files) >= MAX_FILES and relative.as_posix() not in self.files:
                raise ValueError('Test source observation exceeds its file limit')
            self.files.add(relative.as_posix())
        except (OSError, ValueError) as exc:
            self.unresolved_count += 1
            if len(self.unresolved) < 100:
                self.unresolved.append({'nodeid': str(subject)[:2000],
                    'path': str(filename)[:2000], 'reason': str(exc)[:1000]})

    def module(self, module):
        if not isinstance(module, types.ModuleType):
            self.add(None, 'unittest loader module')
            return
        values = vars(module)
        if values.get('__file__') is None and values.get('__path__') is not None:
            return  # Namespace containers have no executable source of their own.
        self.add(values.get('__file__'), values.get('__name__', ''), selected=False)

    def cases(self, cases):
        for case in cases:
            if isinstance(case, doctest.DocTestCase):
                filename = case._dt_test.filename
                self.add(filename, case.id())
                if isinstance(filename, str) and test_source_kind(filename) == 'document':
                    path = Path(filename).absolute()
                    try:
                        name = self.mapper.add(path)
                        if name in self.files:
                            self.documents[name] = ['doctest']
                    except (ValueError, OSError):
                        pass  # add() already recorded the unresolved source.
                continue
            function = (case._testFunc if isinstance(case, unittest.FunctionTestCase) else
                        getattr(case, getattr(case, '_testMethodName', ''), None))
            try:
                function = inspect.unwrap(function)
                function = getattr(function, '__func__', function)
                filename = function.__code__.co_filename if isinstance(function, types.FunctionType) else None
                self.add(filename, case.id())
                if not isinstance(case, unittest.FunctionTestCase):
                    self.module(sys.modules.get(type(case).__module__))
            except (TypeError, ValueError) as exc:
                self.add(None, type(exc).__name__ + ': ' + str(exc))

    def publish(self, collected):
        _REPORT['test_sources'] = {'schema_version': 5, 'files': sorted(self.files),
            'project_items': [], 'project_items_truncated': False,
            'document_parsers': dict(self.documents),
            'document_optionflags': {name: sorted(doctest.OPTIONFLAGS_BY_NAME) for name in self.documents},
            'kinds': test_source_counts(self.files), 'collected': collected,
            'complete': not self.unresolved_count,
            'unresolved_items': self.unresolved_count, 'unresolved_details': list(self.unresolved),
            'unresolved_details_truncated': self.unresolved_count > len(self.unresolved)}
        _include_import_failure_sources(_REPORT['test_sources'])
        _finish_collection_sources(self.root, _REPORT['test_sources'], self.mapper)


def _install_unittest_collection_isolation():
    """Bind the stdlib CLI while it parses its real argv; isolate only suite loading."""
    parse = unittest.TestProgram.parseArgs
    binding = None

    @functools.wraps(parse)
    def parse_cli(program, argv):
        nonlocal binding
        spec = getattr(sys.modules.get('__main__'), '__spec__', None)
        if (type(program) is not unittest.TestProgram or program.module is not None
                or argv is not sys.argv or not argv or getattr(spec, 'name', '') != 'unittest.__main__'):
            return parse(program, argv)
        original = getattr(sys, 'orig_argv', None)
        # The module spec identifies this interpreter even if its executable
        # has a custom name. Check the original interpreter options and argv.
        if original is not None and python_module_argv(['python', *original[1:]]) != ['unittest'] + argv[1:]:
            return parse(program, argv)
        # Only the outer CLI owns the process arguments. Embedded TestPrograms
        # later in the same interpreter must keep their own argv semantics.
        unittest.TestProgram.parseArgs = parse
        binding = (argv, list(argv), threading.get_ident())
        _REPORT['argument_isolation'] = {'mode': 'unittest_collection', 'scope': 'unittest_cli_suite_loading',
            'runner_argv': argv[:64], 'runner_argv_truncated': len(argv) > 64, 'applied_loads': 0}
        try:
            return parse(program, argv)
        finally:
            binding = None
    unittest.TestProgram.parseArgs = parse_cli

    def isolate_load(load):
        @functools.wraps(load)
        def scoped(*args, **kwargs):
            if binding is None:
                return load(*args, **kwargs)
            argv, values, owner = binding
            if (threading.get_ident() != owner or sys.argv is not argv
                    or not all(type(arg) is str for arg in argv) or argv != values):
                return load(*args, **kwargs)
            _REPORT['argument_isolation']['applied_loads'] += 1
            with _without_runner_arguments(argv):
                return load(*args, **kwargs)
        return scoped

    for name in ('discover', 'loadTestsFromNames', 'loadTestsFromModule'):
        setattr(unittest.TestLoader, name, isolate_load(getattr(unittest.TestLoader, name)))


def _install_unittest_hooks(defer_imports=False):
    """Observe the installed native runner through standard unittest callbacks."""
    global _WORKER
    mode = os.environ['REPO_ENV_UNITTEST_MODE']
    django = os.environ.get('REPO_ENV_DJANGO') == '1'
    owner_key = 'REPO_ENV_UNITTEST_OWNER'
    owner = os.environ.get(owner_key)
    _start_import_observation(os.environ.get('REPO_ENV_SOURCE_ROOT') or
                             os.environ.get('REPO_ENV_NATIVE_REPO') or Path.cwd(),
                             trace=not defer_imports)
    atexit.register(_stop_import_observation)
    _WORKER = bool(owner and owner != str(os.getpid()))
    if _WORKER:
        _REPORT.update(adapter='unittest', mode=mode)
    depth = 0
    running = 0
    native = bool(os.environ.get('REPO_ENV_NATIVE_MODE'))
    selected_ids = []
    sources = _UnittestSources(os.environ.get('REPO_ENV_SOURCE_ROOT') or
                              os.environ.get('REPO_ENV_NATIVE_REPO') or Path.cwd())

    def selection(suite, errors=()):
        if _WORKER:
            return
        def cases(tests):
            for test in getattr(tests, 'subsuites', tests):
                if isinstance(test, unittest.TestSuite):
                    yield from cases(test)
                else:
                    yield test
        selected = list(cases(suite))
        ids = [test.id() for test in selected]
        if native:
            selected_ids.extend(ids)
            ids = list(selected_ids)
        _UNITTEST_SELECTION[:] = ids
        os.environ[owner_key] = str(os.getpid())
        _REPORT.update(adapter='unittest', mode=mode, collected=len(ids),
                       parallel=os.environ.get('REPO_ENV_UNITTEST_PARALLEL') == '1',
                       python_executable=sys.executable, python_prefix=sys.prefix)
        _selection(ids)
        sources.cases(selected)
        sources.publish(len(ids))
        if mode == 'collect':
            error_count = _unittest_collection_failures(selected, errors)
            _REPORT['errors'] = (_REPORT['errors'] if native else 0) + error_count
            _recheck_installed_sources()
            _REPORT['report_complete'] = True
            _flush_report(force=True)
            if not native or django:
                # Django builds the full suite before creating test databases.
                # A native Make/task wrapper must retain that boundary as well.
                raise SystemExit(2 if error_count else 0 if ids else 5)
        _flush_report(force=True)

    # Keep selection/error reporting outside the temporary import argv scope.
    if os.environ.get('REPO_ENV_AGENT_UNITTEST_COLLECTION_ISOLATION') == '1':
        _install_unittest_collection_isolation()
    discover = unittest.TestLoader.discover
    def observed_discover(loader, *args, **kwargs):
        nonlocal depth
        depth += 1
        try:
            suite = discover(loader, *args, **kwargs)
        finally:
            depth -= 1
        if not depth:
            selection(suite, loader.errors)
        return suite
    if django:
        # Observe the configured Django runner AFTER it has built the whole
        # suite (all labels, tags and ordering). Plain unittest discovery would
        # stop at the first label and miss Django's database setup on execution.
        from django.core.management.commands import test as management_test
        get_runner = management_test.get_runner

        @_observe_test_imports
        def observed_get_runner(*args, **kwargs):
            native_runner = get_runner(*args, **kwargs)

            class ObservedDjangoRunner(native_runner):
                @_observe_test_imports
                def build_suite(self, *args, **kwargs):
                    suite = super().build_suite(*args, **kwargs)
                    selection(suite, getattr(self.test_loader, 'errors', ()))
                    return suite

            return ObservedDjangoRunner

        management_test.get_runner = observed_get_runner
    elif not native:
        unittest.TestLoader.discover = observed_discover

    # TestProgram also covers custom entry scripts and nose2's program class.
    # Loader entry points cover callers that construct suites without main().
    # Do not select/count suites here: the native runner retains that boundary.
    unittest.TestProgram.__init__ = _observe_test_imports(unittest.TestProgram.__init__)
    load_module = unittest.TestLoader.loadTestsFromModule
    def observed_module(loader, module, *args, **kwargs):
        if not _WORKER and _PYTEST_CONFIG is None and not _NOSE2_RUNNING and not _SPHINX_RUNNING and not os.environ.get('REPO_ENV_LIT_OWNER'):
            sources.module(module)
        return load_module(loader, module, *args, **kwargs)
    unittest.TestLoader.loadTestsFromModule = observed_module
    for name in ('discover', 'loadTestsFromName', 'loadTestsFromNames',
                 'loadTestsFromModule', 'loadTestsFromTestCase'):
        setattr(unittest.TestLoader, name, _observe_test_imports(getattr(unittest.TestLoader, name)))
    run = unittest.TextTestRunner.run
    make_result = unittest.TextTestRunner._makeResult
    def observed_result(runner):
        result = make_result(runner)
        result._repo_env_observed = running == 1
        return result
    unittest.TextTestRunner._makeResult = observed_result

    def observed_run(runner, suite):
        nonlocal running
        if _PYTEST_CONFIG is not None or _NOSE2_RUNNING or _SPHINX_RUNNING or os.environ.get('REPO_ENV_LIT_OWNER'):
            # unittest runners invoked by a pytest test are part of that test,
            # including deliberate failures used to test runner behavior.
            return run(runner, suite)
        if not _WORKER and (native and not django or not os.environ.get(owner_key)):
            selection(suite)
        if native and mode == 'collect':
            result = unittest.TestResult()
            result.testsRun = suite.countTestCases()
            if _REPORT['errors']:
                result.errors.append((suite, 'Discovery failed; see original collection diagnostics.'))
            return result
        _REPORT['report_complete'] = False
        running += 1
        try:
            result = run(runner, suite)
        finally:
            running -= 1
        _recheck_installed_sources()
        _REPORT['report_complete'] = True
        _flush_report(force=True)
        return result
    unittest.TextTestRunner.run = _observe_test_imports(observed_run)

    def observe(name, original):
        def callback(result, test, *args, **kwargs):
            value = original(result, test, *args, **kwargs)
            if not getattr(result, '_repo_env_observed', False):
                return value
            if name == 'startTest':
                _REPORT['report_complete'] = False
                _unittest_start(result, test)
            elif name == 'stopTest':
                _unittest_stop(result, test)
            elif name == 'addSuccess':
                _unittest_outcome(result, test, 'passed')
            elif name == 'addSkip':
                _unittest_outcome(result, test, 'skipped')
                _record_skip(test.id(), 'call', str(args[0]))
            elif name == 'addExpectedFailure':
                _unittest_outcome(result, test, 'xfailed')
            elif name == 'addUnexpectedSuccess':
                _unittest_outcome(result, test, 'xpassed')
            else:
                err = args[-1]
                if name == 'addSubTest':
                    _unittest_subtest(result, test, args[0], 'passed' if err is None else
                        'failed' if issubclass(err[0], test.failureException) else 'errors')
                if err is not None:
                    item = args[0] if name == 'addSubTest' else test
                    failure = name == 'addFailure' or name == 'addSubTest' and issubclass(err[0], test.failureException)
                    _unittest_outcome(result, test, 'failed' if failure else 'errors')
                    _record_unittest_failure(item, 'call' if failure else 'setup',
                                             result._exc_info_to_string(err, item), tb=err[2], exception=err[1])
            _flush_report()
            return value
        return callback
    for name in ('startTest', 'stopTest', 'addSuccess', 'addSkip', 'addExpectedFailure',
                 'addUnexpectedSuccess', 'addError', 'addFailure', 'addSubTest'):
        setattr(unittest.TestResult, name, observe(name, getattr(unittest.TestResult, name)))

    def finish():
        if not _WORKER and os.environ.get(owner_key) == str(os.getpid()):
            _REPORT['native_process_complete'] = True
            _flush_report(force=True)
    atexit.register(finish)


def _linux_process_identity(pid, proc_root=Path('/proc')):
    # /proc/PID/stat's comm field may itself contain spaces and parentheses.
    fields = (proc_root / str(pid) / 'stat').read_text().rsplit(')', 1)[1].split()
    return fields[0], fields[19]


def _test_process_alive(active):
    pid = active.get('test_pid')
    if type(pid) is not int or pid <= 0:
        return False
    if sys.platform.startswith('linux'):
        try:
            state, birth = _linux_process_identity(pid)
        except (OSError, ValueError, IndexError):
            # Unknown ownership cannot justify timing out a
            # possibly unrelated PID. The outer suite deadline still applies.
            return False
        return state not in {'Z', 'X', 'x'} and active.get('test_process_birth', birth) == birth
    try:
        os.kill(pid, 0)
        return True
    except (OSError, ValueError):
        return False


def _active_test_reports(report_path, saved):
    if not saved.get('parallel'):
        return [saved] if saved.get('active_test') and _test_process_alive(saved) else []
    # The xdist master receives overlapping logstart/logfinish events. Its
    # last node ID is not an executing test; only worker receipts own deadlines.
    active = []
    inactive = set(saved.get('inactive_workers', []))
    for path in islice(report_path.parent.glob('worker-*.json'), 256):
        worker = _read_test_report(path) or {}
        if (worker.get('active_test') and not worker.get('report_complete')
                and worker.get('worker_id') not in inactive
                and worker.get('resume_key') == saved.get('resume_key')
                and _test_process_alive(worker)):
            active.append(worker)
    return active


def _record_test_thread():
    """Identify the executing thread without adding a test-side worker.

    An in-process helper thread changes threading.enumerate()/active_count()
    and can change executor/cleanup behavior. Never create one in a test.
    """
    _REPORT.pop('test_thread', None)
    if sys.platform.startswith('linux') and _TRACE_STREAM is not None:
        native_id = (threading.get_native_id() if hasattr(threading, 'get_native_id') else
                     os.getpid() if threading.current_thread() is threading.main_thread() else None)
        if native_id is not None:
            try:
                _, birth = _linux_process_identity(native_id, Path('/proc') / str(os.getpid()) / 'task')
            except (OSError, ValueError, IndexError):
                return
            _REPORT['test_thread'] = {'ident': threading.get_ident(), 'native_id': native_id, 'birth': birth}


def _gc_stack_sample(phase, info):
    # Coverage/debugger callbacks may own the tracing API. Normal Python GC
    # cycles still offer sampling points during allocation-heavy computation.
    if phase == 'stop' and time.monotonic() >= _NEXT_STACK_SAMPLE:
        _sample_test_stack()


def _sample_test_stack(frame=None):
    """Record a bounded sample when the owner next enters observed Python code.

    Test frameworks can replace or restore process signal handlers at any time.
    Sampling uses the observer already active for the item and never delivers
    signals or creates threads. Native calls may leave a gap in observations.
    """
    global _NEXT_STACK_SAMPLE
    owner = _REPORT.get('test_thread') or {}
    if (_TRACE_STREAM is None or not _REPORT.get('active_test')
            or owner.get('ident') != threading.get_ident() or _REPORT.get('test_pid') != os.getpid()):
        return
    now = time.monotonic()
    _NEXT_STACK_SAMPLE = now + TEST_ACTIVITY_INTERVAL
    try:
        if frame is None:
            frame = sys._getframe(1)
        while frame is not None and frame.f_code.co_filename == __file__:
            frame = frame.f_back
        if frame is None:
            return
        filename, name = frame.f_code.co_filename, frame.f_code.co_name
        cpu_seconds = time.thread_time()
        _STACK_SAMPLES.append({'at': now, 'cpu_seconds': cpu_seconds, 'thread_birth': owner['birth'],
            'location': hashlib.sha256(_json_text((filename, name)).encode()).hexdigest(),
            'frame': {'file': filename[-300:], 'function': name[:100], 'line': frame.f_lineno}})
        data = {key: _REPORT[key] for key in ('test_pid', 'active_test', 'active_test_started_at')}
        data.update(thread_id=owner['native_id'], samples=list(_STACK_SAMPLES), sampler='cooperative_test_thread')
        target = Path(_TRACE_STREAM.name).with_name(f'computation-{os.getpid()}.json')
        temporary = target.with_suffix('.tmp')
        temporary.write_text(_json_text(data), encoding='utf-8')
        temporary.replace(target)
        if _TRACE_STREAM.tell() - _REPORT['stack_offset'] < 1048576:
            _TRACE_STREAM.write(f'Owner thread sampled at monotonic {now:.3f} (most recent call first):\n')
            for _ in range(40):
                if frame is None:
                    break
                code = frame.f_code
                _TRACE_STREAM.write(f'  File "{code.co_filename[-300:]}", line {frame.f_lineno} in {code.co_name[:100]}\n')
                frame = frame.f_back
            _TRACE_STREAM.flush()
    except Exception:
        pass  # Audit hooks can deny frame access. Missing advisory evidence leaves the existing deadline in force.


def _test_computation_evidence(report_path, active, now, file_evidence, *, observation=None):
    """Recent sustained owner-thread CPU plus multiple observed execution scopes.

    This is bounded evidence for a grace period, not a proof of termination.
    Earlier file progress can bridge a transition into a long native compute
    call. Neither CPU alone nor unrelated background work qualifies.
    """
    observation = {} if observation is None else observation
    observation.update(status='unavailable', observed_at=now, thresholds={
        'recent_seconds': TEST_ACTIVITY_WINDOW, 'history_seconds': TEST_COMPUTATION_WINDOW,
        'minimum_cpu_ratio': TEST_COMPUTATION_MIN_CPU_RATIO,
        'minimum_locations': TEST_COMPUTATION_MIN_LOCATIONS})

    def decline(reason, **details):
        observation.update(status='rejected', reason=reason, **details)
        return None

    try:
        observation['sampling_backend'] = (active.get('test_thread') or {}).get('sampling_backend')
        path = report_path.with_name(f"computation-{int(active['test_pid'])}.json")
        with path.open(encoding='utf-8') as stream:
            content = stream.read(32769)
        if len(content) > 32768:
            return decline('snapshot_oversized')
        data = json.loads(content)
        if any(data.get(key) != active.get(key) for key in
               ('test_pid', 'active_test', 'active_test_started_at')):
            return decline('snapshot_owner_mismatch')
        samples = data['samples']
        if not isinstance(samples, list) or not 3 <= len(samples) <= TEST_COMPUTATION_MAX_SAMPLES:
            return decline('insufficient_or_invalid_samples',
                           sample_count=len(samples) if isinstance(samples, list) else None)
        for sample in samples:
            if (not isinstance(sample, dict) or
                    any(type(sample.get(k)) not in (int, float) or not 0 <= sample[k] < float('inf')
                    for k in ('at', 'cpu_seconds'))
                    or not active['active_test_started_at'] <= sample['at'] <= now
                    or not re.fullmatch('[a-f0-9]{64}', sample.get('location', ''))):
                return decline('invalid_sample')
        if data.get('sampler') == 'cooperative_test_thread':
            owner = active.get('test_thread') or {}
            if (not owner.get('birth') or data.get('thread_id') != owner.get('native_id')
                    or any(sample.get('thread_birth') != owner['birth'] for sample in samples)):
                return decline('snapshot_thread_mismatch')
        # Persist bounded original observations before the temporary report tree
        # is removed. A denial must be explainable without inventing its cause.
        observation.update(sample_count=len(samples), thread_id=data.get('thread_id'),
                           samples=copy.deepcopy(samples))
        if any(b['at'] <= a['at'] or b['cpu_seconds'] < a['cpu_seconds']
               or b['thread_birth'] != a['thread_birth'] for a, b in zip(samples, samples[1:])):
            return decline('sample_order_or_thread_identity_changed')
        recent = samples[-3:]
        if now - recent[-1]['at'] > TEST_ACTIVITY_WINDOW:
            return decline('stale_samples', latest_sample_age=now - recent[-1]['at'])
        intervals = []
        for a, b in zip(recent, recent[1:]):
            elapsed = b['at'] - a['at']
            ratio = (b['cpu_seconds'] - a['cpu_seconds']) / elapsed
            intervals.append({'seconds': elapsed, 'cpu_ratio': ratio})
            observation['recent_intervals'] = intervals
            if not TEST_ACTIVITY_INTERVAL * 0.5 <= elapsed <= TEST_ACTIVITY_WINDOW:
                return decline('irregular_sample_intervals')
            if ratio < TEST_COMPUTATION_MIN_CPU_RATIO:
                return decline('insufficient_test_thread_cpu')
        history = [sample for sample in samples if now - sample['at'] <= TEST_COMPUTATION_WINDOW]
        locations = {sample['location']: sample for sample in history}
        prior_file = file_evidence if (file_evidence and
                     now - file_evidence['observed_at'] <= TEST_COMPUTATION_WINDOW) else None
        observation.update(distinct_locations=len(locations), prior_file_progress=bool(prior_file))
        if len(locations) < TEST_COMPUTATION_MIN_LOCATIONS and prior_file is None:
            return decline('insufficient_distinct_locations')
        evidence = {'source': 'test_thread_computation_progress', 'thread_id': data['thread_id'],
                    'observed_at': recent[-1]['at'], 'recent_intervals': copy.deepcopy(intervals),
                    'sample_seconds': round(recent[-1]['at'] - recent[0]['at'], 3),
                    'cpu_seconds': round(recent[-1]['cpu_seconds'] - recent[0]['cpu_seconds'], 3),
                    'distinct_locations': len(locations), 'history_seconds': TEST_COMPUTATION_WINDOW,
                    'observed_locations': [{'frame': sample.get('frame', {}),
                                            'age_seconds': round(now - sample['at'], 3)}
                                           for sample in list(locations.values())[:8]],
                    'frames': [sample.get('frame', {}) for sample in recent]}
        if prior_file:
            evidence['prior_file_progress'] = {k: v for k, v in prior_file.items() if k != 'observed_at'}
            evidence['prior_file_age_seconds'] = round(now - prior_file['observed_at'], 3)
        observation.update(status='qualified', reason='test_thread_computation_progress')
        return evidence
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
        return decline('observation_unavailable', error_type=type(exc).__name__)


def _test_file_activity(pid, report_root, *, proc_root=Path('/proc')):
    """Bounded Linux process-tree metadata; never read repository file contents.

    Regular-file offsets exclude stdout/stderr capture, pipes, sockets, devices
    and controller reports. Computation is observed separately on the test's
    own thread. Missing procfs/permissions leave the deadline unchanged.
    """
    if type(pid) is not int or pid <= 0:
        return {}
    pending, seen, files = [pid], set(), {}
    while pending:
        current = pending.pop()
        if current in seen:
            continue
        seen.add(current)
        if len(seen) > 64:
            return {}
        process = proc_root / str(current)
        try:
            birth = (process / 'stat').read_text().rsplit(')', 1)[1].split()[19]
            io = dict(line.split(':', 1) for line in (process / 'io').read_text().splitlines())
            io_bytes = int(io['rchar']) + int(io['wchar'])
            tasks = list(islice((process / 'task').iterdir(), 65))
            if len(tasks) > 64:
                return {}
            for task in tasks:
                pending.extend(int(child) for child in (task / 'children').read_text().split())
            descriptors = list(islice((process / 'fd').iterdir(), 257))
            if len(descriptors) > 256:
                return {}
            stdio = set()
            for number in ('0', '1', '2'):
                try:
                    info = (process / 'fd' / number).stat()
                    stdio.add((info.st_dev, info.st_ino))
                except OSError:
                    pass
            for fd in descriptors:
                try:
                    info = fd.stat()
                    if not stat.S_ISREG(info.st_mode) or (info.st_dev, info.st_ino) in stdio:
                        continue
                    target = Path(os.readlink(fd))
                    if not target.is_absolute() or _is_relative_to(target, report_root):
                        continue
                    fields = dict(line.split(':', 1) for line in
                                  (process / 'fdinfo' / fd.name).read_text().splitlines())
                    position = int(fields['pos'])
                    key = (current, birth, fd.name, info.st_dev, info.st_ino)
                    files[key] = {'position': position, 'path': str(target)[:500], 'pid': current,
                                  'io_bytes': io_bytes}
                except (OSError, ValueError, KeyError):
                    continue
        except (OSError, ValueError, IndexError, KeyError):
            continue
    return files


class _HTTPTransferProgress:
    """Compare passive response-byte receipts for this exact test invocation.

    Log output, file seeks, requests without responses and buffered response
    sizes are not transfer progress. Missing/old observations fail closed. The
    supervisor never reads a response body or issues a replacement request.
    """
    def __init__(self, root):
        self.root = root.resolve()
        self.samples = {}

    def poll(self, report_path, active, now):
        slot = (str(report_path), active.get('test_pid'))
        invocation = (active.get('active_test'), active.get('active_test_started_at'),
                      active.get('resume_key'), active.get('python_executable'))
        sample = self.samples.get(slot)
        if sample is None or sample['invocation'] != invocation:
            if len(self.samples) >= 256:
                self.samples.pop(next(iter(self.samples)))
            sample = {'invocation': invocation, 'at': -float('inf'), 'responses': {}, 'evidence': None}
            self.samples[slot] = sample
        if now - sample['at'] >= TEST_ACTIVITY_INTERVAL:
            try:
                path = Path(active['http_snapshot_path'])
                if path.is_symlink() or not _is_relative_to(path.resolve(), self.root):
                    raise ValueError('HTTP observation outside the report directory')
                saved = json.loads(_bounded_text(path, 1024 * 1024))
                owner = {key: active.get(key) for key in (
                    'active_test', 'active_test_started_at', 'test_pid', 'resume_key')}
                observed = saved['observed_at']
                evidence = saved['evidence']
                if (saved.get('owner') != owner or any(owner[k] is None for k in (
                        'active_test', 'active_test_started_at', 'test_pid'))
                        or type(observed) not in (int, float)
                        or not owner['active_test_started_at'] <= observed <= now
                        or now - observed > TEST_ACTIVITY_WINDOW
                        or evidence.get('scope') != 'same_test_process_passive'
                        or evidence.get('nodeid') != owner['active_test']
                        or not isinstance(active.get('python_executable'), str)
                        or not active['python_executable']
                        or evidence.get('python') != active.get('python_executable')
                        or evidence.get('observation_error')):
                    raise ValueError('HTTP observation is stale, unavailable or belongs to another test')
                responses = evidence['responses']
                if not isinstance(responses, list) or len(responses) > _HTTPObserver.RESPONSE_LIMIT:
                    raise ValueError('Invalid response inventory')
                current = {}
                for response in responses:
                    key, size, status = response.get('id'), response.get('body_bytes_observed'), response.get('status')
                    if (type(key) is str and re.fullmatch(r'http-[0-9]{1,12}', key)
                            and type(status) is int and 200 <= status < 300
                            and response.get('body_source') == 'client_read_return'
                            and type(size) is int and size >= 0):
                        if key in current:
                            raise ValueError('Duplicate HTTP response identity')
                        current[key] = size
                changes = [{'response_id': key, 'body_bytes_observed': size,
                            'advanced_bytes': size - sample['responses'][key]}
                           for key, size in current.items() if key in sample['responses']
                           and size - sample['responses'][key] >= TEST_ACTIVITY_MIN_BYTES]
                previous_at = sample.get('observed_at', -float('inf'))
                if (changes and 0 < observed - previous_at <= TEST_ACTIVITY_WINDOW
                        and now - sample['at'] <= TEST_ACTIVITY_WINDOW):
                    sample['evidence'] = {'source': 'test_http_response_body_progress',
                        'observed_at': observed, 'sample_seconds': round(observed - previous_at, 3),
                        'responses': sorted(changes, key=lambda row: row['advanced_bytes'], reverse=True)[:4]}
                elif (not current or any(size < sample['responses'].get(key, 0)
                                         for key, size in current.items())):
                    sample['evidence'] = None
                sample.update(responses=current, observed_at=observed)
            except (OSError, ValueError, TypeError, KeyError, AttributeError):
                sample.update(responses={}, evidence=None)
            sample['at'] = now
        evidence = sample['evidence']
        return (copy.deepcopy(evidence) if evidence and
                0 <= now - evidence['observed_at'] <= TEST_ACTIVITY_WINDOW else None)


def test_deadline_policy():
    return {'version': 6, 'default_seconds': DEFAULT_TEST_TIMEOUT,
            'scope_resolution': {'operation': 'library_enforced_not_a_test_total',
                'test': 'explicit_controller_cap_then_repository_contract_then_fallback',
                'suite': 'original_shared_hard_deadline_including_continuations',
                'declared_operations_without_test_total': 'defer_default_test_watchdog_to_suite',
                'unresolved_declarations': 'retain_fallback_and_report_gap'},
            'extended_seconds': SLOW_TEST_TIMEOUT, 'initial_extensions_per_test': 1,
            'evidence': ['test_process_data_file_progress', 'test_thread_computation_progress',
                         'test_http_response_body_progress'],
            'http_transfer': {'evidence': 'test_http_response_body_progress',
                'renewal_seconds': TEST_TRANSFER_GRACE, 'maximum_test_seconds': TEST_TRANSFER_MAX_TIMEOUT,
                'minimum_bytes_per_sample': TEST_ACTIVITY_MIN_BYTES,
                'requires_matching_owner_and_response': True, 'bounded_by_suite': True},
            'sample_interval_seconds': TEST_ACTIVITY_INTERVAL,
            'recent_window_seconds': TEST_ACTIVITY_WINDOW, 'minimum_bytes': TEST_ACTIVITY_MIN_BYTES,
            'computation_history_seconds': TEST_COMPUTATION_WINDOW,
            'computation_min_cpu_ratio': TEST_COMPUTATION_MIN_CPU_RATIO,
            'computation_min_locations': TEST_COMPUTATION_MIN_LOCATIONS,
            'computation_max_samples': TEST_COMPUTATION_MAX_SAMPLES,
            'computation_progress_retention_seconds': TEST_ACTIVITY_WINDOW,
            'maximum_extended_tests': 100, 'outer_deadlines_retained': True}


class _TestDeadlinePolicy:
    """One computation/file grace, then bounded leases for active HTTP transfers.

    Parent-owned state survives pytest/tox restarts. An interrupted extended
    invocation cannot acquire another allowance on a later continuation.
    Suite and repository deadlines remain enforced by their existing owners.
    """
    def __init__(self, root, timeout):
        self.root = root
        self.wall_budget_seconds = timeout
        self.suite_deadline = time.monotonic() + timeout
        self.samples = {}
        self.extensions = {}
        self.decisions = {}
        self.http_transfer = _HTTPTransferProgress(root)

    def _decision(self, active, identity, invocation, reason, seconds, observation=None):
        key = (identity, invocation)
        previous = self.decisions.get(key)
        if ((previous is None and len(self.decisions) < 100) or
                (previous is not None and (previous['seconds'], previous['reason']) != (seconds, reason))):
            record = {'nodeid': active['active_test'], 'session_key': identity[0],
                      'seconds': seconds, 'reason': reason}
            if observation is not None:
                record['observation'] = observation
            self.decisions[key] = record
            progress('test_timeout_decision', **record)
        active['timeout_decision'] = self.decisions.get(key, {
            'nodeid': active['active_test'], 'seconds': seconds, 'reason': reason,
            'observation_retained': False})

    def seconds(self, report_path, active, *, now=None):
        base = active.get('test_timeout_seconds', 0)
        policy = active.get('active_test_budget', {})
        started = active.get('active_test_started_at')
        if type(started) not in (int, float):
            return base
        now = time.monotonic() if now is None else now
        identity = (active.get('resume_key') or str(report_path), active['active_test'])
        invocation = (active.get('test_pid'), started)
        resolution = policy.get('resolution')
        if resolution in {'repository_timer', 'operation_limits_and_suite_deadline'}:
            self._decision(active, identity, invocation, resolution, 0, {
                'budget': copy.deepcopy(policy), 'suite_remaining_seconds': max(0, self.suite_deadline - now)})
            return 0
        if policy.get('scope') == 'test_call' and not policy.get('explicit'):
            phase_start = active.get('active_test_phase_started_at')
            if active.get('active_test_phase') != 'call' or type(phase_start) not in (int, float) or base <= 0:
                return 0
            limit = max(0.001, phase_start - started + base)
            if now - started >= limit:
                self._decision(active, identity, invocation, 'repository_call_limit', limit, {'budget': copy.deepcopy(policy)})
            return limit
        if not _extendible_test_deadline(base, policy):
            if base > 0 and now - started >= base:
                self._decision(active, identity, invocation, 'explicit_or_repository_limit', base,
                               {'budget': copy.deepcopy(policy)})
            return base
        extended = self.extensions.get(identity)
        transfer = (self.http_transfer.poll(report_path, active, now)
                    if now - started >= TEST_ACTIVITY_INTERVAL else None)
        if extended:
            if extended['_invocation'] != invocation:
                if now - started >= base:
                    self._decision(active, identity, invocation, 'extension_already_used', base)
                return base
            limit = extended['seconds']
            if now - started >= limit:
                ceiling = min(TEST_TRANSFER_MAX_TIMEOUT, self.suite_deadline - started)
                if transfer and now - started < ceiling and ceiling > limit:
                    # A lease starts at the previous deadline, not the current
                    # poll: delayed supervision cannot replenish elapsed time.
                    renewed = min(limit + TEST_TRANSFER_GRACE, ceiling)
                    if renewed > now - started:
                        receipt = {'seconds': renewed, 'elapsed_seconds': round(now - started, 3),
                                   'evidence': transfer}
                        extended.update(seconds=renewed, extension_count=extended['extension_count'] + 1,
                                        latest_transfer=receipt)
                        self._decision(active, identity, invocation, transfer['source'], renewed, receipt)
                        progress('test_timeout_extended', **{k: v for k, v in extended.items()
                                                            if not k.startswith('_')})
                        return renewed
                reason = ('suite_budget_exhausted' if now >= self.suite_deadline else
                          'http_transfer_limit_reached' if now - started >= TEST_TRANSFER_MAX_TIMEOUT else
                          'http_transfer_progress_unconfirmed')
                self._decision(active, identity, invocation, reason, limit,
                    {'elapsed_seconds': round(now - started, 3), 'http_transfer': transfer,
                     'maximum_test_seconds': TEST_TRANSFER_MAX_TIMEOUT})
            elif 'timeout_decision' not in active:
                decision = self.decisions.get((identity, invocation))
                if decision is not None:
                    active['timeout_decision'] = decision
            return limit
        # Fast tests incur no procfs scan. Keep bounded earlier file progress
        # so a transition to computation is not lost at the default deadline.
        if now - started < TEST_ACTIVITY_INTERVAL:
            return base
        slot = (str(report_path), active.get('test_pid'))
        owner = (identity, invocation, active.get('python_executable'), active.get('test_process_birth'),
                 active.get('test_thread', {}).get('native_id'), active.get('test_thread', {}).get('ident'))
        sample = self.samples.get(slot)
        if sample is None or sample['owner'] != owner:
            if len(self.samples) >= 256:
                self.samples.pop(next(iter(self.samples)))
            sample = {'owner': owner, 'at': now, 'files': _test_file_activity(invocation[0], self.root),
                      'evidence': None}
            self.samples[slot] = sample
        elif now - sample['at'] >= TEST_ACTIVITY_INTERVAL:
            files = _test_file_activity(invocation[0], self.root)
            changes = [{**value, 'advanced_bytes': value['position'] - sample['files'][key]['position']}
                       for key, value in files.items() if key in sample['files']
                       and value['position'] - sample['files'][key]['position'] >= TEST_ACTIVITY_MIN_BYTES
                       and value['io_bytes'] - sample['files'][key]['io_bytes'] >= TEST_ACTIVITY_MIN_BYTES]
            if changes and now - sample['at'] <= TEST_ACTIVITY_WINDOW:
                sample['evidence'] = {'source': 'test_process_data_file_progress', 'observed_at': now,
                                      'sample_seconds': round(now - sample['at'], 3),
                                      'files': sorted(changes, key=lambda v: v['advanced_bytes'], reverse=True)[:4]}
            sample.update(at=now, files=files)
        # Qualify progress while it happens, not only at the deadline. A test
        # may finish computation and enter a short network wait just before its
        # default budget expires. File/HTTP evidence already survives such a
        # transition; give computation the same bounded recent window.
        if (now - sample.get('computation_checked_at', -float('inf')) >= TEST_ACTIVITY_INTERVAL
                or now - started >= base):
            computation = {}
            candidate = _test_computation_evidence(report_path, active, now, sample['evidence'],
                                                   observation=computation)
            sample.update(computation_checked_at=now, computation_observation=computation)
            if candidate:
                # The source sample's timestamp is authoritative. Re-reading
                # a receipt must never refresh its eligibility window.
                sample['computation_evidence'] = candidate
            elif computation.get('reason') not in {
                    'insufficient_test_thread_cpu', 'insufficient_distinct_locations'}:
                sample.pop('computation_evidence', None)
        if now - started < base:
            return base
        evidence = sample['evidence']
        observation = {'elapsed_seconds': round(now - started, 3),
                       'suite_remaining_seconds': round(max(0, self.suite_deadline - now), 3)}
        if evidence and now - evidence['observed_at'] <= TEST_ACTIVITY_WINDOW:
            evidence = {k: v for k, v in evidence.items() if k != 'observed_at'}
            observation['file_progress'] = evidence
        else:
            observation['computation'] = sample['computation_observation']
            evidence = sample.get('computation_evidence')
            if evidence and 0 <= now - evidence['observed_at'] <= TEST_ACTIVITY_WINDOW:
                observation['computation_progress'] = {
                    **evidence, 'age_seconds': round(now - evidence['observed_at'], 3)}
            else:
                evidence = None
        if transfer:
            evidence = transfer
            observation['http_transfer'] = transfer
        # Generic computation/file progress only earns this first grace.
        # Keep the record bounded by declining further extensions after 100.
        limit = SLOW_TEST_TIMEOUT
        if (now < self.suite_deadline and limit > base and evidence
                and len(self.extensions) < 100):
            record = {'nodeid': active['active_test'], 'session_key': identity[0],
                      'python': active.get('python_executable'), 'environment': active.get('python_prefix'),
                      'session': active.get('native_session'), 'original_seconds': base, 'seconds': limit,
                      'elapsed_seconds': round(now - started, 3), 'extension_count': 1,
                      'suite_remaining_seconds': round(self.suite_deadline - now, 3),
                      'evidence': evidence,
                      '_invocation': invocation}
            self.extensions[identity] = record
            self._decision(active, identity, invocation, evidence['source'], limit, observation)
            progress('test_timeout_extended', **{k: v for k, v in record.items() if not k.startswith('_')})
            return limit
        reason = ('suite_budget_exhausted' if now >= self.suite_deadline else
                  'extension_limit_reached' if len(self.extensions) >= 100 else 'insufficient_progress')
        self._decision(active, identity, invocation, reason, base, observation)
        return base

    def report(self):
        return {'test_timeout_policy': test_deadline_policy(),
                'controller_wall_budget_seconds': self.wall_budget_seconds,
                'test_timeout_decisions': list(self.decisions.values()), 'test_timeout_extensions': [
            {k: v for k, v in record.items() if not k.startswith('_')} for record in self.extensions.values()]}


def _test_deadline(report_path, policy=None):
    saved = _read_test_report(report_path) or {}
    for active in _active_test_reports(report_path, saved):
        started = active.get('active_test_started_at')
        # Use one instant for renewal and expiry. Reading a receipt may cross
        # the boundary; a later clock read must not kill a still-renewable test.
        now = time.monotonic()
        seconds = policy.seconds(report_path, active, now=now) if policy else active.get('test_timeout_seconds', 0)
        if (isinstance(started, (int, float)) and isinstance(seconds, (int, float))
                and seconds > 0 and now - started >= seconds):
            return {**active, 'test_timeout_seconds': seconds,
                    '_aggregate_snapshot': {**saved, 'active_test': active['active_test']}}
    return None


_CASE_COUNTS = ('completed', 'passed', 'failed', 'errors', 'skipped', 'xfailed', 'xpassed', 'timed_out_tests')


def _append_case(root, key, record):
    if not re.fullmatch(r'[a-f0-9]{64}', key):
        raise ValueError('Invalid pytest continuation identity')
    root.mkdir(exist_ok=True)
    record = {field: value for field, value in record.items()
              if field in {*_CASE_COUNTS, 'nodeid', 'failures', 'skip_reasons', 'timeouts',
                           'failures_truncated', 'skip_reasons_truncated', 'timeouts_truncated'} and value}
    with (root / (key + '.jsonl')).open('a+b') as stream:
        # Remove only an interrupted final append before adding another row.
        end = stream.seek(0, os.SEEK_END)
        if end:
            stream.seek(end - 1)
            if stream.read(1) != b'\n':
                position = end
                while position:
                    start = max(0, position - 8192)
                    stream.seek(start)
                    block = stream.read(position - start)
                    newline = block.rfind(b'\n')
                    if newline >= 0:
                        stream.truncate(start + newline + 1)
                        break
                    position = start
                else:
                    stream.truncate(0)
        # Only a terminal test result is committed. Partial call/teardown
        # results from other workers killed with the stalled one are retried.
        stream.write((_json_text(record) + '\n').encode('utf-8'))


def _read_cases(root, key):
    if not re.fullmatch(r'[a-f0-9]{64}', key):
        raise ValueError('Invalid pytest continuation identity')
    path = root / (key + '.jsonl')
    records = {}
    if path.is_file():
        with path.open('rb') as stream:
            for line in stream:
                # A process-group kill may interrupt its last append. An
                # incomplete record is not committed and must execute again.
                if not line.endswith(b'\n'):
                    break
                record = json.loads(line)
                records[record['nodeid']] = record
    return records


def _apply_case_ledger(report, root, *, counts_only=False):
    key = report.get('resume_key')
    if not key:
        return report
    records = list(_read_cases(root / 'case-results', key).values())
    result = dict(report)
    for field in _CASE_COUNTS:
        result[field] = sum(record.get(field, 0) for record in records)
    result['errors'] += report.get('collection_errors', 0)
    result['skipped'] += report.get('collection_skipped', 0)
    if counts_only:
        return result
    _record_test_outcomes(result, records)
    for field in ('failures', 'skip_reasons', 'timeouts'):
        # Collection failures do not have a terminal test record.
        items = [item for item in report.get(field, []) if item.get('phase') == 'collect']
        items += [item for record in records for item in record.get(field, [])]
        result[field] = (_merge_skip_reasons(items) if field == 'skip_reasons' else
                         _sample_failures(items) if field == 'failures' else items[:100])
        result[field + '_truncated'] = (field != 'skip_reasons' and len(items) > 100) or any(
            record.get(field + '_truncated') for record in records)
    result['per_test_timed_out'] = result['timed_out_tests'] > 0
    if result['timeouts']:
        result['timeout_test'] = result['timeouts'][0]['nodeid']
        result['timeout_context'] = result['timeouts'][0].get('timeout_context', {})
        result['test_timeout_seconds'] = result['timeouts'][0]['seconds']
    return json.loads(_serialize_test_report(result))


class _CommandOutputCapture:
    """Spool originals independently of JSON tails, without changing child I/O.

    Anonymous files stay open until this invocation's output is archived.
    Disk failures remain evidence failures; they must not kill the test or turn
    a bounded preview into a supposedly complete original.
    """
    def __init__(self, root):
        self.root = root
        self.streams = {}
        self.sizes = {'stdout': 0, 'stderr': 0}
        self.error = None

    def __enter__(self):
        try:
            for name in self.sizes:
                self.streams[name] = tempfile.TemporaryFile(mode='w+b', dir=self.root)
        except OSError as exc:
            self.error = type(exc).__name__ + ': ' + str(exc)
        return self

    def __exit__(self, *args):
        for stream in self.streams.values():
            try:
                stream.close()
            except OSError as exc:
                self.error = type(exc).__name__ + ': ' + str(exc)

    def write(self, name, data):
        self.sizes[name] += len(data)
        if self.error:
            return
        try:
            if self.streams[name].write(data) != len(data):
                raise OSError('Incomplete process output write')
        except OSError as exc:
            self.error = type(exc).__name__ + ': ' + str(exc)

    def parts(self, name):
        if self.error:
            raise ValueError('Original process output unavailable: ' + self.error)
        stream = self.streams[name]
        stream.flush()
        if stream.tell() != self.sizes[name]:
            raise ValueError('Original process output size mismatch')
        stream.seek(0)
        decoder = codecs.getincrementaldecoder('utf-8')(errors='replace')
        pending = ''
        while True:
            data = stream.read(65536)
            pending += decoder.decode(data, final=not data)
            # Preserve CR progress updates, UTF-8, and credentials crossing
            # reads. Do not redact arbitrary transport chunks independently.
            boundary = max(pending.rfind('\n'), pending.rfind('\r')) + 1
            if boundary:
                yield _http_redact(pending[:boundary])
                pending = pending[boundary:]
            if len(pending) > 4_000_000:
                raise ValueError('Process output line exceeds safe redaction buffer')
            if not data:
                yield _http_redact(pending)
                break


def _archive_command_output(result, capture, argv, *, destination, cwd, invocation, crash=None):
    """Archive ordinary failures and truncated streams with process ownership.

    A shell child's error is not necessarily an exception owned by a test.
    Preserve all received bytes without fabricating a test result or exit code.
    """
    complete = not (capture.error or result.get('drain_truncated'))
    def originals():
        for name in ('stdout', 'stderr'):
            yield '\n--- Controller process ' + name + ' ---\n'
            yield from capture.parts(name)
    failure = crash[1] if crash else {}
    identity = _archive_failure(failure.get('nodeid', '<process-output>'), failure.get('phase', 'process'),
        failure.get('outcome', 'observed'), '', [],
        destination=destination, source_complete=complete, original_parts=originals(),
        owner={'command': argv, 'cwd': cwd, 'invocation': invocation,
               'invocation_id': result.get('invocation_id'),
               'python': failure.get('python'), 'environment': failure.get('environment'),
               **({'process_crash': failure['process_crash']} if failure else {}), 'reporter_python': sys.executable,
               'error_ownership': 'unverified', 'capture_scope': 'controller_process_output',
               'returncode': result.get('returncode'), 'timed_out': result.get('timed_out', False)})
    reference = {'diagnostic_id': identity, 'complete': bool(identity) and complete,
                 'scope': 'controller_process_output', 'bytes': dict(capture.sizes),
                 'invocation': invocation}
    if not reference['complete']:
        reference['error'] = capture.error or _REPORT.get('diagnostic_archive_error') or 'Process output archive unavailable'
    return reference


def fatal_test_site(result, report):
    """Read the faulting Python thread from a serial test process's stderr."""
    code = result.get('returncode')
    if (type(code) is not int or code >= 0 or result.get('timed_out') or result.get('cancelled')
            or (result.get('container_state') or {}).get('OOMKilled')
            or report.get('parallel') is not False or report.get('report_complete') is not False
            or not isinstance(report.get('active_test'), str) or not report['active_test']
            or result.get('process_invocations', 1) != 1):
        return None
    signals = {'SIGABRT': 'Aborted', 'SIGBUS': 'Bus error', 'SIGFPE': 'Floating point exception',
               'SIGILL': 'Illegal instruction', 'SIGSEGV': 'Segmentation fault'}
    number = {'SIGABRT': 6, 'SIGBUS': 7, 'SIGFPE': 8, 'SIGILL': 4, 'SIGSEGV': 11} if (
        result.get('container_state')) else {s: getattr(signal, s, None) for s in signals}
    name = next((s for s in signals if number[s] == -code), None)
    stderr = result.get('stderr') or ''
    if not name or not isinstance(stderr, str):
        return None
    header = 'Fatal Python error: ' + signals[name]
    lines = stderr.splitlines()
    # Never join a stale header with another process or another thread's stack.
    headers = [i for i, line in enumerate(lines) if line.startswith('Fatal Python error: ')]
    if len(headers) != 1 or lines[headers[0]].rstrip() != header:
        return None
    ident = report.get('active_thread_ident') or (report.get('test_thread') or {}).get('ident')
    current = [i for i in range(headers[0] + 1, len(lines)) if
               re.fullmatch(r'Current thread (0x[\da-fA-F]+) \(most recent call first\):', lines[i])]
    if len(current) != 1 or int(lines[current[0]].split()[2], 16) != ident:
        return None
    frames = []
    for line in lines[current[0] + 1:current[0] + 9]:
        match = re.fullmatch(r'  File "([^"\x00-\x1f]{1,1024})", line ([1-9]\d{0,8}) in ([^\x00-\x1f]{1,256})', line)
        if not match:
            break
        frames.append({'file': match[1], 'line': int(match[2]), 'function': match[3]})
    if frames:
        return {'signal': name, 'returncode': code, 'nodeid': report['active_test'],
                'test_phase': report.get('active_test_phase'), 'frames': frames}


def crash_site_detail(site):
    frame = site['frames'][0]
    return (f"{site['signal']} (returncode={site['returncode']}) during {site.get('test_phase') or 'test'} "
            f"of {site['nodeid']} at {frame['file']}:{frame['line']} in {frame['function']}"
            + ('\n' + frame['source_line'] if frame.get('source_line') else ''))


def _crash_source_lines(site, root, manifest):
    """Bind reported lines only to original regular files with matching bytes."""
    if not manifest:
        return
    with SourceTree(root) as tree:
        for frame in site['frames'][:3]:
            path = Path(frame['file'])
            if not path.is_absolute() or not _is_relative_to(path, root) or path.suffix != '.py':
                continue
            relative = path.relative_to(root).as_posix()
            if '.git' in PurePosixPath(relative).parts:
                continue
            expected = manifest.get('files', {}).get(relative, {}).get('sha256')
            if not expected:
                continue
            try:
                data = tree.read_bytes(relative, limit=1024 * 1024)
                if hashlib.sha256(data).hexdigest() == expected:
                    line = data.splitlines()[frame['line'] - 1].decode('utf-8')
                    frame.update(source_line=_http_redact(line.strip()[:512]), source_sha256=expected)
            except (OSError, ValueError, IndexError):
                continue


def _observed_crash_case(result, root, env, manifest):
    if (not env.get('REPO_ENV_PYTEST_LEDGER') or env.get('REPO_ENV_NATIVE_REPORTS')
            or type(result.get('returncode')) is not int or result['returncode'] >= 0
            or result.get('timed_out') or result.get('drain_truncated')):
        return None
    saved = _read_test_report(root / 'report.json') or {}
    key = saved.get('resume_key')
    if (not result.get('invocation_id') or result['invocation_id'] != saved.get('active_invocation_id')
            or not result.get('invocation_pid') or result['invocation_pid'] != saved.get('test_pid')
            or saved.get('mode') != 'run' or saved.get('session_role') != 'test'
            or saved.get('active_test_phase') != 'call' or saved.get('unique_test_ids') is not True
            or not re.fullmatch('[a-f0-9]{64}', key or '')
            or not re.fullmatch('[a-f0-9]{64}', saved.get('selection_sha256') or '')
            or not re.fullmatch('[a-f0-9]{64}', saved.get('crash_collection_sha256') or '')
            or saved.get('infrastructure_error') or saved.get('collection_errors')
            or saved.get('repository_suite_timeout')):
        return None
    site = fatal_test_site(result, saved)
    if not site:
        return None
    try:
        selected = json.loads(_bounded_text(root / 'collection.json', 16_000_000))
        if (not isinstance(selected, list) or len(selected) != saved.get('collected')
                or not all(isinstance(node, str) for node in selected) or len(set(selected)) != len(selected)
                or site['nodeid'] not in selected or
                hashlib.sha256(b''.join(node.encode() + b'\0' for node in selected)).hexdigest() != saved['selection_sha256']):
            return None
        committed = _read_cases(root / 'case-results', key)
        if site['nodeid'] in committed or not committed.keys() <= set(selected):
            return None
    except (ValueError, OSError, KeyError):
        return None
    try:
        _crash_source_lines(site, Path(env['REPO_ENV_SOURCE_ROOT']), manifest)
    except OSError:
        pass  # Source verification separately gates restart and final acceptance.
    failure = {'nodeid': site['nodeid'], 'phase': 'crash', 'outcome': 'failed',
               'python': saved.get('python_executable'), 'environment': saved.get('python_prefix'),
               'occurrences': 1, 'process_crash': site, 'traceback': crash_site_detail(site)}
    return saved, failure


def _continuation_health(result, nodeid, recovery_checks, deadline):
    """Recheck the resources shared by the next invocation within the suite deadline."""
    resources = result.get('timeout_context', {}).get('resources', {})
    cgroup = resources.get('after_cleanup', {}).get('cgroup', {})
    pids_max = cgroup.get('pids.max')
    reason = None
    if resources.get('survivor_count'):
        reason = 'Processes from the timed-out invocation remain after cleanup.'
    elif sys.platform.startswith('linux') and not resources.get('after_cleanup', {}).get('available'):
        reason = 'Could not verify process cleanup after timeout.'
    elif isinstance(pids_max, int) and cgroup.get('pids.current', 0) >= pids_max:
        reason = 'No PID capacity after timeout cleanup.'
    checks = []
    for check in recovery_checks:
        if reason:
            break
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            reason = 'Suite deadline reached before recovery verification.'
            break
        if check.get('argv'):
            probe = command(check['argv'], cwd=check['cwd'], env={**os.environ, **check['env']},
                            timeout=min(remaining, 60), output_limit=2400)
            verified = probe.get('returncode') == 0 and not probe.get('timed_out')
        else:
            probe, verified = {'stderr': 'No matching controller-owned session probe.'}, False
        checks.append({'step': check['id'], 'verified': verified,
                       **{k: probe[k] for k in ('returncode', 'timed_out', 'stderr') if k in probe}})
        if not verified:
            reason = 'Shared browser session could not be verified after timeout.'
    return {'nodeid': nodeid, 'restart_allowed': reason is None, 'checks': checks,
            **({'reason': reason} if reason else {})}


def _command_with_test_continuation(argv, *, root, timeout, env, test_deadlines=None,
                                    crash_manifest=None, recovery_checks=(), **kwargs):
    """Kill a stalled group, account for that case, then run remaining pytest items.

    The total command deadline is shared by every restart. No source, test
    arguments or collection identity are changed. Evidence-backed per-test
    extensions are bounded by the original command deadline.
    """
    started = time.monotonic()
    env = dict(env)
    outputs = {'stdout': '', 'stderr': ''}
    stream_truncated = {'stdout': False, 'stderr': False}
    cleanup_observations = {}
    archive_errors = []
    output_archives = []
    diagnostic_archives = []
    recovery_history = []
    crash_count = 0
    first_crash = None
    crash_snapshot = None
    restarts, invocations, any_truncated = 0, 0, False
    on_output = kwargs.pop('on_output', None)
    on_progress = kwargs.pop('on_progress', None)
    if on_progress is not None:
        # The command clock restarts with each process; the suite clock does not.
        kwargs['on_progress'] = lambda elapsed: on_progress(round(time.monotonic() - started, 3))
    while True:
        invocations += 1
        if test_deadlines:
            test_deadlines.samples.clear()
        env['REPO_ENV_CONTINUATION_ATTEMPT'] = str(restarts)
        # A counter alone is ambiguous across commands that share a report
        # directory. Descendants inherit this identity through native adapters.
        env['REPO_ENV_INVOCATION_ID'] = os.urandom(16).hex()
        with _CommandOutputCapture(root) as capture:
            def observe_output(name, data):
                capture.write(name, data)
                if on_output is not None:
                    on_output(name, data)
            result = command(argv, timeout=max(0.001, timeout - (time.monotonic() - started)),
                             env=env, on_output=observe_output, **kwargs)
            result['invocation_id'] = env['REPO_ENV_INVOCATION_ID']
            result['invocation'] = restarts
            # Freeze process/worker observations before timeout continuation,
            # native cleanup or the enclosing TemporaryDirectory removes them.
            destination = env.get('REPO_ENV_DIAGNOSTIC_DIR') or os.environ.get('REPO_ENV_DIAGNOSTIC_DIR')
            diagnostics = (_archive_process_diagnostics(result, root, argv, destination=destination,
                           cwd=kwargs.get('cwd'), invocation=restarts) if destination else None)
            if diagnostics is not None:
                diagnostic_archives.append(diagnostics)
                if not diagnostics['complete']:
                    archive_errors.extend(diagnostics['errors'])
            _reconcile_repository_timeout(result, root)
            if result.get('per_test_timed_out') and 'resources' not in result.get('timeout_context', {}):
                after, tasks = _resource_snapshot()
                remaining = _invocation_tasks(tasks, result.get('invocation_pid'), result['invocation_id'])
                result.setdefault('timeout_context', {})['resources'] = {
                    'before_cleanup': {'available': False, 'reason': 'Runner terminated before controller sampling.'},
                    'after_cleanup': after, 'survivor_count': len(remaining),
                    'survivors': [tasks[pid] for pid in sorted(remaining)[:24]]}
            snapshot = _retain_timeout_diagnostics(result, root)
            crash = _observed_crash_case(result, root, env, crash_manifest)
            failure = None
            reference = None
            if result.get('per_test_timed_out'):
                failure = _timeout_failure(result, diagnostic_dir=env.get('REPO_ENV_DIAGNOSTIC_DIR'),
                                           output_capture=capture)
                if failure.get('diagnostic_archive_complete') is False:
                    archive_errors.append(failure['diagnostic_archive_error'])
                reference = result.get('timeout_context', {}).get('output_archive')
            elif (result.get('returncode') not in (None, 0) or result.get('timed_out')
                  or result.get('output_truncated') or restarts or diagnostics is not None):
                if destination:
                    reference = _archive_command_output(result, capture, argv, destination=destination,
                        cwd=kwargs.get('cwd'), invocation=restarts, crash=crash)
                    if not reference['complete']:
                        archive_errors.append(reference['error'])
            if reference:
                # Freeze this invocation's preview before concatenating tails
                # or restarting. Only the diagnostic_id names the full original.
                preview = _http_redact('\n'.join(str(result.get(k, '')) for k in ('stdout', 'stderr')))
                output_archives.append(dict(reference, invocation=restarts,
                    invocation_id=result['invocation_id'], diagnostic={
                        'scope': 'command_tree', 'text': _diagnostic_excerpt(preview, 12000),
                        'sha256': hashlib.sha256(preview.encode()).hexdigest(), 'sha256_scope': 'preview_source',
                        'truncated': bool(result.get('output_truncated')) or len(preview) > 12000}))
        if env.get('REPO_ENV_NATIVE_REPORTS'):
            for observation in _restore_tox_native_cleanup(root, env.get('REPO_ENV_SOURCE_ROOT')):
                cleanup_observations[(observation.get('receipt'), observation.get('source'))] = observation
        for field in outputs:
            combined = outputs[field] + result.get(field, '')
            stream_truncated[field] |= len(combined) > OUTPUT_LIMIT or bool(
                result.get(field + '_truncated', result.get('output_truncated', False)))
            any_truncated |= len(combined) > OUTPUT_LIMIT
            outputs[field] = combined[-OUTPUT_LIMIT:]
        any_truncated |= bool(result.get('output_truncated'))
        key = result.get('timeout_session_key')
        if crash:
            saved, failure = crash
            crash_snapshot = saved
            key, nodeid = saved['resume_key'], failure['nodeid']
            if reference:
                failure.update(diagnostic_id=reference['diagnostic_id'],
                               diagnostic_archive_complete=reference['complete'])
            crash_count += 1
            first_crash = first_crash or failure['process_crash']
            _append_case(root / 'case-results', key, {'nodeid': nodeid, 'completed': 1,
                         'failed': 1, 'failures': [failure]})
            if crash_manifest:
                checked = verify_tree(Path(env['REPO_ENV_SOURCE_ROOT']), crash_manifest,
                                      require_generated_copies=True)
                if checked.get('ok') is not True:
                    result['continuation_error'] = 'Source integrity verification failed before crash continuation.'
                    result['continuation_integrity'] = checked
                    break
            env['REPO_ENV_CRASH_RESUME_SCOPE'] = key + ':' + saved['selection_sha256']
            env['REPO_ENV_CRASH_COLLECTION'] = saved['crash_collection_sha256']
        elif not result.get('per_test_timed_out') or not key:
            if result.get('per_test_timed_out') and snapshot is not None:
                # Runners without pytest's continuation ledger still need a
                # terminal timeout outcome. Keep the suite incomplete: we
                # cannot safely restart its remaining items.
                nodeid, seconds = result['timeout_test'], result['test_timeout_seconds']
                snapshot['completed'] = snapshot.get('completed', 0) + 1
                snapshot['timed_out_tests'] = snapshot.get('timed_out_tests', 0) + 1
                snapshot['report_complete'] = False
                snapshot.setdefault('failures', []).append(failure)
                snapshot.setdefault('timeouts', []).append({'nodeid': nodeid, 'seconds': seconds,
                    'timeout_context': result.get('timeout_context', {})})
            break
        else:
            nodeid = result['timeout_test']
            ledger = root / 'case-results'
            previous = _read_cases(ledger, key).get(nodeid, {})
            if previous.get('timed_out_tests'):
                result['continuation_error'] = 'Timed-out test was unexpectedly selected again.'
                break
            seconds = result['test_timeout_seconds']
            context = result.get('timeout_context', {})
            _append_case(ledger, key, {'nodeid': nodeid, 'completed': 1, 'timed_out_tests': 1,
                                      'failures': [failure], 'timeouts': [{'nodeid': nodeid, 'seconds': seconds,
                                                                        'timeout_context': context}]})
        if any(item.get('status') == 'refused' for item in cleanup_observations.values()):
            result['continuation_error'] = 'Native source cleanup was refused; remaining tests cannot safely restart.'
            break
        if result.get('per_test_timed_out'):
            health = _continuation_health(result, nodeid, recovery_checks, started + timeout)
            recovery_history.append(health)
            reason = health.get('reason')
            if reason:
                result.update(continuation_error=reason, infrastructure_error='timeout_recovery_failed',
                              report_complete=False)
                if env.get('REPO_ENV_NATIVE_REPORTS'):
                    snapshot, _ = _native_reports(root)
                elif snapshot is not None:
                    snapshot = _apply_case_ledger(snapshot, root)
                break
        if not restarts and env.get('REPO_ENV_NATIVE_REPORTS'):
            receipts = (snapshot or {}).get('test_sources', {}).get('generated_sources', [])
            preparation = receipts[0].get('native_preparation') if receipts and isinstance(receipts[0], dict) else None
            if isinstance(preparation, dict) and all(isinstance(r, dict) and r.get('phase') == 'before_test_discovery'
                    and r.get('verified_after_discovery') is True and r.get('native_preparation') == preparation
                    for r in receipts):
                raw = _json_text(preparation).encode('utf-8')
                if len(raw) <= 16000000:
                    try:
                        with (root / 'initial-native-preparation.json').open('xb') as stream:
                            stream.write(raw)
                    except OSError as exc:
                        result['continuation_error'] = 'Could not retain the initial native preparation ledger: ' + str(exc)
                        break
                    env['REPO_ENV_INITIAL_PREPARATION_SHA256'] = hashlib.sha256(raw).hexdigest()
        if time.monotonic() - started >= timeout:
            result['timed_out'] = True
            result['timeout_reason'] = 'total'
            break
        restarts += 1
        progress('run', continuation='restart_remaining_tests', **(
            {'crashed_test': nodeid, 'signal': failure['process_crash']['signal'], 'crashed_tests': crash_count}
            if crash else {'timeout_test': nodeid, 'timed_out_tests': restarts - crash_count}))
        # Old worker snapshots must not trip the watchdog of the new process.
        paths = list(root.glob('worker-*.json')) + list(root.glob('process-*/worker-*.json'))
        for path in paths:
            try:
                path.unlink()
            except FileNotFoundError:
                pass
        for path in [root / 'report.json', *root.glob('process-*/report.json')]:
            if path.is_file():
                saved = _read_test_report(path) or {}
                saved['active_test'] = None
                path.write_text(_serialize_test_report(saved), encoding='utf-8')
    result.update(outputs, duration_seconds=round(time.monotonic() - started, 3),
                  continuation_restarts=restarts, process_invocations=invocations, output_truncated=any_truncated)
    result.update({key + '_truncated': value for key, value in stream_truncated.items()})
    if output_archives:
        result['process_output_archives'] = output_archives
    if crash_count:
        result.update(crashed_tests=crash_count, first_process_crash=first_crash,
                      last_invocation_returncode=result.get('returncode'))
        final_report = snapshot or _read_test_report(root / 'report.json') or {}
        if (final_report.get('selection_sha256') != crash_snapshot['selection_sha256']
                or final_report.get('resume_key') != crash_snapshot['resume_key']
                or final_report.get('observation_error')):
            reason = final_report.get('observation_error') or 'Original pytest selection unavailable after crash continuation.'
            snapshot = dict(crash_snapshot, active_test=None, report_complete=False)
            _observation_error(snapshot, reason)
            result['continuation_error'] = reason
        if result.get('returncode') in (0, 5):
            result['returncode'] = 1
    if diagnostic_archives:
        result['process_diagnostic_archives'] = diagnostic_archives
    if recovery_history:
        result['continuation_health'] = recovery_history
    if test_deadlines:
        result.update(test_deadlines.report())
    if cleanup_observations:
        result['native_cleanup'] = list(cleanup_observations.values())
    if archive_errors:
        result.update(diagnostic_archive_complete=False,
                      diagnostic_archive_error='; '.join(dict.fromkeys(archive_errors))[:2000])
    return result, snapshot


def _timeout_failure(result, *, diagnostic_dir=None, output_capture=None):
    context = result.get('timeout_context', {})
    stack_source = result.pop('_timeout_stack_source', None)
    seconds = result['test_timeout_seconds']
    failure = {'nodeid': result['timeout_test'], 'phase': 'timeout', 'outcome': 'timeout',
            'python': result.get('timeout_python'), 'environment': result.get('timeout_environment'),
            'traceback': f'TestTimeout: exceeded {seconds} seconds\n' + context.get('stack', context.get('stack_head', '')),
            'occurrences': 1, 'http_evidence': copy.deepcopy(context.get('http_evidence', {})),
            'child_process_evidence': copy.deepcopy(context.get('child_process_evidence', {})),
            'captured_sections': copy.deepcopy(context.get('captured_sections', [])),
            'capture_limitations': ['Only process output already received by the controller survives a kill; '
                                   'pytest buffers and other workers may not be attributable to this item.'],
            'timeout_context': copy.deepcopy({k: v for k, v in context.items()
                                             if k not in {'http_evidence', 'captured_sections', 'stack'}})}
    output_complete = output_capture is not None and output_capture.error is None
    if output_capture is not None:
        failure['timeout_context']['process_output_capture'] = {
            'scope': 'controller_process_output', 'bytes': dict(output_capture.sizes),
            'complete': output_complete, 'error': output_capture.error}
        for item in failure['captured_sections']:
            name = item['name'][len('Controller process '):]
            if name in output_capture.sizes:
                item['truncated'] = output_capture.sizes[name] > OUTPUT_LIMIT
    sections = [(item['name'], item.get('content', '')) for item in failure['captured_sections']]
    sections.append(('Timeout observation', _json_text({
        'timeout_context': failure['timeout_context'], 'http_evidence': failure['http_evidence'],
        'capture_limitations': failure['capture_limitations']})))
    def originals():
        if stack_source is not None:
            yield f'TestTimeout: exceeded {seconds} seconds\n'
            yield from _timeout_stack_parts(stack_source)
        else:
            yield failure['traceback']
        for name, content in sections:
            yield '\n\n--- ' + name + ' ---\n'
            stream = name[len('Controller process '):]
            if output_complete and name in ('Controller process stdout', 'Controller process stderr'):
                yield from output_capture.parts(stream)
            else:
                yield content
    complete = not ((result.get('output_truncated') and not output_complete) or result.get('drain_truncated')
                    or (output_capture is not None and output_capture.error)
                    or context.get('stack_truncated') or result.get('timeout_diagnostic_error')
                    or (context.get('stack_preview_truncated') and stack_source is None)
                    or (not context.get('stack') and context.get('stack_head_truncated'))
                    or (not output_complete and any(item.get('truncated') for item in failure['captured_sections'])))
    destination = diagnostic_dir or os.environ.get('REPO_ENV_DIAGNOSTIC_DIR')
    diagnostic_id = _archive_failure(failure['nodeid'], 'timeout', 'timeout', failure['traceback'], sections,
        source_complete=complete, destination=destination, original_parts=originals(), owner={
            'python': failure['python'], 'environment': failure['environment'],
            'command': None, 'session': result.get('timeout_session'),
            'resume_key': context.get('owner', {}).get('resume_key'),
            'invocation_id': result.get('invocation_id'),
            'invocation': result.get('invocation'),
            'reporter_python': sys.executable, 'error_ownership': 'controller_observed_test_timeout',
            'capture_scope': 'controller_observed_at_deadline'})
    if diagnostic_id:
        failure['diagnostic_id'] = diagnostic_id
        if output_complete:
            context['output_archive'] = {'diagnostic_id': diagnostic_id, 'complete': True,
                                        'scope': 'controller_process_output', 'bytes': dict(output_capture.sizes)}
            failure['timeout_context']['output_archive'] = dict(context['output_archive'])
        if stack_source is not None:
            context['stack_archive'] = {'diagnostic_id': diagnostic_id, 'complete': True,
                                       'bytes': stack_source['size'] - stack_source['offset']}
            failure['timeout_context']['stack_archive'] = dict(context['stack_archive'])
            failure['traceback_truncated'] = bool(context.get('stack_preview_truncated'))
    elif destination:
        failure.update(diagnostic_archive_complete=False,
            diagnostic_archive_error=_REPORT.get('diagnostic_archive_error') or
                                     'Original timeout evidence could not be archived')
    return failure


def _reconcile_repository_timeout(result, root):
    """Account for a runner-owned hard exit before our longer watchdog fires.

    This adapter requires a recorded live timer, its elapsed deadline, matching
    item/process/session and pytest-timeout's stack dump. Unknown exits, signals,
    complete reports and ambiguous worker deaths are never guessed or resumed.
    """
    if result.get('per_test_timed_out') or result.get('timed_out') or result.get('returncode') != 1:
        return
    output = str(result.get('stdout', '')) + '\n' + str(result.get('stderr', ''))
    if not re.search(r'(?m)^\+{3,} Timeout \+{3,}\s*$', output) or 'Stack of ' not in output:
        return
    candidates = []
    paths = [root / 'report.json', *islice(root.glob('process-*/report.json'), 256)]
    for path in paths:
        saved = _read_test_report(path) or {}
        if saved.get('report_complete') or saved.get('parallel') or not saved.get('active_test'):
            continue
        receipt = saved.get('repository_timeout', {})
        seconds, started = receipt.get('seconds'), receipt.get('started_at')
        key = saved.get('resume_key')
        if (receipt.get('source') != 'pytest-timeout' or receipt.get('method') != 'thread'
                or receipt.get('nodeid') != saved['active_test']
                or receipt.get('test_pid') != saved.get('test_pid')
                or not isinstance(key, str) or not re.fullmatch('[a-f0-9]{64}', key)
                or receipt.get('session_key') != key
                or type(seconds) not in (int, float) or not 0 < seconds <= 7200
                or type(started) not in (int, float) or not 0 <= time.monotonic() - started
                or time.monotonic() - started + 0.05 < seconds
                or saved['active_test'] in _read_cases(root / 'case-results', key)):
            continue
        candidates.append((saved, receipt))
    if len(candidates) != 1:
        if candidates:
            result['external_timeout_observation'] = {'status': 'ambiguous', 'candidates': len(candidates),
                'instruction': 'Multiple incomplete sessions match; no timeout identity or continuation inferred.'}
        return
    saved, receipt = candidates[0]
    result.update(per_test_timed_out=True, timeout_reason='repository_test_timeout',
        timeout_test=saved['active_test'], timeout_session_key=saved['resume_key'],
        timeout_python=saved.get('python_executable'), timeout_environment=saved.get('python_prefix'),
        timeout_session=copy.deepcopy(saved.get('native_session')),
        test_timeout_seconds=receipt['seconds'], timeout_snapshot=saved,
        timeout_http_path=saved.get('http_snapshot_path'),
        timeout_owner={key: saved.get(key) for key in (
            'active_test', 'active_test_started_at', 'test_pid', 'resume_key')},
        timeout_context={'source': 'pytest-timeout', 'method': 'thread',
            'policy': receipt, 'stack': _http_redact(output[-OUTPUT_LIMIT:]),
            'stack_truncated': len(output) > OUTPUT_LIMIT,
            'runtime_capabilities': saved.get('runtime_capabilities', [])})


def _stack_file_identity(info):
    return (info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns)


@contextmanager
def _open_timeout_stack(source):
    path = Path(source['path'])
    if path.is_symlink() or not _is_relative_to(path.resolve(), Path(source['root']).resolve()):
        raise ValueError('Timeout stack is outside the controller report directory')
    descriptor = os.open(str(path), os.O_RDONLY | os.O_NONBLOCK | getattr(os, 'O_NOFOLLOW', 0))
    with os.fdopen(descriptor, 'rb') as stream:
        info = os.fstat(stream.fileno())
        if not stat.S_ISREG(info.st_mode) or _stack_file_identity(info) != source['identity']:
            raise ValueError('Original timeout stack changed before archival')
        yield stream
        if _stack_file_identity(os.fstat(stream.fileno())) != source['identity']:
            raise ValueError('Original timeout stack changed during archival')


def _timeout_stack_parts(source):
    """Read the entire frozen test range, preserving UTF-8 and redaction boundaries."""
    with _open_timeout_stack(source) as stream:
        stream.seek(source['offset'])
        remaining = source['size'] - source['offset']
        decoder = codecs.getincrementaldecoder('utf-8')(errors='replace')
        pending = ''
        while remaining:
            data = stream.read(min(65536, remaining))
            if not data:
                raise ValueError('Original timeout stack ended before its recorded size')
            remaining -= len(data)
            pending += decoder.decode(data)
            # Redact whole lines so credentials split across transport reads
            # are not exposed. Memory is bounded by a chunk plus one line.
            boundary = pending.rfind('\n') + 1
            if boundary:
                yield _http_redact(pending[:boundary])
                pending = pending[boundary:]
        yield _http_redact(pending + decoder.decode(b'', final=True))


def _archive_process_diagnostics(result, root, argv, *, destination, cwd, invocation):
    """Archive probe-owned text files before their temporary workspace disappears.

    This includes incomplete native sessions and xdist workers even when a
    wrapper absorbs their exit status. Preserve observations, not inferred
    crash causes or synthetic test outcomes. Never traverse project files or
    follow links supplied by a child process.
    """
    root = Path(root).resolve()
    paths, sources, errors = {}, {}, []
    abnormal = bool(result.get('returncode') not in (None, 0) or result.get('timed_out')
                    or result.get('output_truncated'))
    filename = re.compile(r'(?:(?:report|collection|parameter-identities|worker-\d+|http-\d+|'
                          r'computation-\d+|(?:exit-)?startup-\d+-\d+)\.(?:json|tmp)|'
                          r'(?:collection|parameter-identities)\.\d+\.tmp|traceback-\d+\.log)')

    def error(path, exc):
        errors.append(str(path) + ': ' + type(exc).__name__ + ': ' + str(exc)[:500])

    def source(path):
        relative = path.relative_to(root)
        if any((root / Path(*relative.parts[:i])).is_symlink() for i in range(1, len(relative.parts) + 1)):
            raise ValueError('Diagnostic path contains a symbolic link')
        info = path.stat()
        if not stat.S_ISREG(info.st_mode):
            raise ValueError('Diagnostic path is not a regular file')
        return {'path': str(path), 'root': str(root), 'offset': 0,
                'size': info.st_size, 'identity': _stack_file_identity(info)}

    try:
        folders = [root]
        for path in sorted(root.iterdir()):
            # Native sessions use mkdtemp suffixes or continuation hashes,
            # rather than PIDs. xdist workers share their session directory.
            if re.fullmatch(r'process-[A-Za-z0-9_-]+', path.name):
                if path.is_symlink() or not path.is_dir():
                    error(path.name, ValueError('Invalid diagnostic session directory'))
                else:
                    folders.append(path)
        for folder in folders:
            try:
                for path in sorted(folder.iterdir()):
                    if filename.fullmatch(path.name):
                        paths[path.relative_to(root).as_posix()] = path
            except OSError as exc:
                error(folder.relative_to(root), exc)
        # Reports advertise expected files. A missing advertised stack must not
        # disappear from the inventory and become a "complete" empty archive.
        for name, path in list(paths.items()):
            try:
                frozen = sources[name] = source(path)
                if not (path.name == 'report.json' or re.fullmatch(r'worker-\d+\.json|exit-startup-\d+-\d+\.json', path.name)):
                    continue
                with _open_timeout_stack(frozen) as stream:
                    raw = stream.read(TEST_REPORT_LIMIT + 1)
                if len(raw) > TEST_REPORT_LIMIT:
                    raise ValueError('Diagnostic report exceeds metadata reader limit')
                saved = json.loads(raw)
                if not isinstance(saved, dict):
                    raise ValueError('Diagnostic report is not an object')
                abnormal |= saved.get('report_complete') is False or (
                    type(saved.get('returncode')) is int and saved['returncode'] < 0)
                for key, prefix, suffix in [('stack_path', 'traceback-', '.log'), ('http_snapshot_path', 'http-', '.json')]:
                    if not saved.get(key):
                        continue
                    pid = saved.get('test_pid')
                    if type(pid) is not int or pid <= 0:
                        raise ValueError('Advertised diagnostic has no process identity')
                    expected = path.parent / (prefix + str(pid) + suffix)
                    if Path(saved[key]).absolute() != expected.absolute():
                        # /tmp and /private/tmp can identify the same directory.
                        if Path(saved[key]).resolve() != expected.resolve():
                            raise ValueError('Advertised diagnostic is outside its process scope')
                    paths[expected.relative_to(root).as_posix()] = expected
            except (OSError, RuntimeError, TypeError, ValueError) as exc:
                error(name, exc)
    except (OSError, RuntimeError, ValueError) as exc:
        error('<inventory>', exc)
    if not abnormal and not errors:
        return None
    owner = {'command': argv, 'cwd': cwd, 'invocation': invocation,
             'invocation_id': result.get('invocation_id'),
             'python': None, 'environment': None, 'reporter_python': sys.executable,
             'error_ownership': 'unverified', 'capture_scope': 'process_diagnostic_snapshot',
             'returncode': result.get('returncode'), 'timed_out': result.get('timed_out', False)}
    files = []
    for name, path in sorted(paths.items()):
        record = {'path': name, 'status': 'unavailable', 'diagnostic_id': None}
        files.append(record)
        try:
            frozen = sources.get(name) or source(path)
            record['source_bytes'] = frozen['size']
            identity = _archive_failure('<process-diagnostic>', 'process', 'observed', '', [],
                destination=destination, original_parts=_timeout_stack_parts(frozen),
                owner={**owner, 'diagnostic_path': name, 'source_bytes': frozen['size']})
            if not identity:
                raise OSError(_REPORT.get('diagnostic_archive_error') or 'Diagnostic publication failed')
            record.update(status='archived', diagnostic_id=identity)
        except (OSError, RuntimeError, TypeError, ValueError) as exc:
            record['error'] = type(exc).__name__ + ': ' + str(exc)[:500]
            error(name, exc)
    stacks = [item for item in files if re.fullmatch(r'traceback-\d+\.log', Path(item['path']).name)]
    manifest = {'schema_version': 1, **owner, 'files': files, 'errors': errors,
                'stack_status': ('not_observed' if not stacks else
                                 'unavailable' if any(item['status'] != 'archived' for item in stacks) else
                                 'retained' if any(item['source_bytes'] for item in stacks) else 'empty'),
                'limitations': 'Snapshots may precede the crash and include other sessions. '
                               'Archival does not guarantee that the runtime emitted a fatal stack or a core dump.'}
    identity = _archive_failure('<process-diagnostics>', 'process', 'observed', _json_text(manifest), [],
        destination=destination, owner={**owner, 'capture_scope': 'process_diagnostic_manifest'})
    if not identity:
        errors.append(_REPORT.get('diagnostic_archive_error') or 'Diagnostic manifest publication failed')
    return {'diagnostic_id': identity, 'complete': bool(identity) and not errors,
            'invocation': invocation, 'scope': 'process_diagnostic_snapshot',
            'files': files, 'stack_status': manifest['stack_status'], 'errors': errors}


def _retain_timeout_diagnostics(result, root):
    """Freeze originals before restart; only the report's stack preview is bounded."""
    snapshot = result.pop('timeout_snapshot', None)
    trace = result.pop('timeout_stack_path', None)
    offset = result.pop('timeout_stack_offset', 0)
    http_path = result.pop('timeout_http_path', None)
    owner = result.pop('timeout_owner', {})
    if not result.get('per_test_timed_out'):
        return snapshot
    context = result.setdefault('timeout_context', {})
    context.update(test=result.get('timeout_test'), owner=owner)
    earlier = [{k: f[k] for k in ('phase', 'diagnostic_id', 'traceback_sha256') if k in f}
               for f in (snapshot or {}).get('failures', [])
               if f.get('nodeid') == result.get('timeout_test') and f.get('phase') in ('setup', 'call')]
    if earlier:
        context['earlier_phase_failures'] = earlier
    if result.get('timeout_decision'):
        context['deadline_decision'] = result['timeout_decision']
    context['captured_sections'] = [
        {'name': 'Controller process ' + stream, 'scope': 'process_output_not_item_capture',
         'content': _http_redact(str(result[stream])[-OUTPUT_LIMIT:])}
        for stream in ('stdout', 'stderr') if result.get(stream)]
    evidence = {'scope': 'same_test_process_passive', 'phase': 'timeout',
                'nodeid': result.get('timeout_test'), 'python': result.get('timeout_python'),
                'responses': [], 'pending_requests': [], 'truncated': False,
                'observation_error': 'No matching HTTP snapshot was available at the deadline.'}
    context['http_evidence'] = evidence
    if http_path:
        try:
            path = Path(http_path)
            if path.is_symlink() or not _is_relative_to(path.resolve(), root.resolve()):
                raise ValueError('HTTP snapshot is outside the controller report directory')
            saved = json.loads(_bounded_text(path, 1024 * 1024))
            if (not owner or any(owner.get(key) is None for key in (
                    'active_test', 'active_test_started_at', 'test_pid')) or saved.get('owner') != owner):
                raise ValueError('HTTP snapshot owner does not match the timed-out test')
            observed = saved['evidence']
            if (observed.get('scope') != evidence['scope'] or any(observed.get(key) != evidence[key]
                    for key in ('nodeid', 'phase', 'python'))):
                raise ValueError('HTTP evidence owner does not match the timed-out test')
            context['http_evidence'] = observed
            processes = saved.get('child_process_evidence')
            if (isinstance(processes, dict) and processes.get('scope') == 'test_thread_subprocess_calls'
                    and processes.get('parent_pid') == owner.get('test_pid')
                    and all(processes.get(key) == evidence[key] for key in ('nodeid', 'phase', 'python'))):
                context['child_process_evidence'] = processes
        except (OSError, RuntimeError, TypeError, ValueError, KeyError) as exc:
            evidence['observation_error'] = f'{type(exc).__name__}: {_exception_message(exc)}'[:1000]
    if trace:
        try:
            trace = Path(trace)
            if trace.is_symlink() or not _is_relative_to(trace.resolve(), root.resolve()):
                raise ValueError('Timeout stack is outside the controller report directory')
            info = trace.stat()
            if type(offset) is not int or not 0 <= offset <= info.st_size:
                raise ValueError('Invalid original timeout stack offset')
            source = {'path': str(trace), 'root': str(root), 'offset': offset,
                      'size': info.st_size, 'identity': _stack_file_identity(info)}
            with _open_timeout_stack(source) as stream:
                stream.seek(offset)
                head = stream.read(2000)
                stream.seek(max(offset, info.st_size - 16000))
                raw = stream.read(16000)
            stack = _http_redact(raw.decode('utf-8', 'replace'))
            result['_timeout_stack_source'] = source
            combined = result.get('stderr', '') + '\n' + stack
            result['stderr'] = combined[-OUTPUT_LIMIT:]
            result['stderr_preview_truncated'] = len(combined) > OUTPUT_LIMIT
            context.update(stack=stack, stack_head=_http_redact(head.decode('utf-8', 'replace')),
                           stack_truncated=False, stack_source_bytes=info.st_size - offset,
                           stack_source_offset=offset, stack_preview_truncated=info.st_size - offset > 16000,
                           stack_head_truncated=info.st_size - offset > 2000)
        except (OSError, RuntimeError, TypeError, ValueError) as exc:
            result['timeout_diagnostic_error'] = f'{type(exc).__name__}: {_exception_message(exc)}'[:1000]
    return snapshot


def _coverage_postprocessing(argv):
    """Recognize literal report consumers, never arbitrary shell or test commands."""
    if not argv:
        return False
    argv = list(argv)
    if argv[0] in {'env', '/usr/bin/env'}:
        argv.pop(0)
    while argv and re.fullmatch(r'[A-Za-z_]\w*=.*', argv[0]):
        argv.pop(0)
    # Unwrap only recognized manager options, never an arbitrary argument
    # containing the word coverage. Execution keeps the entire source prefix.
    for _ in range(8):
        tail = _manager_run_arguments(argv)
        if tail is None:
            break
        argv = tail
    if not argv:
        return False
    argv = python_module_argv(argv) or argv
    if not argv:
        return False
    executable = Path(argv[0]).name
    return (executable in {'diff-cover', 'diff_cover.diff_cover_tool'} or
            executable == 'coverage' and argv[1:2] in
            (['report'], ['html'], ['xml'], ['json'], ['lcov'], ['annotate'], ['combine']))


def _tox_cleanup_path(source_root, cwd, value):
    """Resolve a literal native command path without traversing links or Git."""
    if (not isinstance(value, str) or not value or '..' in Path(value).parts
            or any(char in value for char in '\n\r$`;|&<>')):
        raise ValueError('Cleanup requires literal paths without traversal')
    path = Path(os.path.abspath(str(Path(cwd) / value)))
    relative = path.relative_to(source_root)
    if not relative.parts or '.git' in relative.parts:
        raise ValueError('Cleanup cannot target the source root or Git metadata')
    current = source_root
    for part in relative.parts:
        current /= part
        if current.is_symlink():
            raise ValueError('Cleanup cannot traverse symlinks')
    return path, relative.as_posix()


def _tox_cleanup_signature(path):
    metadata = path.lstat()
    if not stat.S_ISREG(metadata.st_mode) or metadata.st_nlink != 1:
        raise ValueError('Cleanup requires a regular file without hard links')
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(chunk)
    return {'sha256': digest.hexdigest(), 'mode': metadata.st_mode & 0o7777}


def _tox_cleanup_manifest(root, source_root):
    if source_root is None:
        raise ValueError('Cleanup source root is not bound')
    source_root = Path(source_root).resolve()
    path = root / 'source-manifest.json'
    if path.is_symlink() or not path.is_file():
        raise ValueError('Cleanup requires the controller source manifest')
    manifest = json.loads(path.read_text())
    if (not isinstance(manifest, dict) or manifest.get('schema_version') != 3
            or not isinstance(manifest.get('files'), dict)):
        raise ValueError('Cleanup requires a source manifest with original file modes')
    return source_root, manifest['files']


def _tox_cleanup_receipts(root):
    for path in sorted(root.glob('tox-cleanup-*.json')):
        try:
            if path.is_symlink() or not path.is_file() or path.stat().st_size > 1_000_000:
                continue
            receipt = json.loads(path.read_text())
            if (isinstance(receipt, dict) and receipt.get('schema_version') == 1
                    and receipt.get('status') in {'pending', 'complete'}
                    and isinstance(receipt.get('pairs'), list) and len(receipt['pairs']) <= 128
                    and all(isinstance(pair, dict) for pair in receipt['pairs'])
                    and isinstance(receipt.get('observations', []), list)
                    and all(isinstance(item, dict) for item in receipt.get('observations', []))):
                yield path, receipt
        except (OSError, ValueError, TypeError):
            continue


def _write_tox_cleanup_receipt(root, receipt, destination=None):
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode='w', prefix='.tox-cleanup-', suffix='.json',
                                         dir=str(root), delete=False) as stream:
            temporary = Path(stream.name)
            json.dump(receipt, stream)
        destination = destination or temporary.with_name(temporary.name[1:])
        os.replace(str(temporary), str(destination))
        return destination
    finally:
        if temporary is not None and temporary.exists():
            temporary.unlink()


def _tox_configuration_manifest(manifest, configurations):
    """An exact session view, never an exemption or a replacement baseline.

    Only non-executable configuration data may differ while a registered native
    backup/restore pair is active. Python, tests, documents and Git stay bound
    to their original identities. The caller still verifies the entire tree.
    """
    if not isinstance(configurations, list) or len(configurations) > 128:
        raise ValueError('Invalid temporary configuration observations')
    result, seen = copy.deepcopy(manifest), set()
    for item in configurations:
        if not isinstance(item, dict) or set(item) != {
                'receipt', 'environment', 'prefix', 'manifest_sha256',
                'source', 'backup', 'original', 'during'}:
            raise ValueError('Invalid temporary configuration identity')
        source, backup = item['source'], item['backup']
        for name in (source, backup):
            if (not isinstance(name, str) or not name or name == '.'
                    or PurePosixPath(name).is_absolute() or '..' in PurePosixPath(name).parts
                    or '.git' in PurePosixPath(name).parts or str(PurePosixPath(name)) != name
                    or name in seen):
                raise ValueError('Temporary configuration paths overlap or escape the source tree')
            seen.add(name)
        if (Path(source).suffix.lower() not in {'.toml', '.ini', '.cfg', '.json', '.yaml', '.yml'}
                or test_source_kind(source) != 'unsupported'
                or backup in manifest.get('files', {}) or backup in manifest.get('directories', {})
                or backup in manifest.get('generated_copies', {})
                or not isinstance(item['environment'], str) or not item['environment']
                or not isinstance(item['prefix'], str) or not Path(item['prefix']).is_absolute()
                or '..' in Path(item['prefix']).parts
                or not re.fullmatch(r'tox-cleanup-[\w-]+\.json', str(item['receipt']))
                or not re.fullmatch(r'[a-f0-9]{64}', str(item['manifest_sha256']))):
            raise ValueError('Temporary change is not an owned configuration backup/restore pair')
        for state in (item['original'], item['during']):
            if (not isinstance(state, dict) or set(state) != {'sha256', 'mode'}
                    or not re.fullmatch(r'[a-f0-9]{64}', str(state['sha256']))
                    or type(state['mode']) is not int or not 0 <= state['mode'] <= 0o777
                    or state['mode'] & 0o111):
                raise ValueError('Temporary configuration must be ordinary non-executable data')
        if (manifest.get('files', {}).get(source) != item['original']
                or item['during']['mode'] != item['original']['mode']):
            raise ValueError('Temporary configuration differs from its original source identity or mode')
        result['files'][source] = item['during']
        result['files'][backup] = item['original']
    return result


def _verify_tox_configurations(root, manifest, configurations):
    _tox_configuration_manifest(manifest, configurations)
    for item in configurations:
        if item['manifest_sha256'] != _ci_digest(manifest):
            raise ValueError('Temporary configuration belongs to a different source manifest')
        for name, state in ((item['source'], item['during']), (item['backup'], item['original'])):
            path, _ = _tox_cleanup_path(Path(root), root, name)
            if _tox_cleanup_signature(path) != state:
                raise ValueError('Temporary configuration or backup changed during test discovery/execution: ' + name)


def _capture_tox_configurations(root, manifest):
    """Bind the pre-discovery state to this tox environment's prior intent."""
    name = os.environ.get('REPO_ENV_TOX_CLEANUP', '')
    if not name:
        return []
    folder = Path(os.environ['REPO_ENV_NATIVE_REPORTS'])
    receipts = [receipt for path, receipt in _tox_cleanup_receipts(folder) if path.name == name]
    if len(receipts) != 1:
        raise ValueError('Temporary configuration has no unique native cleanup receipt')
    receipt = receipts[0]
    if (receipt.get('status') != 'pending' or receipt.get('source_root') != str(root)
            or receipt.get('manifest_sha256') != _ci_digest(manifest)
            or receipt.get('python_prefix') != sys.prefix
            or os.environ.get('TOX_ENV_NAME', receipt.get('environment')) != receipt.get('environment')):
        raise ValueError('Temporary configuration receipt does not belong to the active test environment')
    configurations = []
    for pair in receipt['pairs']:
        if set(pair) != {'source', 'backup', 'expected'}:
            raise ValueError('Invalid native cleanup source pair')
        original, relative = _tox_cleanup_path(Path(root), root, pair['source'])
        backup, backup_relative = _tox_cleanup_path(Path(root), root, pair['backup'])
        expected = manifest['files'].get(relative)
        if pair.get('expected') != expected:
            raise ValueError('Native cleanup intent differs from the original source manifest')
        if not os.path.lexists(backup) and _tox_cleanup_signature(original) == expected:
            continue  # This native pair has not started, or already restored.
        item = {'receipt': name, 'environment': receipt['environment'], 'prefix': sys.prefix,
                'manifest_sha256': _ci_digest(manifest), 'source': relative, 'backup': backup_relative,
                'original': expected, 'during': _tox_cleanup_signature(original)}
        configurations.append(item)
    _verify_tox_configurations(root, manifest, configurations)
    return configurations


def _register_tox_native_cleanup(command_groups, *, cwd, environment, version, python_prefix=None):
    """Authorize only native cp A B / mv [-f] B A source restoration pairs.

    This records intent before commands execute, without copying source or
    broadening the integrity manifest. The repository-created backup must still
    match that manifest before either the tox hook or parent can restore it.
    """
    folder = os.environ.get('REPO_ENV_NATIVE_REPORTS')
    source = os.environ.get('REPO_ENV_SOURCE_ROOT')
    if not folder or not source:
        return None
    root = Path(folder)
    try:
        source_root, files = _tox_cleanup_manifest(root, source)
        copies, moves = {}, {}
        for index, entry in enumerate(entry for group in command_groups for entry in group):
            argv = list(entry.args if version == 4 else entry)
            if not argv or any(not isinstance(arg, str) for arg in argv):
                continue
            executable = argv[0]
            if executable in {'cp', '/bin/cp', '/usr/bin/cp'} and len(argv) == 3:
                arguments, target = argv[1:], copies
            elif executable in {'mv', '/bin/mv', '/usr/bin/mv'}:
                arguments, target = argv[1:], moves
                if arguments[:1] == ['-f']:
                    arguments = arguments[1:]
                if len(arguments) != 2:
                    continue
            else:
                continue
            if any(argument.startswith('-') for argument in arguments):
                continue
            try:
                first, _ = _tox_cleanup_path(source_root, cwd, arguments[0])
                second, _ = _tox_cleanup_path(source_root, cwd, arguments[1])
            except (OSError, ValueError, RuntimeError):
                continue
            target.setdefault((str(first), str(second)), []).append(index)
        active = {value for _, saved in _tox_cleanup_receipts(root) if saved.get('status') == 'pending'
                  for pair in saved.get('pairs', []) if isinstance(pair, dict)
                  for value in (pair.get('source'), pair.get('backup'))}
        pairs = []
        for (original, backup), positions in copies.items():
            restores = moves.get((backup, original), [])
            if (len(positions) != 1 or len(restores) != 1 or positions[0] >= restores[0]
                    or original == backup or original in active or backup in active
                    or sum(first == original for first, _ in copies) != 1
                    or sum(second == backup for _, second in copies) != 1):
                continue
            path, temporary = Path(original), Path(backup)
            relative = path.relative_to(source_root).as_posix()
            backup_relative = temporary.relative_to(source_root).as_posix()
            expected = files.get(relative)
            if (not isinstance(expected, dict) or set(expected) != {'sha256', 'mode'}
                    or not isinstance(expected['mode'], int) or not 0 <= expected['mode'] <= 0o7777
                    or not isinstance(expected['sha256'], str)
                    or not re.fullmatch(r'[a-f0-9]{64}', expected['sha256'])
                    or backup_relative in files or os.path.lexists(temporary)):
                continue
            if _tox_cleanup_signature(path) != expected:
                continue
            pairs.append({'source': original, 'backup': backup, 'expected': expected})
        if not pairs:
            return None
        # Keep completed receipts for parent-side observations; they never
        # reserve paths or authorize another restoration after completion.
        receipt = {'schema_version': 1, 'status': 'pending', 'source_root': str(source_root),
                   'environment': str(environment), 'owner_pid': os.getpid(), 'pairs': pairs}
        if python_prefix is not None:
            manifest = json.loads((root / 'source-manifest.json').read_text())
            if manifest.get('native_preparation'):
                native_preparation_contract(manifest)
                receipt.update(manifest_sha256=_ci_digest(manifest), python_prefix=str(python_prefix))
        return _write_tox_cleanup_receipt(root, receipt)
    except (OSError, ValueError, TypeError, KeyError, RuntimeError):
        return None


def _restore_tox_native_cleanup(root, source_root, *, environment=None, owner_pid=None):
    """Complete only declared, hash-verified restore operations; never a snapshot."""
    root = Path(root)
    observations = []
    for receipt_path, receipt in _tox_cleanup_receipts(root):
        if (environment is not None and receipt.get('environment') != str(environment)
                or owner_pid is not None and receipt.get('owner_pid') != owner_pid):
            continue
        if receipt.get('status') == 'pending':
            records = []
            try:
                bound_root, files = _tox_cleanup_manifest(root, source_root)
                if str(bound_root) != receipt.get('source_root'):
                    raise ValueError('Cleanup receipt belongs to a different source root')
                pairs = receipt.get('pairs')
                if (not isinstance(pairs, list) or not pairs or len(pairs) > 128
                        or any(not isinstance(pair, dict) for pair in pairs)):
                    raise ValueError('Invalid cleanup pairs')
                for pair in pairs:
                    item = {'source': pair.get('source'), 'backup': pair.get('backup')}
                    try:
                        original, relative = _tox_cleanup_path(bound_root, bound_root, pair['source'])
                        backup, backup_relative = _tox_cleanup_path(bound_root, bound_root, pair['backup'])
                        expected = files.get(relative)
                        if (expected != pair.get('expected') or not isinstance(expected, dict)
                                or set(expected) != {'sha256', 'mode'} or backup_relative in files
                                or original == backup):
                            raise ValueError('Cleanup receipt is not authorized by the source manifest')
                        item['expected'] = expected
                        # Native mv has already completed, or cp never started.
                        # Missing backup never authorizes rewriting the source.
                        if not os.path.lexists(backup):
                            item['status'] = ('already_original' if _tox_cleanup_signature(original) == expected
                                              else 'refused')
                            if item['status'] == 'refused':
                                item['reason'] = 'Original changed without a verified backup'
                        elif _tox_cleanup_signature(backup) != expected:
                            raise ValueError('Backup hash or mode differs from original source')
                        else:
                            before = _tox_cleanup_signature(original)
                            os.replace(str(backup), str(original))
                            if _tox_cleanup_signature(original) != expected:
                                raise ValueError('Restored source failed hash or mode verification')
                            item.update(status='restored', before_sha256=before['sha256'],
                                        restored_sha256=expected['sha256'])
                    except (OSError, ValueError, TypeError, KeyError, RuntimeError) as exc:
                        item.update(status='refused', reason=str(exc)[:1000])
                    records.append(item)
            except (OSError, ValueError, TypeError, KeyError, RuntimeError) as exc:
                records.append({'status': 'refused', 'reason': str(exc)[:1000]})
            receipt.update(status='complete', observations=records)
            _write_tox_cleanup_receipt(root, receipt, receipt_path)
        observations.extend({'receipt': receipt_path.name, 'environment': receipt.get('environment'),
                             'python_prefix': receipt.get('python_prefix'),
                             'manifest_sha256': receipt.get('manifest_sha256'), **item}
                            for item in receipt.get('observations', []))
    return observations


def _defer_tox_coverage(command_groups, *, version):
    if not _collecting_tests():
        return
    deferred = []
    for commands in command_groups:
        kept = []
        for entry in commands:
            argv = entry.args if version == 4 else entry
            # Reporting may live in a separate selected tox environment, or
            # commands_pre. It consumes execution data regardless of where a
            # test command occurs. Unknown commands and coverage run stay intact.
            # The aggregate still requires a nonempty observable test suite.
            if _coverage_postprocessing(argv):
                deferred.append({'kind': 'deferred_coverage_postprocessing', 'tool': 'tox',
                                 'command': _shell_join(argv)[:4000],
                                 'reason': 'Report requires executed tests; retained unchanged in L3.'})
            else:
                kept.append(entry)
        commands[:] = kept
    root = os.environ.get('REPO_ENV_NATIVE_REPORTS')
    if root and deferred:
        # Orchestrator metadata is separate from test session reports.
        with (Path(root) / f'collection-adjustments-{os.getpid()}.jsonl').open('a') as stream:
            for item in deferred:
                stream.write(json.dumps(item) + '\n')


def _record_native_coverage_deferral(root, command):
    with (Path(root) / f'collection-adjustments-{os.getpid()}.jsonl').open('a') as stream:
        stream.write(json.dumps({'kind': 'deferred_coverage_postprocessing',
            'tool': command[0], 'command': _shell_join(command)[:4000],
            'reason': 'Report requires executed tests; retained unchanged in L3.'}) + '\n')


def _install_coverage_collection_adapter(root):
    """Defer literal report consumers in Python entry scripts and ``-m``.

    runpy executes a module in a new __main__ namespace, so replacing an imported
    module's main() does not affect ``python -m diff_cover.diff_cover_tool``.
    Intercept only known reporting modules; test commands still execute normally.
    This also works before Python 3.10, where sys.orig_argv is unavailable.
    """
    import runpy
    run_module = runpy._run_module_as_main

    def collecting_module(name, *args, **kwargs):
        command = [name, *sys.argv[1:]]
        if name in {'coverage', 'diff_cover.diff_cover_tool'} and _coverage_postprocessing(command):
            _record_native_coverage_deferral(root, command)
            return None
        return run_module(name, *args, **kwargs)

    runpy._run_module_as_main = collecting_module
    executable = Path(sys.argv[0]).name
    command = [executable, *sys.argv[1:]]
    if executable not in {'coverage', 'diff-cover'} or not _coverage_postprocessing(command):
        return False
    if executable == 'coverage':
        import coverage.cmdline
        coverage.cmdline.main = lambda *a, **k: 0
    else:
        import diff_cover.diff_cover_tool
        diff_cover.diff_cover_tool.main = lambda *a, **k: 0
    _record_native_coverage_deferral(root, command)
    return True


def _huggingface_runtime_environment(effective):
    """Preserve operator authentication across native environment boundaries."""
    path = os.environ.get('REPO_ENV_HF_TOKEN_PATH')
    if not path:
        return {}
    values = {key: os.environ[key] for key in ('HF_TOKEN', 'HF_TOKEN_PATH', 'REPO_ENV_HF_TOKEN_PATH')}
    if (any(effective(key) != value for key, value in values.items()) or
            effective('HUGGING_FACE_HUB_TOKEN') not in ('', values['HF_TOKEN']) or
            (effective('HF_ENDPOINT') or 'https://huggingface.co').rstrip('/') != 'https://huggingface.co'):
        raise ValueError('Runtime Hugging Face configuration conflicts with operator authentication; '
                         'use --no-huggingface-auth to retain repository configuration')
    return values


def _tox_probe_environment(set_env):
    """Keep instrumentation importable after tox applies repository setenv."""
    root = os.environ.get('REPO_ENV_NATIVE_REPORTS')
    if not root:
        return

    def effective(name):
        fallback = os.environ.get(name, '')
        # tox 4 lazily resolves SetEnv values; tox 3 exposes get/setitem,
        # but is not a dict and has no update method.
        load = getattr(set_env, 'load', None)
        if load is None:
            return set_env.get(name, fallback)
        return load(name) if name in set_env else fallback

    pythonpath = effective('PYTHONPATH')
    paths = pythonpath.split(os.pathsep) if pythonpath else []
    # Preserve repository entries, including their order and empty components.
    # Only the controller-owned directory is normalized on repeated hooks.
    paths = [root, *[path for path in paths if path != root]]
    plugins = effective('PYTEST_PLUGINS')
    names = plugins.split(',') if plugins else []
    plugin = '_repo_env_probe_plugin'
    names = [name for name in names if name != plugin] + [plugin]
    values = {'PYTHONPATH': os.pathsep.join(paths), 'PYTEST_PLUGINS': ','.join(names)}
    github_netrc = os.environ.get('REPO_ENV_GITHUB_NETRC')
    if github_netrc:
        if effective('NETRC') not in ('', github_netrc):
            raise ValueError('tox NETRC conflicts with configured GitHub authentication; use --no-github-auth')
        values['NETRC'] = github_netrc
    values.update(_huggingface_runtime_environment(effective))
    if 'REPO_ENV_REPAIR_PACKAGES' in os.environ:
        values['REPO_ENV_REPAIR_PACKAGES'] = os.environ['REPO_ENV_REPAIR_PACKAGES']
    update = getattr(set_env, 'update', None)
    if update is not None:
        # SetEnv.update also invalidates tox 4's cached execution environment.
        update(values)
    else:
        for name, value in values.items():
            set_env[name] = value


def _native_dependency_id(record):
    return hashlib.sha256(json.dumps(record, sort_keys=True).encode()).hexdigest()[:20]


def _native_dependency_records():
    records = json.loads(os.environ.get('REPO_ENV_NATIVE_DEPENDENCIES', '[]'))
    if not isinstance(records, list):
        raise ValueError('Invalid native dependency transaction contract')
    return records


def _native_dependency_boundary(argv):
    """Recognize a literal test or Poetry run, preserving manager options.

    Recognition does not prove ownership. The helper runs through the same
    manager and verifies its actual interpreter before any installation.
    """
    wrapper, inner = [], list(argv)
    module = python_module_argv(inner)
    poetry = (1 if inner and Path(inner[0]).name == 'poetry' else
              python_invocation(inner)['end'] if module and module[0] == 'poetry' else None)
    if poetry is not None:
        index = poetry
        while index < len(inner) and inner[index] != 'run':
            arg = inner[index]
            if arg in {'-C', '--directory', '-P', '--project'} and index + 1 < len(inner):
                index += 2
            elif (arg in {'-n', '--no-interaction', '--no-plugins', '--no-cache', '-q', '--quiet',
                          '-v', '-vv', '-vvv', '--verbose', '--ansi', '--no-ansi'}
                  or arg.startswith(('--directory=', '--project='))):
                index += 1
            else:
                return None
        if index == len(inner):
            return None
        wrapper, inner = inner[:index + 1], inner[index + 1:]
        if inner[:1] == ['--']:
            wrapper.append(inner.pop(0))
    module = python_module_argv(inner)
    direct = bool(inner) and (Path(inner[0]).name in {'pytest', 'py.test'} or
                             module and module[0] in {'pytest', 'unittest'})
    if inner and (Path(inner[0]).name == 'coverage' or module and module[0] == 'coverage'):
        invocation = parse_test_invocation(_shell_join(inner))
        direct = bool(invocation and invocation.get('runner') in {'pytest', 'unittest'})
    return (wrapper, inner) if direct else None


def _inject_tox_dependency_repairs(groups, *, environment, python_prefix, version):
    """Install after native setup, through the bound test's actual manager."""
    for record in _native_dependency_records():
        if record['environment'] != environment:
            continue
        if Path(record['python']).parent.parent != Path(python_prefix):
            raise ValueError('Native dependency target prefix differs from the resolved tox environment')
        injected = 0
        marker = '--native-dependency-repair'
        for group in groups:
            index = 0
            while index < len(group):
                entry = group[index]
                argv = list(entry.args if version == 4 else entry)
                if marker in argv:
                    injected += 1
                    index += 2  # Already inserted immediately before a test.
                    continue
                boundary = _native_dependency_boundary(argv)
                if boundary is None:
                    index += 1
                    continue
                wrapper, inner = boundary
                # An explicit absolute Python/test executable must be owned by
                # this environment, not a sibling or the controller tooling.
                if Path(inner[0]).is_absolute() and Path(inner[0]).parent != Path(python_prefix) / 'bin':
                    raise ValueError('Native dependency boundary executes a different interpreter')
                executable = inner[0] if python_invocation(inner) else 'python'
                command = [*wrapper, executable if wrapper else record['python'], '-I',
                           str(Path(__file__).resolve()), marker, json.dumps(record, sort_keys=True),
                           json.dumps(inner)]
                if version == 4:
                    from tox.config.types import Command
                    command = Command(command)
                group.insert(index, command)
                injected += 1
                index += 2
        if not injected:
            raise ValueError('Native dependency target has no supported direct test command; '
                             'the installation hypothesis has not been executed')


_NATIVE_DEPENDENCY_INSTALLER = '/opt/tools/pip/bin/python'


def _native_versions_match(requirements, installed):
    # Use the recorded isolated installer's PEP 440 implementation. The test
    # environment need not install packaging/pip merely for our observation.
    script = ('import json,sys; from pip._vendor.packaging.requirements import Requirement; '
              'pins,versions=json.loads(sys.argv[1]),json.loads(sys.argv[2]); '
              'sys.exit(0 if all(Requirement(p).name in versions and '
              'Requirement(p).specifier.contains(versions[Requirement(p).name],prereleases=True) '
              'for p in pins) else 1)')
    try:
        return subprocess.run([_NATIVE_DEPENDENCY_INSTALLER, '-I', '-c', script,
            json.dumps(requirements), json.dumps(installed)], check=False, timeout=30).returncode == 0
    except (OSError, subprocess.TimeoutExpired):
        return False


def _verify_native_dependency_boundary(argv):
    if not isinstance(argv, list) or not _native_dependency_boundary(argv):
        raise ValueError('Native dependency test boundary is unsupported')
    executable = shutil.which(argv[0])
    if not executable or Path(os.path.abspath(executable)).parent != Path(sys.prefix) / 'bin':
        raise ValueError('Native dependency test executable is outside the owning interpreter')
    if not python_invocation(argv):
        # A same-directory console script can still name a sibling Python.
        with open(executable, 'rb') as stream:
            shebang = stream.readline(4096).decode('utf-8').strip()
        if shebang != '#!' + sys.executable:
            raise ValueError('Native dependency test console script names a different interpreter')
    return {'argv': argv, 'executable': executable, 'python': sys.executable, 'prefix': sys.prefix}


def _run_native_dependency_repair(record, boundary=None):
    """Execute a checked offline resolver transaction in the owning interpreter."""
    identity = _native_dependency_id(record)
    folder = Path(os.environ['REPO_ENV_NATIVE_REPORTS'])
    receipt = {'id': identity, 'request': record, 'python': sys.executable,
               'python_prefix': sys.prefix, 'status': 'failed', 'phase': 'before_test_command'}
    try:
        if (str(Path(record['python']).parent.parent) != sys.prefix
                or os.path.abspath(record['python']) != os.path.abspath(sys.executable)):
            raise ValueError('Native dependency transaction interpreter identity mismatch')
        if boundary is not None:
            receipt['boundary'] = _verify_native_dependency_boundary(boundary)
        wheels = '/opt/env-agent-native-wheels/' + identity
        if not Path(wheels).is_dir() or Path(wheels).is_symlink():
            raise ValueError('Native dependency offline wheel preparation is missing')
        base = [_NATIVE_DEPENDENCY_INSTALLER, '-I', '-m', 'pip', '--isolated', '--python', sys.executable]
        install = [*base, 'install', '--no-input', '--no-index', '--find-links', wheels, *record['requirements']]
        preview = folder / ('dependency-resolution-' + identity + '-' + str(os.getpid()) + '.json')
        for command in ([*install, '--dry-run', '--report', str(preview)], install, [*base, 'check']):
            subprocess.run(command, check=True)
        receipt['resolution'] = json.loads(preview.read_text())
        # Read metadata in a fresh process after the resolver mutation.
        observe = ('import importlib.metadata as m,json; '
                   'print(json.dumps({n:m.version(n) for n in ' + repr(
                       [pin.split('==', 1)[0] for pin in record['requirements']]) + '}))')
        installed = json.loads(subprocess.check_output([sys.executable, '-I', '-c', observe], text=True))
        receipt['installed'] = installed
        if not _native_versions_match(record['requirements'], installed):
            raise ValueError('Native dependency requested version was not installed')
        receipt['status'] = 'installed'
        return 0
    except Exception as exc:
        receipt['error'] = str(exc)
        print('Native dependency repair failed: ' + str(exc), file=sys.stderr)
        return 1
    finally:
        destination = folder / ('native-dependency-' + identity + '-' + str(os.getpid()) + '.json')
        destination.write_text(json.dumps(receipt, sort_keys=True))


def _audit_native_dependency_repairs(result, root):
    requested = _native_dependency_records()
    if not requested:
        return
    receipts, errors = [], []
    for path in root.glob('native-dependency-*.json'):
        try:
            receipt = json.loads(path.read_text())
            if not isinstance(receipt, dict):
                raise ValueError('receipt is not an object')
            receipts.append(receipt)
        except (OSError, ValueError) as exc:
            errors.append({'reason': 'invalid_native_dependency_receipt', 'error': str(exc)})
    for record in requested:
        matches = [r for r in receipts if r.get('request') == record]
        sessions = [s for s in result.get('native_sessions', [])
                    if s.get('python_executable') == record['python']
                    and s.get('native_session', {}).get('name') == record['environment']]
        if not matches or any(r.get('status') != 'installed' for r in matches):
            errors.append({'request': record, 'reason': 'native_installation_missing_or_failed'})
        prefix = str(Path(record['python']).parent.parent)
        if any(r.get('python') != record['python'] or r.get('python_prefix') != prefix
               or r.get('boundary', {}).get('python') != record['python']
               or r.get('boundary', {}).get('prefix') != prefix for r in matches):
            errors.append({'request': record, 'reason': 'native_installation_interpreter_unverified'})
        if not sessions:
            errors.append({'request': record, 'reason': 'owning_test_session_not_observed'})
        for session in sessions:
            packages = {re.sub(r'[-_.]+', '-', p.get('name', '').lower()): p.get('version')
                        for p in session.get('repair_dependency_observation', {}).get('packages', [])}
            if (session.get('report_complete') is not True or session.get('python_prefix') != prefix
                    or not _native_versions_match(record['requirements'], packages)):
                errors.append({'request': record, 'reason': 'requested_versions_not_observed_in_test_session'})
    result['native_dependency_repairs'] = {'complete': not errors, 'receipts': receipts, 'diagnostics': errors}
    if errors:
        # Preserve test failures and native output. This is an additional
        # unsatisfied environment contract, never a replacement diagnostic.
        if result.get('returncode') == 0:
            result['returncode'] = 1


TOOL_CACHE_PATHS = ('PRE_COMMIT_HOME', 'XDG_CACHE_HOME', 'PIP_CACHE_DIR', 'UV_CACHE_DIR')


def _tox_cache_pass_env():
    """Pass planned tool-cache locations through tox's normal environment filters."""
    declared = os.environ.get('REPO_ENV_AGENT_TOX_CACHE_KEYS', '').split()
    return [key for key in TOOL_CACHE_PATHS if key in declared and os.path.isabs(os.environ.get(key, ''))]


def tox_before_run_commands(tox_env):
    """Add probe variables after tox has resolved aliases and inheritance."""
    values = tox_env.conf['pass_env']
    for name in ('PYTHONPATH', 'PYTEST_PLUGINS', 'REPO_ENV_*', *_tox_cache_pass_env()):
        if name not in values:
            values.append(name)
    _tox_probe_environment(tox_env.conf['set_env'])
    groups = [tox_env.conf[key] for key in ('commands_pre', 'commands', 'commands_post')]
    _defer_tox_coverage(groups, version=4)
    if os.environ.get('REPO_ENV_SOURCE_ROOT'):
        receipt = _register_tox_native_cleanup(groups, cwd=tox_env.conf['change_dir'],
            environment=tox_env.conf.name, version=4, python_prefix=tox_env.conf['env_dir'])
        tox_env.conf['set_env'].update({'REPO_ENV_TOX_CLEANUP': receipt.name if receipt else ''})
    _inject_tox_dependency_repairs(groups, environment=tox_env.conf.name,
                                  python_prefix=tox_env.conf['env_dir'], version=4)


def tox_runtest_pre(venv):
    venv.envconfig.passenv.update({'PYTHONPATH', 'PYTEST_PLUGINS', *[k for k in os.environ if k.startswith('REPO_ENV_')]})
    venv.envconfig.passenv.update(_tox_cache_pass_env())
    _tox_probe_environment(venv.envconfig.setenv)
    groups = [getattr(venv.envconfig, key, []) for key in ('commands_pre', 'commands', 'commands_post')]
    _defer_tox_coverage(groups, version=3)
    receipt = _register_tox_native_cleanup(groups, cwd=getattr(venv.envconfig, 'changedir', None),
        environment=getattr(venv.envconfig, 'envname', ''), version=3,
        python_prefix=getattr(venv.envconfig, 'envdir', None))
    venv.envconfig.setenv['REPO_ENV_TOX_CLEANUP'] = receipt.name if receipt else ''
    _inject_tox_dependency_repairs(groups, environment=venv.envconfig.envname,
                                  python_prefix=venv.envconfig.envdir, version=3)


# Pluggy markers without a controller dependency on tox/pluggy. Each hook is
# optional so this temporary distribution supports both tox 3 and tox 4.
tox_before_run_commands.tox_impl = {'optionalhook': True}
tox_runtest_pre.tox_impl = {'optionalhook': True}


def tox_after_run_commands(tox_env, exit_code, outcomes):
    folder = os.environ.get('REPO_ENV_NATIVE_REPORTS')
    if folder:
        _restore_tox_native_cleanup(folder, os.environ.get('REPO_ENV_SOURCE_ROOT'),
                                    environment=getattr(tox_env.conf, 'name', ''), owner_pid=os.getpid())
    root = os.environ.get('REPO_ENV_STARTUP_REPORTS')
    if root and type(exit_code) is int and exit_code >= 0:
        try:
            # Retain both failures and successful prerequisite commands. A
            # repaired gate must have its own wait receipt, even if a later
            # command fails before pytest can collect anything.
            # Retried, ignored and inverted exits are not gate evidence.
            latest = {item.request.run_id: item for item in outcomes}
            for run_id, outcome in latest.items():
                match = re.fullmatch(r'(commands(?:_pre|_post)?)\[(\d+)\]', run_id)
                if not match or type(outcome.exit_code) is not int or outcome.exit_code < 0:
                    continue
                configured = tox_env.conf[match[1]][int(match[2])]
                if (configured.ignore_exit_code or getattr(configured, 'invert_exit_code', False)
                        or list(configured.args) != list(outcome.request.cmd)):
                    continue
                _record_process_exit(Path(root), outcome.metadata.get('pid'), os.getpid(), outcome.exit_code,
                    scope='manager_command',
                    diagnostic=outcome.out + '\n' + outcome.err if outcome.exit_code > 0 else None)
        except Exception:
            pass  # Unsupported manager APIs leave ownership unverified.


def tox_runtest_post(venv):
    folder = os.environ.get('REPO_ENV_NATIVE_REPORTS')
    if folder:
        _restore_tox_native_cleanup(folder, os.environ.get('REPO_ENV_SOURCE_ROOT'),
                                    environment=getattr(venv.envconfig, 'envname', ''), owner_pid=os.getpid())


tox_after_run_commands.tox_impl = {'optionalhook': True}
tox_runtest_post.tox_impl = {'optionalhook': True}


def tox_env_teardown(tox_env):
    """Record failed interpreter discovery without rerunning it or changing tox.

    Teardown also runs for skipped environments. Read only an attempted search's
    cached result, so unselected environments and arbitrary test output cannot
    manufacture missing prerequisites. This supports both skip and fail policy.
    """
    root = os.environ.get('REPO_ENV_NATIVE_REPORTS')
    if (not root or any(os.environ.get(key) for key in (
            'REPO_ENV_PYTEST_OWNER', 'REPO_ENV_UNITTEST_OWNER', 'REPO_ENV_TESTFLO_OWNER',
            'REPO_ENV_NOSE2_OWNER', 'REPO_ENV_SPHINX_OWNER', 'REPO_ENV_LIT_OWNER'))
            or getattr(tox_env, '_base_python_searched', False) is not True
            or getattr(tox_env, '_base_python', False) is not None):
        return
    try:
        requested = list(tox_env.conf['base_python'])
        if not requested or not all(isinstance(value, str) for value in requested):
            return
        record = {'manager': 'tox', 'environment': tox_env.conf.name,
                  'requested': requested, 'status': 'missing',
                  'source': 'native_interpreter_discovery', 'python': sys.executable,
                  'ci_stage': os.environ.get('REPO_ENV_CI_STAGE')}
        identity = hashlib.sha256(_json_text([os.getpid(), record]).encode()).hexdigest()
        path = Path(root) / ('missing-interpreter-' + identity + '.json')
        temporary = path.with_suffix('.tmp')
        temporary.write_text(_json_text(record), encoding='utf-8')
        temporary.replace(path)
    except (OSError, ValueError, TypeError, KeyError, AttributeError):
        pass  # Unsupported manager APIs leave discovery unverified.


tox_env_teardown.tox_impl = {'optionalhook': True}


def _install_tox_setup_adapter(*, preparing=False):
    """Reuse only a successful, unchanged tox-pdm dependency installation.

    Embedded in preparation and loaded by the validation sitecustomize. Test
    commands and tox environment/package setup retain their native behavior.
    """
    import hashlib
    try:
        from importlib import metadata as _metadata
    except ImportError:
        try:
            import importlib_metadata as _metadata
        except ImportError:
            return  # Optional tox-pdm cache; native setup still runs normally.
    import json
    import os
    from pathlib import Path
    import sys
    import time

    argv = getattr(sys, 'orig_argv', [])
    if not (Path(sys.argv[0]).name in {'tox', 'tox.exe'} or
            any(argv[i:i + 2] == ['-m', 'tox'] for i in range(len(argv) - 1))):
        return
    try:
        from tox_pdm.plugin import PdmRunner
        from tox.execute.api import Outcome
        from tox.execute.request import ExecuteRequest
    except ImportError:
        return
    if getattr(PdmRunner.execute, '_repo_env_setup_adapter', False):
        return
    original = PdmRunner.execute

    def execute(self, cmd, stdin, show=None, cwd=None, run_id='', executor=None, **kwargs):
        def native():
            return original(self, cmd, stdin, show, cwd, run_id, executor, **kwargs)
        # Only tox-pdm's own dependency phase qualifies. Commands, commands_pre
        # and custom executors must always execute, even if they invoke PDM.
        # Extra native options are not covered by the preparation receipt.
        if (run_id != 'install_deps' or executor is not None or kwargs or len(cmd) < 3
                or str(cmd[0]) != self.options.pdm or list(cmd[1:3]) != ['sync', '--no-self']):
            return native()
        receipt = Path(self.env_dir) / '.repo-env-pdm-setup.json'
        try:
            root = Path(self.core['tox_root'])
            inputs = {}
            for name in ('pyproject.toml', 'pdm.lock', 'pdm.toml', '.pdm.toml', 'tox.ini', 'setup.cfg', '.pdm-python'):
                path = root / name
                if path.exists():
                    if path.stat().st_size > 8_000_000:
                        return native()
                    inputs[name] = hashlib.sha256(path.read_bytes()).hexdigest()
            if 'pdm.lock' not in inputs:
                return native()
            environment = self.environment_variables
            policy = {k: v for k, v in environment.items()
                      if k.startswith(('PDM_', 'PIP_', 'UV_')) or k == 'VIRTUAL_ENV'}
            for key in ('PIP_CONSTRAINT', 'PIP_BUILD_CONSTRAINT', 'PIP_REQUIREMENT',
                        'UV_CONSTRAINT', 'UV_BUILD_CONSTRAINT'):
                for name in policy.get(key, '').split():
                    path = Path(cwd or root) / name
                    if not path.is_file() or path.stat().st_size > 8_000_000:
                        return native()
                    inputs[str(path)] = hashlib.sha256(path.read_bytes()).hexdigest()
            identity = {'command': [str(arg) for arg in cmd], 'cwd': str(cwd or root),
                'environment': str(self.env_dir), 'policy': policy, 'inputs': inputs,
                'venv': (Path(self.env_dir) / 'pyvenv.cfg').read_text(),
                'tools': {name: _metadata.version(name) for name in ('tox', 'tox-pdm')}}
            key = hashlib.sha256(json.dumps(identity, sort_keys=True).encode()).hexdigest()
            saved = json.loads(receipt.read_text()) if receipt.is_file() and receipt.stat().st_size < 4096 else {}
        except (OSError, ValueError, KeyError, AttributeError, _metadata.PackageNotFoundError):
            return native()
        if not preparing and saved == {'schema_version': 1, 'key': key, 'exit_code': 0}:
            notice = '[repo-env-setup] Reusing prepared PDM dependencies in ' + str(self.env_dir)
            print(notice, file=sys.stderr, flush=True)
            now = time.monotonic()
            return Outcome(ExecuteRequest(cmd, Path(cwd or root), environment, stdin, run_id),
                False, 0, '', notice + '\n', now, now, [str(arg) for arg in cmd],
                {'repo_env_setup': 'reused_preparation', 'receipt_sha256': key})
        # Never retain an earlier success if a new preparation fails.
        try:
            receipt.unlink()
        except FileNotFoundError:
            pass
        outcome = native()
        if preparing and outcome.exit_code == 0:
            receipt.write_text(json.dumps({'schema_version': 1, 'key': key, 'exit_code': 0}))
        return outcome

    execute._repo_env_setup_adapter = True
    PdmRunner.execute = execute


def _run_checked_nox_preparation(command):
    """Observe native/flagged Nox launches without changing their interpreter.

    Used when in-process instrumentation would alter Python startup options.
    The fresh report is a preparation observation, never a test result.
    """
    import json
    from pathlib import Path
    import subprocess
    import sys
    import tempfile
    with tempfile.TemporaryDirectory(prefix='rea-nox-prepare-') as directory:
        report = Path(directory) / 'report.json'
        boundary = command.index('--') if '--' in command else len(command)
        result = subprocess.run([*command[:boundary], '--report', str(report), *command[boundary:]])
        if result.returncode:
            raise SystemExit(result.returncode if result.returncode > 0 else 128 - result.returncode)
        try:
            data = json.loads(report.read_text())
            sessions = data.get('sessions') if isinstance(data, dict) else None
            complete = (isinstance(sessions, list) and bool(sessions)
                        and all(isinstance(item, dict) and item.get('result') == 'success' for item in sessions))
        except (OSError, ValueError):
            complete, sessions = False, None
        if not complete:
            raise RuntimeError('[repo-env-setup] Nox preparation incomplete: no complete nonempty successful '
                               'session report. Inspect the original output, entry guards and runtime prerequisites.')
        summary = [{'name': item.get('session', item.get('name', '?')), 'status': item['result']}
                   for item in sessions]
        print('[repo-env-setup] Nox preparation verified: ' + json.dumps(summary, sort_keys=True),
              file=sys.stderr, flush=True)


def _prepare_missing_nox_python(runner, *, uv='/opt/tools/uv/bin/uv',
                                directory='/opt/env-agent-python', bin_directory='/opt/env-agent-tools/bin'):
    """Supply an exact CPython requested by a selected Nox session during setup.

    Called only after Nox's own resolver reports a missing interpreter. Keep
    custom paths, implementations and backend policies under native control.
    Self-contained because online preparation embeds this source in its owner.
    """
    import json
    import os
    from pathlib import Path
    import re
    import shlex
    import subprocess
    import sys

    requested = getattr(runner.func, 'python', None)
    if not isinstance(requested, str):
        return False
    match = re.fullmatch(r'(?:python)?(3\.\d+(?:\.\d+)?)', requested)
    backend = (getattr(runner.global_config, 'force_venv_backend', None)
               or getattr(runner.func, 'venv_backend', None)
               or getattr(runner.global_config, 'default_venv_backend', 'virtualenv'))
    if (not match or not isinstance(backend, str)
            or not set(backend.split('|')) <= {'virtualenv', 'venv', 'uv'}):
        return False
    # A custom executable PATH remains authoritative. Never replace a project
    # interpreter or change the unversioned python/python3 defaults.
    if bin_directory not in os.environ.get('PATH', '').split(os.pathsep) or not os.access(uv, os.X_OK):
        return False
    version = match[1]
    alias = Path(bin_directory) / ('python' + version)
    if os.path.lexists(alias):
        return False
    env = dict(os.environ, UV_PYTHON_INSTALL_DIR=directory, UV_PYTHON_DOWNLOADS='automatic',
               UV_NATIVE_TLS='true', UV_NO_CONFIG='true', UV_NO_CACHE='true')
    # Compatible with pinned uv 0.6.17: --default is preview-only and cannot
    # accept multiple targets. Neither default aliases nor preview are needed.
    print('[repo-env-setup] Preparing Nox interpreter: ' + json.dumps(
        {'session': str(runner.name), 'python': requested, 'backend': backend}), file=sys.stderr, flush=True)
    subprocess.run([uv, 'python', 'install', version], env=env, check=True)
    found = subprocess.check_output([uv, 'python', 'find', '--managed-python', '--no-python-downloads', version],
                                    env=env, universal_newlines=True).strip()
    executable = Path(found).resolve()
    if not executable.is_file() or Path(directory).resolve() not in executable.parents:
        raise RuntimeError('Nox Python installation resolved outside its managed environment: ' + found)
    identity = json.loads(subprocess.check_output([str(executable), '-c',
        'import json, sys; print(json.dumps([sys.implementation.name, list(sys.version_info[:3])]))'],
        env=env, universal_newlines=True))
    expected = [int(part) for part in version.split('.')]
    if identity[0] != 'cpython' or identity[1][:len(expected)] != expected:
        raise RuntimeError('Nox Python installation does not match the requested CPython ' + version)
    alias.parent.mkdir(parents=True, exist_ok=True)
    # Exec wrappers preserve the real executable/home for relocatable Python
    # and venv creation. A cross-directory symlink can record the wrong home.
    with alias.open('x') as stream:
        stream.write('#!/bin/sh\nexec ' + shlex.quote(str(executable)) + ' "$@"\n')
    alias.chmod(0o755)
    print('[repo-env-setup] Nox interpreter prepared: ' + json.dumps(
        {'session': str(runner.name), 'python': requested, 'executable': str(executable), 'alias': str(alias)}),
        file=sys.stderr, flush=True)
    return True


def _install_nox_setup_adapter(*, preparing=False):
    """Prepare literal installer runs in their Nox venv; reuse only recorded runs.

    This self-contained function is also embedded in the online preparation
    command. Repository files and test commands are never rewritten.
    """
    import hashlib
    import json
    import os
    from pathlib import Path
    import re
    import sys
    from nox.sessions import Session

    if getattr(Session.run, '_repo_env_setup_adapter', False):
        return getattr(Session.run, '_repo_env_verify_preparation', None)
    original = Session.run
    original_install = getattr(Session, 'run_install', Session.run_always)
    install_methods = {name: getattr(Session, name) for name in ('install', 'conda_install')
                       if hasattr(Session, name)}
    reset = set()

    verify_preparation = None
    if preparing:
        from nox import tasks
        from nox.sessions import SessionRunner
        from nox.virtualenv import InterpreterNotFound
        original_create_venv = SessionRunner._create_venv

        def create_venv(runner):
            try:
                return original_create_venv(runner)
            except InterpreterNotFound:
                if not _prepare_missing_nox_python(runner):
                    raise
            # A fresh native venv object discards the failed resolver cache.
            # Session names, requested Python and backend stay unchanged.
            return original_create_venv(runner)

        SessionRunner._create_venv = create_venv
        original_manifest = tasks.run_manifest
        observed = {'complete': False, 'sessions': [], 'problem': 'No Nox session manifest was executed.'}

        def run_manifest(manifest, global_config):
            # Snapshot the selected sessions before Nox consumes its iterator.
            # Notifications/dependencies may add more, but cannot replace any
            # originally selected session. Skips are not completed preparation.
            selected = {id(session) for session, enabled in manifest.list_all_sessions() if enabled}
            observed['problem'] = 'Nox stopped before the selected session preparation completed.'
            results = original_manifest(manifest, global_config)
            finished = set()
            for result in results:
                status = getattr(getattr(result, 'status', None), 'name', '')
                session = getattr(result, 'session', None)
                observed['sessions'].append({'name': str(getattr(session, 'name', '?')), 'status': status})
                if status == 'SUCCESS':
                    finished.add(id(session))
            observed['complete'] = (bool(selected) and selected <= finished and bool(results)
                                    and all(item['status'] == 'SUCCESS' for item in observed['sessions']))
            observed['problem'] = 'One or more selected Nox sessions were absent, skipped or unsuccessful.'
            return results

        def verify_preparation():
            if not observed['complete']:
                raise RuntimeError('[repo-env-setup] Nox preparation incomplete: ' + observed['problem']
                                   + ' Sessions: ' + json.dumps(observed['sessions'], sort_keys=True)
                                   + ' Inspect the original output, entry guards and runtime prerequisites.')
            print('[repo-env-setup] Nox preparation verified: ' + json.dumps(observed['sessions'], sort_keys=True),
                  file=sys.stderr, flush=True)

        tasks.run_manifest = run_manifest

    def installer(args):
        if not args or not all(isinstance(arg, (str, os.PathLike)) for arg in args):
            return False
        argv = [os.fspath(arg) for arg in args]
        parsed = python_invocation(argv)
        if parsed:
            if parsed['kind'] != 'module':
                return False
            argv = [parsed['target'], *parsed['args']]
        if not argv:
            return False
        tool, tail = Path(argv[0]).name, argv[1:]
        return (tool in {'poetry', 'pdm'} and tail[:1] in (['install'], ['sync']) or
                tool in {'pip', 'pip3'} and tail[:1] == ['install'] or
                tool == 'uv' and (tail[:1] == ['sync'] or tail[:2] == ['pip', 'install']))

    def version_query(args):
        # A literal version query is setup input even when its output is used
        # by Python control flow. Never infer this from silent=True: tests and
        # arbitrary scripts may also capture output. Module/-c/script operands
        # must not be mistaken for interpreter options.
        if not args or not all(isinstance(arg, (str, os.PathLike)) for arg in args):
            return False
        argv = [os.fspath(arg) for arg in args]
        parsed = python_invocation(argv)
        if parsed:
            return ((parsed['kind'] == 'inspect' and parsed['target'] in {'--version', '-V'}
                     and not parsed['args']) or
                    (parsed['kind'] == 'module' and parsed['args'] == ['--version']))
        return len(argv) == 2 and argv[1] == '--version'

    def prepared_install(method, native, session, args, kwargs):
        if not getattr(session.virtualenv, 'is_sandboxed', False):
            return native(session, *args, **kwargs)
        location = getattr(session.virtualenv, 'location', None)
        if not location:
            return native(session, *args, **kwargs)
        receipt = Path(location) / '.repo-env-setup.json'
        try:
            # Streams/callables cannot be replayed. Keep their native behavior.
            # Old Nox copies os.environ into session.env; newer Nox stores only
            # overrides. Inherited observer/process variables are not session
            # policy and differ between preparation, collection and execution.
            environment = {name: value for name, value in session.env.items()
                           if name not in os.environ or value != os.environ[name]}
            call = json.dumps([method, session.name, str(Path.cwd()),
                               [os.fspath(a) for a in args], kwargs, environment],
                              sort_keys=True)
        except (TypeError, ValueError):
            return native(session, *args, **kwargs)
        key = hashlib.sha256(call.encode()).hexdigest()
        if preparing and receipt not in reset:
            try:
                receipt.unlink()
            except FileNotFoundError:
                pass
            reset.add(receipt)
        try:
            saved = json.loads(receipt.read_text())
            records = saved['calls'] if saved.get('schema_version') == 2 else {}
            if not isinstance(records, dict):
                records = {}
        except (OSError, ValueError, KeyError, AttributeError):
            records = {}
        if preparing:
            if session._runner.global_config.no_install and session.virtualenv._reused:
                raise RuntimeError('Cannot prepare Nox installer with --no-install: ' + str(location))
            value = native(session, *args, **kwargs)
            if value is None or isinstance(value, (str, bool)):
                # The digest identifies the call without persisting environment
                # values or command arguments, which may contain credentials.
                records[key] = {'result': value}
                receipt.write_text(json.dumps({'schema_version': 2, 'calls': records}))
            return value
        record = records.get(key)
        if session.virtualenv._reused and isinstance(record, dict) and 'result' in record:
            print('[repo-env-setup] Reusing prepared installer in ' + str(location) + ': ' + method,
                  file=sys.stderr, flush=True)
            return record.get('result')
        # Old images, changed commands and missing receipts must still expose
        # their real setup failures, never manufacture a successful install.
        return native(session, *args, **kwargs)

    def run(session, *args, **kwargs):
        if preparing and version_query(args):
            return original_install(session, *args, **kwargs)
        if installer(args):
            native = original_install if preparing else original
            if '--dry-run' in args:
                return native(session, *args, **kwargs)  # A preview is a fresh query, not a completed install.
            return prepared_install('run', native, session, args, kwargs)
        return original(session, *args, **kwargs)

    def run_install(session, *args, **kwargs):
        if installer(args) and '--dry-run' not in args:
            return prepared_install('run_install', original_install, session, args, kwargs)
        # run_always/run_install also carry setup queries whose return values
        # drive Python control flow. Execute them afresh with native semantics.
        return original_install(session, *args, **kwargs)

    def wrap_install(method, native):
        def install(session, *args, **kwargs):
            if '--dry-run' in args:
                return native(session, *args, **kwargs)
            return prepared_install(method, native, session, args, kwargs)
        return install

    run._repo_env_setup_adapter = True
    run._repo_env_verify_preparation = verify_preparation
    Session.run = run
    Session.run_install = run_install
    Session.run_always = run_install
    for method, native in install_methods.items():
        setattr(Session, method, wrap_install(method, native))
    return verify_preparation


def _nox_reuse_options(tail, repo):
    """Reuse prepared environments without suppressing native setup queries."""
    boundary = tail.index('--') if '--' in tail else len(tail)
    args = tail[:boundary]
    if runner_mode(['nox', *args]) != 'test':
        return []
    # An alternate Noxfile can change cwd before resolving envdir; leave these
    # less direct launches to Nox rather than borrowing an unrelated .nox tree.
    if any(arg == '--noxfile' or arg.startswith(('-f', '--noxfile=')) for arg in args):
        return []
    directory = '.nox'
    for index, arg in enumerate(args):
        if arg == '--envdir':
            if index + 1 >= len(args) or args[index + 1].startswith('-'):
                return []
            directory = args[index + 1]
        elif arg.startswith('--envdir='):
            directory = arg.partition('=')[2]
        elif (arg in {'-N', '--no-reuse-existing-virtualenvs', '-r', '-R',
                     '--reuse-existing-virtualenvs', '--reuse-venv'}
              or arg.startswith('--reuse-venv=')):
            return []
    return ['--reuse-existing-virtualenvs'] if directory and (repo / directory).is_dir() else []


def _reuse_staged_nox_environment(argv):
    """Reuse online-prepared Nox environments inside a staged shell recipe."""
    if os.environ.get('REPO_ENV_CI_STAGE'):
        options = _nox_reuse_options(argv[1:], Path.cwd())
        boundary = argv.index('--') if '--' in argv else len(argv)
        argv[boundary:boundary] = options


def _install_nose2_hooks(native):
    """Observe nose2's final plugin events and its native selected suite.

    nose2 does not subclass TextTestRunner/TestResult. Observe its own event
    dispatch after plugins have mapped outcomes, including multiprocessing's
    parent-side replay. Collection replaces only the final executor, like
    nose2's collect plugin; L3 keeps the authored executor and configuration.
    """
    from nose2 import events, loader, util
    if getattr(native.PluggableTestRunner.run, '_repo_env_observed', False):
        return
    mode = os.environ['REPO_ENV_NATIVE_MODE']
    active = {}
    selected = []
    sources = _UnittestSources(os.environ.get('REPO_ENV_SOURCE_ROOT') or
                               os.environ.get('REPO_ENV_NATIVE_REPO') or Path.cwd())

    # nose2 has its own loader, so unittest's loader hooks never see these
    # modules. Retain even empty/guarded modules inspected during discovery;
    # the final plugin-selected suite supplies the actual implementations.
    load_module = loader.PluggableTestLoader.loadTestsFromModule
    def observed_module(instance, module, *args, **kwargs):
        if not _WORKER and _PYTEST_CONFIG is None and not _NOSE2_RUNNING and not _SPHINX_RUNNING and not os.environ.get('REPO_ENV_LIT_OWNER'):
            sources.module(module)
        return load_module(instance, module, *args, **kwargs)
    loader.PluggableTestLoader.loadTestsFromModule = _observe_test_imports(observed_module)

    def cases(suite):
        if isinstance(suite, unittest.BaseTestSuite):
            for item in suite:
                yield from cases(item)
        else:
            yield suite

    failed_load = loader.PluggableTestLoader._makeFailedTest
    def observed_failed_load(instance, classname, name, exception):
        suite = failed_load(instance, classname, name, exception)
        info = exception if isinstance(exception, tuple) else (
            type(exception), exception, exception.__traceback__)
        for case in cases(suite):
            case._repo_env_load_error = info
        return suite
    loader.PluggableTestLoader._makeFailedTest = observed_failed_load

    def collect(suite, result):
        # Only native discovery-error placeholders are reported as errors.
        # No fixtures, test methods or user-defined TestCase.run are invoked.
        for test in cases(suite):
            result.startTest(test)
            error = getattr(test, '_repo_env_load_error', None)
            if error:
                if error[2] is None:
                    # nose2 formats a missing traceback as serialized worker
                    # data. Supply a traceback for its saved discovery error,
                    # without executing the synthetic test or user fixtures.
                    try:
                        raise error[1]
                    except BaseException:
                        error = sys.exc_info()
                result.addError(test, error)
            else:
                result.addSuccess(test)
            result.stopTest(test)

    dispatch = events.Hook.__call__
    def observed_event(hook, event):
        value = dispatch(hook, event)
        if not active or os.getpid() != active['pid']:
            return value  # Parent replay is the sole source of outcome counts.
        if hook.method == 'startTestRun' and getattr(event, 'runner', None) is active['runner']:
            active['result'] = event.result
            selected_cases = list(cases(event.suite))
            selected.extend(test.id() for test in selected_cases)
            _UNITTEST_SELECTION[:] = selected
            _REPORT.update(collected=len(selected), report_complete=False)
            _selection(selected)
            sources.cases(selected_cases)
            sources.publish(len(selected))
            if event.handled:
                _observation_error(_REPORT, 'A nose2 plugin handled execution before suite observation.')
            elif mode == 'collect':
                event.executeTests = collect
                _REPORT['execution_adjustments'] = [{'kind': 'deferred_test_execution', 'tool': 'nose2',
                    'reason': 'L2 enumerates the native plugin-selected suite without running fixtures or tests.'}]
            elif getattr(event.executeTests, '__module__', '') == 'nose2.plugins.collect':
                active['collect_only'] = True
                _observation_error(_REPORT, 'nose2 collection-only configuration cannot supply L3 test outcomes.')
            _flush_report(force=True)
            return value
        if getattr(event, 'result', None) is not active.get('result') or active.get('result') is None:
            return value  # Nested runners are part of the outer test, not extra suites.
        if hook.method == 'testOutcome' and mode == 'collect':
            if event.outcome in {'error', 'failed'}:
                _REPORT['errors'] += 1
                _REPORT['collection_errors'] += 1
                _record_failure(event.test.id(), 'collect', 'failed', util.exc_info_to_string(event.exc_info, event.test),
                                exception_tree=_exception_evidence(event.exc_info[1], event.exc_info[2]))
            return value
        if mode != 'run' or active.get('collect_only'):
            return value
        if hook.method == 'startTest':
            _unittest_start(event.result, event.test)
        elif hook.method == 'stopTest':
            _unittest_stop(event.result, event.test)
        elif hook.method == 'testOutcome':
            test, kind = event.test, event.outcome
            if kind == 'subtest':
                if event.exc_info is None:
                    return value
                parent = getattr(test, 'test_case', test)
                kind = 'failed' if issubclass(event.exc_info[0], parent.failureException) else 'error'
            outcome = {'passed': 'passed' if event.expected else 'xpassed',
                       'failed': 'xfailed' if event.expected else 'failed',
                       'error': 'errors', 'skipped': 'skipped'}.get(kind)
            if outcome is None:
                _observation_error(_REPORT, 'Unrecognized nose2 outcome: ' + str(kind))
                return value
            # Some Python versions emit a skipped selected item without
            # startTest/stopTest. Fixture errors/skips keep their own identity.
            unstarted_skip = (outcome == 'skipped' and test.id() in selected
                              and test.id() not in _unittest_cases(event.result))
            if unstarted_skip:
                _unittest_start(event.result, test)
            _unittest_outcome(event.result, test, outcome)
            detail = (util.exc_info_to_string(event.exc_info, test) if event.exc_info
                      else str(event.reason or kind))
            if outcome in {'failed', 'errors', 'xpassed'}:
                _record_failure(test.id(), 'call' if outcome != 'errors' else 'setup', 'failed', detail,
                    exception_tree=_exception_evidence(event.exc_info[1], event.exc_info[2]) if event.exc_info else None)
            elif outcome in {'skipped', 'xfailed'}:
                _record_skip(test.id(), 'call', detail, outcome=outcome)
            if unstarted_skip:
                _unittest_stop(event.result, test)
        _flush_report()
        return value
    events.Hook.__call__ = observed_event

    run = native.PluggableTestRunner.run
    def observed_run(runner, suite):
        global _NOSE2_RUNNING
        if _PYTEST_CONFIG is not None or _NOSE2_RUNNING or _SPHINX_RUNNING or os.environ.get('REPO_ENV_LIT_OWNER'):
            return run(runner, suite)
        _NOSE2_RUNNING = True
        previous_owner = os.environ.get('REPO_ENV_NOSE2_OWNER')
        os.environ['REPO_ENV_NOSE2_OWNER'] = str(os.getpid())
        active.update(runner=runner, pid=os.getpid(), result=None, collect_only=False)
        _REPORT.update(adapter='nose2', mode=mode, python_executable=sys.executable,
                       python_prefix=sys.prefix, report_complete=False)
        try:
            result = run(runner, suite)
            failed = any(_REPORT.get(k) for k in ('failed', 'errors', 'xpassed'))
            _recheck_installed_sources()
            _REPORT['report_complete'] = (bool(active.get('result'))
                and not _REPORT.get('infrastructure_error')
                and (mode == 'collect' or _REPORT['completed'] == _REPORT['collected'] or failed))
            return result
        finally:
            active.clear()
            _NOSE2_RUNNING = False
            if previous_owner is None:
                os.environ.pop('REPO_ENV_NOSE2_OWNER', None)
            else:
                os.environ['REPO_ENV_NOSE2_OWNER'] = previous_owner
            _REPORT['active_test'] = None
            _flush_report(force=True)
    observed_run._repo_env_observed = True
    native.PluggableTestRunner.run = _observe_test_imports(observed_run)


def _install_sphinx_doctest_hooks(native):
    """Observe native Sphinx blocks, including fixtures, without converting tests.

    Sphinx has no collect-only builder. Its own test_group constructs DocTests;
    defer only runner.run during discovery, then call the unchanged group once
    for execution. Native skipif selection and comparison flags remain intact.
    A block is one observed item, not one item per interactive prompt.
    """
    builder = native.DocTestBuilder
    if getattr(builder.test_group, '_repo_env_observed', False):
        return
    mode = os.environ['REPO_ENV_NATIVE_MODE']
    group_method, runner_method = builder.test_group, native.SphinxDocTestRunner.run
    doc_method, finish_method = builder.test_doc, builder.finish
    active, ids, outcomes, sources = {}, [], [], set()
    document_blocks = {}
    unresolved = [0]
    root = Path(os.environ.get('REPO_ENV_SOURCE_ROOT') or Path.cwd()).absolute()
    mapper = _InstalledSourceMap(root, capture_generated=True)

    def nested():
        return (_PYTEST_CONFIG is not None or _NOSE2_RUNNING or _SPHINX_RUNNING or
                bool(os.environ.get('REPO_ENV_UNITTEST_OWNER') or os.environ.get('REPO_ENV_LIT_OWNER')))

    def source_file(value):
        try:
            path = Path(value).absolute()
            relative = mapper.add(path, dependency=True)
            sources.add(relative)
            return relative
        except (ValueError, OSError):
            unresolved[0] += 1
            return '<unresolved-document>'

    def selected():
        _REPORT['collected'] = len(ids)
        _selection(ids)
        flags = sorted(doctest.OPTIONFLAGS_BY_NAME)
        documents = {name: ['sphinx'] for name in sources if test_source_kind(name) == 'document'}
        _REPORT['test_sources'] = {'schema_version': 4, 'files': sorted(sources)[:MAX_FILES],
            'document_parsers': documents, 'document_optionflags': {name: flags for name in documents},
            'sphinx_blocks': {name: sorted(document_blocks.get(name, ())) for name in documents},
            'kinds': test_source_counts(sources), 'unresolved_items': unresolved[0],
            'collected': len(ids), 'complete': not unresolved[0] and len(sources) <= MAX_FILES and
            len(flags) <= 128 and all(re.fullmatch(r'[A-Za-z_]\w{0,63}', flag) for flag in flags)}
        _finish_collection_sources(root, _REPORT['test_sources'], mapper)
        _flush_report(force=True)

    def run(runner, test, *args, **kwargs):
        instance = active.get('builder')
        if instance is None:
            return runner_method(runner, test, *args, **kwargs)
        role = ('test' if runner is instance.test_runner else
                'setup' if runner is instance.setup_runner else
                'cleanup' if runner is instance.cleanup_runner else None)
        if role is None:
            return runner_method(runner, test, *args, **kwargs)
        signature = hashlib.sha256(json.dumps([test.name, test.filename, test.lineno,
            [(e.source, e.want, e.exc_msg, sorted(e.options.items())) for e in test.examples]],
            sort_keys=True).encode()).hexdigest()
        if active.get('discover'):
            if role == 'test':
                number = len(active['blocks']) + 1
                nodeid = active['document'] + '::sphinx::' + test.name + '::block-' + str(number) + '-' + signature[:16]
                active['blocks'].append((signature, nodeid))
                ids.append(nodeid)
            return doctest.TestResults(0, 0)
        nodeid = active['document'] + '::sphinx::' + test.name + '::' + role
        if role == 'test':
            index = active['index']
            active['index'] += 1
            if index >= len(active['blocks']) or active['blocks'][index][0] != signature:
                _observation_error(_REPORT, 'Sphinx execution differs from native block discovery')
            else:
                nodeid = active['blocks'][index][1]
        _start_test(nodeid)
        captured = []
        destination = kwargs.get('out')
        if destination is not None and not args:
            def out(text):
                captured.append(text)
                return destination(text)
            kwargs['out'] = out
        try:
            result = runner_method(runner, test, *args, **kwargs)
            failed, attempted = result
            if role == 'test':
                outcome = 'failed' if failed else 'passed' if attempted else 'skipped'
                _REPORT[outcome] += 1
                outcomes.append({'nodeid': nodeid, 'completed': 1, outcome: 1})
                if outcome == 'skipped':
                    _record_skip(nodeid, 'call', 'Native doctest flags skipped every example in this block')
                _stop_test()
            elif failed:
                _REPORT['errors'] += 1
            if failed:
                _record_failure(nodeid, 'call' if role == 'test' else role, 'failed', ''.join(captured))
            return result
        finally:
            _REPORT['active_test'] = None
            _REPORT.pop('active_test_started_at', None)
            _flush_report(force=True)

    def group(instance, value):
        global _SPHINX_RUNNING
        if nested() or 'document' not in active:
            return group_method(instance, value)
        previous_owner = os.environ.get('REPO_ENV_SPHINX_OWNER')
        previous_running = _SPHINX_RUNNING
        _SPHINX_RUNNING = True
        os.environ['REPO_ENV_SPHINX_OWNER'] = str(os.getpid())
        active.update(builder=instance, blocks=[], index=0, discover=True)
        try:
            # The builder has already applied its directives, includes, groups
            # and skipif settings. Setup/cleanup can each span several files.
            for block in (*value.setup, *(pair[0] for pair in value.tests), *value.cleanup):
                if block.filename in ('<global_setup>', '<global_cleanup>'):
                    continue  # Sphinx configuration, outside document source.
                if not block.filename:
                    unresolved[0] += 1
                    continue
                name = source_file(Path(instance.srcdir) / block.filename)
                if test_source_kind(name) == 'document':
                    if type(block.lineno) is not int:
                        unresolved[0] += 1
                        continue
                    code = block.code.rstrip('\n')
                    if code.strip():
                        document_blocks.setdefault(name, set()).add((block.lineno, len(code.splitlines()),
                            block.type, hashlib.sha256(code.encode('utf-8')).hexdigest()))
            group_method(instance, value)
            selected()
            if mode == 'run':
                active['discover'] = False
                group_method(instance, value)
                _record_test_outcomes(_REPORT, outcomes)
        finally:
            active.pop('builder', None)
            active['discover'] = False
            _SPHINX_RUNNING = previous_running
            if previous_owner is None:
                os.environ.pop('REPO_ENV_SPHINX_OWNER', None)
            else:
                os.environ['REPO_ENV_SPHINX_OWNER'] = previous_owner
    group._repo_env_observed = True

    def document(instance, docname, doctree):
        if nested():
            return doc_method(instance, docname, doctree)
        _REPORT.update(adapter='sphinx_doctest_blocks', mode=mode,
                       python_executable=sys.executable, python_prefix=sys.prefix, report_complete=False)
        active['document'] = source_file(instance.env.doc2path(docname))
        try:
            return doc_method(instance, docname, doctree)
        finally:
            active.pop('document', None)

    def finish(instance):
        if nested():
            return finish_method(instance)
        value = finish_method(instance)
        selected()
        _recheck_installed_sources()
        failed = any(_REPORT[k] for k in ('failed', 'errors'))
        _REPORT['report_complete'] = not _REPORT.get('infrastructure_error') and (
            mode == 'collect' or _REPORT['completed'] == len(ids) or failed)
        if mode == 'collect':
            _REPORT['execution_adjustments'] = [{'kind': 'deferred_test_execution', 'tool': 'sphinx.ext.doctest',
                'reason': 'Native group discovery defers runner execution of setup, test and cleanup blocks.'}]
        _flush_report(force=True)
        return value

    native.SphinxDocTestRunner.run = run
    builder.test_group, builder.test_doc, builder.finish = group, _observe_test_imports(document), finish


def _install_lit_worker(worker):
    # lit pickles its public execute function for the pool. Observe the inner
    # call in the worker so concurrent deadlines belong to the executing PID.
    execute = getattr(worker, '_execute', None)
    if not callable(execute) or getattr(execute, '_repo_env_observed', False):
        return

    @functools.wraps(execute)
    def observed(test, config):
        global _WORKER, _REPORT
        if not os.environ.get('REPO_ENV_LIT_OWNER'):
            return execute(test, config)
        previous = _WORKER, _REPORT
        _WORKER, _REPORT = True, _new_test_report()
        try:
            _start_test(test.getFullName())
            try:
                return execute(test, config)
            finally:
                _stop_test()
        finally:
            _WORKER, _REPORT = previous
    observed._repo_env_observed = True
    worker._execute = observed


def _lit_outcomes(tests):
    kinds = {'PASS': 'passed', 'FLAKYPASS': 'passed', 'FAIL': 'failed', 'XFAIL': 'xfailed',
             'XPASS': 'xpassed', 'UNSUPPORTED': 'skipped', 'UNRESOLVED': 'errors', 'TIMEOUT': 'failed'}
    records = []
    for test in tests:
        node = test.getFullName()
        result = test.result
        code = getattr(getattr(result, 'code', None), 'name', None)
        outcome = kinds.get(code)
        if not outcome:
            # lit also uses SKIPPED for unstarted tests after an interruption
            # or --max-failures. Those are not completed executions.
            if code != 'SKIPPED':
                _observation_error(_REPORT, 'Unrecognized lit result for ' + node + ': ' + str(code))
            continue
        _REPORT['completed'] += 1
        _REPORT[outcome] += 1
        records.append({'nodeid': node, 'completed': 1, outcome: 1})
        if outcome in {'failed', 'errors', 'xpassed'}:
            _record_failure(node, 'call', 'failed', result.output or code)
        elif outcome in {'skipped', 'xfailed'}:
            _record_skip(node, 'call', result.output or code, outcome=outcome)
        if code == 'TIMEOUT':
            _REPORT['timed_out_tests'] += 1
    _record_test_outcomes(_REPORT, records)


def _lit_sources(tests, configs, shell_format, root):
    mapper = _IMPORT_OBSERVER.source_mapper
    inputs, hashes, files = {}, {}, set()
    total = 0
    for path in configs:
        if test_source_kind(path) != 'python':
            raise ValueError('Unknown Python configuration source: ' + str(path))
        files.add(mapper.add(path))
    for test in tests:
        if type(test.config.test_format) is not shell_format:
            raise ValueError('Unsupported lit test format: ' + type(test.config.test_format).__name__)
        path = Path(test.getFilePath()).absolute()
        name = mapper.regular(path, root)
        if name not in hashes:
            data = _installed_source_bytes(path, root, min(MAX_FILE_BYTES, MAX_SCAN_BYTES - total))
            total += len(data)
            hashes[name] = hashlib.sha256(data).hexdigest()
        inputs[test.getFullName()] = {'file': name, 'sha256': hashes[name]}
        if test_source_kind(path) == 'python':
            files.add(mapper.add(path))
    _REPORT['lit_inputs'] = inputs
    sources = {'files': sorted(files), 'complete': bool(configs), 'collected': len(tests),
               'unresolved_items': 0 if configs else 1}
    _REPORT['test_sources'] = sources
    _finish_collection_sources(root, sources, mapper)


def _install_lit_hooks(native):
    """Observe lit's selected ShTest objects after native filtering and sharding."""
    main = getattr(native, 'main', None)
    if not callable(main) or getattr(main, '_repo_env_observed', False):
        return

    class Collected(Exception):
        pass

    @functools.wraps(main)
    def observed_main(*args, **kwargs):
        global _REPORT, _IMPORT_OBSERVER, _FAILURE_KEYS, _FAILURE_DIAGNOSTIC_GROUPS, _SKIP_KEYS
        if (_PYTEST_CONFIG is not None or _NOSE2_RUNNING or _SPHINX_RUNNING or
                os.environ.get('REPO_ENV_UNITTEST_OWNER') or os.environ.get('REPO_ENV_LIT_OWNER')):
            return main(*args, **kwargs)
        # An unrelated package may share the import name. Enter the adapter
        # only for an LLVM lit module with its discovery and Test APIs.
        lit = getattr(native, 'lit', None)
        if not getattr(lit, '__versioninfo__', None) or not hasattr(lit, 'Test'):
            return main(*args, **kwargs)
        root = Path(os.environ['REPO_ENV_SOURCE_ROOT']).resolve()
        mode = os.environ['REPO_ENV_NATIVE_MODE']
        folder = Path(tempfile.mkdtemp(prefix='process-', dir=os.environ['REPO_ENV_NATIVE_REPORTS']))
        paths = {'REPO_ENV_LIT_OWNER': str(os.getpid()), 'REPO_ENV_PROBE_REPORT': str(folder / 'report.json'),
                 'REPO_ENV_PROBE_COLLECTION': str(folder / 'collection.json')}
        previous_paths = {key: os.environ.get(key) for key in paths}
        previous_report, previous_observer = _REPORT, _IMPORT_OBSERVER
        previous_errors = _FAILURE_KEYS, _FAILURE_DIAGNOSTIC_GROUPS, _SKIP_KEYS
        _REPORT, _IMPORT_OBSERVER = _new_test_report(), None
        _FAILURE_KEYS, _FAILURE_DIAGNOSTIC_GROUPS, _SKIP_KEYS = {}, {}, {}
        configs = set()
        finished = False

        def unsupported(detail):
            _observation_error(_REPORT, detail)
            _flush_report(force=True)
            raise SystemExit(2)

        def load(config, path, *args, **kwargs):
            configs.add(Path(path).absolute())
            return load_config(config, path, *args, **kwargs)

        def selected(tests, lit_config, opts, discovered_tests):
            nonlocal finished
            ids = [test.getFullName() for test in tests]
            _REPORT.update(collected=len(ids), deselected=discovered_tests - len(ids))
            _selection(ids)
            if lit_config.noExecute:
                unsupported('The authored lit configuration selects --no-execute; it cannot supply test outcomes.')
            if len(ids) != len(set(ids)) or len(ids) > MAX_FILES:
                unsupported('Ambiguous lit identities or lit selection exceeds the source observation limit.')
            try:
                _lit_sources(tests, configs, lit.formats.ShTest, root)
            except (AttributeError, OSError, ValueError) as exc:
                unsupported('Incomplete lit source observation: ' + str(exc))
            _flush_report(force=True)
            if mode == 'collect':
                if lit_config.numErrors:
                    _REPORT['errors'] = _REPORT['collection_errors'] = lit_config.numErrors
                    raise SystemExit(2)
                _REPORT['execution_adjustments'] = [{'tool': 'lit', 'kind': 'deferred_test_execution'}]
                finished = True
                raise Collected()
            run_tests(tests, lit_config, opts, discovered_tests)
            _lit_outcomes(tests)
            finished = not lit_config.numErrors and _REPORT['completed'] == len(ids)

        os.environ.update(paths)
        try:
            _native_session_identity()
            _REPORT.update(adapter='lit', mode=mode, python_executable=sys.executable,
                           python_prefix=sys.prefix, parallel=True, report_complete=False)
            run_tests = getattr(native, 'run_tests', None)
            config_class = getattr(getattr(lit, 'TestingConfig', None), 'TestingConfig', None)
            load_config = getattr(config_class, 'load_from_path', None)
            if not callable(run_tests) or not callable(load_config):
                unsupported('This lit runtime has no supported native selection/configuration hooks.')
            _start_import_observation(root, trace=False)
            _install_lit_worker(lit.worker)
            native.run_tests, config_class.load_from_path = selected, load
            try:
                return _observe_test_imports(main)(*args, **kwargs)
            except Collected:
                return
            except SystemExit as exc:
                test_failure = mode == 'run' and exc.code == 1 and any(
                    _REPORT[key] for key in ('failed', 'xpassed', 'errors'))
                if exc.code not in (0, None) and not test_failure:
                    finished = False
                    if 'lit_inputs' not in _REPORT and not _REPORT.get('infrastructure_error'):
                        _REPORT['errors'] = _REPORT['collection_errors'] = 1
                        _flush_report(force=True)
                raise
            except BaseException:
                finished = False
                raise
            finally:
                native.run_tests, config_class.load_from_path = run_tests, load_config
                if 'lit_inputs' in _REPORT:
                    _recheck_installed_sources()
                    _REPORT['report_complete'] = finished and not _REPORT.get('infrastructure_error')
                    _flush_report(force=True)
        finally:
            _stop_import_observation()
            _REPORT, _IMPORT_OBSERVER = previous_report, previous_observer
            _FAILURE_KEYS, _FAILURE_DIAGNOSTIC_GROUPS, _SKIP_KEYS = previous_errors
            for key, value in previous_paths.items():
                if value is None:
                    os.environ.pop(key, None)
                else:
                    os.environ[key] = value

    observed_main._repo_env_observed = True
    native.main = observed_main


def _observe_runner_import(name, install):
    import importlib.machinery
    if name in sys.modules:
        install(sys.modules[name])
        return
    class RunnerFinder:
        def find_spec(self, fullname, path=None, target=None):
            if fullname != name:
                return None
            spec = importlib.machinery.PathFinder.find_spec(fullname, path)
            if spec is None or spec.loader is None:
                return None
            original = spec.loader
            class ObservedLoader:
                def __getattr__(self, attribute):
                    return getattr(original, attribute)

                def create_module(self, spec):
                    return original.create_module(spec)

                def exec_module(self, module):
                    original.exec_module(module)
                    install(module)
            spec.loader = ObservedLoader()
            sys.meta_path.remove(self)
            return spec
    sys.meta_path.insert(0, RunnerFinder())


def _install_testflo_hooks():
    """Observe testflo's own discovery and parent result stream, including MPI.

    L2 uses its dry-run discovery; L3 retains the original options, worker/MPI
    dispatch, fixtures and outcomes. No conversion to pytest/unittest discovery.
    """
    import testflo.main as native
    from testflo.test import Test
    from testflo.utresult import UnitTestResult
    mode = os.environ['REPO_ENV_NATIVE_MODE']
    owner = os.getpid()
    os.environ['REPO_ENV_TESTFLO_OWNER'] = str(owner)
    _REPORT.update(adapter='testflo', mode=mode, parallel=True, python_executable=sys.executable,
                   python_prefix=sys.prefix, report_complete=False)
    _start_import_observation(os.environ.get('REPO_ENV_SOURCE_ROOT') or Path.cwd())
    atexit.register(_stop_import_observation)
    sources = _UnittestSources(os.environ.get('REPO_ENV_SOURCE_ROOT') or Path.cwd())

    def observe_source(test):
        # Bind the actual discovered module and implementation, never a path
        # inferred from a test ID. Inherited methods can live in another file.
        module = sys.modules.get(test.modpath)
        sources.module(module)
        try:
            subject = getattr(module, test.tcasename) if test.tcasename else module
            function = inspect.unwrap(getattr(subject, test.funcname))
            function = getattr(function, '__func__', function)
            sources.add(function.__code__.co_filename if isinstance(function, types.FunctionType) else None,
                        test.spec)
        except (AttributeError, TypeError, ValueError) as exc:
            sources.add(None, test.spec + ': ' + str(exc))
    if mode == 'collect':
        def collection_options(options):
            options.dryrun = True
            options.coverage = options.coveragehtml = False
            # No MPI subprocesses are needed to enumerate N_PROCS tests.
            options.nompi = True
            return options
        get_options, read_config = native.get_options, native.read_config_file
        native.get_options = lambda *a, **k: collection_options(get_options(*a, **k))
        def read_collection_config(path, options):
            value = read_config(path, options)
            collection_options(options)
            return value
        native.read_config_file = read_collection_config
        _REPORT['execution_adjustments'] = [{'kind': 'deferred_test_execution', 'tool': 'testflo',
            'reason': 'L2 uses native dry-run discovery; L3 retains all execution and coverage options.'}]
    run_pipeline, run_test = native.run_pipeline, Test.run
    active = []
    def result_callback(original, outcome):
        def observed(result, case, *args, **kwargs):
            value = original(result, case, *args, **kwargs)
            if active and case.id().endswith('.' + str(active[-1].tcasename) + '.' + str(active[-1].funcname)):
                active[-1]._repo_env_outcome = outcome
            return value
        return observed
    # testflo folds unittest expected failures into OK. Preserve the callback
    # distinction as observer metadata without changing the runner's result.
    for method, outcome in (('addExpectedFailure', 'xfailed'), ('addUnexpectedSuccess', 'xpassed'), ('addError', 'errors')):
        setattr(UnitTestResult, method, result_callback(getattr(UnitTestResult, method), outcome))

    def active_test(test, *args, **kwargs):
        global _WORKER
        _WORKER = os.getpid() != owner
        _REPORT['report_complete'] = False
        _start_test(test.spec)
        active.append(test)
        try:
            return run_test(test, *args, **kwargs)
        finally:
            active.pop()
            # Worker files supply deadlines only. The parent result stream is
            # the sole source of counts, including returned MPI outcomes.
            _REPORT['active_test'] = None
            _flush_report(force=True)
    Test.run = active_test

    def observed_pipeline(source, pipe, *args, **kwargs):
        ids, seen, finished = [], set(), set()
        terminal_records = []
        discovery = pipe[0]
        def discover(values):
            for group in discovery(values):
                for test in group:
                    if test.spec not in seen:
                        ids.append(test.spec)
                        seen.add(test.spec)
                        observe_source(test)
                        if mode == 'collect' and test.status == 'FAIL':
                            _REPORT['errors'] += 1
                            _record_failure(test.spec, 'collect', 'failed', test.err_msg)
                _REPORT['collected'] = len(ids)
                _selection(ids)
                _flush_report(force=True)
                yield group
            _REPORT['collected'] = len(ids)
            _selection(ids)
            sources.publish(len(ids))
            _flush_report(force=True)

        def outcomes(values):
            for group in values:
                for test in group:
                    if mode == 'run' and test.spec not in finished:
                        finished.add(test.spec)
                        outcome = getattr(test, '_repo_env_outcome', None) or ({
                            'OK': 'xpassed' if test.expected_fail else 'passed',
                            'FAIL': 'xfailed' if test.expected_fail else 'failed',
                            'SKIP': 'skipped'}).get(test.status)
                        if outcome is None:
                            _observation_error(_REPORT, 'Unrecognized testflo outcome for ' + test.spec)
                        else:
                            _REPORT[outcome] += 1
                            _REPORT['completed'] += 1
                            if len(terminal_records) <= 20000:
                                terminal_records.append({'nodeid': test.spec, 'completed': 1, outcome: 1})
                            if outcome in {'failed', 'xpassed', 'errors'}:
                                _record_failure(test.spec, 'call', 'failed', test.err_msg or str(test.status))
                            elif outcome in {'skipped', 'xfailed'}:
                                _record_skip(test.spec, 'call', test.err_msg or str(test.status), outcome=outcome)
                            _flush_report(force=True)
                yield group
        try:
            result = run_pipeline(source, [discover, pipe[1], outcomes, *pipe[2:]], *args, **kwargs)
        except BaseException:
            _REPORT['report_complete'] = False
            _flush_report(force=True)
            raise
        _REPORT['active_test'] = None
        _recheck_installed_sources()
        _REPORT['report_complete'] = not _REPORT.get('infrastructure_error') and (
            mode == 'collect' or len(finished) == len(ids) or result != 0)
        if mode == 'run':
            _record_test_outcomes(_REPORT, terminal_records)
        _flush_report(force=True)
        return (2 if _REPORT['errors'] else result) if mode == 'collect' else result
    native.run_pipeline = observed_pipeline


def _record_process_exit(root, pid, parent_pid, returncode, *, scope='subprocess', diagnostic=None, manager=None):
    """Join an OS wait result to exactly one child-authored process instance.

    Never infer a child's status from a wrapper's status or replace exit behavior.
    A missing receipt (isolated Python, exec chains, abrupt termination) stays unknown.
    """
    if type(returncode) is not int or type(pid) is not int:
        return
    try:
        paths = list(islice(root.glob('startup-' + str(pid) + '-*.json'), 2))
        if len(paths) != 1:
            return
        path = paths[0]
        record = json.loads(_bounded_text(path, 262144))
        if not isinstance(record, dict) or record.get('pid') != pid or record.get('parent_pid') != parent_pid:
            return
        receipt = {'pid': pid, 'parent_pid': parent_pid, 'returncode': returncode,
                   'process_instance': record.get('process_instance'), 'source': 'parent_wait', 'scope': scope}
        if record.get('invocation_id'):
            receipt['invocation_id'] = record['invocation_id']
        target = path.with_name('exit-' + path.name)
        if scope == 'manager_command' or manager is not None:
            waited = json.loads(_bounded_text(target, 4096))
            if not isinstance(waited, dict) or any(waited.get(k) != receipt[k] for k in receipt if k != 'scope'):
                return
        if manager is not None:
            receipt['manager'] = manager
        if isinstance(diagnostic, str):
            receipt['diagnostic'] = {'scope': 'process', 'text': _diagnostic_excerpt(diagnostic, 12000),
                'sha256': hashlib.sha256(diagnostic.encode()).hexdigest(), 'truncated': len(diagnostic) > 12000}
            diagnostic_id = _archive_failure('<python-command>', 'command', 'failed', diagnostic, [], owner={
                'python': record.get('python_executable'), 'environment': record.get('python_prefix'),
                'command': record.get('argv'), 'error_ownership': 'observed_python_process'})
            if diagnostic_id:
                receipt['diagnostic']['diagnostic_id'] = diagnostic_id
            elif os.environ.get('REPO_ENV_DIAGNOSTIC_DIR'):
                receipt['observation_error'] = 'Command diagnostic archive unavailable'
        temporary = target.with_suffix('.tmp')
        temporary.write_text(json.dumps(receipt))
        temporary.replace(target)
    except Exception:
        pass  # Observability cannot change the application's wait result.


_MANAGER_WAIT_CONTEXT = threading.local()


def _install_process_exit_observer(root):
    """Observe POSIX subprocess waits, including tools that use poll/communicate."""
    original = getattr(subprocess.Popen, '_handle_exitstatus', None)
    if original is None or getattr(original, '_repo_env_exit_observer', False):
        return

    def observed(process, *args, **kwargs):
        result = original(process, *args, **kwargs)
        _record_process_exit(root, process.pid, os.getpid(), process.returncode)
        capture = getattr(_MANAGER_WAIT_CONTEXT, 'capture', None)
        if capture is not None:
            try:
                capture(process)
            except Exception:
                pass  # A manager observation never changes OS wait behavior.
        return result

    observed._repo_env_exit_observer = True
    subprocess.Popen._handle_exitstatus = observed


def _install_nox_command_observer():
    """Promote actual Nox commands only after native success/failure semantics.

    A CommandFailed caught by the session is not a failed gate. Bind the exact
    exception escaping the session function, then require Nox's FAILED result.
    Ordinary subprocess waits, installers and custom success exits remain separate.
    """
    import nox.command as command
    from nox.sessions import Session, SessionRunner
    root = os.environ.get('REPO_ENV_STARTUP_REPORTS')
    if not root or getattr(SessionRunner.execute, '_repo_env_command_observer', False):
        return
    original_execute, original_run = SessionRunner.execute, getattr(Session, '_run', None)
    original_command, original_popen = command.run, getattr(command, 'popen', None)
    if not callable(original_run) or not callable(original_popen):
        return  # Unsupported versions must not change the original invocation.
    local = threading.local()

    @functools.wraps(original_popen)
    def popen(*args, **kwargs):
        call = getattr(local, 'command', None)
        if call is None:
            return original_popen(*args, **kwargs)
        waits = {}
        previous = getattr(_MANAGER_WAIT_CONTEXT, 'capture', None)

        def capture(process):
            if args and process.args == args[0] and len(waits) < 16:
                waits[process.pid] = process.returncode

        _MANAGER_WAIT_CONTEXT.capture = capture
        try:
            result = original_popen(*args, **kwargs)
        finally:
            _MANAGER_WAIT_CONTEXT.capture = previous
        if (isinstance(result, tuple) and len(result) == 2 and len(waits) == 1
                and type(result[0]) is int and next(iter(waits.values())) == result[0]):
            call.append({'pid': next(iter(waits)), 'returncode': result[0],
                         'output': result[1] if isinstance(result[1], str) else None})
        return result

    @functools.wraps(original_command)
    def run_command(*args, **kwargs):
        state = getattr(local, 'session', None)
        if state is None or not getattr(local, 'session_run', False):
            return original_command(*args, **kwargs)
        previous = getattr(local, 'command', None)
        calls = []
        local.command = calls
        try:
            value = original_command(*args, **kwargs)
        except command.CommandFailed as exc:
            if len(calls) == 1 and calls[0]['returncode'] > 0 and len(state['failed']) < 128:
                state['failed'].append((exc, calls[0]))
            raise
        else:
            if len(calls) == 1 and calls[0]['returncode'] >= 0 and len(state['passed']) < 128:
                state['passed'].append(calls[0])
            return value
        finally:
            local.command = previous

    @functools.wraps(original_run)
    def run(session, *args, **kwargs):
        previous = getattr(local, 'session_run', False)
        local.session_run = getattr(local, 'runner', None) is getattr(session, '_runner', None)
        try:
            return original_run(session, *args, **kwargs)
        finally:
            local.session_run = previous

    class ObservedFunction:
        def __init__(self, function, state):
            self.function, self.state = function, state

        def __getattr__(self, name):
            return getattr(self.function, name)

        def __call__(self, *args, **kwargs):
            try:
                return self.function(*args, **kwargs)
            except command.CommandFailed as exc:
                self.state['propagated'] = exc
                raise

    @functools.wraps(original_execute)
    def execute(runner, *args, **kwargs):
        previous = getattr(local, 'session', None), getattr(local, 'runner', None)
        state = {'failed': [], 'passed': [], 'propagated': None}
        function = runner.func
        local.session, local.runner = state, runner
        runner.func = ObservedFunction(function, state)
        try:
            result = original_execute(runner, *args, **kwargs)
        finally:
            runner.func = function
            local.session, local.runner = previous
        try:
            status = getattr(getattr(result, 'status', None), 'name', '')
            records = [(item, 'passed' if item['returncode'] == 0 else 'accepted_exit')
                       for item in state['passed']]
            records += [(item, 'failed' if status == 'FAILED' and exc is state['propagated']
                         else 'handled_failure') for exc, item in state['failed']]
            for item, outcome in records:
                promoted = status in {'SUCCESS', 'FAILED'} and outcome in {'passed', 'failed'}
                _record_process_exit(Path(root), item['pid'], os.getpid(), item['returncode'],
                    scope='manager_command' if promoted else 'subprocess', diagnostic=item['output'] or None,
                    manager={'name': 'nox', 'session': str(runner.name), 'status': status,
                             'command_outcome': outcome, 'failure_propagated': outcome == 'failed'})
        except Exception:
            pass  # Unsupported manager APIs retain ordinary subprocess evidence.
        return result

    execute._repo_env_command_observer = True
    SessionRunner.execute, Session._run = execute, run
    command.run, command.popen = run_command, popen


def _process_packages():
    packages, complete = {}, True
    for index, dist in enumerate(_metadata.distributions()):
        if index >= 2048:
            complete = False
            break
        name = re.sub(r'[-_.]+', '-', dist.metadata.get('Name', '')).lower()
        version = str(dist.version)
        if not name or len(name) > 256 or len(version) > 256:
            complete = False
            continue
        if name in packages and packages[name] != version:
            complete = False
        packages[name] = version
    return packages, complete


def _environment_identity(prefix):
    try:
        info = Path(prefix).stat()
        return {'device': info.st_dev, 'inode': info.st_ino}
    except (OSError, TypeError):
        return None


def _process_activity(pid):
    """Read bounded Linux process counters, without tracing or signalling it."""
    if not sys.platform.startswith('linux') or type(pid) is not int or pid <= 0:
        return None
    try:
        root = Path('/proc') / str(pid)
        fields = _bounded_text(root / 'stat', 8192).rsplit(')', 1)[1].split()
        return {'parent_pid': int(fields[1]), 'birth_ticks': fields[19],
                'state': fields[0],
                'cpu_seconds': (int(fields[11]) + int(fields[12])) / os.sysconf('SC_CLK_TCK')}
    except (OSError, ValueError, IndexError, AttributeError):
        return None


class _NativePhaseBudget:
    """Bound setup and active suites separately across all siblings/restarts.

    Parallel setup while a test is active is charged to the test budget.
    Missing observations consume setup time, never an unlimited allowance.
    CPU/output activity cannot reset or enlarge either limit.
    """
    def __init__(self, root, mode, test_timeout, setup_timeout):
        self.root, self.mode = root, mode
        self.limits = {'native_setup': setup_timeout, mode: test_timeout}
        self.elapsed = dict.fromkeys(self.limits, 0.0)
        self.phase = 'native_setup'
        self.last = time.monotonic()
        self.reports = {}

    def _active(self):
        # The deadline poll must not repeatedly aggregate node IDs, installed
        # sources and failure archives. Cache only each session's lifecycle.
        paths = list(islice(self.root.glob('process-*/report.json'), 512))
        self.reports = {p: value for p, value in self.reports.items() if p in paths}
        for path in paths:
            try:
                info = path.stat()
                stamp = (info.st_ino, info.st_mtime_ns, info.st_size)
                previous = self.reports.get(path)
                if previous is None or previous[0] != stamp:
                    report = _read_test_report(path) or {}
                    previous = (stamp, report.get('report_complete') is True,
                                report.get('session_role') == 'auxiliary_collection',
                                report.get('session_pid', report.get('test_pid')))
                    self.reports[path] = previous
                _, complete, auxiliary, pid = previous
                if complete or auxiliary or type(pid) is not int or not 0 < pid < 2 ** 31:
                    continue
                try:
                    os.kill(pid, 0)
                except ProcessLookupError:
                    continue
                except PermissionError:
                    pass
                return True
            except (OSError, ValueError):
                continue
        return False

    def poll(self):
        now = time.monotonic()
        self.elapsed[self.phase] += max(0, now - self.last)
        self.last = now
        expired = next((name for name in self.limits if self.elapsed[name] >= self.limits[name]), None)
        self.phase = self.mode if self._active() else 'native_setup'
        return expired

    def snapshot(self):
        return {'schema_version': 1, 'policy': 'cumulative_native_phases_v1',
                'limits_seconds': dict(self.limits),
                'elapsed_seconds': {k: round(v, 3) for k, v in self.elapsed.items()},
                'active_phase': self.phase,
                'wall_limit_seconds': sum(self.limits.values())}


class _NativeSetupActivity:
    """Advisory setup samples; CPU activity is never permission to extend time."""
    def __init__(self, root):
        self.root = root
        self.states = {}
        self.complete = True

    def poll(self):
        try:
            self._poll()
        except (OSError, ValueError, TypeError, KeyError, IndexError, AttributeError):
            self.complete = False

    def _poll(self):
        observed = _startup_processes(self.root)
        self.complete = self.complete and observed['processes_complete']
        now = time.monotonic()
        for record in observed['processes']:
            identity = record.get('process_instance')
            if not identity or record.get('exited'):
                continue
            current = _process_activity(record.get('pid'))
            if (current is None or not record.get('process_birth_ticks')
                    or current['birth_ticks'] != record['process_birth_ticks']
                    or current['parent_pid'] != record.get('parent_pid')):
                continue  # Never attribute a recycled/reparented PID to a receipt.
            if identity not in self.states:
                if len(self.states) >= 64:
                    self.complete = False
                    continue
                self.states[identity] = {
                    'process_instance': identity, 'pid': record['pid'],
                    'python_executable': record.get('python_executable'),
                    'python_prefix': record.get('python_prefix'), 'cwd': record.get('cwd'),
                    'argv': [_http_redact(str(arg))[:500] for arg in record.get('argv', [])[:16]],
                    'argv_truncated': len(record.get('argv', [])) > 16 or
                        any(len(str(arg)) > 500 for arg in record.get('argv', [])[:16]),
                    'samples': deque(maxlen=3)}
            self.states[identity]['samples'].append({'at': now, **current})

    def snapshot(self):
        processes = []
        for state in self.states.values():
            samples = list(state['samples'])
            item = {k: v for k, v in state.items() if k != 'samples'}
            item.update(samples=samples, alive_at_last_sample=True)
            if len(samples) > 1:
                item.update(cpu_delta_seconds=round(samples[-1]['cpu_seconds'] - samples[0]['cpu_seconds'], 6),
                            wall_delta_seconds=round(samples[-1]['at'] - samples[0]['at'], 6))
            processes.append(item)
        return {'scope': 'native_preparation_between_test_sessions', 'sampler': 'parent_procfs',
                'available': bool(processes), 'complete': self.complete,
                'processes': processes,
                'limitation': 'CPU counters do not prove progress, a deadlock, or a particular dependency fault; '
                              'no test deadline is extended. Missing process samples remain unknown.'}


def _observe_test_child_exception():
    observer = _RUNTIME_PROVENANCE
    if observer is None or getattr(observer, 'exception_hook_installed', False):
        return
    observer.exception_hook_installed = True
    previous = sys.excepthook

    def uncaught(kind, value, tb):
        try:
            if os.getpid() == observer.pid:
                trace = ''.join(traceback.format_exception(kind, value, tb))
                observer.record['failure'] = {'origin': 'observed_child_uncaught_exception',
                    'exception_type': kind.__module__ + '.' + kind.__qualname__,
                    'traceback': _http_redact(_diagnostic_excerpt(trace, 16000)),
                    'traceback_sha256': hashlib.sha256(trace.encode()).hexdigest(),
                    'traceback_truncated': len(trace) > 16000,
                    'exception_tree': _exception_evidence(value, tb)}
                # Keep raw child evidence private until a failing parent command
                # binds it. Expected/caught negative children are not failures.
                retained = _http_redact(trace)
                observer.path.with_suffix('.trace').write_text(retained, encoding='utf-8')
                observer.record['failure']['trace_file_sha256'] = hashlib.sha256(retained.encode()).hexdigest()
                packages, complete = _process_packages()
                observer.record.update(packages=packages, packages_complete=complete)
                observer.save()
        except Exception:
            observer.record['complete'] = False
        finally:
            previous(kind, value, tb)
    sys.excepthook = uncaught


def _observe_python_startup():
    """Record a real process independently of the test runner's session hooks.

    No imports, test cases or successful initialization are inferred from argv.
    Exceptions are observed in-process; explicit exits need a matching parent wait.
    Killed processes and descendants of active tests stay unknown.
    """
    _start_runtime_provenance()
    root = os.environ.get('REPO_ENV_STARTUP_REPORTS')
    if not root:
        return
    if any(os.environ.get(key) for key in (
            'REPO_ENV_PYTEST_OWNER', 'REPO_ENV_UNITTEST_OWNER', 'REPO_ENV_TESTFLO_OWNER',
            'REPO_ENV_NOSE2_OWNER', 'REPO_ENV_SPHINX_OWNER', 'REPO_ENV_LIT_OWNER')):
        _observe_test_child_exception()
        return
    pid = os.getpid()
    initial_modules = set(sys.modules)
    target = Path(root) / ('startup-' + str(pid) + '-' + str(time.monotonic_ns()) + '.json')
    _install_process_exit_observer(Path(root))
    original_argv = getattr(sys, 'orig_argv', None)
    argv = list(original_argv if original_argv is not None else sys.argv)
    record = {'schema_version': 1, 'source': 'observed_python_process',
              'pid': pid, 'parent_pid': os.getppid(), 'process_instance': target.stem,
              'invocation_id': os.environ.get('REPO_ENV_INVOCATION_ID'),
              'ci_stage': os.environ.get('REPO_ENV_CI_STAGE'), 'python_executable': sys.executable,
              'python_prefix': sys.prefix, 'python_version': platform.python_version(),
              'environment_identity': _environment_identity(sys.prefix),
              'python_base_prefix': sys.base_prefix,
              'argv': argv[:64], 'argv_source': 'sys.orig_argv' if original_argv is not None else 'sys.argv',
              'warning_options': list(sys.warnoptions), 'cwd': os.getcwd(), 'exited': False,
              'identity_complete': bool(argv) and len(argv) <= 64
                  and all(isinstance(arg, str) and len(arg) <= 4096 for arg in argv)}
    record['argv'] = [str(arg)[:4096] for arg in record['argv']]
    record['resolver_policy_environment'] = resolver_policy_observation()
    activity = _process_activity(pid)
    if activity is not None:
        record['process_birth_ticks'] = activity['birth_ticks']

    def save():
        # A fork inherits callbacks; it must never overwrite its parent's receipt.
        if os.getpid() != pid:
            return
        try:
            temporary = target.with_suffix('.tmp')
            temporary.write_text(json.dumps(record, ensure_ascii=True), encoding='utf-8')
            temporary.replace(target)
        except Exception:
            # Observability must not replace the application's exit/exception.
            # A missing/incomplete receipt is denied by the controller.
            pass

    def uncaught(kind, value, tb):
        try:
            if os.getpid() == pid and not _REPORT.get('python_executable'):
                runtime_modules_at_failure = list(sys.modules.items())
                trace = ''.join(traceback.format_exception(kind, value, tb))
                frames, cursor = [], tb
                while cursor is not None and len(frames) < 64:
                    frame = cursor.tb_frame
                    frames.append({'module': str(frame.f_globals.get('__name__', ''))[:256],
                                   'function': frame.f_code.co_name[:256],
                                   'file': frame.f_code.co_filename[:2048], 'line': cursor.tb_lineno})
                    cursor = cursor.tb_next
                failure = {'exception_type': kind.__module__ + '.' + kind.__qualname__,
                           'frames': frames, 'frames_complete': cursor is None,
                           'traceback_sha256': hashlib.sha256(trace.encode('utf-8', errors='replace')).hexdigest(),
                           'traceback': _diagnostic_excerpt(trace, 12000),
                           'traceback_truncated': len(trace) > 12000,
                           'origin': 'uncaught_exception', 'before_session': True}
                failure['exception_tree'] = _exception_evidence(value, tb)
                if isinstance(value, ImportError) and isinstance(getattr(value, 'name', None), str):
                    failure['import_name'] = value.name[:256]
                missing, seen, cause = [], set(), value
                while cause is not None and id(cause) not in seen and len(seen) < 16:
                    seen.add(id(cause))
                    if isinstance(cause, ModuleNotFoundError) and isinstance(cause.name, str):
                        missing.append(cause.name[:256])
                    cause = cause.__cause__ or (None if cause.__suppress_context__ else cause.__context__)
                failure['missing_imports'] = sorted(set(missing))
                failure['exception_chain_complete'] = cause is None
                tree = failure['exception_tree']
                diagnostic = _archive_failure('<python-startup>', 'startup', 'failed', trace, [],
                                              exception_tree=tree)
                if diagnostic:
                    failure['diagnostic_id'] = diagnostic
                elif os.environ.get('REPO_ENV_DIAGNOSTIC_DIR'):
                    record['observation_error'] = 'Startup exception archive unavailable'
                record['failure'] = failure
                packages, complete = _process_packages()
                record.update(packages=packages, packages_complete=complete)
                record['resolver_policy_environment'] = resolver_policy_observation()
                # A stdlib/runtime component can be installed without creating
                # distribution metadata. Record completed, file-backed imports
                # from this interpreter's runtime only, never arbitrary probes.
                modules, budget = {}, 8 * 1048576
                runtime_roots = {Path(sys.prefix).resolve(), Path(sys.base_prefix).resolve()}
                record['runtime_roots'] = sorted(str(path) for path in runtime_roots)
                for name, module in runtime_modules_at_failure:
                    if name in initial_modules or not isinstance(module, types.ModuleType):
                        continue
                    attributes = vars(module)
                    spec = attributes.get('__spec__')
                    filename = attributes.get('__file__')
                    if (not isinstance(filename, str) or spec is None
                            or getattr(spec, '_initializing', False)):
                        continue
                    path = Path(filename).resolve()
                    if not any(_is_relative_to(path, root) for root in runtime_roots):
                        continue
                    try:
                        size = path.stat().st_size
                        if len(modules) >= 512 or size > min(1048576, budget):
                            continue
                        with path.open('rb') as stream:
                            content = stream.read(min(1048576, budget) + 1)
                        budget -= len(content)
                        if len(content) != size:
                            continue
                        modules[name] = {'file': str(path), 'sha256': hashlib.sha256(content).hexdigest(),
                                         'initialization_complete': True}
                    except OSError:
                        continue
                record['loaded_runtime_modules'] = modules
        except Exception as exc:
            record['observation_error'] = type(exc).__name__ + ': startup evidence unavailable'
        finally:
            save()
            original_hook(kind, value, tb)

    def exited():
        if os.getpid() == pid:
            record['exited'] = True
            record['before_session'] = not bool(_REPORT.get('python_executable'))
            if record['before_session'] and 'packages' not in record:
                try:
                    packages, complete = _process_packages()
                    record.update(packages=packages, packages_complete=complete)
                except Exception:
                    record['observation_error'] = 'Exit inventory unavailable'
            save()

    original_hook = sys.excepthook
    sys.excepthook = uncaught
    atexit.register(exited)
    save()


def _isolated_build_links(argv, environment, directory):
    """Offer prepared wheels only to pip's isolated dependency installer."""
    selected = environment.get('REPO_ENV_AGENT_ISOLATED_BUILD_WHEELS', '').split()
    if (not selected or len(argv) < 3 or Path(argv[0]).parts[-2:] != ('pip', '__pip-runner__.py')
            or argv[1] != 'install' or '--' not in argv):
        return ''
    boundary = argv.index('--')
    options = argv[2:boundary]
    default_index = 'https://pypi.org/simple'
    if (not {'--ignore-installed', '--no-user', '--prefix', '-i'} <= set(options)
            or '--isolated' in options or '--no-index' in options
            or any(arg.split('=', 1)[0] in {'-f', '--find-links', '--extra-index-url', '--index-url'} for arg in options)
            or environment.get('PIP_INDEX_URL', default_index).rstrip('/') != default_index
            or any(environment.get(key) for key in
                   ('PIP_FIND_LINKS', 'PIP_NO_INDEX', 'PIP_EXTRA_INDEX_URL', 'PIP_CONFIG_FILE'))):
        return ''
    index_pos = options.index('-i') + 1
    prefix_pos = options.index('--prefix') + 1
    if (options.count('-i') != 1 or options.count('--prefix') != 1 or max(index_pos, prefix_pos) >= len(options)
            or options[index_pos].rstrip('/') != default_index):
        return ''
    target = Path(options[prefix_pos])
    if not target.is_absolute() or target.name not in {'normal', 'overlay'} or not target.parent.name.startswith('pip-build-env-'):
        return ''
    names = set()
    for requirement in argv[boundary + 1:]:
        match = re.match(r'^([A-Za-z0-9_.-]+)\s*(?:$|[<>=!~;\[])', requirement)
        if match:
            names.add(re.sub(r'[-_.]+', '-', match[1]).lower())
    wanted = names.intersection(selected)
    if not wanted:
        return ''
    return ' '.join(p.as_uri() for p in sorted(directory.glob('*.whl'))
                    if re.sub(r'[-_.]+', '-', p.name.split('-', 1)[0]).lower() in wanted
                    and not p.is_symlink() and p.is_file())


def _startup_sitecustomize(path, hook=''):
    """Chain original initialization and retain authored Python flags unchanged."""
    path.write_text(
        'import importlib.machinery, importlib.util, os, sys\n'
        'import _repo_env_probe_plugin as probe\n'
        'if os.environ.get("REPO_ENV_AGENT_ISOLATED_BUILD_WHEELS"):\n'
        '    links = probe._isolated_build_links(sys.argv, os.environ, probe.Path("/opt/env-agent-wheels"))\n'
        '    if links: os.environ["PIP_FIND_LINKS"] = links\n'
        'probe._observe_python_startup()\n'
        'paths = [p for p in sys.path if os.path.realpath(p) != os.path.realpath(os.path.dirname(__file__))]\n'
        'spec = importlib.machinery.PathFinder.find_spec("sitecustomize", paths)\n'
        'if spec is not None and spec.loader is not None:\n'
        '    spec.loader.exec_module(importlib.util.module_from_spec(spec))\n' + hook,
        encoding='utf-8')


def _command_exit_detail(record, receipt, execution):
    """Use process-owned diagnostics first, otherwise exactly its invocation.

    Aggregate stdout/stderr cannot identify an original after continuation.
    Missing or ambiguous identities deliberately keep the evidence gate closed.
    """
    if receipt.get('diagnostic'):
        return receipt['diagnostic']
    archives = execution.get('process_output_archives', [])
    identity = record.get('invocation_id')
    if identity:
        matches = [item for item in archives if item.get('invocation_id') == identity]
        detail = matches[0].get('diagnostic') if len(matches) == 1 else None
        if (receipt.get('invocation_id') == identity and len(matches) == 1
                and matches[0].get('complete') is True and matches[0].get('diagnostic_id')
                and isinstance(detail, dict) and detail.get('scope') == 'command_tree'
                and isinstance(detail.get('text'), str) and isinstance(detail.get('sha256'), str)
                and type(detail.get('truncated')) is bool):
            archive = matches[0]
            return dict(detail, diagnostic_id=archive['diagnostic_id'],
                        invocation_id=identity, invocation=archive.get('invocation'))
        return {'scope': 'command_tree', 'text': 'Original invocation output could not be identified.',
                'sha256': None, 'truncated': True, 'invocation_id': identity}
    # Older single-invocation receipts have no token. Retain that compatibility
    # without assigning any aggregate output to a continued invocation.
    if not execution.get('continuation_restarts') and execution.get('process_invocations', 1) == 1:
        preview = _http_redact('\n'.join(str(execution.get(k, '')) for k in ('stdout', 'stderr')))
        detail = {'scope': 'command_tree', 'text': _diagnostic_excerpt(preview, 12000),
                  'sha256': hashlib.sha256(preview.encode()).hexdigest(), 'sha256_scope': 'preview_source',
                  'truncated': bool(execution.get('output_truncated')) or len(preview) > 12000}
        if len(archives) == 1 and not archives[0].get('invocation_id') and archives[0].get('complete') is True:
            detail['diagnostic_id'] = archives[0].get('diagnostic_id')
        return detail
    return {'scope': 'command_tree', 'text': 'Original invocation identity was not recorded.',
            'sha256': None, 'truncated': True}


def _classify_command_tree_exits(processes):
    """A wrapper's exit after a child session is not a pre-session failure.

    Keep the nonzero exit and its archive: it may also contain a post-test
    command failure. Do not infer propagation, test outcomes or error ownership.
    """
    index = {}
    for record in processes:
        if isinstance(record.get('invocation_id'), str) and record['invocation_id'] and type(record.get('pid')) is int:
            index.setdefault((record['invocation_id'], record['pid']), []).append(record)
    for child in processes:
        if (child.get('before_session') is not False or child.get('exited') is not True
                or not isinstance(child.get('invocation_id'), str) or type(child.get('pid')) is not int):
            continue
        identity, parent, seen = child.get('invocation_id'), child.get('parent_pid'), {child.get('pid')}
        while type(parent) is int and parent not in seen:
            seen.add(parent)
            candidates = index.get((identity, parent), [])
            if len(candidates) != 1:
                break
            ancestor = candidates[0]
            failure = ancestor.get('failure') or {}
            if failure.get('origin') == 'command_exit':
                failure['before_session'] = False
                failure['session_scope'] = 'descendant_test_session'
                owners = failure.setdefault('session_processes', [])
                if child.get('process_instance') not in owners:
                    owners.append(child.get('process_instance'))
            parent = ancestor.get('parent_pid')


def _startup_processes(root, execution=None):
    """Bounded receipts, separate from native sessions and all test counters."""
    paths = list(islice(root.glob('startup-*.json'), 1025))
    processes, complete, remaining = [], len(paths) <= 1024, 8 * 1048576
    for path in sorted(paths[:1024]):
        try:
            size = path.stat().st_size
            if path.is_symlink() or size > min(262144, remaining):
                raise ValueError('Startup receipt exceeds observation limit')
            remaining -= size
            record = json.loads(path.read_text(encoding='utf-8'))
            if not isinstance(record, dict) or record.get('schema_version') != 1:
                raise ValueError('Invalid startup receipt')
            executable = record.get('python_executable')
            record['interpreter_present'] = isinstance(executable, str) and Path(executable).is_file()
            if record.get('process_instance'):
                record['environment_identity_matches'] = bool(record.get('environment_identity')) and (
                    record['environment_identity'] == _environment_identity(record.get('python_prefix', '')))
            exit_path = path.with_name('exit-' + path.name)
            if exit_path.exists():
                receipt = json.loads(_bounded_text(exit_path, 65536))
                if (isinstance(receipt, dict) and receipt.get('source') == 'parent_wait' and record.get('process_instance')
                        and all(receipt.get(k) == record.get(k) for k in ('process_instance', 'pid', 'parent_pid'))
                        and type(receipt.get('returncode')) is int):
                    record['exit_observation'] = {k: v for k, v in receipt.items() if k != 'diagnostic'}
                    if receipt.get('observation_error'):
                        record['observation_error'] = receipt['observation_error']
                    record['returncode'] = receipt['returncode']
                    if (receipt['returncode'] > 0 and record.get('exited') is True
                            and receipt.get('scope') in {'invocation', 'manager_command'}
                            and record.get('before_session') is True and not record.get('failure')
                            and execution is not None):
                        detail = _command_exit_detail(record, receipt, execution)
                        record['failure'] = {'origin': 'command_exit', 'before_session': True,
                            'returncode': receipt['returncode'], 'exception_type': None, 'frames': [],
                            'diagnostic_scope': detail['scope'], 'traceback': detail['text'],
                            'traceback_sha256': detail['sha256'], 'traceback_truncated': detail['truncated'],
                            'traceback_sha256_scope': detail.get('sha256_scope', 'original'),
                            'diagnostic_id': detail.get('diagnostic_id'),
                            **{k: detail[k] for k in ('invocation_id', 'invocation') if k in detail}}
            processes.append(record)
        except (ValueError, OSError):
            complete = False
    _classify_command_tree_exits(processes)
    def priority(record):
        module = python_module_argv(record.get('argv') or []) or []
        if record.get('failure') or (record.get('returncode') or 0) > 0:
            return 0
        if module[:2] == ['pip', 'install']:
            return 1
        if module[:1] in (['venv'], ['virtualenv'], ['tox'], ['nox'], ['pre_commit']):
            return 2
        return 3
    count = len(processes)
    processes = sorted(processes, key=priority)[:128]
    return {'process_observation_version': 1, 'processes': processes,
            'processes_complete': complete and count <= 128,
            'observed_process_count': count, 'process_selection': 'failures_then_installers_then_creators'}


def _native_child_bootstrap():
    """Called by the temporary sitecustomize in each native Python process."""
    root = os.environ.get('REPO_ENV_NATIVE_REPORTS')
    if not root:
        return
    if os.environ.get('REPO_ENV_LIT_OWNER'):
        if os.environ.get('REPO_ENV_NATIVE_MODE') == 'run':
            _observe_runner_import('lit.worker', _install_lit_worker)
        return
    if (os.environ.get('REPO_ENV_PYTEST_OWNER') or os.environ.get('REPO_ENV_TESTFLO_OWNER')
            or os.environ.get('REPO_ENV_NOSE2_OWNER') or os.environ.get('REPO_ENV_SPHINX_OWNER')):
        # True xdist workers are admitted later using their controller receipt.
        # Other descendants must not publish suites or install unittest hooks.
        return
    # Native wrappers may also replace PYTEST_PLUGINS. Register the observer
    # after their environment edits, retaining every authored plugin in order.
    plugin = '_repo_env_probe_plugin'
    plugins = os.environ.get('PYTEST_PLUGINS', '').split(',')
    os.environ['PYTEST_PLUGINS'] = ','.join([name for name in plugins if name and name != plugin] + [plugin])
    argv = getattr(sys, 'orig_argv', [])
    module = python_module_argv(argv)
    _install_tox_observer()
    _install_tox_setup_adapter()
    if (Path(sys.argv[0]).name in {'nox', 'nox.exe'} or
            (module or [])[:1] == ['nox']):
        _reuse_staged_nox_environment(sys.argv)
        _install_nox_setup_adapter()
        _install_nox_command_observer()
    owner = os.environ.get('REPO_ENV_UNITTEST_OWNER')
    if not owner:
        folder = Path(tempfile.mkdtemp(prefix='process-', dir=root))
        os.environ['REPO_ENV_PROBE_REPORT'] = str(folder / 'report.json')
        os.environ['REPO_ENV_PROBE_COLLECTION'] = str(folder / 'collection.json')
    _native_session_identity()
    executable = Path(sys.argv[0]).name
    if executable == 'testflo' or (module or [])[:1] == ['testflo']:
        _install_testflo_hooks()
        return
    if os.environ['REPO_ENV_NATIVE_MODE'] == 'collect':
        if _install_coverage_collection_adapter(root):
            return
    os.environ['REPO_ENV_UNITTEST_MODE'] = os.environ['REPO_ENV_NATIVE_MODE']
    os.environ['REPO_ENV_UNITTEST_PARALLEL'] = '0'
    # Before Python 3.10, site startup exposes script entry points only through
    # sys.argv. Use that evidence for Django recognition without reconstructing
    # interpreter flags or guessing which module an ambiguous "-m" will run.
    django_argv = getattr(sys, 'orig_argv', sys.argv)
    django_position = _django_command(django_argv)
    os.environ['REPO_ENV_DJANGO'] = ('1' if django_position is not None
        and django_argv[django_position:django_position + 1] == ['test'] else '0')
    _install_unittest_hooks(defer_imports=True)
    _observe_runner_import('nose2.runner', _install_nose2_hooks)
    _observe_runner_import('sphinx.ext.doctest', _install_sphinx_doctest_hooks)
    _observe_runner_import('lit.main', _install_lit_hooks)


def _native_session_identity():
    repo = Path(os.environ['REPO_ENV_NATIVE_REPO'])
    cwd = Path.cwd()
    prefix = Path(sys.prefix)
    _REPORT['session_pid'] = os.getpid()
    _REPORT['native_session'] = {
        'cwd': cwd.relative_to(repo).as_posix() if _is_relative_to(cwd, repo) else str(cwd),
        'environment': prefix.relative_to(repo).as_posix() if _is_relative_to(prefix, repo) else platform.python_version(),
        'python': platform.python_version(), 'implementation': platform.python_implementation(),
        'name': os.environ.get('NOX_CURRENT_SESSION') or os.environ.get('TOX_ENV_NAME'),
    }
    if os.environ.get('REPO_ENV_CI_STAGE'):
        _REPORT['native_session']['ci_stage'] = os.environ['REPO_ENV_CI_STAGE']


def _native_reports(folder, *, snapshots=None, progress_only=False):
    sessions, auxiliary, ids = [], [], []
    active_tests = []
    active_budgets = []
    paths = sorted(islice(folder.glob('process-*/report.json'), 513), key=lambda p: p.stat().st_mtime_ns)
    complete = len(paths) <= 512
    latest = {}
    for path in paths[:512]:
        report = snapshots[path] if snapshots is not None and path in snapshots else _read_test_report(path)
        latest[report.get('resume_key') if report and report.get('resume_key') else str(path)] = (path, report)
    for path, report in latest.values():
        if report is None:
            complete = False
            continue
        if report.get('session_role') == 'auxiliary_collection':
            auxiliary.append(report)
            continue
        sessions.append(_apply_case_ledger(report, folder, counts_only=progress_only))
        if not report.get('report_complete'):
            for active in _active_test_reports(path, report):
                active_tests.append(active['active_test'])
                if len(active_budgets) < 16:
                    active_budgets.append({'nodeid': active['active_test'], 'python': active.get('python_executable'),
                                          **_test_budget_summary(active.get('active_test_budget', {}))})
        if progress_only:
            continue
        if not report.get('selection_sha256'):
            complete = False
        try:
            selection_path = path.with_name('collection.json')
            if selection_path.stat().st_size > 16_000_000:
                raise ValueError('Native collection artifact exceeds limit')
            nodeids = json.loads(selection_path.read_text())
            if not isinstance(nodeids, list) or not all(isinstance(n, str) for n in nodeids):
                raise ValueError('Invalid native selection')
            if len(nodeids) != report.get('collected'):
                complete = False
        except (ValueError, OSError):
            nodeids, complete = [], False
        identity = json.dumps(report.get('native_session', {}), sort_keys=True)
        ids.extend(identity + '::' + nodeid for nodeid in nodeids)
    keys = ('collected', 'completed', 'passed', 'failed', 'errors', 'skipped', 'xfailed', 'xpassed',
            'deselected', 'timed_out_tests', 'collection_errors', 'collection_skipped')
    aggregate = {key: sum(s.get(key, 0) for s in sessions) for key in keys}
    active_sessions = 0
    for session in sessions:
        if session.get('report_complete') is True:
            continue
        pid = session.get('session_pid', session.get('test_pid'))
        if not isinstance(pid, int) or isinstance(pid, bool) or not 0 < pid < 2 ** 31:
            continue
        try:
            os.kill(pid, 0)
        except ProcessLookupError:
            continue
        except PermissionError:
            pass  # The process exists even if another identity owns it.
        active_sessions += 1
    aggregate['active_native_sessions'] = active_sessions
    aggregate['active_tests'] = list(dict.fromkeys(active_tests))[:16]
    aggregate['active_test_budgets'] = active_budgets
    if progress_only:
        # Heartbeats need live counts even when the final diagnostic report exceeds its byte budget.
        aggregate['native_session_count'] = len(sessions)
        if len(_json_text(aggregate).encode('utf-8')) > TEST_REPORT_LIMIT:
            aggregate.update(active_tests=[], active_test_budgets=[], active_test_details_truncated=True)
        return aggregate, []
    for key in ('failures', 'skip_reasons', 'timeouts'):
        records = [{**({'python': s.get('python_executable'),
                       'python_executable': s.get('python_executable'),
                       'environment': s.get('python_prefix'),
                       'session': s.get('native_session')}), **item}
                   for s in sessions for item in s.get(key, [])]
        aggregate[key] = (_merge_skip_reasons(records) if key == 'skip_reasons' else
                          _sample_failures(records) if key == 'failures' else records[:100])
        aggregate[key + '_truncated'] = (key != 'skip_reasons' and len(records) > 100) or any(
            s.get(key + '_truncated') for s in sessions)
    execution_adjustments = [item for s in sessions for item in s.get('execution_adjustments', [])]
    if execution_adjustments:
        aggregate['execution_adjustments'] = execution_adjustments[:128]
    adjustments = [item for s in sessions for item in s.get('collection_adjustments', [])]
    for path in islice(folder.glob('collection-adjustments-*.jsonl'), 128):
        with path.open() as stream:
            for line in islice(stream, 128):
                try:
                    adjustments.append(json.loads(line))
                except ValueError:
                    # A heartbeat may race an orchestrator writing its final
                    # line. The final aggregation rereads the completed file.
                    continue
    if adjustments:
        aggregate['collection_adjustments'] = adjustments[:128]
    ids.sort()
    digest = hashlib.sha256()
    for nodeid in ids:
        digest.update(nodeid.encode() + b'\0')
    aggregate.update(selection_sha256=digest.hexdigest(), native_sessions=[
        {k: s[k] for k in ('native_session', 'session_role', 'pytest_original_options', 'python_executable', 'python_prefix', 'python_hash_seed', 'import_runtime', 'collected', 'completed', 'selection_sha256', 'report_complete', 'repair_dependency_observation', 'adapter', 'lit_inputs', 'argument_isolation', 'pytest_root_log_isolation', 'repository_test_budgets', 'repository_suite_timeout') if k in s}
        for s in sessions], report_available=bool(sessions),
        report_complete=bool(sessions) and complete and all(s.get('report_complete') is True for s in sessions))
    # Keep session-qualified terminal identities across native runners. A
    # capped failure preview is not evidence that all other items passed.
    terminal_records = []
    outcome_complete = bool(sessions)
    for session in sessions:
        outcomes = session.get('test_outcomes', {})
        identity = json.dumps(session.get('native_session', {}), sort_keys=True)
        outcome_complete &= (outcomes.get('complete') is True and
                             outcomes.get('selection_sha256') == session.get('selection_sha256'))
        items = outcomes.get('items', {})
        if not isinstance(items, dict):
            outcome_complete = False
            continue
        for node, outcome in items.items():
            if len(terminal_records) > 20000:
                outcome_complete = False
                break
            if not isinstance(node, str) or outcome not in _OUTCOME_KEYS:
                outcome_complete = False
                continue
            terminal_records.append({'nodeid': identity + '::' + node, 'completed': 1, outcome: 1})
    _record_test_outcomes(aggregate, terminal_records)
    aggregate['test_outcomes']['complete'] &= outcome_complete
    if any('subtest_outcomes' in session for session in sessions):
        receipts, receipt_size = [], 0
        receipt_complete = aggregate['test_outcomes']['complete']
        for session in sessions:
            receipt = session.get('subtest_outcomes', {})
            receipt_complete &= (receipt.get('complete') is True and receipt.get('schema_version') == 1
                and receipt.get('selection_sha256') == session.get('selection_sha256'))
            receipt_size += len(json.dumps(receipt, ensure_ascii=False).encode())
            if receipt_size > 2000000:
                receipt_complete = False
                break
            receipts.append({**receipt, 'python': session.get('python_executable'),
                             'session': session.get('native_session')})
        aggregate['subtest_outcomes'] = {'schema_version': 1, 'complete': bool(receipt_complete),
            'selection_sha256': aggregate['selection_sha256'], 'sessions': receipts}
    if auxiliary:
        aggregate['auxiliary_sessions'] = [{k: s[k] for k in (
            'native_session', 'session_role', 'pytest_original_options', 'python_executable',
            'python_prefix', 'collected', 'completed', 'errors', 'failures', 'failures_truncated', 'pytest_exitstatus',
            'report_complete', 'infrastructure_error', 'observation_error') if k in s} for s in auxiliary]
        # Excluding non-test outcomes must not hide a genuine observer failure.
        for report in auxiliary:
            if report.get('infrastructure_error'):
                aggregate.update({k: report[k] for k in (
                    'controller_failure', 'infrastructure_error', 'observation_error') if k in report})
    aggregate['per_test_timed_out'] = aggregate['timed_out_tests'] > 0
    if aggregate['timeouts']:
        first = aggregate['timeouts'][0]
        aggregate.update(timeout_test=first['nodeid'], test_timeout_seconds=first['seconds'],
                         timeout_context=first.get('timeout_context', {}))
    _merge_report_diagnostics(aggregate, sessions)
    if aggregate.get('infrastructure_error'):
        aggregate['report_complete'] = False
    return json.loads(_serialize_test_report(aggregate)), ids


def _native_missing_interpreters(folder):
    records = []
    for path in sorted(folder.glob('missing-interpreter-*.json')):
        try:
            record = json.loads(_bounded_text(path, 16384))
            if (record.get('source') == 'native_interpreter_discovery'
                    and record.get('status') == 'missing' and record not in records):
                records.append(record)
        except (OSError, ValueError, TypeError, AttributeError):
            continue
    return records


def _ci_stage_expectations(native_command):
    """Read only the controller's exact, bounded CI sequence marker."""
    try:
        argv = shlex.split(native_command)
    except ValueError:
        return None
    if (len(argv) != 5 or argv[0] != 'bash' or argv[1] not in {'-eo', '-euo'}
            or argv[2:4] != ['pipefail', '-c']):
        return None
    prefix = '# repo-env-ci-sequence-v1: '
    first_line = argv[4].split('\n', 1)[0]
    if not first_line.startswith(prefix):
        return None
    if len(first_line) > 16384:
        raise ValueError('CI stage observability marker exceeds its size limit')
    try:
        expected = json.loads(first_line[len(prefix):])
    except ValueError as exc:
        raise ValueError('Invalid CI stage observability marker') from exc
    if (not isinstance(expected, list) or not expected
            or any(not isinstance(item, str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,95}', item)
                   for item in expected)
            or len(set(expected)) != len(expected)):
        raise ValueError('CI stage observability marker requires unique bounded stage identifiers')
    return expected


def _native_observer_sites(repo, environment, source_root=None):
    """Find existing runtime sites without importing or executing repository code."""
    import site
    sites = set()
    for value in site.getsitepackages():
        path = Path(value)
        if path.is_dir():
            sites.add(path.resolve())
    prefixes = {Path(sys.prefix)}
    for name in ('VIRTUAL_ENV', 'CONDA_PREFIX'):
        if environment.get(name):
            prefixes.add(Path(environment[name]))
    for value in environment.get('PATH', '').split(os.pathsep)[:128]:
        path = Path(value)
        if path.is_absolute() and path.name in {'bin', 'Scripts'}:
            prefixes.add(path.parent)
    for base in {Path(repo), Path(source_root or repo)}:
        prefixes.update(base / name for name in ('.venv', 'venv', 'env'))
        for name in ('.tox', '.nox', '.pixi/envs'):
            prefixes.update(islice((base / name).glob('*'), 64))
    prefixes.update(islice(Path('/opt/tools').glob('*'), 64))
    for prefix in sorted(prefixes)[:256]:
        # Only prepared environments qualify; a project lib/ directory does not.
        if not ((prefix / 'pyvenv.cfg').is_file() or (prefix / 'conda-meta/history').is_file()):
            continue
        if not any((prefix / name).is_file() for name in ('bin/python', 'bin/python3', 'Scripts/python.exe')):
            continue
        for pattern in ('lib/python*/site-packages', 'lib64/python*/site-packages', 'Lib/site-packages'):
            for path in islice(prefix.glob(pattern), 8):
                resolved = path.resolve()
                if path.is_dir() and _is_relative_to(resolved, prefix.resolve()):
                    sites.add(resolved)
    return sorted(sites)[:64]


@contextmanager
def _native_observer_paths(root, repo, environment, source_root=None):
    """Keep the observer reachable when native wrappers replace PYTHONPATH.

    Each .pth only adds this invocation's temporary directory, and only in a
    child carrying its exact report-directory identity. Normal site startup
    still loads/chains sitecustomize after all .pth files; no project environment
    variable, installed module, or authored interpreter flag is replaced.
    """
    folder = str(root)
    identity = hashlib.sha256(folder.encode()).hexdigest()
    line = ('import os, sys; ' +
            'sys.path.insert(0, ' + repr(folder) + ') if ' +
            'os.environ.get("REPO_ENV_NATIVE_REPORTS") == ' + repr(folder) +
            ' and ' + repr(folder) + ' not in sys.path else None\n')
    data = line.encode('utf-8')
    owned = []
    receipt = {'transport': 'invocation_scoped_site_path',
               'scope': 'current_interpreter_and_existing_runtime_environments',
               'registered': [], 'unavailable': [], 'cleanup_errors': [], 'cleanup_complete': False}
    try:
        for site in _native_observer_sites(repo, environment, source_root):
            path = site / ('zz_repo_env_observer_' + identity + '.pth')
            try:
                # Never replace another invocation's or an installed file.
                fd = os.open(str(path), os.O_WRONLY | os.O_CREAT | os.O_EXCL |
                             getattr(os, 'O_NOFOLLOW', 0), 0o644)
            except OSError as exc:
                receipt['unavailable'].append({'site': str(site), 'error': type(exc).__name__})
                continue
            info = os.fstat(fd)
            owned.append((path, info.st_dev, info.st_ino))
            with os.fdopen(fd, 'wb') as stream:
                stream.write(data)
            receipt['registered'].append(str(site))
        yield receipt
    finally:
        for path, device, inode in reversed(owned):
            try:
                info = path.lstat()
                if not stat.S_ISREG(info.st_mode) or (info.st_dev, info.st_ino) != (device, inode):
                    raise ValueError('Observer registration was replaced')
                path.unlink()
            except FileNotFoundError:
                pass  # A native environment recreation can remove the old site.
            except (OSError, ValueError) as exc:
                receipt['cleanup_errors'].append({'path': str(path), 'error': str(exc)[:300]})
        receipt['cleanup_complete'] = not receipt['cleanup_errors']


def _install_tox_observer():
    """Register with tox without advertising a fake installed distribution.

    Both supported tox generations load plugins through pluggy. Keep the
    original discovery intact and add only this invocation's observer to the
    tox manager; package metadata and other plugin groups are unchanged.
    """
    def observe(module):
        manager_type = module.PluginManager
        original = manager_type.load_setuptools_entrypoints
        if getattr(original, '_repo_env_tox_observer', False):
            return

        def load(manager, group, name=None):
            count = original(manager, group, name)
            if (group == 'tox' and manager.project_name == 'tox'
                    and name in (None, 'repo_env_probe')
                    and not manager.has_plugin('repo_env_probe')):
                manager.register(sys.modules[__name__], name='repo_env_probe')
            return count

        load._repo_env_tox_observer = True
        manager_type.load_setuptools_entrypoints = load

    loaded = sys.modules.get('pluggy')
    if loaded is not None:
        observe(loaded)
        return
    # Lazy registration also covers embedded tox and Python versions without
    # sys.orig_argv. Do not import optional plugins into unrelated programs.
    class PluggyFinder:
        _repo_env_tox_observer = True

        def find_spec(self, fullname, path=None, target=None):
            if fullname != 'pluggy':
                return None
            spec = importlib.machinery.PathFinder.find_spec(fullname, path)
            if spec is None or not hasattr(spec.loader, 'exec_module'):
                return None
            original_exec = spec.loader.exec_module

            def execute(module):
                original_exec(module)
                observe(module)

            spec.loader.exec_module = execute
            if self in sys.meta_path:
                sys.meta_path.remove(self)
            return spec

    if not any(getattr(finder, '_repo_env_tox_observer', False) for finder in sys.meta_path):
        sys.meta_path.insert(0, PluggyFinder())


def _selection_complete(result, nodeids, successful_codes):
    if (result.get('report_complete') is not True or result.get('timed_out') or result.get('cancelled')
            or len(nodeids) != result.get('collected')):
        return False
    if result.get('returncode') in successful_codes:
        return True
    # A test failure can follow complete discovery. Require terminal evidence
    # for the exact selection before accepting a nonzero execution manifest.
    outcomes = result.get('test_outcomes') or {}
    items = outcomes.get('items')
    code = result.get('returncode')
    # A native wrapper can translate pytest's failure exit code (e.g. make
    # returns 2). Complete terminal item receipts establish selection only.
    wrapper_failure = (result.get('native_command') is True and type(code) is int and 1 < code < 126
                       and result.get('completed') == len(nodeids) and bool(result.get('native_sessions'))
                       and all(s.get('report_complete') is True for s in result['native_sessions']))
    return (result.get('mode') == 'run' and (code == 1 or wrapper_failure)
            and not result.get('collection_errors') and not result.get('timed_out_tests')
            and bool(result.get('failed') or result.get('errors') or result.get('xpassed'))
            and outcomes.get('complete') is True and outcomes.get('selection_sha256') == result.get('selection_sha256')
            and isinstance(items, dict) and len(items) == len(nodeids) and set(items) == set(nodeids))


def _copy_probe_inputs(directory):
    for name in ('source-manifest.json', 'installed-source-rechecks.json'):
        path = Path(__file__).with_name(name)
        if path.is_file() and not path.is_symlink():
            shutil.copyfile(path, directory / name)


def run_native_suite(repo, mode, native_command, timeout, per_test_timeout=0, collection_output=None,
                     source_root=None, native_setup_timeout=0, *, recovery_checks=(), static_check_command=None):
    """Run the complete native recipe and aggregate observed Python suites."""
    expected_ci_stages = _ci_stage_expectations(native_command)
    with tempfile.TemporaryDirectory(prefix='repo-env-native-') as folder:
        root = Path(folder)
        plugin = '_repo_env_probe_plugin'
        shutil.copyfile(__file__, root / (plugin + '.py'))
        _copy_probe_inputs(root)
        _startup_sitecustomize(root / 'sitecustomize.py', 'probe._native_child_bootstrap()\n')
        env = test_process_environment()
        env.pop('REPO_ENV_UNITTEST_OWNER', None)
        env.update(REPO_ENV_NATIVE_REPORTS=folder, REPO_ENV_NATIVE_MODE=mode,
                   REPO_ENV_STARTUP_REPORTS=folder,
                   REPO_ENV_PROBE_MODE=mode,
                   REPO_ENV_SOURCE_ROOT=str(source_root or repo),
                   REPO_ENV_NATIVE_REPO=str(repo), REPO_ENV_PER_TEST_TIMEOUT=str(per_test_timeout))
        if mode == 'run' and per_test_timeout:
            env['REPO_ENV_PYTEST_LEDGER'] = str(root / 'case-results')
        env['PYTHONPATH'] = os.pathsep.join([folder, env.get('PYTHONPATH', '')]).rstrip(os.pathsep)
        env['PYTEST_PLUGINS'] = ','.join(filter(None, [env.get('PYTEST_PLUGINS', ''), plugin]))
        # The temporary tox plugin preserves both passenv/pass_env, per-env
        # overrides and inheritance. CLI overrides can shadow those aliases.
        output = _NativeOutputProgress(mode)
        wall_timeout = timeout + native_setup_timeout
        phase_budget = (_NativePhaseBudget(root, mode, timeout, native_setup_timeout)
                        if native_setup_timeout else None)
        test_deadlines = _TestDeadlinePolicy(root, wall_timeout)
        setup_activity = _NativeSetupActivity(root)
        def sample_setup():
            data, _ = _native_reports(root, progress_only=True)
            if not data['active_native_sessions']:
                setup_activity.poll()
        def observe(elapsed):
            data, _ = _native_reports(root, progress_only=True)
            if not data['active_native_sessions']:
                setup_activity.poll()
            output.flush()
            progress(mode if data['active_native_sessions'] else 'native_setup', requested_mode=mode,
                     elapsed_seconds=elapsed, collected=data['collected'], completed=data['completed'],
                     **{key: data.get(key, 0) for key in ('passed', 'failed', 'errors', 'skipped', 'timed_out_tests')},
                     active_tests=data['active_tests'],
                     active_test_budgets=data['active_test_budgets'],
                     active_test_details_truncated=data.get('active_test_details_truncated', False),
                     native_sessions=data['native_session_count'],
                     active_native_sessions=data['active_native_sessions'], **output.summary())
        def deadline():
            for report in islice(root.glob('process-*/report.json'), 512):
                expired = _test_deadline(report, test_deadlines)
                if expired:
                    # Freeze all session counts at the same deadline observation.
                    expired['_aggregate_snapshot'], _ = _native_reports(
                        root, snapshots={report: expired['_aggregate_snapshot']})
                    return expired
            return None
        execution_command = static_check_command or native_command
        # Reuse prepared environments, but never inject --no-install: it also
        # skips run_always queries. Only observed successful installer calls
        # are replayed by the setup adapter; unknown calls keep native behavior.
        if not any(char in native_command for char in '\n$`;|&'):
            argv = shlex.split(native_command)
            literal = _literal_test_command(native_command)
            start = literal[2] + len(argv) - len(literal[0]) if literal else 0
            python = python_invocation(argv[start:])
            end = (start + python['end'] if python and python['kind'] == 'module' and python['target'] == 'nox'
                   else start + 1 if argv[start:] and Path(argv[start]).name in {'nox', 'nox.exe'} else None)
            if end is not None:
                boundary = argv.index('--', end) if '--' in argv[end:] else len(argv)
                argv[boundary:boundary] = _nox_reuse_options(argv[end:], repo)
                execution_command = _shell_join(argv)
        observe(0.0)
        with _native_observer_paths(root, repo, env, source_root) as observer_paths:
            executed, snapshot = _command_with_test_continuation(['/bin/bash', '-euo', 'pipefail', '-c', execution_command],
                               root=root, recovery_checks=recovery_checks,
                               cwd=str(repo), env=env, timeout=wall_timeout, on_progress=observe,
                               test_deadlines=test_deadlines,
                               phase_budget=phase_budget,
                               on_output=output,
                               on_timeout=sample_setup,
                               watchdog=deadline if mode == 'run' and per_test_timeout else None)
        output.finish()
        aggregate, nodeids = _native_reports(root)
        if snapshot is not None:
            aggregate = {**snapshot, 'active_native_sessions': aggregate['active_native_sessions']}
        result = {'schema_version': 3, 'kind': 'pytest', 'mode': mode, 'native_command': True,
                  'adapter': 'native_python_sessions', 'command': native_command,
                  'execution_command': execution_command, 'observer_path_registration': observer_paths,
                  **aggregate, **executed}
        result['launch'] = {'argv': ['/bin/bash', '-euo', 'pipefail', '-c', execution_command],
                            'cwd': str(repo), **_startup_processes(root, executed)}
        _runtime_provenance_result(root, result, source_root or repo)
        result['report_complete'] = aggregate['report_complete'] and not executed.get('timed_out')
        if executed.get('timed_out') and not executed.get('per_test_timed_out'):
            result['timeout_phase'] = executed.get('timeout_phase') or (
                mode if aggregate['active_native_sessions'] else 'native_setup')
            if result['timeout_phase'] == 'native_setup':
                result.update(setup_activity=setup_activity.snapshot(),
                    reason='Native preparation timed out before or between test sessions. '
                           'Completed sibling sessions are retained; the full recipe remains incomplete. '
                           'Inspect installer/resolver output; CPU activity alone does not establish its cause.')
        if aggregate.get('timed_out_tests') and executed.get('returncode') in (0, 5):
            result['returncode'] = 1
        _check_test_counts(result)
        _audit_native_dependency_repairs(result, root)
        if not aggregate['report_available'] and executed.get('returncode') == 0 and not executed.get('timed_out'):
            # A wrapper can exit successfully before launching tests (for
            # example when runtime prerequisites are absent). Missing sessions
            # alone do not prove a controller capability gap. Keep the original
            # exit status/output and let bounded diagnosis inspect the recipe.
            result.update(test_session_not_observed=True,
                          reason='Native command exited successfully without an observable Python test session. '
                                 'Diagnose its output, entry-point guards and runtime prerequisites; '
                                 'a missing collection adapter has not been established.')
        elif not aggregate['report_available']:
            result['reason'] = 'Native command failed before an observable test session; inspect its launch/setup error.'
            if executed.get('timed_out'):
                result.update(timeout_phase='native_setup', setup_activity=setup_activity.snapshot(),
                    reason='Native command timed out before an observable test session. '
                           'Inspect setup/installer output and observed process activity; '
                           'no test failure or particular blocked dependency has been established.')
            text = re.sub(r'\x1b\[[0-9;]*m', '', executed.get('stdout', '') + '\n' + executed.get('stderr', ''))
            environments = list(dict.fromkeys(re.findall(r'Using virtualenv:\s*([^\s]+)', text)))[:12]
            failed_setup = re.search(r'Command ([^\n]+) failed with exit code (\d+)', text)
            if environments and failed_setup and not executed.get('timed_out'):
                result['setup_failure'] = {'environments': environments, 'command': failed_setup[1],
                                           'returncode': int(failed_setup[2])}
                result['reason'] = ('Native session setup failed before test collection: ' + failed_setup[1] +
                                    ' (exit ' + failed_setup[2] + ') in ' + environments[0] +
                                    '. Inspect the nested environment preparation and installer output.')
        if result.get('returncode') not in (None, 0):
            text = re.sub(r'\x1b\[[0-9;]*m', '', executed.get('stdout', '') + '\n' + executed.get('stderr', ''))
            if re.search(r"(?m)^(?:ModuleNotFoundError:|(?:ImportError:|ERROR:) Error importing plugin)[^\n]*"
                         r"(?:No module named ['\"]_repo_env_probe_plugin['\"])", text):
                message = ('The controller test observer was not importable in the native child environment. '
                           'Check instrumentation paths and wrapper environment overrides.')
                result.update(controller_failure=True, infrastructure_error='test_observation_error',
                              observer_import_error=True, observation_error=message, reason=message,
                              report_complete=False)
        if not observer_paths['cleanup_complete']:
            message = 'Temporary controller observer path registrations could not be cleaned up.'
            result.update(controller_failure=True, infrastructure_error='test_observation_error',
                          observation_error=message, reason=message, report_complete=False)
        if expected_ci_stages is not None:
            observed = list(dict.fromkeys(session.get('native_session', {}).get('ci_stage')
                            for session in aggregate['native_sessions']
                            if session.get('native_session', {}).get('ci_stage')))
            missing = [stage for stage in expected_ci_stages if stage not in observed]
            result['ci_stages'] = {'expected': expected_ci_stages, 'observed': observed, 'missing': missing}
            if missing:
                result['report_complete'] = False
                if executed.get('returncode') == 0 and not executed.get('timed_out'):
                    result.update(test_session_not_observed=True,
                                  reason='CI test invocations produced no observable Python test session: ' +
                                         ', '.join(missing) + '. Diagnose stage output and runtime prerequisites; '
                                         'a successful wrapper exit does not verify those stages.')
        missing_interpreters = _native_missing_interpreters(root)
        if missing_interpreters:
            result.update(missing_interpreters=missing_interpreters, report_complete=False,
                          test_session_not_observed=True,
                          reason='Required native environments could not find their Python interpreters: ' +
                          '; '.join(str(item['environment']) + ' requires ' + ', '.join(item['requested'])
                                    for item in missing_interpreters) +
                          '. Provision the requested interpreters and rerun the unchanged command; '
                          'successful or skipped sibling environments do not verify these environments.')
        if collection_output is not None:
            collection_output.write_text(json.dumps({'schema_version': 2, 'command': native_command,
                'nodeids': nodeids, 'selection_complete': _selection_complete(result, nodeids, (0,)),
                'parameter_identities': {'schema_version': 1,
                    'selection_sha256': result['selection_sha256'],
                    'records': list(_native_parameter_identities(root, aggregate['native_sessions'], nodeids).items())},
                **{key: result[key] for key in ('collected', 'selection_sha256', 'native_sessions', 'report_complete')},
                **({'ci_stages': result['ci_stages']} if 'ci_stages' in result else {})}))
        return result


def run_pytest(repo: Path, mode: str, roots: list[str], timeout: float,
               per_test_timeout: float = 0, runner: str = "pytest", native_command: str = '',
               collection_output: Path | None = None, source_root: Path | None = None,
               native_setup_timeout: float = 0, *, crash_manifest=None, recovery_checks=(), replay_fixture_mocks=False,
               static_check_command=None) -> dict:
    if repo.is_symlink() or not repo.is_dir():
        raise ValueError('repo must be an existing non-symlink directory')
    repo = repo.absolute()
    if source_root is not None:
        if source_root.is_symlink() or not source_root.is_dir() or not _is_relative_to(repo.resolve(), source_root.resolve()):
            raise ValueError('Working directory must be inside the source root')
    invocation = parse_test_invocation(native_command) if native_command else None
    if invocation and invocation.get('orchestrated'):
        return run_native_suite(repo, mode, native_command, timeout, per_test_timeout, collection_output,
                                source_root, native_setup_timeout, recovery_checks=recovery_checks,
                                **({'static_check_command': static_check_command} if static_check_command else {}))
    checked = []
    for root in roots:
        relative = Path(root)
        if relative.is_absolute() or '..' in relative.parts or root.startswith('-'):
            raise ValueError('test roots must be relative paths inside the repository')
        # Roots are relative to the test working directory. source_root only
        # bounds that directory and identifies the immutable checkout.
        current = repo
        for part in relative.parts:
            current = current / part
            if current.is_symlink():
                raise ValueError('test roots must not traverse symlinks')
        if not current.exists():
            raise ValueError(f'test root does not exist: {root}')
        checked.append(str(current))
    with tempfile.TemporaryDirectory(prefix='repo-env-probe-') as temp:
        temp_path = Path(temp)
        plugin = '_repo_env_probe_plugin'
        shutil.copyfile(__file__, temp_path / f'{plugin}.py')
        _copy_probe_inputs(temp_path)
        report_path = temp_path / 'report.json'
        env = test_process_environment()
        # Only a direct invocation has this cwd contract. Native orchestrators
        # legitimately choose different directories for their child sessions.
        env['REPO_ENV_AGENT_EXPECTED_TEST_CWD'] = str(repo)
        if native_command and invocation is None:
            raise ValueError('Not a supported literal test invocation')
        prefix = [sys.executable, '-m', 'pytest']
        arguments = checked
        if invocation:
            runner = invocation['runner']
            # Preserve every authored interpreter option, including isolated
            # mode. Recognition must not replace Python startup semantics.
            prefix = invocation['prefix']
            arguments = invocation['args']
            env.update(invocation['env'])
        env['REPO_ENV_PROBE_REPORT'] = str(report_path)
        env['REPO_ENV_PROBE_MODE'] = mode
        env['REPO_ENV_SOURCE_ROOT'] = str(source_root or repo)
        env['REPO_ENV_STARTUP_REPORTS'] = temp
        _startup_sitecustomize(temp_path / 'sitecustomize.py')
        collection_path = temp_path / 'collection.json'
        # Keep the full selection out of frequently rewritten progress reports.
        env.pop('REPO_ENV_PROBE_COLLECTION', None)
        if runner == 'pytest' or collection_output is not None:
            env['REPO_ENV_PROBE_COLLECTION'] = str(collection_path)
        if mode == 'run' and runner == 'pytest':
            env['REPO_ENV_PYTEST_LEDGER'] = str(temp_path / 'case-results')
            if not per_test_timeout:
                env['REPO_ENV_DIRECT_CRASH_LEDGER'] = '1'
        env['REPO_ENV_PER_TEST_TIMEOUT'] = str(per_test_timeout)
        env['PYTHONPATH'] = os.pathsep.join([temp, env.get('PYTHONPATH', '')]).rstrip(os.pathsep)
        argv = prefix + ['-p', plugin, '--color=no', '--tb=short']
        if replay_fixture_mocks:
            if runner != 'pytest' or mode != 'run':
                raise ValueError('Fixture replay requires direct pytest execution')
            for filename in ('_rea_fixture_replay.py', 'fixture-targets.json'):
                shutil.copyfile(Path(__file__).with_name(filename), temp_path / filename)
        if mode == 'collect':
            argv.append('--collect-only')
        argv.extend(arguments)
        if invocation and runner == 'unittest':
            env.pop('REPO_ENV_UNITTEST_OWNER', None)
            env['REPO_ENV_UNITTEST_MODE'] = mode
            env['REPO_ENV_UNITTEST_PARALLEL'] = '1' if invocation['parallel'] else '0'
            env['REPO_ENV_DJANGO'] = '1' if invocation.get('django') else '0'
            _startup_sitecustomize(temp_path / 'sitecustomize.py', 'probe._install_unittest_hooks()\n')
            argv = invocation['prefix'] + invocation['args']
            if invocation.get('commands'):
                commands = invocation['commands']
                if mode == 'collect':
                    commands = commands[:invocation['test_index'] + 1]
                argv = ['/bin/bash', '-euo', 'pipefail', '-c', ' && '.join(_shell_join(cmd) for cmd in commands)]
        elif runner == 'unittest':
            argv = [sys.executable, str(temp_path / f'{plugin}.py'), 'unittest-child',
                    '--repo', str(repo), '--mode', mode]
            for root in roots:
                argv += ['--root', root]
        last_progress = {}
        def show_progress(elapsed, saved_report=None):
            saved = saved_report if saved_report is not None else _read_test_report(report_path) or {}
            if saved.get('resume_key'):
                saved = _apply_case_ledger(saved, temp_path)
                last_progress.update(saved)
            elif last_progress and not saved_report:
                # A fresh child may not yet have collected or loaded its ledger.
                saved = {**last_progress, 'active_test': None}
            active = _active_test_reports(report_path, saved)
            progress(mode, elapsed_seconds=elapsed,
                     **{key: saved[key] for key in ('collected', 'completed', 'passed', 'failed',
                        'errors', 'skipped', 'timed_out_tests', 'active_test') if key in saved},
                     **({'active_test_elapsed_seconds': round(max(0, time.monotonic() - saved['active_test_started_at']), 1),
                         'active_test_timeout_seconds': saved.get('test_timeout_seconds'),
                         'active_test_budget': saved.get('active_test_budget', {})}
                        if saved.get('active_test') and isinstance(saved.get('active_test_started_at'), (int, float)) else {}),
                     **({'active_tests': [item['active_test'] for item in active[:16]]} if saved.get('parallel') else {}))
        show_progress(0)
        # Resolve relative commands/PATH entries in the child's cwd, not in
        # the controller process that happens to call this function.
        executable = str(repo / argv[0]) if os.path.dirname(argv[0]) else argv[0]
        launch_path = os.pathsep.join(str(repo / part) for part in env.get('PATH', os.defpath).split(os.pathsep))
        launch = {'prefix': list(prefix) if runner == 'pytest' else list(invocation['prefix']) if invocation else argv[:2],
                  'argv': list(argv), 'cwd': str(repo),
                  'resolved_executable': shutil.which(executable, path=launch_path),
                  'console_entry': bool(invocation and Path(invocation['prefix'][0]).name in {'pytest', 'py.test'}),
                  'arguments': list(arguments)}
        test_deadlines = _TestDeadlinePolicy(temp_path, timeout)
        result, snapshot = _command_with_test_continuation(argv, root=temp_path,
                         cwd=str(repo), timeout=timeout, env=env, on_progress=show_progress,
                         test_deadlines=test_deadlines, crash_manifest=crash_manifest, recovery_checks=recovery_checks,
                         watchdog=(lambda: _test_deadline(report_path, test_deadlines)) if mode == 'run' and per_test_timeout else None)
        launch.update(_startup_processes(temp_path, result))
        report = dict(collected=0, passed=0, failed=0, errors=0, skipped=0, failures=[])
        # Freeze the aggregate at the deadline. A stack-dump signal may let a
        # blocked system call return before the following process-group kill;
        # that race must not turn the timed-out test into a passing result.
        parsed = snapshot if snapshot is not None else _read_test_report(report_path)
        available = parsed is not None
        report.update(_apply_case_ledger(parsed or {}, temp_path))
        show_progress(result.get('duration_seconds', 0), report)
        if report.get('timed_out_tests') and result.get('returncode') in (0, 5):
            result['returncode'] = 1
        result = {'schema_version': 2, 'kind': runner, 'mode': mode,
                **({'command': native_command, 'native_command': True} if native_command else {}),
                **report, **result, 'report_available': available,
                'report_complete': bool(report.get('report_complete')) and not result['timed_out'],
                'launch': launch}
        _runtime_provenance_result(temp_path, result, source_root or repo)
        if replay_fixture_mocks:
            result['fixture_receipts'] = {}
            for node in json.loads((temp_path / 'fixture-targets.json').read_text()):
                path = temp_path / ('fixture-' + hashlib.sha256(node.encode()).hexdigest() + '.json')
                if path.is_file() and not path.is_symlink() and path.stat().st_size <= 16384:
                    receipt = json.loads(path.read_text())
                    if receipt.get('nodeid') == node:
                        result['fixture_receipts'][node] = receipt
        _check_test_counts(result)
        if collection_output is not None:
            nodeids = json.loads(collection_path.read_text(encoding='utf-8')) if collection_path.is_file() else []
            manifest = {
                'schema_version': 1, 'runner': runner, 'command': native_command or _shell_join(argv),
                'roots': roots, 'nodeids': nodeids,
                'parameter_identities': {'schema_version': 1,
                    'selection_sha256': result.get('selection_sha256'),
                    'records': list(_read_parameter_identities(collection_path, nodeids).items())},
                'selection_complete': _selection_complete(result, nodeids, (0, 5)),
                **{key: result[key] for key in ('collected', 'deselected', 'skipped', 'errors',
                    'selection_sha256', 'report_available', 'report_complete', 'returncode',
                    'timed_out', 'failures', 'skip_reasons') if key in result},
            }
            collection_output.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        return result


def _unittest_child(repo, mode, roots):
    # The direct adapter must bind passive HTTP receipts and timeout archives
    # to its interpreter, just like native unittest and pytest sessions.
    _REPORT.update(python_executable=sys.executable, python_prefix=sys.prefix)
    sys.path.insert(0, str(repo))
    _start_import_observation(os.environ.get('REPO_ENV_SOURCE_ROOT') or repo)
    sources = _UnittestSources(os.environ.get('REPO_ENV_SOURCE_ROOT') or repo)
    suite = unittest.TestSuite()
    discovery_errors = []
    # This programmatic adapter has already parsed its private probe options.
    # Only the explicit roots below belong to unittest discovery.
    with _without_runner_arguments(sys.argv):
        for root in roots or ['.']:
            loader = unittest.TestLoader()
            load_module = loader.loadTestsFromModule
            def observed_module(module, *args, **kwargs):
                sources.module(module)
                return load_module(module, *args, **kwargs)
            loader.loadTestsFromModule = observed_module
            path = repo / root
            if path.is_file():
                module = path.relative_to(repo).with_suffix('').as_posix().replace('/', '.')
                suite.addTests(loader.loadTestsFromName(module))
            else:
                top = str(repo) if path == repo or (path / '__init__.py').exists() else None
                suite.addTests(loader.discover(str(path), top_level_dir=top))
            discovery_errors.extend(loader.errors)

    def flatten(tests):
        for test in tests:
            if isinstance(test, unittest.TestSuite):
                yield from flatten(test)
            else:
                yield test
    cases = list(flatten(suite))
    _UNITTEST_SELECTION[:] = [case.id() for case in cases]
    _REPORT['collected'] = len(cases)
    _selection([case.id() for case in cases])
    sources.cases(cases)
    sources.publish(len(cases))
    _flush_report(force=True)
    if mode == 'collect':
        _REPORT['errors'] = _unittest_collection_failures(cases, discovery_errors)
        code = 2 if _REPORT['errors'] else 0 if cases else 5
    else:
        class Result(unittest.TextTestResult):
            def startTest(self, test):
                super().startTest(test)
                _unittest_start(self, test)
            def stopTest(self, test):
                _unittest_stop(self, test)
                super().stopTest(test)
            def addSuccess(self, test):
                super().addSuccess(test); _unittest_outcome(self, test, 'passed')
            def addSkip(self, test, reason):
                super().addSkip(test, reason); _unittest_outcome(self, test, 'skipped')
                _record_skip(test.id(), 'call', reason)
            def addExpectedFailure(self, test, err):
                super().addExpectedFailure(test, err); _unittest_outcome(self, test, 'xfailed')
            def addUnexpectedSuccess(self, test):
                super().addUnexpectedSuccess(test); _unittest_outcome(self, test, 'xpassed')
            def record_error(self, test, err, category, parent=None):
                _unittest_outcome(self, parent or test, category)
                _record_unittest_failure(test, 'call' if category == 'failed' else 'setup',
                                         self._exc_info_to_string(err, test), tb=err[2], exception=err[1])
                _flush_report()
            def addError(self, test, err):
                super().addError(test, err); self.record_error(test, err, 'errors')
            def addFailure(self, test, err):
                super().addFailure(test, err); self.record_error(test, err, 'failed')
            def addSubTest(self, test, subtest, err):
                super().addSubTest(test, subtest, err)
                _unittest_subtest(self, test, subtest, 'passed' if err is None else
                    'failed' if issubclass(err[0], test.failureException) else 'errors')
                if err is not None:
                    self.record_error(subtest, err, 'failed' if issubclass(err[0], test.failureException) else 'errors', test)
        result = unittest.TextTestRunner(resultclass=Result, verbosity=1).run(suite)
        code = 0 if result.wasSuccessful() and cases else 5 if not cases else 1
    _recheck_installed_sources()
    _REPORT['report_complete'] = True
    _flush_report(force=True)
    return code


def repair_check(targets: list[dict]) -> dict:
    """Execute bounded probes for failures observed in the previous candidate."""
    if not isinstance(targets, list) or len(targets) > 256:
        raise ValueError('repair targets must be a list of at most 256 items')
    checks, failures = [], []
    for target in targets:
        kind, name = target.get('kind'), target.get('name')
        if kind not in {'executable', 'import', 'library', 'system_package'}:
            continue
        if target.get('requires_behavior_review') or target.get('requires_ownership_review'):
            checks.append({'target': target, 'ok': False, 'status': 'not_run',
                           'reason': 'Behavior or execution ownership must be established before probing.'})
            continue
        if not isinstance(name, str) or not re.fullmatch(r'[A-Za-z0-9_./+:-]{1,160}', name):
            raise ValueError('Invalid repair target name')
        interpreter = target.get('python') or sys.executable
        if not isinstance(interpreter, str) or not Path(interpreter).is_absolute():
            raise ValueError('Repair interpreter must be an absolute path')
        if kind == 'library':
            if not re.fullmatch(r'lib[A-Za-z0-9_.+-]+\.so(?:\.[0-9]+)*', name):
                raise ValueError('Invalid library SONAME')
            result = command([interpreter, '-c',
                'import ctypes,sys; ctypes.CDLL(sys.argv[1]); print(sys.argv[1])', name], timeout=20)
        elif kind == 'system_package':
            if target.get('manager') != 'apt' or not re.fullmatch(r'[a-z0-9][a-z0-9+.-]*(?::[a-z0-9-]+)?', name):
                raise ValueError('Invalid system package target')
            result = command(['dpkg-query', '-W', '-f=${Status}', name], timeout=10)
            if result.get('returncode') == 0 and result.get('stdout', '').strip() != 'install ok installed':
                result.update(returncode=1, stderr='Package is not fully installed: ' + name)
        elif kind == 'executable':
            # An executable in the controller's main venv does not prove the
            # tool is present in the failing Nox/tox session.
            found = shutil.which(name, path=str(Path(interpreter).parent)) if target.get('python') else shutil.which(name)
            result = {'returncode': 0 if found else 1, 'stderr': '' if found else 'Executable missing: ' + name,
                      'resolved_path': found}
            if found and name.rsplit('/', 1)[-1] == 'git':
                result.update(command([found, '--version'], timeout=10))
                if result.get('returncode') == 0 and not result.get('stdout', '').startswith('git version '):
                    result.update(returncode=1, stderr='Git version probe returned unexpected output')
        else:
            result = command([interpreter, '-c',
                'import importlib,sys; importlib.import_module(sys.argv[1])', name], timeout=20)
        ok = result.get('returncode') == 0 and not result.get('timed_out') and not result.get('infrastructure_error')
        checks.append({'target': target, 'ok': ok, **result})
        if not ok:
            failures.append({'nodeid': target['id'], 'traceback': result.get('stderr', '')[-2500:],
                             'python': interpreter, 'python_executable': interpreter,
                             'environment': str(Path(interpreter).parent.parent),
                             **{key: target[key] for key in ('session', 'command') if key in target}})
    failed_targets = [item['target'] for item in checks if not item['ok']]
    return {'kind': 'repair_check', 'ok': not failed_targets, 'returncode': 1 if failed_targets else 0,
            'checks': checks, 'failed_targets': failed_targets, 'failures': failures}


SOURCE_SYMLINK_POLICY = 'preserve-no-follow-v1'


class SourceAccessError(OSError):
    """A source object cannot be accessed without crossing its trust boundary."""


class SourceTree:
    """Descriptor-relative access to a controller-owned source root.

    The root's ancestors belong to the controller. Below that root every
    directory is opened with O_NOFOLLOW, including after a concurrent rename.
    Keep this implementation in the standalone probe so host and container
    integrity checks have exactly the same boundary.
    """
    def __init__(self, root):
        self.root = Path(root)
        self.fd = None

    def __enter__(self):
        if not all(hasattr(os, flag) for flag in ('O_DIRECTORY', 'O_NOFOLLOW')):
            raise SourceAccessError('Safe source access requires descriptor-relative no-follow operations')
        self.fd = os.open(self.root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        return self

    def __exit__(self, *exc):
        os.close(self.fd)
        self.fd = None

    @staticmethod
    def parts(relative):
        if (not isinstance(relative, str) or not relative or '\x00' in relative
                or relative.startswith('/') or '..' in relative.split('/')):
            raise SourceAccessError('Invalid relative source path: ' + repr(relative))
        return [part for part in relative.split('/') if part not in ('', '.')]

    @contextmanager
    def directory(self, relative='.'):
        parts = self.parts(relative)
        fd = os.dup(self.fd)
        try:
            for part in parts:
                child = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=fd)
                os.close(fd)
                fd = child
            yield fd
        finally:
            os.close(fd)

    @contextmanager
    def parent(self, relative):
        parts = self.parts(relative)
        if not parts:
            raise SourceAccessError('Expected a source entry, not the root')
        with self.directory('/'.join(parts[:-1]) or '.') as fd:
            yield fd, parts[-1]

    def stat(self, relative):
        if relative == '.':
            return os.fstat(self.fd)
        with self.parent(relative) as (fd, name):
            return os.stat(name, dir_fd=fd, follow_symlinks=False)

    def readlink(self, relative):
        with self.parent(relative) as (fd, name):
            return os.readlink(name, dir_fd=fd)

    @contextmanager
    def open_file(self, relative):
        with self.parent(relative) as (fd, name):
            opened = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=fd)
        with os.fdopen(opened, 'rb') as stream:
            before = os.fstat(stream.fileno())
            if not stat.S_ISREG(before.st_mode):
                raise SourceAccessError('Source entry is not a regular file: ' + relative)
            yield stream
            after = os.fstat(stream.fileno())
            if (before.st_ino, before.st_size, before.st_mtime_ns, before.st_mode) != (
                    after.st_ino, after.st_size, after.st_mtime_ns, after.st_mode):
                raise SourceAccessError('Source file changed while being read: ' + relative)

    def read_bytes(self, relative, limit=16 * 1024 * 1024):
        with self.open_file(relative) as stream:
            if os.fstat(stream.fileno()).st_size > limit:
                raise SourceAccessError('Source file exceeds read limit: ' + relative)
            data = stream.read(limit + 1)
            if len(data) > limit:
                raise SourceAccessError('Source file exceeds read limit: ' + relative)
            return data

    def digest(self, relative):
        with self.open_file(relative) as stream:
            mode = stat.S_IMODE(os.fstat(stream.fileno()).st_mode)
            digest = hashlib.sha256()
            for chunk in iter(lambda: stream.read(1024 * 1024), b''):
                digest.update(chunk)
        return {'sha256': digest.hexdigest(), 'mode': mode}

    def entries(self, relative='.', limit=None):
        with self.directory(relative) as fd:
            with os.scandir(fd) as entries:
                if limit is not None:
                    entries = heapq.nsmallest(limit, entries, key=lambda entry: entry.name)
                return sorted((entry.name, entry.stat(follow_symlinks=False)) for entry in entries)

    def walk(self, relative='.', onerror=None):
        pending = [relative]
        while pending:
            relative = pending.pop()
            try:
                entries = self.entries(relative)
            except OSError as exc:
                if onerror is None:
                    raise
                onerror(relative, exc)
                continue
            dirs = [name for name, info in entries if stat.S_ISDIR(info.st_mode)]
            files = [name for name, info in entries if not stat.S_ISDIR(info.st_mode)]
            yield relative, dirs, files
            prefix = '' if relative == '.' else relative + '/'
            pending.extend(prefix + name for name in reversed(dirs))

    def resolve_relative(self, relative, *, missing_ok=False):
        """Resolve internal aliases only; never stat an absolute/escaped target."""
        pending = deque(self.parts(relative))
        resolved, followed = [], 0
        while pending:
            part = pending.popleft()
            if part in ('', '.'):
                continue
            if part == '..':
                if not resolved:
                    raise SourceAccessError('Source link escapes root: ' + relative)
                resolved.pop()
                continue
            candidate = '/'.join(resolved + [part])
            try:
                info = self.stat(candidate)
            except FileNotFoundError:
                if not missing_ok:
                    raise
                info = None
            if info is not None and stat.S_ISLNK(info.st_mode):
                followed += 1
                if followed > 40:
                    raise SourceAccessError('Source link cycle or depth limit: ' + relative)
                target = self.readlink(candidate)
                if target.startswith('/'):
                    raise SourceAccessError('Absolute source link is not readable on the host: ' + relative)
                pending.extendleft(reversed(target.split('/')))
            else:
                if info is not None and pending and not stat.S_ISDIR(info.st_mode):
                    raise SourceAccessError('Source path crosses a non-directory: ' + relative)
                resolved.append(part)
        return '/'.join(resolved) or '.'


def source_text(root, relative, limit=256_000, *, internal_links=False):
    """Bounded static evidence; external aliases are never materialized."""
    with SourceTree(root) as tree:
        if internal_links:
            relative = tree.resolve_relative(relative)
        return tree.read_bytes(relative, limit).decode('utf-8', errors='replace')


def git_index_stat_digest(data: bytes) -> str | None:
    """Fingerprint an index excluding *only* entry stat-cache fields.

    Parse v2/v3/v4 directly, without Git, config, gitfiles or environment-based
    redirects. Keep modes, OIDs, stages, all flags, raw path bytes and extensions.
    Validate the trailing SHA-1/SHA-256 checksum before considering a refresh.
    Unsupported/corrupt/split indexes retain the ordinary exact-byte check.
    """
    if len(data) > 64_000_000 or len(data) < 32 or data[:4] != b'DIRC':
        return None
    version, count = struct.unpack('>II', data[4:12])
    if version not in (2, 3, 4):
        return None
    hash_size = next((size for size, algorithm in ((20, hashlib.sha1), (32, hashlib.sha256))
                      if len(data) >= 12 + size and algorithm(data[:-size]).digest() == data[-size:]), None)
    if hash_size is None:
        return None
    end, offset, previous = len(data) - hash_size, 12, b''
    if count > (end - offset) // (42 + hash_size):
        return None
    digest = hashlib.sha256(b'git-index-stat-v1\0' + bytes([hash_size]) + data[:12])
    for _ in range(count):
        start = offset
        offset += 42 + hash_size
        if offset > end:
            return None
        flags = int.from_bytes(data[offset - 2:offset], 'big')
        if flags & 0x4000:
            if version == 2:
                return None
            offset += 2
            if offset > end:
                return None
        remove = 0
        if version == 4:
            # OFS_DELTA varint: each continuation adds one before shifting.
            for _ in range(10):
                if offset >= end:
                    return None
                byte = data[offset]
                offset += 1
                remove = (remove << 7) + (byte & 0x7f)
                if not byte & 0x80:
                    break
                remove += 1
            else:
                return None
            if remove > len(previous):
                return None
        nul = data.find(b'\0', offset, end)
        if nul < 0:
            return None
        name = (previous[:len(previous) - remove] if version == 4 else b'') + data[offset:nul]
        if (not name or name.startswith(b'/') or
                any(part in (b'', b'.', b'..', b'.git') for part in name.split(b'/')) or
                flags & 0xfff != min(len(name), 0xfff)):
            return None
        previous = name
        offset = nul + 1
        if version != 4:
            offset = start + ((offset - start + 7) // 8) * 8
            if offset > end or any(data[nul:offset]):
                return None
        # ctime/mtime/dev/ino/uid/gid/size are cache; mode is staged state.
        digest.update(data[start + 24:start + 28])
        digest.update(data[start + 40:offset])
    while offset < end:
        if offset + 8 > end:
            return None
        signature = data[offset:offset + 4]
        size = int.from_bytes(data[offset + 4:offset + 8], 'big')
        finish = offset + 8 + size
        # Mandatory extensions (e.g. split/sparse indexes) need their own
        # semantics; never silently omit their referenced data.
        if not 65 <= signature[0] <= 90 or finish > end:
            return None
        digest.update(data[offset:finish])
        offset = finish
    return digest.hexdigest()


def git_index_entries(root: Path) -> str | None:
    """Ignore Git's stat-cache refresh while protecting staged paths/modes/OIDs."""
    if not shutil.which('git'):
        return None
    try:
        # Git consumes its metadata itself; never give it linked metadata.
        with SourceTree(root) as tree:
            for directory, _, files in tree.walk('.git'):
                if any(stat.S_ISLNK(tree.stat(directory + '/' + name).st_mode) for name in files):
                    return None
        result = command(['git', '--no-optional-locks', '-c', 'core.hooksPath=/dev/null',
                          '-c', 'core.fsmonitor=false', 'ls-files', '--stage', '-z'],
                         cwd=str(root), timeout=20,
                         output_limit=16_000_000,
                         env={**os.environ, 'GIT_CONFIG_NOSYSTEM': '1', 'GIT_CONFIG_GLOBAL': os.devnull})
        if result['returncode'] == 0 and not result['timed_out'] and not result['output_truncated']:
            return hashlib.sha256(result['stdout'].encode()).hexdigest()
    except OSError:
        pass
    return None


def _generated_virtualenv(path: Path, *, source_tree=None, relative='.') -> dict | None:
    """Recognize a newly created Python environment without running its code.

    A directory name or a pyvenv.cfg alone is not sufficient. The caller also
    excludes every directory containing original source or Git metadata.
    """
    config = path / 'pyvenv.cfg'
    try:
        info = source_tree.stat(relative + '/pyvenv.cfg') if source_tree else config.lstat()
        if ((not source_tree and path.is_symlink()) or not stat.S_ISREG(info.st_mode)
                or info.st_nlink != 1 or not 0 < info.st_size <= 16384):
            return None
        data = source_tree.read_bytes(relative + '/pyvenv.cfg', 16384) if source_tree else config.read_bytes()
        values = {}
        for line in data.decode('utf-8').splitlines():
            key, separator, value = line.partition('=')
            if separator:
                key = key.strip().lower()
                if key in values:
                    return None
                values[key] = value.strip()
        version = re.fullmatch(r'(\d+)\.(\d+)(?:\.[\w.]+)?',
                               values.get('version', values.get('version_info', '')))
        if (not version or not Path(values.get('home', '')).is_absolute()
                or values.get('include-system-site-packages', '').lower() not in {'true', 'false'}):
            return None
        layouts = [('bin', 'python', 'lib', 'python' + version[1] + '.' + version[2]),
                   ('bin', 'python', 'lib', 'python' + version[1] + '.' + version[2] + 't'),
                   ('Scripts', 'python.exe', 'Lib', '')]
        for scripts, executable, library, version_dir in layouts:
            ancestors = [path / scripts, path / library]
            if version_dir:
                ancestors.append(path / library / version_dir)
            packages = ancestors[-1] / 'site-packages'
            if source_tree:
                valid_directories = all(stat.S_ISDIR(source_tree.stat(
                    relative + '/' + p.relative_to(path).as_posix()).st_mode) for p in [*ancestors, packages])
            else:
                valid_directories = all(not p.is_symlink() and p.is_dir() for p in [*ancestors, packages])
            if not valid_directories:
                continue
            python = path / scripts / executable
            # Standard venvs may link their interpreter to the base Python.
            # This is the existing availability check for a newly generated
            # runtime environment, not admission of a baseline source link.
            # A dangling interpreter must not create an artifact exemption.
            executable_valid = python.is_file() and (os.name == 'nt' or os.access(python, os.X_OK))
            if executable_valid:
                return {'kind': 'python_virtualenv',
                        'configuration_sha256': hashlib.sha256(data).hexdigest()}
    except (OSError, ValueError, UnicodeError, RuntimeError):
        pass
    return None


def _ci_digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def ci_checkout_declarations(command, cwd='.'):
    """Recognize literal clones in an already source-bound straight-line step.

    This is declaration discovery only. No shell or Git configuration is run by
    the auditor; dynamic destinations and shared/worktree clones stay unproven.
    """
    if not isinstance(command, str) or re.search(r'[`]|\$\(|<<|\|\||[{};]', command.replace('${GITHUB_ENV}', '').replace('${PATH}', '').replace('${PWD}', '')):
        return []
    result = []
    for line in re.split(r'\n|&&', command):
        try:
            words = shlex.split(line, comments=True)
        except ValueError:
            return []
        if not words:
            continue
        if words[0] == 'cd':
            if len(words) != 2 or re.search(r'[$`*?\[\]~]', words[1]):
                return []
            cwd = posixpath.normpath(posixpath.join(cwd, words[1]))
        elif words[:2] == ['git', 'clone']:
            args, values, branch = words[2:], [], None
            while args:
                arg, args = args[0], args[1:]
                if arg in {'--depth', '--branch', '-b'}:
                    if not args:
                        return []
                    value, args = args[0], args[1:]
                    if arg in {'--branch', '-b'}:
                        branch = value
                    elif not value.isdecimal():
                        return []
                elif arg.startswith(('--depth=', '--branch=')):
                    key, value = arg.split('=', 1)
                    if key == '--branch':
                        branch = value
                    elif not value.isdecimal():
                        return []
                elif arg in {'--single-branch', '--no-tags', '--no-hardlinks', '--quiet', '-q', '--progress'}:
                    continue
                elif arg.startswith('-'):
                    return []
                else:
                    values.append(arg)
            if (len(values) not in {1, 2} or any(re.search(r'[$`*?\[\]{}~\s]', v) for v in values)
                    or branch is not None and re.search(r'[$`*?\[\]{}~\s]', branch)):
                return []
            url = values[0]
            if not re.match(r'^(?:https?|ssh|git|file)://', url):
                return []
            target = values[1] if len(values) == 2 else url.rstrip('/').rsplit('/', 1)[-1].removesuffix('.git')
            root = posixpath.normpath(posixpath.join(cwd, target))
            if root.startswith('/workspace/'):
                root = root[len('/workspace/'):]
            if (not root or root in {'.', '..'} or root.startswith('/') or '..' in root.split('/')
                    or '.git' in root.split('/')):
                return []
            result.append({'root': root, 'url': url, 'ref': branch})
        elif words[0] not in {'echo', 'printf', 'export'}:
            # Unknown commands may change directories or replace the clone.
            return []
    return result if len(result) <= 16 else []


def _ci_checkout_bindings(manifest, contract):
    bindings = {}
    protected = set(manifest['files']) | set(manifest.get('directories', {}))
    for index, step in enumerate(contract['steps']):
        for declaration in step.get('checkouts', []):
            source = step.get('source') or {}
            root = declaration.get('root')
            if (not isinstance(root, str) or root in {'', '.', '..'} or root.startswith('/')
                    or str(PurePosixPath(root)) != root or '..' in PurePosixPath(root).parts
                    or '.git' in PurePosixPath(root).parts
                    or set(declaration) != {'root', 'url', 'ref'}
                    or not isinstance(declaration['url'], str)
                    or declaration['ref'] is not None and not isinstance(declaration['ref'], str)
                    or not source.get('sha256')
                    or manifest['files'].get(source.get('file'), {}).get('sha256') != source['sha256']
                    or any(p == root or p.startswith(root + '/') for p in protected)
                    or any(p == root or p.startswith(root + '/') or root.startswith(p + '/') for p in bindings)):
                raise ValueError('CI checkout overlaps protected source or lacks a source binding')
            bindings[root] = {**declaration, 'step': index}
    if len(bindings) > 16:
        raise ValueError('CI checkout count exceeds observation limit')
    return bindings


def _checkout_head(tree, root):
    head = tree.read_bytes(root + '/.git/HEAD', 4096).decode('ascii').strip()
    if head.startswith('ref: '):
        ref = head[5:]
        if not re.fullmatch(r'refs/[A-Za-z0-9_./-]+', ref) or '..' in ref.split('/'):
            raise ValueError('Invalid CI checkout HEAD reference')
        try:
            head = tree.read_bytes(root + '/.git/' + ref, 4096).decode('ascii').strip()
        except FileNotFoundError:
            packed = tree.read_bytes(root + '/.git/packed-refs', 4 * 1024 * 1024).decode('ascii')
            heads = [line.split()[0] for line in packed.splitlines() if line.endswith(' ' + ref)]
            head = heads[0] if len(heads) == 1 else ''
    if not re.fullmatch(r'[0-9a-f]{40}|[0-9a-f]{64}', head):
        raise ValueError('CI checkout has no resolved commit')
    return head


def _observe_git_heads(records, nodeid):
    """Read ordinary checkout metadata at failure time, without launching Git."""
    heads = {}
    for record in records:
        argv, cwd = record.get('argv'), record.get('cwd')
        if (record.get('shell') or record.get('argv_truncated') or record.get('owner', {}).get('nodeid') != nodeid
                or not isinstance(argv, list) or len(argv) < 3 or not all(isinstance(arg, str) for arg in argv)
                or Path(argv[0]).name != 'git'
                or record.get('cwd_source') not in ('explicit', 'inherited')
                or not isinstance(cwd, str) or not cwd.startswith('/')
                or len(cwd) >= 2000 or '[redacted]' in cwd):
            continue
        if argv[1] == 'clone' and len(argv) == 4 and re.fullmatch(
                r'https://[A-Za-z0-9.-]+(?::[0-9]+)?/[A-Za-z0-9._~/-]+', argv[2]):
            destination = Path(argv[3])
            if (not argv[3] or argv[3].startswith('-') or '..' in destination.parts
                    or '[' in argv[3] or record.get('returncode') != 0
                    or record.get('returncode_source') != 'observed_Popen_returncode'):
                continue
            cwd = str(Path(cwd) / destination)
        elif len(argv) != 3 or argv[1] not in ('checkout', 'switch'):
            continue
        if cwd not in heads:
            try:
                with SourceTree('/') as tree:
                    heads[cwd] = _checkout_head(tree, cwd.lstrip('/') or '.')
            except (OSError, ValueError):
                heads[cwd] = None
        if heads[cwd]:
            record['git_head_at_failure'] = heads[cwd]


def _ci_checkout_snapshot(tree, declaration):
    """Hash the entire self-contained clone, including Git data, without Git."""
    root = declaration['root']
    if not stat.S_ISDIR(tree.stat(root + '/.git').st_mode):
        raise ValueError('CI checkout must have an ordinary private .git directory')
    config = tree.read_bytes(root + '/.git/config', 1024 * 1024).decode('utf-8')
    import configparser
    parser = configparser.ConfigParser(interpolation=None, strict=True)
    try:
        parser.read_string(config)
    except configparser.Error as exc:
        raise ValueError('Invalid CI checkout Git configuration') from exc
    if (parser.get('remote "origin"', 'url', fallback=None) != declaration['url']
            or re.search(r'(?im)^\s*(?:\[include(?:if)?\b|(?:worktree|hookspath)\s*=)', config)):
        raise ValueError('CI checkout origin or private Git configuration differs')
    head = _checkout_head(tree, root)
    files, directories, total = {}, {}, 0
    for directory, dirs, names in tree.walk(root):
        mode = stat.S_IMODE(tree.stat(directory).st_mode)
        if mode & 0o7000 or len(files) + len(directories) + len(dirs) + len(names) > 100000:
            raise ValueError('CI checkout exceeds observation limits or has privileged entries')
        directories[directory] = mode
        for name in names:
            path = directory + '/' + name
            info = tree.stat(path)
            if stat.S_ISLNK(info.st_mode) and '.git' not in PurePosixPath(path).parts:
                target = tree.readlink(path)
                resolved = tree.resolve_relative(path, missing_ok=True)
                if not resolved.startswith(root + '/'):
                    raise ValueError('CI checkout link escapes its private tree: ' + path)
                files[path] = {'link': target}
                continue
            if (not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or info.st_mode & 0o7000
                    or path in {root + '/.git/' + p for p in
                        ('commondir', 'gitdir', 'objects/info/alternates', 'objects/info/http-alternates')}):
                raise ValueError('CI checkout contains linked, shared or special entries: ' + path)
            total += info.st_size
            if info.st_size > 256 * 1024 * 1024 or total > 512 * 1024 * 1024:
                raise ValueError('CI checkout exceeds byte observation limit')
            files[path] = tree.digest(path)
    return files, directories, {**declaration, 'commit': head, 'bytes': total}


def ci_uv_sync_lockfile(command, cwd, env):
    """Locate an existing project's lock for a literal, updating uv sync."""
    if not isinstance(command, str) or not isinstance(cwd, str):
        return None
    directory = PurePosixPath(cwd)
    if directory.is_absolute() or '..' in directory.parts or '.git' in directory.parts:
        return None
    if any(env.get(key) for key in ('UV_PROJECT', 'UV_WORKING_DIRECTORY', 'UV_CONFIG_FILE', 'UV_LOCKED',
                                    'UV_FROZEN', 'UV_DRY_RUN', 'UV_SCRIPT', 'UV_NO_PROJECT')):
        return None
    command = command.strip().replace('\\\n', '')
    if not re.fullmatch(r"""[a-zA-Z0-9_./='" \t-]+""", command):
        return None
    try:
        words = shlex.split(command)
    except ValueError:
        return None
    if len(words) < 2 or words[0] not in {'uv', '/opt/tools/uv/bin/uv'} or words[1] != 'sync':
        return None
    selectors = {'--extra', '--no-extra', '--group', '--no-group', '--only-group', '--no-install-package'}
    flags = {'--dev', '--no-dev', '--only-dev', '--all-extras', '--all-groups', '--no-default-groups',
             '--all-packages', '--no-install-project', '--no-install-workspace', '--no-editable',
             '--inexact', '--upgrade', '-U', '--offline', '--quiet', '-q', '--verbose', '-v'}
    args = iter(words[2:])
    for arg in args:
        if arg in flags:
            continue
        name, equals, value = arg.partition('=')
        if name not in selectors or not re.fullmatch(r'[A-Za-z0-9_][A-Za-z0-9_.-]*',
                                                     value if equals else next(args, '')):
            return None
    return str(directory / 'uv.lock')


def ci_lockfile_declarations(command, cwd='.'):
    """Recognize native PDM install's lock output in an exact CI command.

    Unknown shell, project/lock overrides and scripts cannot confer authority.
    No dependency declarations or source files are writable under this rule.
    """
    if not isinstance(command, str) or re.search(r'[$`|;<>\\{}]', command):
        return []
    paths = set()
    for line in command.splitlines():
        try:
            words = shlex.split(line, comments=True)
        except ValueError:
            return []
        if not words:
            continue
        if words[0] == 'cd' and len(words) == 2:
            cwd = posixpath.normpath(posixpath.join(cwd, words[1]))
            continue
        if words[0] not in {'pdm', '/opt/tools/pdm/bin/pdm'} or len(words) < 2:
            return []
        if words[1:] == ['list']:
            continue
        if words[1] != 'install':
            return []
        args = iter(words[2:])
        for arg in args:
            if arg in {'-G', '--group', '--without'}:
                if next(args, None) is None:
                    return []
            elif not (arg in {'-d', '--dev', '--prod', '--no-self', '--no-editable', '-v', '-vv',
                              '--check', '--frozen-lockfile'} or arg.startswith(('-G', '--group=', '--without='))):
                return []
        path = posixpath.normpath(posixpath.join(cwd, 'pdm.lock'))
        if path.startswith('/') or '..' in PurePosixPath(path).parts or '.git' in PurePosixPath(path).parts:
            return []
        paths.add(path)
    return sorted(paths)


POETRY_SHIM_DIRECTORY = '/opt/env-agent-preflight/shims'
POETRY_SHIM_EXPORT = 'export PATH="' + POETRY_SHIM_DIRECTORY + ':$PATH"'
POETRY_INVOCATION_PREFIX = '# REA_POETRY_INVOCATION_V1\n' + POETRY_SHIM_EXPORT + '\n'


def poetry_lock_rebuild(command, *, lock_removed=False):
    """A whole literal lock command, or one exact removal followed by its producer."""
    if not isinstance(command, str) or len(command) > 4096:
        return None
    source = command.strip().replace('\\\n', '')
    parts = re.split(r'[ \t]*&&\s*|\n+', source)
    if len(parts) not in (1, 2) or any(not re.fullmatch(r"""[\w./='" \t,-]+""", part) for part in parts):
        return None
    try:
        commands = [shlex.split(part) for part in parts]
    except ValueError:
        return None
    if len(commands) == 2:
        rm = commands[0]
        if (lock_removed or len(rm) < 2 or rm[0] != 'rm' or rm[-1] not in {'poetry.lock', './poetry.lock'}
                or any(flag not in {'-f', '-r', '-rf', '-fr', '--force', '--recursive', '--'} for flag in rm[1:-1])
                or '--' in rm[1:-2]):
            return None
        lock_removed = True
    args = commands[-1]
    if (lock_removed and len(args) == 2 and args[0] in {'make', 'gmake'}
            and re.fullmatch(r'[A-Za-z0-9_][A-Za-z0-9_.-]*', args[1])):
        return {'operation': 'make', 'target': args[1]}
    if len(args) < 2 or args[0] not in {'poetry', '/opt/tools/poetry/bin/poetry'}:
        return None
    verb = args[1]
    flags = {'--no-interaction', '-n', '--no-ansi', '-q', '--quiet', '-v', '-vv', '-vvv'}
    if verb == 'lock':
        flags.update({'--regenerate', '--no-update'})
    elif lock_removed and verb == 'install':
        flags.update({'--no-root', '--with', '--without', '--only', '--extras', '-E', '--all-extras', '--all-groups'})
    else:
        return None
    options = iter(args[2:])
    for arg in options:
        option, equals, value = arg.partition('=')
        if option not in flags:
            return None
        if option in {'--with', '--without', '--only', '--extras', '-E'}:
            if not re.fullmatch(r'[A-Za-z0-9_][A-Za-z0-9_,.-]*', value if equals else next(options, '')):
                return None
        elif equals:
            return None
    return {'operation': verb}


def _ci_lockfile_paths(manifest, contract, step):
    value = contract['steps'][step]
    source = value.get('source') or {}
    paths = value.get('lockfiles', [])
    if (not isinstance(paths, list) or any(not isinstance(p, str) for p in paths)
            or len(paths) != len(set(paths)) or len(paths) > 16):
        raise ValueError('Invalid CI lockfile declarations')
    if value.get('artifact_scope') == 'uv_lockfile':
        env = {**contract.get('env', {}), **value.get('env', {})}
        lock = ci_uv_sync_lockfile(value.get('command'), value.get('cwd', '.'), env)
        if (not lock or paths != [lock] or contract.get('binding_version', 1) < 6
                or value.get('checkouts') or value.get('pre_commit_hooks')):
            raise ValueError('Invalid CI uv sync lockfile binding')
        lock_name = 'uv.lock'
    elif value.get('artifact_scope') == 'poetry_lockfile':
        work = PurePosixPath(value.get('cwd', '.'))
        proof = value.get('lock_producer') or {}
        invocation = poetry_lock_rebuild(proof.get('command'))
        if (contract.get('binding_version', 1) < 8 or not invocation
                or value.get('command') not in {proof['command'], POETRY_INVOCATION_PREFIX + proof['command']}
                or paths != [str(work / 'poetry.lock')] or value.get('checkouts') or value.get('pre_commit_hooks')):
            raise ValueError('Invalid CI Poetry lockfile binding')
        if invocation['operation'] == 'make':
            makefile = next((str(work / name) for name in ('GNUmakefile', 'makefile', 'Makefile')
                             if str(work / name) in manifest['files']), None)
            if (not makefile or proof.get('makefile') != makefile or proof.get('target') != invocation['target']
                    or not proof.get('sha256') or proof['sha256'] != manifest['files'][makefile].get('sha256')):
                raise ValueError('CI lockfile lacks its protected Make recipe')
        lock_name = 'poetry.lock'
    else:
        lock_name = 'pdm.lock'
    for path in paths:
        if (not isinstance(path, str) or str(PurePosixPath(path)) != path or path.startswith('/')
                or '..' in PurePosixPath(path).parts or '.git' in PurePosixPath(path).parts
                or PurePosixPath(path).name != lock_name
                or not source.get('sha256')
                or manifest['files'].get(source.get('file'), {}).get('sha256') != source['sha256']
                or not manifest['files'].get(path, {}).get('sha256')
                or not manifest['files'].get(str(PurePosixPath(path).with_name('pyproject.toml')), {}).get('sha256')):
            raise ValueError('CI lockfile lacks protected project and producer bindings')
    return set(paths)


def _ci_lockfile_manifest(manifest, contract, ledger):
    result = copy.deepcopy(manifest)
    updates = ledger.get('lock_updates', [])
    if not isinstance(updates, list) or len(updates) > 256:
        raise ValueError('Invalid CI lockfile update ledger')
    seen, previous_step = set(), -1
    for update in updates:
        if not isinstance(update, dict) or set(update) != {'step', 'path', 'before', 'after'}:
            raise ValueError('Invalid CI lockfile update receipt')
        step, path, before, after = (update[k] for k in ('step', 'path', 'before', 'after'))
        if (type(step) is not int or not previous_step <= step < ledger['completed_steps']
                or step < 0 or not isinstance(path, str) or (step, path) in seen
                or path not in _ci_lockfile_paths(manifest, contract, step)
                or before != result['files'].get(path) or not isinstance(after, dict)
                or set(after) != {'sha256', 'mode'} or after['mode'] != before.get('mode')
                or not re.fullmatch(r'[a-f0-9]{64}', str(after.get('sha256')))):
            raise ValueError('CI lockfile receipt breaks original identity or execution order')
        result['files'][path] = copy.deepcopy(after)
        result.setdefault('ci_generated_lockfiles', {})[path] = copy.deepcopy(update)
        seen.add((step, path))
        previous_step = step
    return result


def repository_data_producer(step, manifest):
    """Bind a literal, argument-free repository script, never model prose.

    Source identity is checked again by the post-step tree audit. Shell control
    operators, inline programs, env wrappers and external scripts confer no
    authority. This binding only permits new data, not source generation.
    """
    command = step.get('command', '')
    if not isinstance(command, str) or re.search(r'[$`|;&<>\\\n\r]', command):
        return None
    try:
        words = shlex.split(command)
    except ValueError:
        return None
    if len(words) == 2 and (PurePosixPath(words[0]).name in {'bash', 'sh'} or
                          re.fullmatch(r'python(?:\d+(?:\.\d+)*)?', PurePosixPath(words[0]).name)):
        filename = words[1]
    elif len(words) == 1 and words[0].startswith(('./', '/workspace/')):
        filename = words[0]
    else:
        return None
    if filename.startswith('/workspace/'):
        filename = filename[len('/workspace/'):]
    elif filename.startswith('/'):
        return None
    else:
        filename = posixpath.join(step.get('cwd', '.'), filename)
    filename = posixpath.normpath(filename)
    if (filename.startswith('/') or '..' in PurePosixPath(filename).parts
            or '.git' in PurePosixPath(filename).parts or PurePosixPath(filename).suffix not in {'.sh', '.py'}):
        return None
    original = manifest.get('files', {}).get(filename, {})
    if set(original) != {'sha256', 'mode'}:
        return None
    if len(words) == 1 and not original['mode'] & 0o111:
        return None
    return {'file': filename, 'sha256': original['sha256']}


def _repository_data_path(path):
    """Data permission never authorizes code or loader/build configuration."""
    suffix = PurePosixPath(path).suffix.lower()
    return (suffix not in {'.py', '.pyi', '.pyc', '.pyo', '.pyx', '.pxd', '.pth', '.so', '.pyd',
        '.dylib', '.dll', '.exe', '.com', '.bat', '.cmd', '.ps1', '.sh', '.bash', '.zsh', '.fish',
        '.js', '.mjs', '.cjs', '.ts', '.rs', '.c', '.cc', '.cpp', '.h', '.hpp', '.f', '.f90',
        '.f95', '.for', '.go', '.java', '.class', '.wasm', '.rb', '.pl', '.lua', '.r', '.jl', '.php',
        '.toml', '.cfg', '.ini',
        '.lock', '.yaml', '.yml'} and not re.search(r'\.so(?:\.\d+)+$', path)
        and PurePosixPath(path).name not in {'Makefile', 'GNUmakefile', 'makefile', 'Pipfile',
            'CMakeLists.txt', 'Dockerfile', 'package.json', 'composer.json', 'tsconfig.json',
            '.coveragerc', '.gitattributes', '.gitmodules', '.gitignore'}
        and not any(part.startswith('.') for part in PurePosixPath(path).parts))


def _verify_pre_commit_launcher(path, script, state, producer):
    """Check the complete native launcher without running or sourcing it."""
    spec = producer.get('pre_commit_hooks', {}).get(path)
    if (not spec or not producer.get('source') or not isinstance(script, str) or len(script) > 4096
            or PurePosixPath(path).parent.parts[-2:] != ('.git', 'hooks')
            or not isinstance(state, dict) or type(state.get('mode')) is not int or not state['mode'] & 0o111
            or hashlib.sha256(script.encode()).hexdigest() != state.get('sha256')):
        raise ValueError('Invalid pre-commit launcher receipt: ' + path)
    before, start, tail = script.partition('# start templated\n')
    values, end, after = tail.partition('# end templated\n')
    template = before + start + "INSTALL_PYTHON=''\nARGS=(hook-impl)\n" + end + after
    # SHA-256 of pre_commit/resources/hook-tmpl in the upstream distribution.
    # Every executable byte outside the two installer substitutions is fixed.
    if (hashlib.sha256(template.encode()).hexdigest() != '389c9b36026f658325bc96d4664cf37460e5c415d53059a221bd036023f76ff5'
            or not any(values == 'INSTALL_PYTHON=' + shlex.quote(python) + '\nARGS=('
                       + ' '.join(shlex.quote(arg) for arg in spec['argv']) + ')\n'
                       for python in spec['interpreters'])):
        raise ValueError('Generated pre-commit launcher differs from its template or declared invocation: ' + path)


def ci_artifact_manifest(manifest, contract, ledger):
    """Overlay an attested prefix; only bound installer locks may replace originals."""
    if (not isinstance(ledger, dict) or ledger.get('schema_version') != 1
            or contract.get('schema_version') != 1
            or contract.get('source_manifest_sha256') != _ci_digest(manifest)
            or ledger.get('contract_sha256') != _ci_digest(contract)
            or type(ledger.get('completed_steps')) is not int
            or not 0 <= ledger['completed_steps'] <= len(contract['steps'])
            or not isinstance(ledger.get('files'), dict)
            or not isinstance(ledger.get('directories'), dict)
            or not isinstance(ledger.get('receipts'), list)
            or len(ledger['receipts']) != ledger['completed_steps']):
        raise ValueError('Invalid CI generated-file ledger binding')
    files = ledger['files']
    seen = set()
    scripts = ledger.get('pre_commit_scripts', {})
    if not isinstance(scripts, dict):
        raise ValueError('Invalid pre-commit launcher ledger')
    verified_hooks = set()
    for index, receipt in enumerate(ledger['receipts']):
        paths = receipt.get('paths')
        if (receipt.get('step') != index or not isinstance(paths, list)
                or any(not isinstance(p, str) for p in paths)
                or len(set(paths)) != len(paths) or seen.intersection(paths)
                or paths and not contract['steps'][index].get('source')):
            raise ValueError('Invalid CI generated-file step receipt')
        producer = contract['steps'][index]
        if producer.get('artifact_scope') in {'uv_lockfile', 'poetry_lockfile'} and paths:
            raise ValueError('CI lockfile producer produced undeclared source files')
        if producer.get('artifact_scope') == 'pre_commit_hooks' and (
                producer.get('checkouts') or producer.get('lockfiles')
                or not set(paths).issubset(producer.get('pre_commit_hooks', {}))):
            raise ValueError('Documented hook installer produced an undeclared artifact')
        for path in paths:
            if path in producer.get('pre_commit_hooks', {}):
                _verify_pre_commit_launcher(path, scripts.get(path), files.get(path), producer)
                verified_hooks.add(path)
        if producer.get('artifact_scope') == 'repository_data':
            source = repository_data_producer(producer, manifest)
            if (not source or producer.get('source') != source or producer.get('checkouts')
                    or producer.get('lockfiles') or any(not _repository_data_path(p) for p in paths)):
                raise ValueError('Invalid repository data producer or output')
        seen.update(paths)
    if verified_hooks != set(scripts):
        raise ValueError('Unbound pre-commit launcher receipt')
    bindings = _ci_checkout_bindings(manifest, contract)
    checkouts = ledger.get('checkouts', {})
    if not isinstance(checkouts, dict):
        raise ValueError('Invalid CI checkout receipts')
    for root, receipt in checkouts.items():
        binding = bindings.get(root)
        if (not binding or not isinstance(receipt, dict)
                or set(receipt) != {*binding, 'commit', 'bytes'}
                or any(receipt.get(k) != v for k, v in binding.items())
                or binding['step'] >= ledger['completed_steps']
                or not re.fullmatch(r'[0-9a-f]{40}|[0-9a-f]{64}', str(receipt.get('commit')))
                or type(receipt.get('bytes')) is not int or not 0 <= receipt['bytes'] <= 512 * 1024 * 1024
                or root not in ledger['directories']
                or not all(root + '/.git/' + name in files for name in ('HEAD', 'config'))
                or not any(p.startswith(root + '/') for p in ledger['receipts'][binding['step']]['paths'])):
            raise ValueError('Invalid CI checkout receipt binding')
    checkout_paths = {p for root, binding in checkouts.items()
                      for p in ledger['receipts'][binding['step']]['paths'] if p.startswith(root + '/')}
    checkout_file = lambda path: path in checkout_paths
    if (seen != set(files) or sum(not checkout_file(p) for p in files) > 4000
            or any(sum(p.startswith(root + '/') for p in files) > 100000 for root in checkouts)):
        raise ValueError('Incomplete CI generated-file receipts')
    result = _ci_lockfile_manifest(manifest, contract, ledger)
    if contract.get('native_preparation'):
        result['native_preparation'] = copy.deepcopy(contract['native_preparation'])
    if contract.get('coverage_output'):
        result['coverage_output'] = copy.deepcopy(contract['coverage_output'])
    if contract.get('terminal_static_checks'):
        result['terminal_static_checks'] = copy.deepcopy(contract['terminal_static_checks'])
    if contract.get('script_workflow'):
        result['script_workflow'] = copy.deepcopy(contract['script_workflow'])
    for path, state in files.items():
        link = isinstance(state, dict) and set(state) == {'link'} and checkout_file(path)
        if link:
            owner = next(root for root in checkouts if path.startswith(root + '/'))
            target = state['link']
            if (not isinstance(target, str) or target.startswith('/') or '\0' in target
                    or '.git' in PurePosixPath(path).parts
                    or not posixpath.normpath(posixpath.join(posixpath.dirname(path), target)).startswith(owner + '/')):
                raise ValueError('CI checkout link escapes its private tree')
        if (not path or str(PurePosixPath(path)) != path or PurePosixPath(path).is_absolute()
                or '..' in PurePosixPath(path).parts
                or '.git' in PurePosixPath(path).parts and not checkout_file(path) and path not in verified_hooks
                or path in manifest['files'] or path in manifest.get('directories', {})
                or not isinstance(state, dict) or not link and (set(state) != {'sha256', 'mode'}
                or not re.fullmatch(r'[a-f0-9]{64}', str(state.get('sha256')))
                or type(state.get('mode')) is not int or not 0 <= state['mode'] <= 0o777)):
            raise ValueError('CI generated file overlaps protected source or has invalid identity')
        result['files'][path] = state
        # This overlay is constructed only after validating the independent
        # CI ledger. Controller-side source scans cannot read these generated
        # files from the immutable host checkout; retain their attested origin
        # separately from original source, without weakening runtime hashes.
        result.setdefault('ci_generated_sources', {})[path] = copy.deepcopy(state)
    parents = {p.as_posix() for f in files for p in PurePosixPath(f).parents}
    for path, mode in ledger['directories'].items():
        if (not isinstance(path, str) or path in manifest.get('directories', {})
                or path in manifest['files'] or path == '.' or PurePosixPath(path).is_absolute()
                or '..' in PurePosixPath(path).parts or '.git' in PurePosixPath(path).parts
                    and not any(path.startswith(root + '/') for root in checkouts)
                or str(PurePosixPath(path)) != path
                or type(mode) is not int or not 0 <= mode <= 0o777
                or path not in parents and not any(path == root or path.startswith(root + '/') for root in checkouts)):
            raise ValueError('Invalid CI generated directory')
        result.setdefault('directories', {})[path] = mode
    if checkouts:
        result.setdefault('ci_checkouts', {}).update(copy.deepcopy(checkouts))
    return result


def native_preparation_contract(manifest):
    """Only a controller-bound native CI entry may produce pre-discovery files."""
    entry = manifest.get('native_preparation')
    if not isinstance(entry, dict) or set(entry) != {'command', 'cwd', 'source'}:
        raise ValueError('Native preparation has no source-bound entry')
    source = entry.get('source', {})
    if (not isinstance(source, dict) or not source.get('sha256')
            or manifest.get('files', {}).get(source.get('file'), {}).get('sha256') != source['sha256']
            or not (parse_test_invocation(entry['command']) or {}).get('orchestrated')):
        raise ValueError('Native preparation entry differs from immutable CI source')
    return {'schema_version': 1, 'phase': 'before_test_discovery',
            'source_manifest_sha256': _ci_digest(manifest), 'steps': [entry]}


def verified_tox_configurations(manifest, result):
    """Require session ownership and a terminal restoration for every view.

    This is also checked by the host using the saved report. An empty sibling
    session's generated-file ledger cannot authorize a missing restoration.
    No temporary identity is ever returned as part of the final manifest.
    """
    identities = []
    sessions = result.get('native_sessions', [result])
    receipts = result.get('test_sources', {}).get('generated_sources', [])
    if (not isinstance(receipts, list) or len(receipts) > 128
            or any(not isinstance(r, dict) for r in receipts)
            or not isinstance(sessions, list) or len(sessions) > 128
            or any(not isinstance(s, dict) for s in sessions)):
        raise ValueError('Invalid temporary configuration session observations')
    for receipt in receipts:
        configurations = receipt.get('temporary_configurations', [])
        _tox_configuration_manifest(manifest, configurations)
        if not configurations:
            continue
        native_preparation_contract(manifest)
        if (receipt.get('native_preparation') is None
                or receipt.get('phase') != 'before_test_discovery'
                or receipt.get('verified_after_discovery') is not True
                or receipt.get('verified_after_session') is not True
                or not any(s.get('report_complete') is True
                    and s.get('python_executable') == receipt.get('python')
                    and s.get('python_prefix') == receipt.get('prefix')
                    and s.get('selection_sha256') == receipt.get('selection_sha256') for s in sessions)):
            raise ValueError('Temporary configuration lacks a completed owning test session')
        root = receipt.get('source_root')
        if not isinstance(root, str) or not Path(root).is_absolute() or '..' in Path(root).parts:
            raise ValueError('Temporary configuration source root is invalid')
        for item in configurations:
            if item['manifest_sha256'] != _ci_digest(manifest) or item['prefix'] != receipt.get('prefix'):
                raise ValueError('Temporary configuration manifest or interpreter ownership differs')
            matches = [r for r in result.get('native_cleanup', [])
                       if r.get('receipt') == item['receipt']
                       and r.get('source') == str(Path(root) / item['source'])
                       and r.get('backup') == str(Path(root) / item['backup'])]
            if (len(matches) != 1 or matches[0].get('status') not in {'restored', 'already_original'}
                    or matches[0].get('expected') != item['original']
                    or matches[0].get('environment') != item['environment']
                    or matches[0].get('python_prefix') != item['prefix']
                    or matches[0].get('manifest_sha256') != item['manifest_sha256']):
                raise ValueError('Temporary configuration has no verified native restoration: ' + item['source'])
            identities.append({'python': receipt['python'], 'prefix': receipt['prefix'],
                'selection_sha256': receipt['selection_sha256'],
                **{k: v for k, v in item.items() if k != 'receipt'}})
    return sorted(identities, key=_json_text)


class NativePreparationIncomplete(ValueError):
    """Valid preparation receipts cannot certify an interrupted test lifecycle."""


class NativePreparationLifecycleUnverified(ValueError):
    """Valid preparation was observed, but its post-test identity was not verified."""


def native_preparation_manifest(manifest, result):
    """Recheck identical session-owned preparation receipts before accepting outputs."""
    verified_tox_configurations(manifest, result)
    receipts = result.get('test_sources', {}).get('generated_sources', [])
    ledgers = [r.get('native_preparation') for r in receipts if isinstance(r, dict)]
    if not any(ledger is not None for ledger in ledgers):
        return manifest
    if (not receipts or len(receipts) > 128
            or len(ledgers) != len(receipts) or any(not isinstance(ledger, dict) for ledger in ledgers)
            or any(r.get('phase') != 'before_test_discovery'
                   or any(r.get(key) is not None and type(r[key]) is not bool
                          for key in ('verified_after_discovery', 'verified_after_session')) for r in receipts)
            or any(ledger != ledgers[0] for ledger in ledgers)):
        raise ValueError('Native preparation differs across sessions or has invalid observations')
    contract = native_preparation_contract(manifest)
    if ledgers[0].get('completed_steps') != 1:
        raise ValueError('Native preparation receipt is incomplete')
    observed = ci_artifact_manifest(manifest, contract, ledgers[0])
    if result.get('report_complete') is not True:
        missing = result.get('ci_stages', {}).get('missing', [])
        detail = '. Unobserved CI stages: ' + ', '.join(missing) if missing else ''
        raise NativePreparationIncomplete('Native preparation lacks a complete aggregate observation' + detail)
    if any(r.get('verified_after_discovery') is not True or r.get('verified_after_session') is not True
           for r in receipts):
        error = (NativePreparationLifecycleUnverified
                 if all(r.get('verified_after_discovery') is True
                        and type(r.get('verified_after_session')) is bool for r in receipts)
                 else ValueError)
        raise error('Completed native preparation report lacks verified lifecycle observations')
    return observed


def native_post_integrity(root, manifest, result, manifest_sha256, *, static_checkpoint=None):
    """Keep tree mutations separate from incomplete or invalid lifecycle evidence.

    A completed owner can prove restoration even when a sibling times out.
    Generated files still require the complete preparation ledger: partial
    observations never authorize an overlay or turn an incomplete suite green.
    """
    baseline = verify_tree(root, manifest, require_generated_copies=True)
    try:
        configurations = verified_tox_configurations(manifest, result)
        observed = native_preparation_manifest(manifest, result)
    except ValueError as exc:
        incomplete = isinstance(exc, NativePreparationIncomplete)
        return {**baseline, 'ok': False, 'manifest_sha256': manifest_sha256,
                'source_tree_ok': baseline.get('ok') is True,
                'native_observation_complete': False,
                'native_observation_failure': ('incomplete' if incomplete else
                    'lifecycle_unverified' if isinstance(exc, NativePreparationLifecycleUnverified) else 'invalid'),
                'failure_kind': ('source_mutation' if baseline.get('changed') else
                                 'source_check_error' if baseline.get('error') else
                                 'observation_incomplete' if incomplete else 'observation_invalid'),
                'error': str(exc),
                **({'source_check_error': baseline['error']} if baseline.get('error') else {}),
                **({'verified_temporary_configurations': configurations} if incomplete else {})}
    checked = verify_tree(root, observed, require_generated_copies=True)
    if static_checkpoint and not checked.get('error') and checked.get('added'):
        receipts = _static_stub_receipts(root, manifest, result, checked['added'], static_checkpoint)
        if receipts:
            # Keep the raw diff. Recheck every original and pin the exact bytes/mode
            # of each output for the effective integrity verdict used by all layers.
            effective = {**observed, 'files': {**observed['files'],
                         **{path: receipt['state'] for path, receipt in receipts.items()}}}
            checked = {**verify_tree(root, effective, require_generated_copies=True),
                       'static_analysis_artifacts': {'commands': manifest['terminal_static_checks']['commands'],
                           'raw_changed': checked['changed'], 'raw_added': checked['added'], 'files': receipts}}
    save = coverage_save_receipt(result, manifest.get('coverage_output'))
    verified_coverage = False
    if save and not checked.get('error') and checked['changed'] == [save['path']] and checked['added'] == []:
        try:
            verified_coverage = _coverage_database(root, save['path']) == save['after']
        except (ValueError, OSError):
            pass
    return {**checked, 'manifest_sha256': manifest_sha256,
            **({'verified_coverage_output': save['path']} if verified_coverage else {}),
            'source_tree_ok': checked.get('ok') is True,
            'protected_sources_ok': (not checked.get('error')
                and set(checked.get('changed', [])) == set(checked.get('added', []))
                and not any('.git' in Path(name).parts for name in checked.get('added', []))),
            'native_observation_complete': result.get('report_complete') is True,
            'verified_temporary_configurations': configurations}


def audit_ci_artifacts(root, manifest, contract, previous, step, *, command_succeeded=True,
                       temporary_configurations=None):
    """Attribute new files and declared installer locks to an exact CI step.

    Source and earlier outputs retain their hash/type/mode checks. An original
    lock may change only at its declared installer step, with a chained receipt.
    Partial generation never publishes a ledger; it only authorizes discard.
    The caller owns and retains the ledger outside project control.
    """
    if previous is None:
        previous = {'schema_version': 1, 'contract_sha256': _ci_digest(contract),
                    'completed_steps': 0, 'files': {}, 'directories': {}, 'receipts': []}
    configurations = [] if temporary_configurations is None else temporary_configurations
    _verify_tox_configurations(root, manifest, configurations)
    expected = _tox_configuration_manifest(ci_artifact_manifest(manifest, contract, previous), configurations)
    if type(step) is not int or step != previous['completed_steps'] or step >= len(contract['steps']):
        raise ValueError('CI generated-file audit is out of execution order')
    result = verify_tree(root, expected)
    additions = result.get('added', [])
    producer = contract['steps'][step]
    if producer.get('artifact_scope') == 'poetry_lockfile':
        # The immutable Make recipe must still be the file Make selects at this
        # checkpoint. A previously generated, higher-priority file cannot own it.
        paths = _ci_lockfile_paths(manifest, contract, step)
        lock, = paths
        makefile = producer['lock_producer'].get('makefile')
        try:
            with SourceTree(root) as tree:
                if makefile:
                    directory = PurePosixPath(lock).parent
                    with tree.directory(str(directory)) as fd:
                        names = set(os.listdir(fd))
                    selected = next((str(directory / name) for name in ('GNUmakefile', 'makefile', 'Makefile')
                                     if name in names), None)
                    if selected != makefile:
                        raise ValueError('CI lock producer Makefile differs from ' + makefile)
                if command_succeeded:
                    info = tree.stat(lock)
                    if (not stat.S_ISREG(info.st_mode) or info.st_nlink != 1
                            or not 0 < info.st_size <= 16 * 1024 * 1024):
                        raise ValueError('Invalid CI lockfile output: ' + lock)
        except (OSError, ValueError) as exc:
            return {**result, 'ok': False, 'error': str(exc),
                    'changed': sorted(set(result.get('changed', [])) | {lock})}
    if contract['steps'][step].get('artifact_scope') == 'repository_data' and not result.get('error'):
        # Ordinary non-executable data is allowed by the generic tree check.
        # Bind it too at a data producer, so permissions cannot decide whether
        # an output receives provenance and subsequent mutation protection.
        extra = []
        try:
            with SourceTree(root) as tree:
                ignored = {'__pycache__', '.pytest_cache', '.mypy_cache', '.ruff_cache', '.git',
                           '.venv', 'venv', '.tox', '.nox', '.pixi', 'build', 'dist', '.eggs', 'node_modules'}
                ignored_paths = set(expected.get('generated_directories', [])) | {
                    item['path'] for item in result.get('generated_environments', [])}
                def walk_error(path, exc):
                    raise OSError('Cannot inspect repository data output: ' + path) from exc
                for directory, dirs, files in tree.walk(onerror=walk_error):
                    dirs[:] = [d for d in dirs if d not in ignored and not d.endswith(('.egg-info', '.dist-info'))
                               and posixpath.normpath(posixpath.join(directory, d)) not in
                               ignored_paths]
                    for name in files:
                        path = posixpath.normpath(posixpath.join(directory, name))
                        if path not in expected['files'] and path not in additions:
                            extra.append(path)
                            if len(extra) + len(additions) > 4000:
                                raise ValueError('Repository data output count exceeds observation limit')
            additions = sorted(set(additions) | set(extra))
            changed = sorted(set(result.get('changed', [])) | set(extra))
            result = {**result, 'ok': not changed, 'added': additions, 'changed': changed}
        except (OSError, ValueError) as exc:
            return {**result, 'ok': False, 'error': str(exc)}
    missing_locks = []
    lock_updates = []
    changed_locks = set(result.get('changed', [])) - set(additions)
    if not result.get('error') and changed_locks and changed_locks <= _ci_lockfile_paths(manifest, contract, step):
        try:
            with SourceTree(root) as tree:
                for path in sorted(changed_locks):
                    try:
                        info = tree.stat(path)
                    except FileNotFoundError:
                        if command_succeeded or producer.get('artifact_scope') != 'poetry_lockfile':
                            raise
                        missing_locks.append(path)
                        continue
                    before = expected['files'][path]
                    if (not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or info.st_size > 16 * 1024 * 1024
                            or stat.S_IMODE(info.st_mode) != before.get('mode')):
                        raise ValueError('Unsafe CI lockfile output: ' + path)
                    lock_updates.append({'step': step, 'path': path, 'before': before, 'after': tree.digest(path)})
        except (OSError, ValueError):
            lock_updates = []
    if (missing_locks and not additions and set(missing_locks) == changed_locks and not result.get('error')):
        # A failed resolver can leave its original lock absent. Only the immutable
        # preceding checkpoint may be restored. Never publish this partial state.
        return {**result, 'ci_generated_files': {'status': 'discard_required', 'step': step, 'added': [],
                'updated_locks': missing_locks, 'source': producer['source']}}
    if result.get('error') or set(result.get('changed', [])) != set(additions) | {u['path'] for u in lock_updates}:
        return {**result, 'ci_generated_files': {'status': 'rejected', 'step': step}}
    allowed = bool(producer.get('source')) and producer.get('artifact_scope') not in {'uv_lockfile', 'poetry_lockfile'}
    if additions and not allowed:
        return {**result, 'ci_generated_files': {'status': 'rejected', 'step': step}}
    ledger = copy.deepcopy(previous)
    if lock_updates:
        ledger.setdefault('lock_updates', []).extend(lock_updates)
    try:
        bindings = _ci_checkout_bindings(manifest, contract)
        checkout_paths = set()
        with SourceTree(root) as tree:
            for path, binding in bindings.items():
                if binding['step'] > step:
                    try:
                        tree.stat(path)
                    except FileNotFoundError:
                        continue
                    raise ValueError('CI checkout destination exists before its declared producer: ' + path)
                if binding['step'] != step:
                    continue
                if not command_succeeded:
                    raise ValueError('Failed clone cannot establish a complete CI checkout')
                files, directories, receipt = _ci_checkout_snapshot(tree, binding)
                if (set(files) & set(expected['files']) or set(directories) & set(expected.get('directories', {}))
                        or any(p.startswith(path + '/') and p not in files for p in additions)):
                    raise ValueError('CI checkout is not a wholly new, completely observed tree')
                ledger['files'].update(files)
                ledger['directories'].update(directories)
                ledger.setdefault('checkouts', {})[path] = receipt
                checkout_paths.update(files)
        ordinary = set(additions) - checkout_paths
        previous_checkout_paths = {p for path, binding in previous.get('checkouts', {}).items()
            for p in previous['receipts'][binding['step']]['paths'] if p.startswith(path + '/')}
        if len(set(previous['files']) - previous_checkout_paths) + len(ordinary) > 4000:
            raise ValueError('CI generated-file count exceeds observation limit')
        total_bytes = 0
        with SourceTree(root) as tree:
            for path in sorted(ordinary):
                info = tree.stat(path)
                total_bytes += info.st_size
                declared_hook = path in contract['steps'][step].get('pre_commit_hooks', {})
                if ('.git' in PurePosixPath(path).parts and not declared_hook or not stat.S_ISREG(info.st_mode)
                        or info.st_nlink != 1 or stat.S_IMODE(info.st_mode) & 0o7000
                        or total_bytes > 64 * 1024 * 1024):
                    raise ValueError('CI generated file is linked, special, privileged or exceeds observation limit: ' + path)
                if contract['steps'][step].get('artifact_scope') == 'repository_data':
                    with tree.open_file(path) as stream:
                        head = stream.read(512)
                    if (not _repository_data_path(path) or head.lstrip().startswith(b'#!')
                            or head.startswith((b'\x7fELF', b'MZ', b'\xfe\xed\xfa\xce', b'\xce\xfa\xed\xfe',
                                                b'\xfe\xed\xfa\xcf', b'\xcf\xfa\xed\xfe', b'\xca\xfe\xba\xbe'))):
                        raise ValueError('Repository data preparation produced code or configuration: ' + path)
                ledger['files'][path] = tree.digest(path)
                if declared_hook:
                    # The immutable audit also validates these bytes when the
                    # ledger is read from a checkpoint or independent build.
                    ledger.setdefault('pre_commit_scripts', {})[path] = tree.read_bytes(path, 4096).decode()
                for parent in PurePosixPath(path).parents:
                    name = parent.as_posix()
                    if name == '.' or name in expected.get('directories', {}):
                        continue
                    info = tree.stat(name)
                    if not stat.S_ISDIR(info.st_mode) or stat.S_IMODE(info.st_mode) & 0o7000:
                        raise ValueError('Unsafe CI generated directory: ' + name)
                    ledger['directories'][name] = stat.S_IMODE(info.st_mode)
            # The runner workspace may not have existed in the original tree.
            for path in checkout_paths:
                for parent in PurePosixPath(path).parents:
                    name = parent.as_posix()
                    if name == '.' or name in expected.get('directories', {}) or name in ledger['directories']:
                        continue
                    info = tree.stat(name)
                    if not stat.S_ISDIR(info.st_mode) or info.st_mode & 0o7000:
                        raise ValueError('Unsafe CI checkout parent: ' + name)
                    ledger['directories'][name] = stat.S_IMODE(info.st_mode)
        ledger['completed_steps'] += 1
        ledger['receipts'].append({'step': step, 'paths': sorted(set(additions) | checkout_paths)})
        _verify_tox_configurations(root, manifest, configurations)
        checked = verify_tree(root, _tox_configuration_manifest(ci_artifact_manifest(manifest, contract, ledger),
                                                               configurations))
        if not checked['ok']:
            return checked
    except (OSError, ValueError) as exc:
        return {**result, 'ok': False, 'error': str(exc)}
    if not command_succeeded and (additions or lock_updates or producer.get('artifact_scope') == 'poetry_lockfile'):
        # The temporary overlay above proves that originals and prior generated
        # files are unchanged and every addition satisfies the normal CI rules.
        # Do not export it: neither this failed step nor its files were accepted.
        return {**result, 'ci_generated_files': {'status': 'discard_required', 'step': step,
                'added': sorted(additions), 'updated_locks': sorted(u['path'] for u in lock_updates),
                'source': contract['steps'][step]['source']}, 'lock_updates': lock_updates}
    return {**checked, 'ci_generated_files': {'status': 'recorded', 'step': step,
            'added': sorted(additions), 'updated_locks': sorted(u['path'] for u in lock_updates),
            'source': contract['steps'][step].get('source')}, 'ledger': ledger}


def verify_tree(root: Path, manifest: dict, *, allow_generated: bool = True,
                require_generated_copies: bool = False) -> dict:
    try:
        with SourceTree(root) as tree:
            return _verify_source_tree(tree, Path(os.path.abspath(root)), manifest,
                                       allow_generated=allow_generated,
                                       require_generated_copies=require_generated_copies)
    except OSError as exc:
        return {'kind': 'integrity', 'ok': False, 'checked': 0, 'changed': ['.'],
                'added': [], 'error': 'Unsafe or unavailable source tree: ' + str(exc)}


def _verify_source_tree(tree, root, manifest, *, allow_generated, require_generated_copies):
    if not isinstance(manifest, dict):
        raise ValueError('Source manifest must be an object')
    policy = manifest.get('symlink_policy') if 'schema_version' in manifest else None
    if policy not in (None, SOURCE_SYMLINK_POLICY):
        raise ValueError('Unsupported source symlink policy')
    version = manifest.get('schema_version')
    generated = []
    build_dirs, extensions = [], []
    directories = {}
    git_index = manifest.get('git_index') if version == 3 else None
    git_indices = dict(manifest.get('git_indices', {})) if version == 3 else {}
    checkout_roots = list(manifest.get('ci_checkouts', {})) if version == 3 else []
    index_stat_caches = manifest.get('git_index_stat_caches', {}) if version == 3 else {}
    if git_index is not None:
        git_indices['.'] = git_index
    optional_copies = manifest.get('generated_copies', {}) if version == 3 else {}
    declared_hooks = manifest.get('declared_git_hooks', {}) if version == 3 else {}
    if not isinstance(declared_hooks, dict) or len(declared_hooks) > 64:
        raise ValueError('Invalid declared Git hooks')
    for path, hook in declared_hooks.items():
        if (not isinstance(path, str) or not re.fullmatch(r'\.git/hooks/[A-Za-z0-9][A-Za-z0-9_-]*', path)
                or not isinstance(hook, dict) or set(hook) != {'link', 'target', 'declaration'}
                or any(not isinstance(value, str) for value in hook.values())
                or not re.fullmatch(r'[A-Za-z0-9_./-]+', hook['link']) or hook['link'].startswith('/')
                or posixpath.normpath(posixpath.join('.git/hooks', hook['link'])) != hook['target']
                or hook['target'].startswith('../') or hook['target'] == '..'
                or '.git' in PurePosixPath(hook['target']).parts
                or hook['declaration'] not in {'GNUmakefile', 'makefile', 'Makefile'}
                or path in manifest.get('files', {}) or '.git/hooks' not in manifest.get('directories', {})
                or set(manifest.get('files', {}).get(hook['target'], {})) != {'sha256', 'mode'}
                or set(manifest.get('files', {}).get(hook['declaration'], {})) != {'sha256', 'mode'}):
            raise ValueError('Invalid declared Git hook binding')
        mode = manifest['files'][hook['target']]['mode']
        if type(mode) is not int or not mode & 0o111 or mode & 0o7000:
            raise ValueError('Declared Git hook target is not an ordinary executable')
    if isinstance(version, int):
        if version not in (2, 3) or not isinstance(manifest.get('files'), dict):
            raise ValueError('Unsupported source manifest schema')
        directories = manifest.get('directories', {}) if version == 3 else {}
        if not isinstance(directories, dict):
            raise ValueError('Invalid source directories')
        generated = manifest.get('generated_paths', [])
        if not isinstance(generated, list) or any(not isinstance(p, str) or Path(p).is_absolute() or '..' in Path(p).parts for p in generated):
            raise ValueError('Invalid generated source paths')
        build_dirs, extensions = manifest.get('generated_directories', []), manifest.get('native_extensions', [])
        for paths in (build_dirs, extensions):
            if (not isinstance(paths, list) or any(not isinstance(p, str) or not p or p == '.'
                    or Path(p).is_absolute() or '..' in Path(p).parts or '.git' in Path(p).parts for p in paths)):
                raise ValueError('Invalid native build output paths')
        manifest = dict(manifest['files'])
        if (not isinstance(index_stat_caches, dict) or any(
                not isinstance(path, str) or Path(path).name != 'index' or '.git' not in Path(path).parts
                or path not in manifest or set(manifest[path]) != {'sha256', 'mode'}
                or not isinstance(value, str) or not re.fullmatch(r'[0-9a-f]{64}', value)
                for path, value in index_stat_caches.items())):
            raise ValueError('Invalid Git index stat-cache contract')
        if not isinstance(optional_copies, dict):
            raise ValueError('Invalid generated source copies')
        for relative, expected in optional_copies.items():
            if (not isinstance(relative, str) or Path(relative).is_absolute() or '..' in Path(relative).parts
                    or not isinstance(expected, dict) or set(expected) != {'sha256'}):
                raise ValueError('Invalid generated source copy')
            if relative in manifest:
                raise ValueError('Generated copy overlaps immutable source')
            try:
                tree.stat(relative)
                exists = True
            except FileNotFoundError:
                exists = False
            except OSError:
                exists = True  # Unsafe ancestors must be checked, not ignored.
            if require_generated_copies or exists:
                manifest[relative] = expected
    changed = []
    for relative, mode in directories.items():
        if (not isinstance(relative, str) or Path(relative).is_absolute() or '..' in Path(relative).parts
                or not isinstance(mode, int) or not 0 <= mode <= 0o7777):
            raise ValueError('Invalid source directory entry')
        try:
            info = tree.stat(relative)
            match = stat.S_ISDIR(info.st_mode) and stat.S_IMODE(info.st_mode) == mode
        except OSError:
            match = False
        if not match:
            changed.append(relative + '/')
    for relative, expected in manifest.items():
        if (not isinstance(relative, str) or Path(relative).is_absolute() or
                '..' in Path(relative).parts or not isinstance(expected, dict) or
                set(expected) not in ({'link'}, {'sha256'}, {'sha256', 'mode'})):
            raise ValueError('Invalid source manifest entry')
        try:
            if "link" in expected:
                if not isinstance(expected['link'], str):
                    raise ValueError('Invalid source link target')
                match = stat.S_ISLNK(tree.stat(relative).st_mode) and tree.readlink(relative) == expected['link']
                if match and policy is None:
                    tree.resolve_relative(relative, missing_ok=True)
            else:
                actual = tree.digest(relative)
                match = actual['sha256'] == expected['sha256']
                if not match and allow_generated and relative in index_stat_caches:
                    match = git_index_stat_digest(tree.read_bytes(relative, 64_000_000)) == index_stat_caches[relative]
                if 'mode' in expected:
                    match = match and actual['mode'] == expected['mode']
            if not match:
                changed.append(relative)
        except (OSError, RuntimeError):
            changed.append(relative)
    added = []
    present_hooks = []
    for path in declared_hooks:
        try:
            if stat.S_ISDIR(tree.stat(path).st_mode):
                changed.append(path + '/')
        except FileNotFoundError:
            pass
    environments = []
    original_directories = set(directories)
    for relative in manifest:
        original_directories.update(parent.as_posix() for parent in Path(relative).parents)
    for git_root, git_index in git_indices.items():
        if not isinstance(git_root, str) or Path(git_root).is_absolute() or '..' in Path(git_root).parts:
            raise ValueError('Invalid Git metadata root')
        git_directory = root / git_root
        relative_index = (Path(git_root) / '.git/index').as_posix()
        try:
            actual = hashlib.sha256(tree.read_bytes(relative_index, 64_000_000)).hexdigest()
            mode = stat.S_IMODE(tree.stat(relative_index).st_mode)
            same = actual == git_index['sha256'] and mode == git_index['mode']
            if not same and allow_generated and not any(
                    p.startswith((Path(git_root) / '.git').as_posix() + '/') for p in changed):
                if 'stat_cache_sha256' in git_index:
                    same = bool(git_index['stat_cache_sha256'] and
                                git_index_stat_digest(tree.read_bytes(relative_index, 64_000_000)) == git_index['stat_cache_sha256']
                                and mode == git_index['mode'])
                else:
                    # Old manifests retain their original contract, including
                    # exact-byte protection for their submodule indexes.
                    same = bool(git_index.get('entries_sha256') and git_index_entries(git_directory) == git_index['entries_sha256']
                                and mode == git_index['mode'])
            if not same:
                changed.append(relative_index)
        except (ValueError, OSError, KeyError, TypeError):
            changed.append(relative_index)
    if version in (2, 3):
        artifacts = {'__pycache__', '.pytest_cache', '.mypy_cache', '.ruff_cache', '.git',
                     '.venv', 'venv', '.tox', '.nox', '.pixi', 'build', 'dist', '.eggs', 'node_modules'}
        protected = {'.py', '.pyi', '.pyx', '.pxd', '.so', '.pyd', '.dylib', '.dll', '.rs', '.c', '.cpp', '.h', '.sh', '.toml', '.cfg', '.ini', '.lock', '.yaml', '.yml'}
        for relative_directory, dirs, files in tree.walk(onerror=lambda path, exc: changed.append(path + '/')):
            directory = root / relative_directory
            git_dirs = [root / prefix / '.git' for prefix in git_indices] or [root / '.git']
            git_dirs += [root / prefix / '.git' for prefix in checkout_roots]
            in_git = any(_is_relative_to(Path(directory), git) for git in git_dirs)
            if (allow_generated and not in_git and relative_directory != '.'
                    and relative_directory not in original_directories):
                environment = _generated_virtualenv(Path(directory), source_tree=tree, relative=relative_directory)
                if environment:
                    environments.append({'path': relative_directory, **environment})
                    dirs[:] = []
                    continue
            dirs[:] = [d for d in dirs if (d != '.git' or version == 3) and
                       not (Path(directory) in git_dirs and d == 'logs') and
                       (in_git or (d == '.git' and version == 3) or not allow_generated or
                        d not in artifacts and not d.endswith(('.egg-info', '.dist-info')))]
            if allow_generated and not in_git:
                dirs[:] = [d for d in dirs if (Path(directory) / d).relative_to(root).as_posix() not in build_dirs]
            for name in files:
                path = Path(directory) / name
                relative = path.relative_to(root).as_posix()
                if relative in manifest:
                    continue
                try:
                    info = tree.stat(relative)
                except OSError:
                    added.append(relative)
                    continue
                regular = stat.S_ISREG(info.st_mode)
                link = stat.S_ISLNK(info.st_mode)
                if (allow_generated and relative in declared_hooks and link
                        and tree.readlink(relative) == declared_hooks[relative]['link']):
                    # The target and declaring Makefile still undergo their
                    # original hash/mode checks above. No other Git entry is
                    # exempt, and an existing hook can never be overwritten.
                    present_hooks.append(relative)
                    continue
                if (version == 3 and regular and (any(path == git / 'index' for git in git_dirs)
                                                   or in_git and name.endswith('.lock'))):
                    continue
                if allow_generated and relative in generated and regular:
                    continue
                if (allow_generated and not in_git and regular and any(
                            re.fullmatch(re.escape(stem) + r'(?:\.[A-Za-z0-9_-]+)?\.(?:so|pyd|dylib)', relative)
                            for stem in extensions)):
                    continue
                if (in_git or not allow_generated or link or not regular or path.suffix in protected or
                        re.search(r'\.so(?:\.\d+)+$', name) or
                        info.st_mode & 0o111 or name in {
                            'Makefile', 'Pipfile', '.coveragerc', '.gitattributes', '.gitmodules'}):
                    added.append(relative)
        changed.extend(sorted(added))
    return {"kind": "integrity", "ok": not changed, "checked": len(manifest), "changed": changed,
            'schema_version': version or 1, 'git_metadata_protected': version == 3,
            'symlink_policy': policy or 'legacy-internal-only',
            "added": sorted(added),
            **({'declared_git_hooks': sorted(present_hooks)} if present_hooks else {}),
            **({'generated_environments': environments} if environments else {})}


def _fixture_directory(relative):
    if not isinstance(relative, str):
        return False
    path = PurePosixPath(relative)
    if path.is_absolute() or path.as_posix() != relative or any(p.startswith('.') for p in path.parts):
        return False
    return any(p in {'test', 'tests'} and any(folder in {'data', 'files', 'fixtures', 'testdata'}
               for folder in path.parts[i + 1:-1]) for i, p in enumerate(path.parts[:-1]))


def fixture_text_path(relative):
    return (_fixture_directory(relative) and
            re.search(r'\.(?:inp|out|dat)(?:\.(?:ref|test))?$', relative, re.I) is not None)


def _artifact_file(root, relative, limit=64 * 1024 * 1024, *, archive_input=False):
    """Read only regular, unlinked data files; never follow a directory link."""
    path = root / relative
    if (Path(relative).is_absolute() or '..' in Path(relative).parts
            or any(p.is_symlink() for p in [path, *path.parents])
            or not _is_relative_to(path.resolve(), root)):
        raise ValueError('Artifact path is not an ordinary repository file')
    before = path.stat()
    if (not stat.S_ISREG(before.st_mode) or before.st_nlink != 1
            or before.st_mode & (0o7000 if archive_input else 0o7111) or before.st_size > limit):
        raise ValueError('Artifact is linked, executable, special, or exceeds the size limit')
    with path.open('rb') as stream:
        data = stream.read(limit + 1)
    if len(data) > limit:
        raise ValueError('Artifact exceeds the size limit')
    after = path.stat()
    if (before.st_ino, before.st_size, before.st_mtime_ns, before.st_mode) != (
            after.st_ino, after.st_size, after.st_mtime_ns, after.st_mode):
        raise ValueError('Artifact changed while being inspected')
    return data, {'sha256': hashlib.sha256(data).hexdigest(),
                  'mode': stat.S_IMODE(after.st_mode)}


def _coverage_database(root, path):
    """Validate the bytes we hash, without opening the live database for writing."""
    import sqlite3
    from contextlib import closing, ExitStack
    limit = 64 * 1024 * 1024
    with SourceTree(root) as tree, tree.open_file(path) as stream:
        info = os.fstat(stream.fileno())
        if info.st_nlink != 1 or info.st_mode & 0o7111 or info.st_size > limit:
            raise ValueError('Coverage data is linked, executable, special or too large')
        data = stream.read(limit + 1)
    if len(data) > limit or not data.startswith(b'SQLite format 3\0'):
        raise ValueError('Invalid coverage SQLite database')
    try:
        with ExitStack() as stack:
            if hasattr(sqlite3.Connection, 'deserialize'):
                db = stack.enter_context(closing(sqlite3.connect(':memory:')))
                db.deserialize(data)
            else:
                copy_path = Path(stack.enter_context(tempfile.TemporaryDirectory())) / 'data'
                copy_path.write_bytes(data)
                db = stack.enter_context(closing(sqlite3.connect(copy_path.as_uri() + '?immutable=1', uri=True)))
            db.execute('PRAGMA trusted_schema=OFF')
            columns = {'coverage_schema': ('version',), 'meta': ('key', 'value'), 'file': ('id', 'path'),
                       'context': ('id', 'context'), 'line_bits': ('file_id', 'context_id', 'numbits'),
                       'arc': ('file_id', 'context_id', 'fromno', 'tono'), 'tracer': ('file_id', 'tracer')}
            tables = db.execute("SELECT name, type, sql FROM sqlite_master WHERE type != 'index' LIMIT 8").fetchall()
            if (len(tables) != len(columns) or any(kind != 'table' or name not in columns
                    or not (sql or '').upper().startswith('CREATE TABLE ') for name, kind, sql in tables)
                    or any(tuple(row[1] for row in db.execute('PRAGMA table_info(' + table + ')')) != names
                           for table, names in columns.items())
                    or db.execute('SELECT version FROM coverage_schema LIMIT 2').fetchall() != [(7,)]):
                raise ValueError('Unsupported coverage database schema')
    except sqlite3.Error as exc:
        raise ValueError('Invalid coverage SQLite database') from exc
    return {'sha256': hashlib.sha256(data).hexdigest(), 'mode': stat.S_IMODE(info.st_mode)}


def coverage_save_receipt(run, policy):
    """Match a final library save to its unique completed session and CI policy."""
    if (not isinstance(policy, dict) or run.get('mode') != 'run' or run.get('kind') != 'pytest'
            or run.get('command') != policy.get('command') or run.get('report_complete') is not True
            or not isinstance(run.get('test_sources'), dict) or run['test_sources'].get('complete') is not True):
        return None
    receipts = run['test_sources'].get('generated_sources', [])
    sessions = run.get('native_sessions', [run])
    if not isinstance(receipts, list) or len(receipts) != 1 or not isinstance(sessions, list) or len(sessions) != 1:
        return None
    receipt, session = receipts[0], sessions[0]
    if not isinstance(receipt, dict) or not isinstance(session, dict):
        return None
    save = receipt.get('coverage_save')
    if (receipt.get('phase') != 'before_test_discovery'
            or not isinstance(save, dict) or save.get('writer') != 'pytest-cov'
            or save.get('operation') != 'coverage.Coverage.save' or save.get('path') != policy.get('path')
            or save.get('policy_sha256') != _ci_digest(policy)
            or not isinstance(save.get('after'), dict) or set(save['after']) != {'sha256', 'mode'}
            or not re.fullmatch(r'[a-f0-9]{64}', str(save['after']['sha256']))
            or not isinstance(policy.get('before'), dict) or type(save['after']['mode']) is not int
            or save['after']['mode'] != policy['before'].get('mode')
            or receipt.get('verified_after_discovery') is not True or receipt.get('verified_after_session') is not True
            or session.get('report_complete') is not True or not receipt.get('selection_sha256')
            or receipt['selection_sha256'] != session.get('selection_sha256')
            or not receipt.get('python') or receipt['python'] != session.get('python_executable')
            or not receipt.get('prefix') or receipt['prefix'] != session.get('python_prefix')):
        return None
    return save


def _artifact_media(relative, data):
    """Recognize binary image containers, not source files with an image suffix."""
    suffix = Path(relative).suffix.lower()
    if suffix == '.png' and data.startswith(b'\x89PNG\r\n\x1a\n') and data.endswith(b'IEND\xaeB`\x82'):
        return 'png'
    if suffix in {'.jpg', '.jpeg'} and data.startswith(b'\xff\xd8\xff') and data.endswith(b'\xff\xd9'):
        return 'jpeg'
    if suffix == '.gif' and data[:6] in (b'GIF87a', b'GIF89a') and data.endswith(b';'):
        return 'gif'
    if (suffix == '.webp' and data[:4] == b'RIFF' and data[8:12] == b'WEBP'
            and len(data) >= 12 and int.from_bytes(data[4:8], 'little') + 8 == len(data)):
        return 'webp'
    return None


_ARTIFACT_COMPRESSION_FORMATS = {'.gz': 'gzip', '.bz2': 'bzip2', '.xz': 'xz'}
_ARTIFACT_DECODE_LIMIT = 64 * 1024 * 1024
_ARTIFACT_MEMBER_LIMIT = 128


def _artifact_decode_budget():
    # Shared by all compressed fixtures in one pre/post audit. Reaching a bound
    # leaves affected paths unproven; it never makes the raw manifest pass.
    return {'bytes': 256 * 1024 * 1024, 'deadline': time.monotonic() + 10}


def _artifact_decode_charge(budget, size=0):
    budget['bytes'] -= size
    if budget['bytes'] < 0 or time.monotonic() >= budget['deadline']:
        raise ValueError('Compressed artifact audit resource limit exceeded')


def _artifact_compressed_payload(relative, data, budget):
    """Hash bounded decoded streams, checking EOF/checksums for every member.

    Never extract archives or execute decoded data. Member boundaries are part
    of the proof, so equal concatenated bytes alone cannot hide a changed first
    member. Unlike convenience readers, trailing garbage is rejected.
    """
    import zlib

    kind = _ARTIFACT_COMPRESSION_FORMATS.get(Path(relative).suffix.lower())
    if kind is None or not data:
        raise ValueError('Unsupported or empty compressed stream')
    _artifact_decode_charge(budget, len(data))
    digest, total, members = hashlib.sha256(), 0, []
    decode_errors = (OSError, EOFError, zlib.error)
    try:
        if kind == 'gzip':
            make_decoder = lambda: zlib.decompressobj(16 + zlib.MAX_WBITS)
        elif kind == 'bzip2':
            import bz2
            make_decoder = bz2.BZ2Decompressor
        else:
            import lzma
            make_decoder = lambda: lzma.LZMADecompressor(format=lzma.FORMAT_XZ, memlimit=64 * 1024 * 1024)
            decode_errors += (lzma.LZMAError,)
    except ImportError as exc:
        raise ValueError('Compressed artifact decoder unavailable: ' + kind) from exc
    try:
        while data:
            _artifact_decode_charge(budget)
            if len(members) >= _ARTIFACT_MEMBER_LIMIT:
                raise ValueError('Compressed artifact member limit exceeded')
            decoder = make_decoder()
            member_hash, member_size = hashlib.sha256(), 0
            pending, offset = b'', 0
            while True:
                _artifact_decode_charge(budget)
                if not pending and (kind == 'gzip' or decoder.needs_input):
                    pending = data[offset:offset + 65536]
                    offset += len(pending)
                chunk = decoder.decompress(pending, min(65536, _ARTIFACT_DECODE_LIMIT - total + 1))
                _artifact_decode_charge(budget, len(chunk))
                total += len(chunk)
                if total > _ARTIFACT_DECODE_LIMIT:
                    raise ValueError('Compressed artifact decoded size limit exceeded')
                digest.update(chunk)
                member_hash.update(chunk)
                member_size += len(chunk)
                if decoder.eof:
                    data = decoder.unused_data + data[offset:]
                    break
                if kind == 'gzip':
                    pending = decoder.unconsumed_tail
                    exhausted = not pending and offset == len(data) and not chunk
                else:
                    pending = b''
                    exhausted = decoder.needs_input and offset == len(data)
                if exhausted:
                    raise ValueError('Incomplete compressed stream')
            members.append({'sha256': member_hash.hexdigest(), 'bytes': member_size})
    except decode_errors as exc:
        raise ValueError('Compressed stream could not be verified: ' + str(exc)[:160]) from exc
    return {'sha256': digest.hexdigest(), 'bytes': total, 'members': members}


def _artifact_compressed_file(root, relative, budget, *, archive_input=False):
    _artifact_decode_charge(budget)
    data, state = _artifact_file(root, relative, min(64 * 1024 * 1024, budget['bytes']),
                                 archive_input=archive_input)
    return state, _artifact_compressed_payload(relative, data, budget)


def test_artifact_baseline(root, manifest):
    """Capture output evidence before the original test command, never at install.

    Existing code/configuration is immutable. Recognized media and compressed
    streams with identical decoded content can qualify as rewritten fixtures.
    New serialized data also needs a scoped, repository-owned ignore declaration;
    global ignores are not authorization.
    """
    root = root.resolve()
    baseline = {'media': {}, 'compressed': {}, 'compressed_rejected': {},
                **_artifact_ignore_baseline(manifest), 'complete': True}
    decode_budget = _artifact_decode_budget()
    files = manifest.get('files', {})
    coverage = manifest.get('coverage_output')
    if coverage and files.get(coverage['path']) == coverage['before']:
        try:
            if _coverage_database(root, coverage['path']) == coverage['before']:
                baseline['coverage_output'] = coverage
        except (OSError, ValueError):
            pass
    for relative, expected in files.items():
        if Path(relative).suffix.lower() in _ARTIFACT_COMPRESSION_FORMATS and '.git' not in Path(relative).parts:
            try:
                observed, payload = _artifact_compressed_file(root, relative, decode_budget,
                                                             archive_input=_fixture_directory(relative))
                if observed != expected:
                    raise ValueError('Compressed baseline does not match the source manifest')
                baseline['compressed'][relative] = {
                    **observed, 'payload': payload,
                    'format': _ARTIFACT_COMPRESSION_FORMATS[Path(relative).suffix.lower()]}
            except (OSError, ValueError, RuntimeError) as exc:
                baseline['compressed_rejected'][relative] = str(exc)[:200]
        if Path(relative).suffix.lower() not in {'.png', '.jpg', '.jpeg', '.gif', '.webp'}:
            continue
        try:
            data, observed = _artifact_file(root, relative)
            kind = _artifact_media(relative, data)
            if kind and observed == expected:
                baseline['media'][relative] = {**observed, 'format': kind}
        except (OSError, ValueError, RuntimeError):
            continue  # Unproven media stays protected by the ordinary manifest.
    baseline['repository_paths'] = _artifact_path_snapshot(root)
    return baseline


def _artifact_path_snapshot(root):
    """Record absence before execution without traversing caches or Git objects."""
    result = {'paths': [], 'pruned': [], 'complete': False}
    excluded = {'.git', '.venv', 'venv', '.tox', '.nox', '.pixi', 'node_modules', '__pycache__'}
    try:
        with SourceTree(root) as tree:
            for directory, dirs, files in tree.walk():
                prefix = '' if directory == '.' else directory + '/'
                result['paths'].extend(prefix + name for name in dirs + files)
                if len(result['paths']) > 100000:
                    raise ValueError('Pre-test path snapshot exceeds the entry limit')
                result['pruned'].extend(prefix + name for name in dirs if name in excluded)
                dirs[:] = [name for name in dirs if name not in excluded]
        result['complete'] = True
    except (OSError, ValueError) as exc:
        result['error'] = str(exc)[:200]
    return result


def _artifact_new_repositories(root, manifest, baseline, post):
    """Audit newly created ignored repositories without executing their Git config.

    Only a complete pre-test namespace snapshot proves the root was absent.
    Original repositories/submodules remain immutable. Walk the entire new tree
    without following links; executable fixture files are allowed, special bits,
    shared objects/worktrees and links are not. Hash every reported added file.
    """
    snapshot = baseline.get('repository_paths', {})
    if snapshot.get('complete') is not True:
        return [], {}, {}
    existing = set(snapshot['paths'])
    changed, added = post.get('changed', []), set(post.get('added', []))
    candidates = set()
    for path in added:
        parts = Path(path).parts
        if '.git' in parts and parts.index('.git') > 0:
            candidates.add(Path(*parts[:parts.index('.git')]).as_posix())
    # Empty Git templates create no executable sample hooks, so the raw
    # integrity diff may contain only worktree code. Inspect new ancestors too;
    # do not depend on any particular Git version/template file being flagged.
    parents = {parent.as_posix() for path in added for parent in Path(path).parents
               if parent.as_posix() != '.' and parent.as_posix() not in existing}
    if len(parents) > 32000:
        return [], {}, {'repositories': 'Generated repository ancestor scan exceeds the limit'}
    with SourceTree(root) as tree:
        for parent in sorted(parents):
            if any(parent.startswith(p + '/') for p in snapshot['pruned']):
                continue
            try:
                tree.stat(parent + '/.git')
            except FileNotFoundError:
                continue
            except OSError:
                continue  # The reported entry remains unclassified and protected.
            candidates.add(parent)
    candidates = sorted(candidates)
    if len(candidates) > 128:
        return [], {}, {'repositories': 'Generated repository count exceeds the limit'}
    if any(('.git' in Path(p).parts or Path(p).name in {'.gitignore', '.gitattributes', '.gitmodules'})
           and not any(p.startswith(candidate + '/') for candidate in candidates) for p in changed):
        return [], {}, {'repositories': 'Original Git metadata or ignore rules changed'}
    receipts, states, errors = [], {}, {}
    protected = set(manifest.get('files', {})) | set(manifest.get('directories', {}))
    for relative in candidates:
        try:
            if (relative in existing or any(relative.startswith(p + '/') for p in snapshot['pruned'])
                    or any(p == relative or p.startswith(relative + '/') for p in protected)
                    or any(p.startswith(relative + '/') and p not in added for p in changed)
                    or any(part.startswith('.') for part in Path(relative).parts)):
                raise ValueError('Repository is not a wholly new output directory')
            # Query its root from the original repository. Ignore files inside
            # the newly created repository cannot authorize its own contents.
            ignored = _artifact_ignore_matches(root, [relative], baseline)
            if relative not in ignored:
                raise ValueError('No original scoped ignore rule covers the new repository')
            count, file_count, byte_count, recorded = 0, 0, 0, {}
            with SourceTree(root) as tree:
                if not stat.S_ISDIR(tree.stat(relative + '/.git').st_mode):
                    raise ValueError('Linked Git worktree is not a self-contained output repository')
                for required in ('HEAD', 'config'):
                    if not stat.S_ISREG(tree.stat(relative + '/.git/' + required).st_mode):
                        raise ValueError('Missing ordinary Git metadata')
                config = tree.read_bytes(relative + '/.git/config', 1024 * 1024).decode('utf-8')
                if re.search(r'(?im)^\s*(?:\[include(?:if)?\b|(?:worktree|hookspath)\s*=)', config):
                    raise ValueError('Generated repository config references external configuration or paths')
                for directory, dirs, files in tree.walk(relative):
                    for name in dirs + files:
                        path = directory + '/' + name
                        info = tree.stat(path)
                        count += 1
                        if count > 100000 or info.st_mode & 0o7000:
                            raise ValueError('Generated repository exceeds limits or has special permissions')
                        if name in dirs:
                            continue
                        file_count += 1
                        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
                            raise ValueError('Generated repository contains a link or special file')
                        if path in {relative + '/.git/' + p for p in
                                    ('commondir', 'gitdir', 'objects/info/alternates', 'objects/info/http-alternates')}:
                            raise ValueError('Generated repository references external Git storage')
                        if path in added:
                            byte_count += info.st_size
                            if info.st_size > 64 * 1024 * 1024 or byte_count > 256 * 1024 * 1024:
                                raise ValueError('Generated repository audit exceeds its byte limit')
                            recorded[path] = tree.digest(path)
            expected = {p for p in added if p.startswith(relative + '/')}
            if set(recorded) != expected:
                raise ValueError('Generated repository file evidence is incomplete')
            receipts.append({'root': relative, 'absent_before_test': True, 'tree_verified': True,
                             'self_contained': True, 'files_checked': file_count, 'ignore_rule': ignored[relative]})
            states.update({p: {'repository_root': relative, 'after': state} for p, state in recorded.items()})
        except (OSError, ValueError, RuntimeError, subprocess.TimeoutExpired) as exc:
            errors[relative] = str(exc)[:200]
    return receipts, states, errors


def _artifact_ignore_baseline(manifest):
    roots = sorted(manifest.get('git_indices', {}), key=len, reverse=True)
    if manifest.get('git_index'):
        roots.append('.')
    return {'git_roots': roots, 'ignore_files': {
        path: state['sha256'] for path, state in manifest.get('files', {}).items()
        if Path(path).name == '.gitignore' and 'sha256' in state}}


def _static_output_directory(ignore_file, pattern, path):
    # Git anchors a slash-containing pattern at the declaring file. A bare
    # directory name can match at any depth below it.
    if not re.fullmatch(r'/?(?:[.\w +@=-]+/)+', pattern):
        return None
    parts = pattern.strip('/').split('/')
    parent = PurePosixPath(ignore_file).parent
    target = PurePosixPath(path)
    if any(part in {'.', '..', '.git'} for part in parts) or not _is_relative_to(target, parent):
        return None
    directories = target.relative_to(parent).parts[:-1]
    if len(parts) == 1 and not pattern.startswith('/') and parts[0] in directories:
        return parent.joinpath(*directories[:directories.index(parts[0]) + 1]).as_posix()
    if tuple(parts) == directories[:len(parts)]:
        return parent.joinpath(*parts).as_posix()
    return None


def _static_check_checkpoint(root, repo, manifest, command, marker, initial_paths=None):
    policy = manifest['terminal_static_checks']
    entry = native_preparation_contract(manifest)['steps'][0]
    if command != entry['command'] or repo.absolute() != root / entry['cwd'] or not _ci_stage_expectations(command):
        return None
    argv = shlex.split(command)
    offset = policy['offset']
    if type(offset) is not int or not 0 < offset < len(argv[4]) or argv[4][offset-1:offset+2] != '\n(\n':
        return None
    baseline = _artifact_ignore_baseline(manifest)
    # A declaration added by an earlier install/setup step is part of its
    # generated ledger, not an ignore rule from the original checkout.
    for path in manifest.get('ci_generated_sources', {}):
        baseline['ignore_files'].pop(path, None)
    if not baseline['git_roots'] or not baseline['ignore_files']:
        return None
    initial = initial_paths if initial_paths is not None else _artifact_path_snapshot(root)
    if not initial['complete']:
        return None
    # Use the isolated controller interpreter between stages. A missing or
    # incomplete snapshot leaves the original integrity rules in effect.
    snapshot = _shell_join([sys.executable, '-I', '-S', str(Path(__file__).absolute()), '--static-check-paths', str(root)])
    checkpoint = snapshot + ' > ' + shlex.quote(str(marker)) + ' || :\n'
    argv[4] = argv[4][:offset] + checkpoint + argv[4][offset:]
    return {'command': _shell_join(argv), 'initial': initial, 'baseline': baseline, 'marker': marker}


def _static_stub_receipts(root, manifest, result, additions, checkpoint):
    if (result.get('returncode') != 0 or result.get('timed_out') or result.get('cancelled')
            or result.get('process_invocations') != 1
            or result.get('report_complete') is not True or result.get('ci_stages', {}).get('missing') != []
            or result.get('command') != manifest['native_preparation']['command']
            or result.get('execution_command') != checkpoint['command']):
        return {}
    candidates = [p for p in additions if p.endswith('.pyi') and '.git' not in PurePosixPath(p).parts
                  and p not in manifest['files']]
    if not candidates or len(candidates) > 4000:
        return {}
    try:
        marker = checkpoint['marker']
        data, _ = _artifact_file(marker.parent, marker.name, 16 * 1024 * 1024)
        boundary = json.loads(data)
        if (not isinstance(boundary, dict) or boundary.get('complete') is not True
                or any(not isinstance(boundary.get(key), list) or len(boundary[key]) > 100000
                       or not all(isinstance(p, str) for p in boundary[key]) for key in ('paths', 'pruned'))):
            return {}
        existing = set(manifest.get('directories', {})).union(checkpoint['initial']['paths'], boundary['paths'])
        pruned = set(checkpoint['initial']['pruned']).union(boundary['pruned'])
        rules = _artifact_ignore_matches(root, candidates, checkpoint['baseline'], static_stubs=True)
        receipts = {}
        budget = 32 * 1024 * 1024
        for path, rule in rules.items():
            directory = _static_output_directory(rule['file'], rule['pattern'], path)
            if (not directory or directory in existing
                    or any(parent.as_posix() in pruned for parent in PurePosixPath(directory).parents)):
                continue
            data, state = _artifact_file(root, path, min(budget, 1024 * 1024))
            budget -= len(data)
            if b'\x00' in data or data.startswith(b'#!'):
                continue
            data.decode('utf-8')
            receipts[path] = {'directory': directory, 'absent_before_checks': True, 'ignore': rule, 'state': state}
        return receipts
    except (OSError, ValueError, RuntimeError, subprocess.TimeoutExpired):
        return {}  # Unverified files remain in the ordinary source diff.


def _artifact_ignore_matches(root, paths, baseline, *, static_stubs=False):
    matches = {}
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
    env.update(GIT_CONFIG_NOSYSTEM='1', GIT_CONFIG_GLOBAL=os.devnull, GIT_OPTIONAL_LOCKS='0')
    for prefix in baseline['git_roots']:
        repository = root / prefix
        selected = {str((root / p).relative_to(repository)): p for p in paths
                    if _is_relative_to(root / p, repository)
                    and (static_stubs or not any(part.startswith('.') for part in (root / p).relative_to(repository).parts))}
        # An ignored stub directory may contain tool-written ignore metadata.
        # Its receipt must name the exact original rule for the whole directory.
        # Other artifact policies still exclude new ignore files on the path.
        selected = {path: relative for path, relative in selected.items()
                    if static_stubs or not any((parent / '.gitignore').exists()
                               and (parent / '.gitignore').relative_to(root).as_posix()
                               not in baseline['ignore_files']
                               for parent in (root / relative).parents
                               if _is_relative_to(parent, repository))}
        if not selected:
            continue
        result = subprocess.run(['git', '-c', 'core.excludesFile=' + os.devnull,
                                 'check-ignore', '--no-index', '-z', '-v', '--stdin'],
                                input=('\0'.join(selected) + '\0').encode(), cwd=str(repository),
                                env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=10)
        if result.returncode not in (0, 1):
            raise RuntimeError('git check-ignore failed (exit ' + str(result.returncode) + '): '
                               + result.stderr.decode('utf-8', errors='replace')[:300])
        fields = result.stdout.decode('utf-8').split('\0')
        for i in range(0, len(fields) - 1, 4):
            source, line, pattern, path = fields[i:i + 4]
            if path not in selected or pattern.startswith('!'):
                continue
            rule = (Path(prefix) / source).as_posix()
            expected_hash = baseline['ignore_files'].get(rule)
            # A blanket *.yml or * ignore is not an output-directory contract.
            scope = pattern.lstrip('/').split('/')[0]
            if ('/' not in pattern.lstrip('/') or not scope or (scope.startswith('.') and not static_stubs)
                    or re.search(r'[*?\[\\]', scope) or not expected_hash):
                continue
            data, observed = _artifact_file(root, rule, 1024 * 1024)
            lines = data.decode('utf-8').splitlines()
            if (observed['sha256'] != expected_hash or not line.isdigit()
                    or not 0 < int(line) <= len(lines) or lines[int(line) - 1] != pattern):
                continue
            matches[selected[path]] = {'file': rule, 'sha256': expected_hash,
                                       'line': int(line), 'pattern': pattern}
    return matches


def fixture_expansion_path(archive, original_destination):
    """Only existing unchanged data or ordinary data-file names in a test fixture tree."""
    if not _fixture_directory(archive) or Path(archive).suffix.lower() not in _ARTIFACT_COMPRESSION_FORMATS:
        return False
    target = Path(archive).with_suffix('')
    data_suffixes = {'.csv', '.tsv', '.xml', '.dat', '.inp', '.out'}
    if target.suffix.lower() in data_suffixes:
        return True
    if (target.suffix.lower() in {'.c', '.h', '.r', '.s', '.m', '.py', '.rb', '.js', '.sh', '.go'}
            or target.name in {'BUILD', 'WORKSPACE', 'MODULE', 'Makefile', 'Dockerfile'}):
        return False
    if original_destination and target.with_suffix('').suffix.lower() in data_suffixes:
        return True
    # Untyped data sets often use an uppercase identifier followed by a variant.
    # Restrict these names as well as the conventional data suffixes. A newly
    # materialized source/configuration file cannot qualify on content identity alone.
    return re.fullmatch(r'[A-Z][A-Z0-9_]+(?:_[a-z0-9_]+)?(?:\.[A-Z][a-z0-9_]*)?', target.name) is not None


def _expanded_fixture(root, relative, baseline, before, files, changed, budget, entries, outcomes, hashes):
    target = Path(relative).with_suffix('').as_posix()
    original = files.get(target)
    snapshot = baseline['repository_paths']
    if (not fixture_expansion_path(relative, original) or target in changed
            or not snapshot['complete'] or (not original and target in snapshot['paths'])
            or any(target.startswith(p + '/') for p in snapshot['pruned'])):
        raise ValueError('Cannot establish an isolated data-file expansion')
    data, after = _artifact_file(root, target, min(_ARTIFACT_DECODE_LIMIT, budget['bytes']))
    _artifact_decode_charge(budget, len(data))
    payload = before['payload']
    if (len(data) != payload['bytes'] or after['sha256'] != payload['sha256']
            or (original is not None and original != after) or data.startswith((b'#!', b'\x7fELF', b'MZ'))):
        raise ValueError('Expanded fixture does not match the original decoded data')
    owners = []
    for entry in entries:
        for operation in entry.get('operations', []):
            if not isinstance(operation, dict) or operation.get('kind') != 'os.remove':
                raise ValueError('Archive has additional unexplained operations')
            owners.append(operation.get('fixture_owner'))
    if (not owners or any(entry.get('process_complete') is not True or entry.get('operations_truncated')
                          or entry.get('loads') != [] for entry in entries)
            or not all(fixture_owner_valid(owner, outcomes, hashes) for owner in owners)):
        raise ValueError('Archive removal lacks a selected test owner')
    return {'path': relative, 'kind': 'expanded_test_fixture', 'format': before['format'],
            'before': {k: before[k] for k in ('sha256', 'mode')}, 'archive_absent': True,
            'destination': target, 'destination_before': original, 'after': after,
            'payload_before': payload, 'destination_bytes': len(data), 'owners': owners}


def _original_test_matches(owner, selection, source_hashes):
    if not isinstance(owner, dict) or not isinstance(source_hashes, dict):
        return False
    node = owner.get('nodeid')
    return (isinstance(node, str)
            and re.fullmatch(r'[a-f0-9]{64}', str(selection)) is not None and owner.get('selection_sha256') == selection
            and re.fullmatch(r'[a-f0-9]{64}', str(owner.get('source_sha256'))) is not None
            and source_hashes.get(node.split('::', 1)[0]) == owner['source_sha256'])


def fixture_owner_valid(owner, outcomes, source_hashes):
    return (isinstance(outcomes, dict) and outcomes.get('complete') is True
            and isinstance(outcomes.get('items'), dict)
            and _original_test_matches(owner, outcomes.get('selection_sha256'), source_hashes)
            and owner['nodeid'] in outcomes['items'])


def fixture_spans_valid(spans, before, after, outcomes, source_hashes):
    if (not isinstance(spans, list) or not 1 <= len(spans) <= 32
            or not isinstance(before, dict) or 'mode' not in before):
        return False
    previous = before
    for span in spans:
        if not fixture_owner_valid(span, outcomes, source_hashes):
            return False
        state = span.get('after')
        if span.get('before') != previous or not isinstance(state, dict):
            return False
        if state != {'absent': True} and (set(state) != {'mode', 'sha256'}
                or state['mode'] != before['mode'] or not re.fullmatch(r'[a-f0-9]{64}', str(state['sha256']))):
            return False
        previous = state
    return previous == after


def _test_written_fixture(root, relative, files, entries, outcomes, hashes):
    if len(entries) != 1:
        raise ValueError('Missing or ambiguous fixture writer process')
    entry = entries[0]
    if (entry.get('fixture_observation_invalid') or entry.get('operations_truncated')
            or entry.get('process_complete') is not True or entry.get('phase') != 'test_execution'
            or entry.get('loads') != [] or entry.get('protected_source') is not True):
        raise ValueError('Incomplete test fixture observation')
    _, after = _artifact_file(root, relative, 1024 * 1024)
    before, spans = files[relative], entry.get('fixture_spans')
    if (before.get('mode') != after['mode'] or before.get('sha256') == after['sha256']
            or not fixture_spans_valid(spans, before, after, outcomes, hashes)):
        raise ValueError('Test-owned fixture observations do not cover the original and final contents')
    return {'path': relative, 'kind': 'test_written_fixture', 'before': before, 'after': after,
            'spans': spans}


def generated_yaml_write_valid(entries, after, run, source_hashes):
    """Check an absent-to-final transition witnessed inside one original passing test."""
    if len(entries) != 1 or not isinstance(after, dict):
        return False
    entry = entries[0]
    final = entry.get('execution_end_state')
    spans = entry.get('fixture_spans')
    manifest_sha256 = run.get('pre_integrity', {}).get('writer_manifest_sha256')
    if (not re.fullmatch(r'[a-f0-9]{64}', str(manifest_sha256))
            or entry.get('manifest_sha256') != manifest_sha256 or entry.get('process_complete') is not True
            or entry.get('protected_source') is not False or entry.get('phase') != 'test_execution'
            or entry.get('fixture_observation_invalid') or entry.get('operations_truncated')
            or entry.get('initial') != {'absent': True} or entry.get('loads') != []
            or not isinstance(final, dict) or final != entry.get('final')
            or type(final.get('bytes')) is not int or not 0 < final['bytes'] <= 1024 * 1024
            or after != {k: final.get(k) for k in ('sha256', 'mode')}
            or not isinstance(spans, list) or len(spans) != 1 or not isinstance(spans[0], dict)
            or spans[0].get('before') != {'absent': True} or spans[0].get('after') != after):
        return False
    span, operations = spans[0], entry.get('operations')
    if not isinstance(operations, list) or not 0 < len(operations) <= 32:
        return False
    owner = None
    for event in operations:
        if not isinstance(event, dict) or event.get('kind') not in {
                'write_open_request', 'write_text_entered', 'write_text_returned',
                'write_bytes_entered', 'write_bytes_returned'}:
            return False
        writer = event.get('owner')
        if (not isinstance(writer, dict) or writer.get('unverified_thread')
                or writer.get('nodeid') != span.get('nodeid')
                or writer.get('selection_sha256') != span.get('selection_sha256')
                or (owner is not None and writer != owner)):
            return False
        owner = writer
    outcomes = run.get('test_outcomes')
    selection = run.get('selection_sha256')
    if (not isinstance(outcomes, dict) or outcomes.get('complete') is not True
            or outcomes.get('selection_sha256') != selection or not isinstance(outcomes.get('items'), dict)
            or not isinstance(span.get('nodeid'), str) or owner is None):
        return False
    node = span['nodeid']
    sessions = run.get('native_sessions')
    if sessions is not None:
        if not isinstance(sessions, list) or not isinstance(owner.get('session'), dict):
            return False
        matches = [s for s in sessions if isinstance(s, dict) and s.get('native_session') == owner['session']]
        if (len(matches) != 1 or matches[0].get('report_complete') is not True
                or matches[0].get('python_executable') != owner.get('python') or not owner.get('python')):
            return False
        selection = matches[0].get('selection_sha256')
        node = json.dumps(owner['session'], sort_keys=True) + '::' + node
    return outcomes['items'].get(node) == 'passed' and _original_test_matches(span, selection, source_hashes)


def classify_test_artifacts(root, manifest, baseline, post, run=None):
    """Annotate raw integrity failures without restoring or excluding any file."""
    audit = {'schema_version': 1, 'phase': 'test_execution',
             'manifest_sha256': post.get('manifest_sha256'),
             'artifacts': [], 'rejected': [], 'complete': False}
    changes, added = post.get('changed', []), set(post.get('added', []))
    if not baseline or not baseline.get('complete') or len(changes) > 4000:
        return audit
    root = root.resolve()
    files = manifest.get('files', {})
    decode_budget = _artifact_decode_budget()
    candidates = [p for p in changes if p in added and Path(p).suffix.lower() in {'.yaml', '.yml', '.json'}]
    run = run or {}
    outcomes = run.get('test_outcomes', {})
    hashes = {site: files[site].get('sha256') for site in run.get('test_sources', {}).get('files', []) if site in files}
    changed_paths = set(changes)
    fixture_entries = {}
    for entry in run.get('generated_file_provenance', {}).get('files', []):
        if isinstance(entry, dict) and entry.get('path') in changed_paths:
            fixture_entries.setdefault(entry['path'], []).append(entry)
    try:
        repositories, repository_files, repository_errors = _artifact_new_repositories(root, manifest, baseline, post)
        audit['repositories'] = repositories
        if repository_errors:
            audit['repository_errors'] = repository_errors
        # A new disposable Git tree cannot invalidate the original repository's
        # ignore evidence. Changes to original Git/ignore rules still do.
        rules_changed = any(p not in repository_files and ('.git' in Path(p).parts or Path(p).name in {
            '.gitignore', '.gitattributes', '.gitmodules'}) for p in changes)
        ignored = {}
        if not rules_changed and candidates:
            try:
                ignored = _artifact_ignore_matches(root, candidates, baseline)
            except (OSError, ValueError, RuntimeError, subprocess.TimeoutExpired) as exc:
                # A missing audit prerequisite cannot authorize generated data,
                # but must not erase independently verified media/fixture facts.
                audit['ignore_error'] = type(exc).__name__ + ': ' + str(exc)[:300]
        for relative in changes:
            try:
                before = baseline['media'].get(relative)
                coverage = baseline.get('coverage_output')
                if coverage and relative == coverage['path']:
                    save = coverage_save_receipt(run, coverage)
                    if (coverage != manifest.get('coverage_output') or changes != [relative] or added or not save
                            or post.get('verified_coverage_output') != relative or post.get('native_observation_complete') is not True
                            or _coverage_database(root, relative) != save.get('after')
                            or save['after']['mode'] != coverage['before']['mode']
                            or save['after']['sha256'] == coverage['before']['sha256']):
                        raise ValueError('Coverage change lacks an isolated, verified final pytest-cov save')
                    audit['artifacts'].append({'kind': 'tracked_coverage', 'path': relative,
                        'before': coverage['before'], 'after': save['after']})
                elif relative in repository_files:
                    audit['artifacts'].append({'path': relative, 'kind': 'ignored_generated_repository',
                                              **repository_files[relative]})
                elif before and relative not in added:
                    data, after = _artifact_file(root, relative)
                    if (after['mode'] != before['mode'] or _artifact_media(relative, data) != before['format']
                            or after['sha256'] == before['sha256']):
                        raise ValueError('Media type/permissions changed or the recorded difference is no longer present')
                    audit['artifacts'].append({'path': relative, 'kind': 'tracked_media',
                        'format': before['format'], 'before': {k: before[k] for k in ('sha256', 'mode')},
                        'after': after})
                elif relative in baseline.get('compressed', {}) and relative not in added:
                    before = baseline['compressed'][relative]
                    if not os.path.lexists(root / relative):
                        audit['artifacts'].append(_expanded_fixture(
                            root, relative, baseline, before, files, changed_paths, decode_budget,
                            fixture_entries.get(relative, []), outcomes, hashes))
                        continue
                    after, payload = _artifact_compressed_file(root, relative, decode_budget)
                    if (after['mode'] != before['mode'] or after['sha256'] == before['sha256']
                            or payload != before['payload']):
                        raise ValueError('Decoded compressed content/members or permissions changed, or difference is absent')
                    audit['artifacts'].append({'path': relative, 'kind': 'tracked_compressed_data',
                        'format': before['format'], 'before': {k: before[k] for k in ('sha256', 'mode')},
                        'after': after, 'payload_before': before['payload'], 'payload_after': payload})
                elif relative in files and fixture_text_path(relative):
                    audit['artifacts'].append(_test_written_fixture(
                        root, relative, files, fixture_entries.get(relative, []), outcomes, hashes))
                elif relative in ignored and relative not in files:
                    name = Path(relative).name.lower()
                    if (name in {'action.yml', 'action.yaml', 'mkdocs.yml', 'mkdocs.yaml',
                                 'codecov.yml', 'codecov.yaml', 'tox.yml', 'tox.yaml'}
                            or re.match(r'^(?:environment|conda|compose|docker-compose)(?:[.-]|$)', name)):
                        raise ValueError('Build, dependency or runner configuration')
                    data, after = _artifact_file(root, relative, 1024 * 1024)
                    text = data.decode('utf-8')
                    tags = re.findall(r'(?:^|[\s:[{,])(![^\s,\[\]{}]+)', text)
                    core_tags = {'!!null', '!!bool', '!!int', '!!float', '!!str', '!!seq', '!!map',
                                 '!!binary', '!!timestamp', '!!set', '!!omap', '!!pairs'}
                    unknown_tags = sorted(set(tags) - core_tags)
                    if (not text.strip() or text.startswith('#!')
                            or any(ord(c) < 32 and c not in '\t\r\n' for c in text)
                            or re.search(r'(?m:^%)', text)):
                        raise ValueError('Not plain serialized data')
                    kind = 'ignored_generated_data'
                    if unknown_tags:
                        snapshot = baseline.get('repository_paths', {})
                        if (Path(relative).suffix.lower() not in {'.yaml', '.yml'}
                                or snapshot.get('complete') is not True or relative in snapshot['paths']
                                or any(relative.startswith(p + '/') for p in snapshot['pruned'])
                                or not generated_yaml_write_valid(fixture_entries.get(relative, []), after,
                                                                  run, hashes)):
                            raise ValueError('Non-core serialization tags without a verified test write: '
                                             + ', '.join(tag[:96] for tag in unknown_tags[:4]))
                        # Inspect this output as opaque text; never construct values from its tags.
                        kind = 'test_written_yaml'
                    elif Path(relative).suffix.lower() == '.json':
                        json.loads(text)
                    audit['artifacts'].append({'path': relative, 'kind': kind,
                                              'after': after, 'ignore_rule': ignored[relative]})
                else:
                    raise ValueError(baseline.get('compressed_rejected', {}).get(
                        relative, ('Repository ignore audit unavailable: ' + audit['ignore_error'])
                        if relative in candidates and audit.get('ignore_error')
                        else 'No supported runtime-artifact evidence'))
            except (OSError, ValueError, RuntimeError) as exc:
                audit['rejected'].append({'path': relative, 'reason': str(exc)[:200]})
        audit['complete'] = True
    except (OSError, ValueError, RuntimeError, subprocess.TimeoutExpired) as exc:
        audit['error'] = str(exc)[:300]
    return audit


SETUP_EVIDENCE_LIMIT = 8_000_000


def _runtime_setup_command(step: dict, cwd: Path, timeout: float) -> dict:
    """Keep a bounded original stream separately from the small setup summary."""
    with tempfile.TemporaryFile() as stdout, tempfile.TemporaryFile() as stderr:
        streams = {'stdout': stdout, 'stderr': stderr}
        captured = 0
        truncated = False
        capture_error = None

        def capture(name, data):
            nonlocal captured, truncated, capture_error
            if capture_error is not None:
                return
            retained = data[:max(0, SETUP_EVIDENCE_LIMIT - captured)]
            truncated = truncated or len(retained) != len(data)
            try:
                streams[name].write(retained)
                captured += len(retained)
            except OSError as exc:
                capture_error = type(exc).__name__ + ': ' + str(exc)[:300]

        outcome = command(['/bin/bash', '-euo', 'pipefail', '-c', step['command']],
            cwd=str(cwd), env={**os.environ, **step.get('env', {})}, timeout=timeout,
            output_limit=16384, on_output=capture,
            on_progress=lambda elapsed: progress('runtime_setup', step=step['id'], elapsed_seconds=elapsed))
        failed = outcome.get('returncode') != 0 or outcome.get('timed_out') or outcome.get('infrastructure_error')
        if failed:
            sections = []
            for name, stream in streams.items():
                stream.seek(0)
                text = stream.read().decode('utf-8', 'replace')
                # Process creation can fail before there is a stream to capture.
                sections.append((name, text or outcome.get(name, '')))
            complete = not (truncated or capture_error or outcome.get('drain_truncated'))
            trace = 'Runtime setup failed: ' + step['id']
            diagnostic = _archive_failure(step['id'], 'setup', 'failed', trace, sections,
                                          source_complete=complete)
            outcome['diagnostic_archive_complete'] = bool(diagnostic) and complete
            if diagnostic:
                outcome['diagnostic_id'] = diagnostic
            else:
                outcome['diagnostic_archive_error'] = (capture_error or _REPORT.get('diagnostic_archive_error')
                    or 'Original diagnostic archive unavailable')
            outcome['traceback_truncated'] = bool(outcome.get('output_truncated'))
        return outcome


@contextmanager
def virtual_browser_display(timeout):
    """Let Xvfb allocate a free display and signal readiness, then retain it through validation."""
    previous = os.environ.get('DISPLAY')
    with tempfile.TemporaryFile() as log:
        server = subprocess.Popen(['Xvfb', '-displayfd', '1', '-screen', '0', '1280x1024x24', '-nolisten', 'tcp'],
                                  stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=log)
        try:
            with selectors.DefaultSelector() as selector:
                selector.register(server.stdout, selectors.EVENT_READ)
                ready = selector.select(min(timeout, 15))
                number = os.read(server.stdout.fileno(), 64).strip() if ready else b''
            if not re.fullmatch(rb'[0-9]{1,5}', number) or server.poll() is not None:
                log.seek(max(0, log.tell() - 2000))
                raise RuntimeError('Xvfb failed to provide a ready display: ' + log.read().decode('utf-8', 'replace'))
            os.environ['DISPLAY'] = ':' + number.decode('ascii')
            yield
        finally:
            if previous is None:
                os.environ.pop('DISPLAY', None)
            else:
                os.environ['DISPLAY'] = previous
            server.stdout.close()
            server.terminate()
            try:
                server.wait(timeout=2)
            except subprocess.TimeoutExpired:
                server.kill()
                server.wait()


def run_runtime_setup(steps: list[dict], root: Path, timeout: float, *, manifest=None, contract=None,
                      lifetime=None, recovery_checks=None) -> dict:
    """Run repository prerequisites in the current disposable service session."""
    if lifetime is None:
        with ExitStack() as local:
            return run_runtime_setup(steps, root, timeout, manifest=manifest, contract=contract,
                                     lifetime=local, recovery_checks=recovery_checks)
    started = time.monotonic()
    results, ledger = [], None
    if contract is not None:
        execution = lambda values: [{k: s.get(k, {} if k == 'env' else '.')
                                    for k in ('command', 'cwd', 'env')} for s in values]
        if (manifest is None or contract.get('phase') != 'runtime_setup'
                or execution(steps) != execution(contract.get('steps', []))
                or contract.get('source_manifest_sha256') != _ci_digest(manifest)):
            raise ValueError('Runtime setup differs from its source-bound generation contract')
        initial = verify_tree(root, manifest, require_generated_copies=True)
        if not initial['ok']:
            return {'ok': False, 'failed_step': steps[0]['id'], 'duration_seconds': 0,
                    'steps': [{'id': steps[0]['id'], 'returncode': 97, 'executed': False,
                               'stderr': 'Source changed before runtime setup.', 'integrity': initial}]}
    # Frozen contracts execute in their recorded order. If an older or direct
    # caller supplies a forward dependency, report it before running the consumer.
    providers = {}
    for position, planned in enumerate(steps):
        for resource in planned.get('provides', []):
            providers.setdefault(resource, position)
    for index, step in enumerate(steps):
        cwd = (root / step['cwd']).resolve()
        if not _is_relative_to(cwd, root.resolve()):
            raise ValueError('Runtime setup cwd must stay inside the source root')
        remaining = timeout - (time.monotonic() - started)
        pending = {r: steps[providers[r]]['id'] for r in step.get('requires', [])
                   if providers.get(r, -1) > index}
        if pending:
            outcome = {'returncode': 1, 'executed': False, 'unmet_requirements': pending,
                       'stderr': 'Runtime setup requires resources from later steps: ' + json.dumps(pending)}
        elif remaining <= 0:
            outcome = {'returncode': None, 'timed_out': True, 'stderr': 'Runtime setup deadline exceeded.'}
        else:
            progress('runtime_setup', step=step['id'])
            try:
                if ('browser-display' in step.get('requires', [])
                        and not step.get('env', {}).get('DISPLAY', os.environ.get('DISPLAY'))):
                    lifetime.enter_context(virtual_browser_display(remaining))
                    if 'DISPLAY' in step.get('env', {}):
                        step = {**step, 'env': {**step['env'], 'DISPLAY': os.environ['DISPLAY']}}
                    remaining = max(0.001, timeout - (time.monotonic() - started))
            except (OSError, RuntimeError) as exc:
                outcome = {'returncode': 1, 'stderr': 'Browser display setup failed: ' + str(exc)}
            else:
                outcome = _runtime_setup_command(step, cwd, remaining)
        for resource in step.get('provides', []):
            if resource.startswith('browser-session:'):
                outcome['browser_session'] = resource.split(':', 1)[1]
        succeeded = (outcome.get('returncode') == 0 and not outcome.get('timed_out')
                     and not outcome.get('infrastructure_error'))
        if recovery_checks is not None and succeeded and outcome.get('browser_session'):
            recovery_checks.append({'id': step['id'], 'cwd': str(cwd), 'env': step.get('env', {}),
                                    'argv': shlex.split(step['command']) if step.get('browser_recovery') else None})
        if contract is not None:
            audit = audit_ci_artifacts(root, manifest, contract, ledger, index,
                                       command_succeeded=succeeded)
            outcome['integrity'] = {k: v for k, v in audit.items() if k != 'ledger'}
            if audit.get('ok') is True and succeeded:
                ledger = audit['ledger']
            elif audit.get('ok') is not True:
                outcome.update(command_returncode=outcome.get('returncode'), returncode=97)
        results.append({'id': step['id'], **{key: step[key] for key in ('requires', 'provides') if step.get(key)},
                        **outcome})
        if outcome.get('returncode') != 0 or outcome.get('timed_out') or outcome.get('infrastructure_error'):
            return {'ok': False, 'failed_step': step['id'], 'steps': results,
                    'not_run_steps': [s['id'] for s in steps[index + 1:]],
                    **({'ci_generated_files': ledger} if ledger is not None else {}),
                    'duration_seconds': time.monotonic() - started}
    return {'ok': True, 'steps': results,
            **({'ci_generated_files': ledger} if ledger is not None else {}),
            'duration_seconds': time.monotonic() - started}


def _controller_error(probe, exc):
    trace = traceback.format_exc()
    excerpt = (trace if len(trace) <= OUTPUT_LIMIT else
               trace[:OUTPUT_LIMIT // 2 - 40] + '\n[controller traceback middle truncated]\n' + trace[-OUTPUT_LIMIT // 2:])
    detail = _exception_message(exc)
    result = {'schema_version': 1, 'kind': probe,
              'infrastructure_error': type(exc).__name__, 'controller_failure': True,
              'error': detail[:2000], 'traceback': excerpt,
              'traceback_truncated': len(trace) > OUTPUT_LIMIT, 'traceback_chars': len(trace)}
    if isinstance(exc, ValueError) and re.search(r'test root|source root|repo must', detail):
        result['capability_error'] = 'invalid_test_entry'
    return result


def runtime_location(expected_cwd):
    """Observe startup cwd without correcting it or trusting the PWD variable."""
    expected = str(Path(expected_cwd).resolve())
    actual = str(Path.cwd().resolve())
    result = {'ok': actual == expected, 'expected_cwd': expected, 'actual_cwd': actual,
              'python': sys.executable, 'scope': 'process_startup'}
    if actual != expected:
        result['reason'] = ('Python startup changed the declared working directory: '
            + expected + ' -> ' + actual + '. Keep checkout, test entry and imports in '
            'the same declared workspace; changing PWD or chdir in a startup hook is not a layout repair.')
    return result


def is_test_control_env(key: str, hatch_runtime: bool = False) -> bool:
    """Shared controller policy for variables that change test selection/semantics."""
    key = key.upper()
    return (key.startswith('PYTEST_') or key in {
        'PYTHONWARNINGS', 'PYTHONOPTIMIZE', 'TOXENV', 'TOX_SKIP_ENV', 'TOX_OVERRIDE',
        'TOX_SKIP_MISSING_INTERPRETERS',
        'NOXSESSION', 'NOX_SESSION', 'NOX_SESSIONS',
        'PDM_PROJECT', 'PDM_SKIP_HOOKS', 'PDM_RUN_CWD',
        'MAKEFLAGS', 'GNUMAKEFLAGS', 'MFLAGS', 'MAKEFILES', 'MAKEOVERRIDES'} or
        bool(re.search(r'(^|_)(SKIP_TESTS?|DESELECT_TESTS?|DISABLE_TESTS?|TESTS?_DISABLED?|TEST_ACROSS|TEST_FILTER)(_|$)', key)) or
        (hatch_runtime and key == 'HATCH_ENV'))


def _persisted_export(line: str, environment: dict) -> tuple[str, str]:
    """Read one scalar export, preserving Bash quoting without executing code.

    Support $NAME and ${NAME} references to the incoming environment and prior
    exports. Like installation's bash -u, an unset reference is an error. More
    complex shell expressions must be persisted as concrete, quoted values by
    the installation step, rather than silently becoming literal runtime data.
    """
    match = re.fullmatch(r'\s*export\s+([A-Za-z_][A-Za-z0-9_]*)=(.*)', line)
    if not match:
        raise ValueError('Invalid persisted runtime environment')
    key, word = match.groups()
    result, quote, i = [], None, 0
    while i < len(word):
        char = word[i]
        if quote == "'":
            if char == "'":
                quote = None
            else:
                result.append(char)
        elif char == '\\':
            if i + 1 == len(word):
                raise ValueError('Incomplete escape in persisted environment: ' + key)
            following = word[i + 1]
            # Double quotes only remove backslashes before $, `, ", and \\.
            if quote == '"' and following not in '$`"\\':
                result.append('\\')
            else:
                result.append(following)
                i += 1
        elif char in {'"', "'"}:
            if quote is None:
                quote = char
            elif quote == char:
                quote = None
            else:
                result.append(char)
        elif char == '$':
            reference = re.match(r'\$(?:\{([A-Za-z_][A-Za-z0-9_]*)\}|([A-Za-z_][A-Za-z0-9_]*))', word[i:])
            if not reference:
                raise ValueError('Unsupported expansion in persisted environment: ' + key)
            name = reference[1] or reference[2]
            if name not in environment:
                raise ValueError('Unset variable in persisted environment: ' + name)
            # Expanded data is never parsed again (no recursive expansion,
            # splitting, command substitution, or globbing in assignments).
            result.append(environment[name])
            i += len(reference[0]) - 1
        elif char == '`' or quote is None and char in ';&|<>(){}~':
            raise ValueError('Unsupported shell syntax in persisted environment: ' + key)
        elif quote is None and char.isspace():
            if word[i:].strip():
                raise ValueError('Expected one persisted export per line: ' + key)
            break
        else:
            result.append(char)
        i += 1
    if quote:
        raise ValueError('Unclosed quote in persisted environment: ' + key)
    value = ''.join(result)
    if any(c in value for c in '\r\n\0'):
        raise ValueError('Invalid persisted environment value: ' + key)
    return key, value


def _git_snapshot_environment(environment, urls):
    """Pass declared bundle mappings to Git even when fixtures isolate HOME and system config."""
    if not isinstance(urls, list):
        raise ValueError('Invalid controller Git snapshot URLs')
    if not urls:
        return {}
    raw = environment.get('GIT_CONFIG_COUNT') or '0'
    if not raw.isascii() or not raw.isdecimal() or len(raw) > 10 or int(raw) > len(environment):
        raise ValueError('Invalid inherited Git configuration count')
    count = int(raw)
    try:
        existing = {(environment['GIT_CONFIG_KEY_' + str(i)], environment['GIT_CONFIG_VALUE_' + str(i)])
                    for i in range(count)}
    except KeyError as exc:
        raise ValueError('Incomplete inherited Git configuration') from exc
    additions = {}
    for url in urls:
        if (not isinstance(url, str) or not re.fullmatch(
                r'https://[A-Za-z0-9.-]+(?::[0-9]+)?/(?:[A-Za-z0-9._~-]+/)*[A-Za-z0-9._~-]+\.git', url)
                or any(p in {'.', '..'} for p in url.split('/'))):
            raise ValueError('Invalid controller Git snapshot URL')
        digest = hashlib.sha256(url.encode()).hexdigest()
        key = 'url./opt/env-agent-inputs/git-snapshots/' + digest + '.bundle.insteadOf'
        if (key, url) not in existing:
            additions['GIT_CONFIG_KEY_' + str(count)] = key
            additions['GIT_CONFIG_VALUE_' + str(count)] = url
            existing.add((key, url))
            count += 1
    if additions:
        additions['GIT_CONFIG_COUNT'] = str(count)
    return additions


def load_persisted_environment(path: Path, overrides: dict | None = None,
                               expected_protected: dict | None = None) -> None:
    """Same precedence as fresh installation shells, without evaluating code."""
    pending = {}
    incoming = dict(os.environ)
    effective = dict(incoming)
    removed = set()
    if path.is_file():
        for line in path.read_text().splitlines():
            unset = re.fullmatch(r'\s*unset\s+([A-Za-z_][A-Za-z0-9_]*)\s*', line)
            if unset:
                key = unset[1]
                effective.pop(key, None)
                pending.pop(key, None)
                removed.add(key)
                continue
            key, value = _persisted_export(line, effective)
            pending[key] = value
            effective[key] = value
            removed.discard(key)
    explicit = overrides or {}
    if not isinstance(explicit, dict) or not all(isinstance(k, str) and re.fullmatch(r'[A-Za-z_]\w*', k)
            and isinstance(v, str) and not any(c in v for c in '\r\n\0') for k, v in explicit.items()):
        raise ValueError('Invalid explicit runtime environment')
    effective.update(explicit)
    github_netrc = incoming.get('REPO_ENV_GITHUB_NETRC')
    if github_netrc and (effective.get('NETRC') != github_netrc or
                         effective.get('REPO_ENV_GITHUB_NETRC') != github_netrc):
        raise ValueError('Persisted NETRC conflicts with configured GitHub authentication; use --no-github-auth')
    _huggingface_runtime_environment(lambda key: effective.get(key, ''))
    if expected_protected is not None:
        if (not isinstance(expected_protected, dict) or set(expected_protected) - {'values', 'hatch_runtime', 'git_snapshot_urls'}
                or type(expected_protected.get('hatch_runtime')) is not bool
                or not isinstance(expected_protected.get('values'), dict)):
            raise ValueError('Invalid controller test-environment policy')
        expected = expected_protected['values']
        hatch_runtime = expected_protected['hatch_runtime']
        if not all(isinstance(k, str) and is_test_control_env(k, hatch_runtime)
                   and isinstance(v, str) for k, v in expected.items()):
            raise ValueError('Invalid expected test-environment values')
        observed = {k: v for k, v in effective.items() if is_test_control_env(k, hatch_runtime)}
        changed = sorted(k for k in set(expected) | set(observed) if expected.get(k) != observed.get(k))
        if changed:
            raise ValueError('Persisted runtime environment changed protected test controls: ' + ', '.join(changed))
        explicit = {**explicit, **_git_snapshot_environment(effective, expected_protected.get('git_snapshot_urls', []))}
        for key in ('REPO_ENV_AGENT_EXPECTED_TEST_ENV', 'REPO_ENV_AGENT_RUNTIME_OVERRIDES',
                    'REPO_ENV_AGENT_TOX_CACHE_KEYS',
                    'REPO_ENV_AGENT_NETWORK_POLICY', 'REPO_ENV_REPAIR_PACKAGES',
                    'REPO_ENV_AGENT_PYTEST_ARGUMENT_ISOLATION', 'REPO_ENV_AGENT_UNITTEST_COLLECTION_ISOLATION',
                    'REPO_ENV_AGENT_PYTEST_ROOT_LOG_ISOLATION',
                    'REPO_ENV_AGENT_PROJECT_CPUS'):
            if effective.get(key) != os.environ.get(key):
                raise ValueError('Persisted runtime environment changed controller policy: ' + key)
    # Commit only after parsing and policy validation, including removals.
    # Explicit runtime overrides retain the same precedence as shell exports.
    for key in removed - explicit.keys():
        os.environ.pop(key, None)
    os.environ.update({**pending, **explicit})
    if expected_protected is not None:
        declared = set(incoming.get('REPO_ENV_AGENT_TOX_CACHE_KEYS', '').split()) | pending.keys() | explicit.keys()
        os.environ['REPO_ENV_AGENT_TOX_CACHE_KEYS'] = ' '.join(
            key for key in TOOL_CACHE_PATHS if key in declared and key in os.environ)


def normalize_process_session(value: object) -> dict:
    """Runtime support may establish the existing OS user's login identity."""
    if (not isinstance(value, dict) or set(value) - {'login_identity'}
            or ('login_identity' in value and value['login_identity'] != 'current_user')):
        raise ValueError('test.process_session accepts only login_identity="current_user"')
    return dict(value)


def configure_process_session(value: object) -> dict | None:
    """Create a real Linux login session without replacing application APIs.

    Containers normally inherit an unset audit login UID. glibc getlogin uses
    this kernel session identity before falling back to a terminal/utmp lookup.
    An unset identity can be initialized to the actual process UID even when
    Docker drops capabilities; descendants then inherit it. An existing foreign
    identity is never overwritten and unsupported runtimes fail visibly.
    """
    settings = normalize_process_session(value)
    if not settings:
        return None
    if not sys.platform.startswith('linux'):
        raise RuntimeError('Login-session initialization requires Linux /proc/self/loginuid')
    import pwd
    uid = os.getuid()
    account = pwd.getpwuid(uid).pw_name
    path = Path('/proc/self/loginuid')
    before = path.read_text().strip()
    if before not in {'4294967295', '-1', str(uid)}:
        raise RuntimeError('Refusing to replace an existing login identity different from the current OS user')
    if before != str(uid):
        path.write_text(str(uid))
    after = path.read_text().strip()
    observed = os.getlogin()
    if after != str(uid) or observed != account:
        raise RuntimeError('Kernel login identity did not resolve to the current OS account')
    return {'login_identity': 'current_user', 'uid': uid, 'username': observed,
            'loginuid_before': before, 'loginuid_after': after,
            'mechanism': 'linux_audit_loginuid', 'verified': True}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='probe', required=True)
    inventory_parser = sub.add_parser('inventory')
    inventory_parser.add_argument('--environment-bytes', type=int, default=INVENTORY_METADATA_BYTES)
    inventory_parser.add_argument('--total-bytes', type=int, default=INVENTORY_METADATA_TOTAL_BYTES)
    presence = sub.add_parser('environment-presence')
    presence.add_argument('--pythons', required=True)
    integrity_parser = sub.add_parser('integrity')
    integrity_parser.add_argument('--require-generated-copies', action='store_true')
    ci_artifacts = sub.add_parser('ci-artifacts')
    ci_artifacts.add_argument('--step', required=True, type=int)
    ci_artifacts.add_argument('--previous', type=Path)
    ci_artifacts.add_argument('--output', type=Path)
    ci_artifacts.add_argument('--command-failed', action='store_true')
    dns = sub.add_parser('dns')
    dns.add_argument('--hostname', action='append', required=True)
    dns.add_argument('--preflight', action='store_true')
    dns.add_argument('--address-only', action='store_true')
    dns.add_argument('--budget', type=float, default=6)
    https = sub.add_parser('https-control')
    https.add_argument('--hostname', required=True)
    https.add_argument('--budget', type=float, default=8)
    native = sub.add_parser('command')
    native.add_argument('--command', required=True)
    native.add_argument('--repo', type=Path, required=True)
    native.add_argument('--timeout', type=float, default=300)
    workflow = sub.add_parser('script-workflow')
    workflow.add_argument('--spec', required=True)
    script_imports = sub.add_parser('script-imports')
    script_imports.add_argument('--repo', type=Path, required=True)
    script_imports.add_argument('--scan', required=True)
    repair = sub.add_parser('repair-check')
    repair.add_argument('--targets', required=True)
    imp = sub.add_parser('imports')
    imp.add_argument('--repo', type=Path, required=True)
    imp.add_argument('--module', action='append', default=[])
    imp.add_argument('--root', action='append', default=[])
    imp.add_argument('--command', default='')
    imp.add_argument('--test-cwd', default='.')
    imp.add_argument('--source-discovery', default='{}')
    imp.add_argument('--timeout', type=float, default=20)
    test = sub.add_parser('pytest')
    test.add_argument('--repo', type=Path, required=True)
    test.add_argument('--source-root', type=Path)
    test.add_argument('--mode', choices=['collect', 'run'], required=True)
    test.add_argument('--root', action='append', default=[])
    test.add_argument('--timeout', type=float, default=300)
    test.add_argument('--per-test-timeout', type=float, default=0)
    test.add_argument('--native-setup-timeout', type=float, default=0)
    test.add_argument('--runner', choices=['pytest', 'unittest'], default='pytest')
    test.add_argument('--command', default='')
    test.add_argument('--collection-output', type=Path)
    test.add_argument('--replay-fixture-mocks', action='store_true')
    for target in (native, repair, imp, test):
        target.add_argument('--setup', default='[]')
        target.add_argument('--setup-timeout', type=float, default=300)
        target.add_argument('--process-session', default='{}')
    for target in (native, test):
        target.add_argument('--test-credentials-stdin', action='store_true')
    child = sub.add_parser('unittest-child')
    child.add_argument('--repo', type=Path, required=True)
    child.add_argument('--mode', choices=['collect', 'run'], required=True)
    child.add_argument('--root', action='append', default=[])
    args = parser.parse_args(argv)
    process_session = None
    lifetime = ExitStack()
    try:
        test_credentials = (json.loads(sys.stdin.buffer.read(4097))
                            if getattr(args, 'test_credentials_stdin', False) else {})
        if args.probe == 'script-imports':
            # The parent has already applied persisted CI defaults. Preserve
            # this invocation's subsequent lexical exports and cwd exactly.
            scan = json.loads(args.scan)
            source = _shell_join(scan['python'] + [os.path.relpath(args.repo / scan['path'], args.repo / scan['cwd'])])
            result = imports(args.repo, [], source=source, cwd=scan['cwd'],
                             discovery={'strategy': 'collected_test_sources', 'roots': [scan['path']]})
            print(_json_text(result))
            return 0
        expected_cwd = os.environ.get('REPO_ENV_AGENT_EXPECTED_CWD')
        if expected_cwd:
            location = runtime_location(expected_cwd)
            if not location['ok']:
                print(_json_text({'kind': args.probe, 'status': 'blocked', 'returncode': 1,
                    'report_available': False, 'report_complete': False, 'errors': 1,
                    'runtime_location': location, 'reason': location['reason'],
                    'failures': [{'nodeid': '<runtime-location>', 'phase': 'setup',
                                  'traceback': location['reason'], 'python': sys.executable}]}))
                return 0
        manifest_path = Path(__file__).with_name('source-manifest.json')
        manifest_bytes = manifest_path.read_bytes() if manifest_path.is_file() else None
        manifest = json.loads(manifest_bytes) if manifest_bytes is not None else None
        writer_manifest_sha256 = _ci_digest(manifest) if manifest is not None else None
        if (manifest and manifest.get('native_preparation') and args.probe == 'pytest'
                and args.command != manifest['native_preparation']['command']):
            raise ValueError('Native command differs from its source-bound preparation entry')

        if args.probe == 'ci-artifacts':
            contract = json.loads(Path(__file__).with_name('contract.json').read_text())
            previous = json.loads(args.previous.read_text()) if args.previous else None
            result = audit_ci_artifacts(Path('/workspace'), manifest, contract, previous, args.step,
                                        command_succeeded=not args.command_failed)
            if result.get('ok') is True and 'ledger' in result and args.output:
                args.output.write_text(_json_text(result['ledger']))
            print(_json_text(result))
            return 0 if result.get('ok') is True else 97

        def check_source():
            # Hold the original manifest across setup and test execution, rather
            # than trusting a file re-read after repository code has executed.
            return {**verify_tree(Path('/workspace'), manifest, require_generated_copies=True),
                    'manifest_sha256': hashlib.sha256(manifest_bytes).hexdigest()}

        # Read the controller policy before applying any persisted values. The
        # installation file must not be able to rewrite its own expected values.
        expected_policy = os.environ.get('REPO_ENV_AGENT_EXPECTED_TEST_ENV')
        load_persisted_environment(Path('/opt/env-agent-runtime.env'),
            json.loads(os.environ.get('REPO_ENV_AGENT_RUNTIME_OVERRIDES', '{}')),
            json.loads(expected_policy) if expected_policy is not None else None)
        if args.probe == 'unittest-child':
            return _unittest_child(args.repo, args.mode, args.root)
        if hasattr(args, 'per_test_timeout') and not 0 <= args.per_test_timeout <= 7200:
            raise ValueError('per-test-timeout must be 0..7200')
        if hasattr(args, 'native_setup_timeout') and not 0 <= args.native_setup_timeout <= 7200:
            raise ValueError('native-setup-timeout must be 0..7200')
        if hasattr(args, 'timeout') and not 0 < args.timeout <= 10800:
            raise ValueError('timeout must be positive and at most 10800 seconds')
        process_session = configure_process_session(json.loads(getattr(args, 'process_session', '{}')))
        setup_steps = json.loads(getattr(args, 'setup', '[]'))
        recovery_checks = []
        setup = None
        if setup_steps:
            if not 0 < args.setup_timeout <= 7200:
                raise ValueError('setup-timeout must be positive and at most 7200 seconds')
            runtime_contract_path = Path(__file__).with_name('runtime-ci-contract.json')
            runtime_contract = json.loads(runtime_contract_path.read_text()) if runtime_contract_path.is_file() else None
            setup = run_runtime_setup(setup_steps, Path('/workspace'), args.setup_timeout,
                                      manifest=manifest, contract=runtime_contract, lifetime=lifetime,
                                      recovery_checks=recovery_checks)
            if setup.get('ci_generated_files') is not None:
                manifest = ci_artifact_manifest(manifest, runtime_contract, setup['ci_generated_files'])
                manifest_bytes = _json_text(manifest).encode()
            if hasattr(args, 'timeout') and args.probe in {'pytest', 'command'}:
                args.timeout = max(0.001, args.timeout - setup['duration_seconds'])
        # Setup is not allowed to modify protected source before tests start.
        test_execution = args.probe in {'command', 'script-workflow'} or (
            args.probe == 'pytest' and args.mode == 'run')
        browser_log = None
        if test_execution and setup and setup['ok'] and any(step.get('browser_session') for step in setup['steps']):
            browser_log = Path(lifetime.enter_context(tempfile.TemporaryDirectory())) / 'webgl.jsonl'
            key = 'REPO_ENV_WEBGL_OBSERVATIONS'
            if key in os.environ:
                lifetime.callback(os.environ.__setitem__, key, os.environ[key])
            else:
                lifetime.callback(os.environ.pop, key, None)
            os.environ[key] = str(browser_log)
        static_checks = args.probe == 'pytest' and manifest and manifest.get('terminal_static_checks')
        setup_integrity = check_source() if manifest is not None and (setup or test_execution or static_checks) else None
        initial_resources = _resource_snapshot()[0] if test_execution else None
        artifact_baseline = (test_artifact_baseline(Path('/workspace'), manifest)
                             if test_execution and setup_integrity and setup_integrity['ok'] else None)
        static_checkpoint = None
        if static_checks and setup_integrity['ok'] and (not setup or setup['ok']):
            directory = Path(lifetime.enter_context(tempfile.TemporaryDirectory())).resolve()
            static_checkpoint = _static_check_checkpoint(Path('/workspace'), args.repo, manifest, args.command,
                directory / 'before-static-checks.json', artifact_baseline['repository_paths'] if artifact_baseline else None)
        if artifact_baseline and artifact_baseline.get('coverage_output'):
            policy = artifact_baseline['coverage_output']
            if (args.probe != 'pytest' or args.mode != 'run' or args.command != policy['command']
                    or args.repo.absolute() != Path('/workspace') / policy['cwd']):
                del artifact_baseline['coverage_output']
        if test_credentials and (not setup or setup['ok']) and (not setup_integrity or setup_integrity['ok']):
            for key in test_credentials:
                if key in os.environ:
                    lifetime.callback(os.environ.__setitem__, key, os.environ[key])
                else:
                    lifetime.callback(os.environ.pop, key, None)
            os.environ.update(test_credentials)
        if setup and not setup['ok']:
            failure = setup['steps'][-1]
            result = {'kind': args.probe, 'status': 'blocked', 'report_available': False,
                      'report_complete': False, 'errors': 1, **failure,
                      'reason': 'Runtime setup failed before validation: ' + setup['failed_step'],
                      'failures': [{'phase': 'setup', 'nodeid': setup['failed_step'],
                                    **{key: failure[key] for key in ('diagnostic_id', 'traceback_truncated') if key in failure},
                                    'traceback': failure.get('stdout', '') + '\n' + failure.get('stderr', '')}]}
        elif setup_integrity and not setup_integrity['ok']:
            result = {'kind': args.probe, 'status': 'blocked', 'returncode': 1,
                      'report_available': False, 'report_complete': False,
                      'reason': 'Runtime setup changed protected repository files.'}
        elif args.probe == 'https-control':
            result = https_route_control(args.hostname, args.budget)
        elif args.probe == 'dns':
            if not 0 < args.budget <= 10:
                raise ValueError('DNS probe budget must be positive and at most 10 seconds')
            result = runtime_dns_diagnostics({}, hostnames=args.hostname, budget=args.budget,
                                             query_attempts=3 if args.preflight else 1,
                                             address_only=args.address_only)
            result['scope'] = 'test_container_dns_preflight'
        elif args.probe == 'repair-check':
            result = repair_check(json.loads(args.targets))
        elif args.probe == 'integrity':
            result = verify_tree(Path('/workspace'), manifest, require_generated_copies=args.require_generated_copies)
        elif args.probe == 'inventory':
            result = inventory(environment_bytes=args.environment_bytes, total_bytes=args.total_bytes)
        elif args.probe == 'environment-presence':
            result = environment_presence(json.loads(args.pythons))
        elif args.probe == 'imports':
            result = imports(args.repo, args.module, args.timeout, args.root, args.command, args.test_cwd,
                             json.loads(args.source_discovery))
        elif args.probe == 'script-workflow':
            result = run_script_workflow(Path('/workspace'), 'run', script_workflow_command(json.loads(args.spec)),
                                         300, manifest=manifest)
        elif args.probe == 'command':
            result = {'kind': 'command', 'mode': 'run', 'native_command': True,
                      'command': args.command,
                      **command(['/bin/bash', '-euo', 'pipefail', '-c', args.command],
                                cwd=str(args.repo), timeout=args.timeout,
                                on_progress=lambda elapsed: progress('run', elapsed_seconds=elapsed))}
        elif args.probe == 'pytest' and script_workflow_spec(args.command) is not None:
            result = run_script_workflow(args.repo, args.mode, args.command, args.timeout,
                                         args.collection_output, args.source_root, manifest)
        else:
            result = run_pytest(args.repo, args.mode, args.root, args.timeout, args.per_test_timeout,
                                args.runner, args.command, args.collection_output, args.source_root,
                                args.native_setup_timeout, crash_manifest=manifest, recovery_checks=recovery_checks,
                                **({'static_check_command': static_checkpoint['command']} if static_checkpoint else {}),
                                **({'replay_fixture_mocks': True} if args.replay_fixture_mocks else {}))
        if initial_resources is not None:
            result['resource_observations'] = {'before_execution': initial_resources,
                                               'after_execution': _resource_snapshot()[0]}
        if args.probe == 'pytest' and (result.get('failed') or result.get('errors')
                                     or result.get('timed_out_tests') or result.get('timed_out')):
            network = runtime_dns_diagnostics(result)
            if network is not None:
                result['network_diagnostics'] = network
        if browser_log is not None and browser_log.is_file():
            counts = Counter()
            with browser_log.open() as stream:
                for line in stream:
                    try:
                        item = json.loads(line)
                        counts[(item['session_options'], item['webgl_verified'], item['renderer'],
                                tuple(item['graphics_arguments']))] += 1
                    except (ValueError, TypeError, KeyError):
                        continue
            result['browser_webgl_sessions'] = [
                {'session_options': mode, 'webgl_verified': ok, 'renderer': renderer, 'graphics_arguments': list(flags), 'count': n}
                for (mode, ok, renderer, flags), n in counts.most_common(32)]
        if setup is not None:
            result['runtime_setup'] = setup
        if (test_execution or static_checks) and setup_integrity is not None:
            result['pre_integrity'] = {**setup_integrity, 'phase': 'before_test_command',
                                       'writer_manifest_sha256': writer_manifest_sha256}
            if artifact_baseline and artifact_baseline.get('coverage_output'):
                result['pre_integrity']['coverage_output'] = artifact_baseline['coverage_output']
        if args.probe != 'integrity' and manifest is not None:
            result['post_integrity'] = native_post_integrity(
                Path('/workspace'), manifest, result, hashlib.sha256(manifest_bytes).hexdigest(),
                static_checkpoint=static_checkpoint)
            if artifact_baseline is not None and result['post_integrity'].get('ok') is False:
                result['test_artifact_audit'] = classify_test_artifacts(
                    Path('/workspace'), manifest, artifact_baseline, result['post_integrity'], result)
                result['test_artifact_audit']['provenance'] = result.get('generated_file_provenance', {})
    except Exception as exc:
        result = _controller_error(args.probe, exc)
    finally:
        lifetime.close()
    if process_session is not None:
        result['process_session'] = process_session
    try:
        if args.probe == 'inventory' and result.get('kind') == 'inventory' and os.environ.get('REPO_ENV_DIAGNOSTIC_DIR'):
            result = write_inventory_archive(result, Path(os.environ['REPO_ENV_DIAGNOSTIC_DIR']) / 'inventory', args.total_bytes)
        serialized = _json_text(result)
    except Exception as exc:
        serialized = _json_text(_controller_error(args.probe, exc))
    print(serialized)
    return 97 if args.probe == 'ci-artifacts' else 0


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == '--static-check-paths':
        print(_json_text(_artifact_path_snapshot(Path(sys.argv[2]))))
        raise SystemExit(0)
    if len(sys.argv) in (3, 4) and sys.argv[1] == '--native-dependency-repair':
        raise SystemExit(_run_native_dependency_repair(json.loads(sys.argv[2]),
                         json.loads(sys.argv[3]) if len(sys.argv) == 4 else None))
    raise SystemExit(main())
