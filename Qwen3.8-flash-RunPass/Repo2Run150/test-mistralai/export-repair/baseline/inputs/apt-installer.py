"""Capture the .debs actually handed to dpkg and replay one transaction locally.

Runs inside the build container using only Python's standard library and APT.
The exploration cache can be a shared volume and may contain unrelated files.
"""
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import shutil
import subprocess
import sys
import tempfile


def checksum(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def receipt(step, archives, inventory=None):
    record = {'step': step, 'archives': sorted(archives)}
    if inventory is not None:
        record['inventory'] = inventory
    return json.dumps(record, sort_keys=True).encode()


def installed_packages():
    fmt = r'${db:Status-Status}\t${Package}:${Architecture}=${Version}\n'
    rows = subprocess.check_output(['dpkg-query', '-W', '-f=' + fmt], text=True)
    return {line.split('\t', 1)[1] for line in rows.splitlines() if line.startswith('installed\t')}


def observed_inventory(folder, archives, before):
    """Record actual installed versions, including dependencies and upgrades.

    An empty transaction is valid for packages already in the image. If a
    hook was skipped, the independent dpkg delta exposes an incomplete capture.
    """
    packages = {}
    for name in archives:
        packages[name] = subprocess.check_output(
            ['dpkg-deb', '--showformat=${Package}:${Architecture}=${Version}', '--show',
             str(folder / name)], text=True).strip()
    return {'before': sorted(before), 'added': sorted(installed_packages() - before),
            'packages': packages}


def verified_receipt(folder, step, archives):
    content = (folder / 'receipt.json').read_bytes()
    data = json.loads(content)
    if not isinstance(data, dict) or content != receipt(step, archives, data.get('inventory')):
        raise ValueError('Missing or mismatched APT installation receipt')
    if 'inventory' in data:
        inventory = data['inventory']
        if (not isinstance(inventory, dict) or set(inventory) != {'before', 'added', 'packages'}
                or not isinstance(inventory['packages'], dict)
                or set(inventory['packages']) != set(archives)
                or not all(isinstance(inventory[k], list) for k in ('before', 'added'))):
            raise ValueError('Invalid APT inventory receipt')
        for row in [*inventory['before'], *inventory['added'], *inventory['packages'].values()]:
            if not isinstance(row, str) or not re.fullmatch(r'[a-z0-9][a-z0-9+.-]*:[a-z0-9-]+=[0-9][A-Za-z0-9.+:~_-]*', row):
                raise ValueError('Invalid dpkg package identity')
        missing = set(inventory['added']) - set(inventory['packages'].values())
        if missing:
            raise ValueError('Installed versions missing from APT archives: ' + ', '.join(sorted(missing)))
    return content


def inspect_transaction(folder, replay):
    # Pre-Install-Pkgs protocol 1 supplies the actual archive paths, before
    # docker-clean or the package manager can remove them from its cache.
    for line in sys.stdin:
        path = Path(line.rstrip('\n'))
        if path.suffix != '.deb' or not path.is_file():
            raise ValueError('Invalid APT transaction archive')
        name = checksum(path) + '.deb'
        if replay:
            if not (folder / 'repo' / name).is_file():
                raise ValueError('APT selected an archive outside the frozen transaction: ' + path.name)
            (folder / name).touch()
        else:
            target = folder / name
            if not target.exists():
                with tempfile.NamedTemporaryFile(dir=folder) as tmp:
                    shutil.copyfile(path, tmp.name)
                    os.link(tmp.name, target)


def local_repository(root, step, expected):
    repo = Path(__file__).parent / 'apt-archives' / step
    archives = sorted(repo.glob('*.deb'))
    if repo.is_symlink() or (repo / 'receipt.json').is_symlink():
        raise ValueError('Invalid frozen APT repository')
    content = verified_receipt(repo, step, [p.name for p in archives])
    if hashlib.sha256(content).hexdigest() != expected:
        raise ValueError('Frozen APT archive set differs from the installation receipt')
    # Derive the index from the verified control records. No remote repository
    # or global APT trust setting is changed. Only this private file source is used.
    (root / 'repo').mkdir()
    with (root / 'repo/Packages').open('wb') as index:
        for archive in archives:
            if archive.is_symlink() or checksum(archive) + '.deb' != archive.name:
                raise ValueError('Frozen APT archive checksum mismatch: ' + archive.name)
            (root / 'repo' / archive.name).symlink_to(archive)
            control = subprocess.check_output(['dpkg-deb', '--field', str(archive)])
            index.write(control.rstrip() + b'\n')
            index.write(('Filename: ./' + archive.name + '\nSize: ' + str(archive.stat().st_size)
                         + '\nSHA256: ' + archive.stem + '\n\n').encode())
    (root / 'sources.list').write_text('deb [trusted=yes] file:' + str(root / 'repo') + ' ./\n')
    (root / 'lists/partial').mkdir(parents=True)
    return {p.name for p in archives}


def run(step, expected, script):
    if not re.fullmatch('[a-f0-9]{64}', step):
        raise ValueError('Invalid APT installation step')
    with tempfile.TemporaryDirectory(prefix='rea-apt-', dir='/tmp') as directory:
        root = Path(directory)
        settings = ''
        if expected:
            folder = root
            required = local_repository(root, step, expected)
            settings = (f'Dir::Etc::sourcelist "{root}/sources.list";\n'
                        'Dir::Etc::sourceparts "-";\n'
                        f'Dir::State::lists "{root}/lists";\n'
                        'Dir::Cache::pkgcache "";\nDir::Cache::srcpkgcache "";\n')
        else:
            # Preserve any archives from an earlier partial transaction when
            # the controller retries the same step in this container.
            folder = Path('/opt/env-agent-apt') / step
            folder.mkdir(parents=True, exist_ok=True)
            before = installed_packages()
        argv = [sys.executable, '-I', '-S', __file__, '--check' if expected else '--save', str(folder)]
        settings += 'DPkg::Pre-Install-Pkgs { "' + ' '.join(map(shlex.quote, argv)) + '"; };\n'
        config = root / 'apt.conf'
        prior = os.environ.get('APT_CONFIG')
        config.write_bytes((Path(prior).read_bytes() + b'\n' if prior else b'') + settings.encode())
        env = dict(os.environ, APT_CONFIG=str(config))
        if expected:
            # A literal install may rely on an update from an earlier step.
            subprocess.run(['apt-get', '-qq', 'update'], env=env, check=True)
        result = subprocess.run(['/bin/bash', '-euo', 'pipefail', '-c', script], env=env)
        if result.returncode:
            return result.returncode
        used = {p.name for p in folder.glob('*.deb')}
        if expected:
            if used != required:
                raise ValueError('APT did not install the complete frozen transaction')
        else:
            inventory = observed_inventory(folder, used, before)
            (folder / 'receipt.json').write_bytes(receipt(step, used, inventory))
        return 0


if __name__ == '__main__':
    if sys.argv[1] in ('--save', '--check'):
        inspect_transaction(Path(sys.argv[2]), sys.argv[1] == '--check')
    else:
        sys.exit(run(*sys.argv[1:]))
