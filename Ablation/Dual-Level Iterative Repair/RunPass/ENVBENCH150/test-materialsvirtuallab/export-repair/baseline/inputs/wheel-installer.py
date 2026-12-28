def local_archive_size_limit(path):
    # A binary wheel may occupy the entire existing 512 MiB retention budget.
    return (512 if str(path).endswith('.whl') else 128) * 1024 * 1024

def retain_local_archive(path, store='/opt/env-agent-local-archives', workspace='/workspace'):
    """Copy a local archive into a bounded, content-addressed store atomically."""
    import fcntl
    import hashlib
    import os
    from pathlib import Path
    import stat
    import time
    import uuid

    path, workspace, store = Path(path), Path(workspace), Path(store)
    if not path.is_absolute() or not str(path).endswith(('.tar.gz', '.zip', '.whl')):
        return None
    try:
        relative = path.relative_to(workspace)
    except ValueError:
        return None
    if '..' in relative.parts or not relative.parts:
        raise ValueError('Local archive path escaped workspace')
    flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK

    def directory(path, create=False):
        if not path.is_absolute() or '..' in path.parts:
            raise ValueError('Archive store requires an absolute, confined path')
        fd = os.open('/', flags | os.O_DIRECTORY)
        try:
            for part in path.parts[1:]:
                if create:
                    try:
                        os.mkdir(part, 0o755, dir_fd=fd)
                    except FileExistsError:
                        pass
                child = os.open(part, flags | os.O_DIRECTORY, dir_fd=fd)
                os.close(fd)
                fd = child
            return fd
        except BaseException:
            os.close(fd)
            raise

    source_dir = directory(path.parent)
    try:
        source_fd = os.open(path.name, flags, dir_fd=source_dir)
    finally:
        os.close(source_dir)
    with os.fdopen(source_fd, 'rb') as source:
        before = os.fstat(source.fileno())
        limit = local_archive_size_limit(path)
        if not stat.S_ISREG(before.st_mode) or before.st_size > limit:
            raise ValueError('Local archive must be a regular file of at most %d MiB' % (limit >> 20))
        root_fd = directory(store, create=True)
        lock_fd, temp_name = None, None
        try:
            # Create once, then open the existing lock without O_CREAT. Some
            # filesystems return ENOENT for simultaneous non-exclusive creates.
            lock_flags = os.O_WRONLY | os.O_NOFOLLOW | os.O_NONBLOCK
            try:
                lock_fd = os.open('.lock', lock_flags | os.O_CREAT | os.O_EXCL, 0o600, dir_fd=root_fd)
            except FileExistsError:
                lock_fd = os.open('.lock', lock_flags, dir_fd=root_fd)
            if not stat.S_ISREG(os.fstat(lock_fd).st_mode):
                raise ValueError('Invalid archive store lock')
            deadline = time.monotonic() + 5
            while True:
                try:
                    fcntl.flock(lock_fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    break
                except BlockingIOError:
                    if time.monotonic() >= deadline:
                        raise ValueError('Local archive store lock timed out')
                    time.sleep(0.02)
            temporary = '.capture-' + uuid.uuid4().hex
            target_fd = os.open(temporary, os.O_CREAT | os.O_EXCL | os.O_WRONLY | os.O_NOFOLLOW,
                                0o644, dir_fd=root_fd)
            temp_name = temporary  # Only remove files created by this invocation.
            checksum, size = hashlib.sha256(), 0
            with os.fdopen(target_fd, 'wb') as target:
                for block in iter(lambda: source.read(1024 * 1024), b''):
                    size += len(block)
                    if size > limit:
                        raise ValueError('Local archive exceeded its size limit during capture')
                    checksum.update(block)
                    target.write(block)
            after = os.fstat(source.fileno())
            identity = lambda s: (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns)
            if identity(before) != identity(after) or size != before.st_size:
                raise ValueError('Local archive changed during capture')
            digest = checksum.hexdigest()
            entries = os.listdir(root_fd)
            retained_bytes, retained_count = 0, 0
            for name in entries:
                if name.startswith('.'):
                    continue
                stored_fd = os.open(name, flags | os.O_DIRECTORY, dir_fd=root_fd)
                try:
                    for filename in os.listdir(stored_fd):
                        info = os.stat(filename, dir_fd=stored_fd, follow_symlinks=False)
                        if not stat.S_ISREG(info.st_mode):
                            raise ValueError('Invalid object in local archive store')
                        retained_bytes += info.st_size
                        retained_count += 1
                finally:
                    os.close(stored_fd)
            # Account filenames too: equal bytes under new names cannot bypass limits.
            existing_asset = False
            if digest in entries:
                stored_fd = os.open(digest, flags | os.O_DIRECTORY, dir_fd=root_fd)
                try:
                    existing_asset = path.name in os.listdir(stored_fd)
                finally:
                    os.close(stored_fd)
            if not existing_asset and (retained_count >= 256 or retained_bytes + size > 512 * 1024 * 1024):
                raise ValueError('Local archive store exceeds 256 files or 512 MiB')
            if digest not in entries:
                # Bound disk use across intermediate builds as well as final inputs.
                if len([name for name in entries if not name.startswith('.')]) >= 128:
                    raise ValueError('Local archive store exceeds 128 content identities')
                os.mkdir(digest, 0o755, dir_fd=root_fd)
            content_fd = os.open(digest, flags | os.O_DIRECTORY, dir_fd=root_fd)
            try:
                # link is atomic and never replaces an existing asset or follows a link.
                try:
                    os.link(temp_name, path.name, src_dir_fd=root_fd, dst_dir_fd=content_fd)
                except FileExistsError:
                    existing_fd = os.open(path.name, flags, dir_fd=content_fd)
                    with os.fdopen(existing_fd, 'rb') as existing:
                        info = os.fstat(existing.fileno())
                        if not stat.S_ISREG(info.st_mode) or info.st_size != size:
                            raise ValueError('Retained local archive is corrupt')
                        observed = hashlib.sha256()
                        for block in iter(lambda: existing.read(1024 * 1024), b''):
                            observed.update(block)
                        if observed.hexdigest() != digest:
                            raise ValueError('Retained local archive is corrupt')
            finally:
                os.close(content_fd)
            return {'sha256': digest, 'path': str(path), 'bytes': size,
                    'retained': str(store / digest / path.name)}
        finally:
            if temp_name is not None:
                os.unlink(temp_name, dir_fd=root_fd)
            if lock_fd is not None:
                os.close(lock_fd)
            os.close(root_fd)

def _physical_environment_sites(sites, *, issues=None, alias_evidence=None):
    """Collapse only proven site aliases within one prefix, before scanning distributions.

    Also embedded in the standalone wheel and tox installers. Keep unproven
    directories separate even if their direct URL files have identical bytes.
    """
    import os
    import stat

    sites = sorted(sites)
    issues = issues if issues is not None else []
    aliases, physical = {}, {}
    alias_evidence = alias_evidence if alias_evidence is not None else {}
    for site in sites:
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
    return [site for site in sites if str(site) not in aliases], aliases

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

"""Container-side local wheel handling. Also shipped as a standalone Python 3.7 script."""
from contextlib import ExitStack, contextmanager
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import uuid
from urllib.parse import unquote, urlsplit

INPUTS = Path('/opt/env-agent-inputs/installed-wheels')
STORE = Path('/opt/env-agent-local-archives')
# The controller prepends the snapshotted capture and receipt functions when
# shipping this module. Keep ordinary module imports usable in tests as well.
if __package__:
    from .local_archive_capture import local_archive_size_limit, retain_local_archive
    from .runtime_probe import _physical_environment_sites, local_archive_installation_receipt


def wheel_path(arg):
    if ' @ ' in arg:
        arg = arg.rsplit(' @ ', 1)[1]
    if '.whl' not in arg or arg.startswith('-'):
        return None
    url = urlsplit(arg)
    if url.scheme == 'file' and not url.netloc:
        arg = unquote(url.path)
    elif url.scheme or arg.startswith('-'):
        return None
    if not arg.endswith('.whl'):
        return None
    path = Path(os.path.abspath(arg))
    if '..' in Path(arg).parts or path.name.startswith('.') or any(c in str(path) for c in '\r\n\0'):
        raise ValueError('Invalid local wheel input: ' + arg)
    return str(path)


@contextmanager
def wheel_directory(path, create=False):
    """Keep the verified parent open across copy and rename."""
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    fd = os.open('/', flags)
    try:
        for part in path.parts[1:]:
            if create:
                try:
                    os.mkdir(part, mode=0o755, dir_fd=fd)
                except FileExistsError:
                    pass
            child = os.open(part, flags, dir_fd=fd)
            os.close(fd)
            fd = child
        yield fd
    finally:
        os.close(fd)


def stream_hash(stream, output=None):
    checksum = hashlib.sha256()
    for block in iter(lambda: stream.read(1048576), b''):
        checksum.update(block)
        if output is not None:
            output.write(block)
    return checksum.hexdigest()


def restore_wheel(record):
    target = Path(record['path'])
    sha = record['sha256']
    if not re.fullmatch('[0-9a-f]{64}', sha) or wheel_path(str(target)) != str(target):
        raise ValueError('Invalid frozen wheel binding')
    flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK
    with ExitStack() as stack:
        try:
            assets = stack.enter_context(wheel_directory(INPUTS / sha))
            source = stack.enter_context(os.fdopen(os.open(target.name, flags, dir_fd=assets), 'rb'))
        except FileNotFoundError as exc:
            raise ValueError('Frozen wheel missing: ' + str(target)) from exc
        info = os.fstat(source.fileno())
        if not stat.S_ISREG(info.st_mode) or info.st_size > local_archive_size_limit(target):
            raise ValueError('Invalid frozen wheel: ' + str(target))
        parent = stack.enter_context(wheel_directory(target.parent, create=True))
        try:
            current_fd = os.open(target.name, flags, dir_fd=parent)
        except FileNotFoundError:
            current_fd = None
        if current_fd is not None:
            with os.fdopen(current_fd, 'rb') as current:
                existing = os.fstat(current.fileno())
                if not stat.S_ISREG(existing.st_mode):
                    raise ValueError('Invalid wheel destination: ' + str(target))
                if existing.st_size == info.st_size and stream_hash(current) == sha:
                    if stream_hash(source) != sha:
                        raise ValueError('Frozen wheel hash mismatch: ' + str(target))
                    return  # No write needed, including for repository-tracked wheels.
        temp = '.wheel-' + uuid.uuid4().hex
        fd = os.open(temp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644, dir_fd=parent)
        try:
            with os.fdopen(fd, 'wb') as output:
                if stream_hash(source, output) != sha:
                    raise ValueError('Frozen wheel hash mismatch: ' + str(target))
            os.replace(temp, target.name, src_dir_fd=parent, dst_dir_fd=parent)
        finally:
            try:
                os.unlink(temp, dir_fd=parent)
            except FileNotFoundError:
                pass


def frozen_records():
    manifest = INPUTS / 'manifest.json'
    expected = os.environ.get('REA_FROZEN_WHEEL_BINDINGS')
    if not expected and not manifest.exists():
        return None
    content = manifest.read_bytes()
    if expected and hashlib.sha256(content).hexdigest() != expected:
        raise ValueError('Frozen wheel manifest mismatch')
    return json.loads(content)


def installed_origin(path, interpreter):
    matches = []
    prefix = Path(interpreter).parent.parent
    sites, _ = _physical_environment_sites(prefix.glob('lib/python*/site-packages'))
    for site in sites:
        for direct in site.glob('*.dist-info/direct_url.json'):
            if direct.is_symlink() or direct.stat().st_size > 8192:
                continue
            origin = json.loads(direct.read_text())
            if wheel_path(origin.get('url', '')) == path:
                info = direct.stat()
                matches.append((direct.parent, origin, (info.st_dev, info.st_ino, info.st_ctime_ns)))
    if len(matches) > 1:
        print('[repo-env-archive] Multiple installed distributions for', path,
              'under', interpreter, [str(m[0]) for m in matches[:5]], file=sys.stderr, flush=True)
    return matches[0] if len(matches) == 1 else None


def receipt_for(capture, interpreter, before):
    path = capture['path']
    current = installed_origin(path, interpreter)
    if not current or current == before:
        # pip can accept a wheel argument without reinstalling the distribution.
        # The earlier install remains the consumer of its bytes.
        return None
    metadata, origin, _ = current
    declared = origin.get('archive_info', {}).get('hashes', {}).get('sha256')
    if declared and declared != capture['sha256']:
        # A successful pip install can skip an already satisfied distribution.
        return None
    if not declared:
        after = retain_local_archive(path, store=str(STORE), workspace='/')
        if after['sha256'] != capture['sha256']:
            raise ValueError('Wheel changed during installation: ' + path)
    receipt = local_archive_installation_receipt(metadata, capture=capture,
                                                 interpreter=interpreter, store=str(STORE))
    return {k: receipt[k] for k in ('interpreter', 'path', 'name', 'version', 'sha256')}


def install_wheels(step, slot, interpreter, paths, install):
    paths = list(dict.fromkeys(str(p) for p in paths))
    if not paths:
        return install()
    interpreter = str(Path(interpreter).parent / 'python')
    key = [step, slot, interpreter]
    session = Path(os.environ['REPO_ENV_AGENT_WHEEL_SESSION'])
    stream = hashlib.sha256(json.dumps(key).encode()).hexdigest()
    records = frozen_records()
    # Keep installation order within each native consumer/venv. Other venvs
    # use independent locks and may still be provisioned concurrently.
    with ExitStack() as locks:
        for path in sorted(paths):
            name = '.lock-' + hashlib.sha256(path.encode()).hexdigest()
            lock = locks.enter_context((session / name).open('a'))
            fcntl.flock(lock, fcntl.LOCK_EX)
        log = locks.enter_context((session / stream).open('a+'))
        fcntl.flock(log, fcntl.LOCK_EX)
        log.seek(0)
        ordinal = sum(1 for _ in log)
        binding = dict(step=step, slot=slot, interpreter=interpreter, ordinal=ordinal)
        if records is not None:
            selected = [r for r in records if all(r[k] == v for k, v in binding.items())]
            # Some arguments may already be satisfied. Verify the complete
            # set of actual installations against the manifest in run_step.
            if not {r['path'] for r in selected}.issubset(paths):
                raise ValueError('Frozen wheel installation inputs differ: ' + repr(binding))
            for record in selected:
                restore_wheel(record)
        observed, captures = [], []
        for path in paths:
            try:
                capture = retain_local_archive(path, store=str(STORE), workspace='/')
                captures.append((capture, installed_origin(path, interpreter)))
            except (ValueError, OSError) as exc:
                if records is not None:
                    raise
                observed.append(dict(binding, path=path, observation_error=str(exc)[:500]))
        result = install()
        if result is False or type(result) is int and result != 0:
            return result
        for capture, before in captures:
            try:
                receipt = receipt_for(capture, interpreter, before)
            except (ValueError, OSError) as exc:
                if records is not None:
                    raise
                observed.append(dict(binding, path=capture['path'], observation_error=str(exc)[:500]))
                continue
            if receipt:
                receipt.update(binding)
                observed.append(receipt)
        log.write(json.dumps(observed) + '\n')
        return result


def run_step(step, script):
    with tempfile.TemporaryDirectory(prefix='rea-wheel-install-') as session:
        env = dict(os.environ, REPO_ENV_AGENT_WHEEL_SESSION=session)
        result = subprocess.call(['/bin/bash', '-euo', 'pipefail', '-c', script], env=env)
        if result:
            return result
        observed = []
        for stream in sorted(Path(session).glob('[0-9a-f]*')):
            for line in stream.read_text().splitlines():
                observed.extend(json.loads(line))
        records = frozen_records()
        expected = [r for r in (records or []) if r['step'] == step]
        if expected or os.environ.get('REA_FROZEN_WHEEL_BINDINGS'):
            def ordered(items):
                return sorted(json.dumps(r, sort_keys=True) for r in items)
            if ordered(expected) != ordered(observed):
                raise ValueError('Native wheel consumption differs from the frozen installation: ' + step)
        uses = STORE / '.wheel-uses'
        uses.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=str(uses), mode='w', delete=False) as temp:
            json.dump(observed, temp, sort_keys=True)
        os.replace(temp.name, uses / (hashlib.sha256(step.encode()).hexdigest() + '.json'))
    return 0


def installer_python(argv):
    exe = Path(shutil.which(argv[0]) or argv[0]).absolute()
    for index, arg in enumerate(argv):
        if arg == '--python' and index + 1 < len(argv) or arg.startswith('--python='):
            value = argv[index + 1] if arg == '--python' else arg.split('=', 1)[1]
            python = Path(value)
            if python.is_dir():
                return str(python.absolute() / 'bin/python')
            return shutil.which(value) or str(python.absolute())
    if exe.name == 'uv':
        return str(Path(os.environ.get('VIRTUAL_ENV', '.venv')).absolute() / 'bin/python')
    return str(exe.parent / 'python')


def tox_install(step):
    # Hook the native consumer, including installations performed internally by
    # tox plugins. Keep the existing tox adapter for sdists and other inputs.
    try:
        from tox.tox_env.api import ToxEnv
    except ImportError:
        from importlib import import_module
        VirtualEnv = import_module('tox.venv').VirtualEnv
        original = VirtualEnv.install_pkg

        def install_pkg(env, path, *args, **kwargs):
            paths = [wheel_path(str(path))] if str(path).endswith('.whl') else []
            return install_wheels(step, 'tox', env.envconfig.envpython, paths,
                                  lambda: original(env, path, *args, **kwargs))
        VirtualEnv.install_pkg = install_pkg
    else:
        original = ToxEnv._install

        def install_packages(env, arguments, *args, **kwargs):
            paths = []
            if isinstance(arguments, (list, tuple)):
                paths = [str(p.path) for p in arguments if str(getattr(p, 'path', '')).endswith('.whl')]
            if not paths:
                return original(env, arguments, *args, **kwargs)
            return install_wheels(step, 'tox', env.env_python(), paths,
                                  lambda: original(env, arguments, *args, **kwargs))
        ToxEnv._install = install_packages


if __name__ == '__main__':
    if sys.argv[1] == '--step':
        sys.exit(run_step(sys.argv[2], sys.argv[3]))
    step, slot, argv = sys.argv[1], sys.argv[2], sys.argv[3:]
    inputs = []
    while argv[:1] == ['--wheel-input']:
        inputs.append(argv[1])
        argv = argv[2:]
    inputs.extend(argv[argv.index('install') + 1:])
    paths = [path for arg in inputs for path in [wheel_path(arg)] if path]
    sys.exit(install_wheels(step, slot, installer_python(argv), paths, lambda: subprocess.call(argv)))
