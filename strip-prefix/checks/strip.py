"""Checks for the strip-prefix mod of restic.

  python3 strip.py strip   the new option: backup --strip-prefix DIR stores DIR as / and records the stripped paths
  python3 strip.py stock   what must not change: a backup without the option keeps the full paths

A temporary folder stands in for an LVM/ZFS snapshot of a system, mounted at two different places. No network.
restic is $RESTIC_BIN or $MODJOLT_BUILD/restic.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

RESTIC = os.environ.get('RESTIC_BIN') or str(Path(os.environ.get('MODJOLT_BUILD', '.')) / 'restic')
REPO_PHRASE = 'throwaway-repo-for-this-check'  # a temporary repository, deleted after the check


def fail(msg):
    print('FAIL: ' + msg)
    sys.exit(1)


def ok(msg):
    print('ok: ' + msg)


class World:
    def __init__(self):
        self.root = Path(os.path.realpath(tempfile.mkdtemp(prefix='strip-')))
        self.env = {**os.environ, 'RESTIC_PASSWORD': REPO_PHRASE, 'RESTIC_REPOSITORY': str(self.root / 'repo'),
                    'RESTIC_CACHE_DIR': str(self.root / 'cache'), 'HOME': str(self.root)}
        self.run('init')
        # the "snapshot of the system", mounted at mnt/snap1
        self.snap1 = self.root / 'mnt' / 'snap1'
        (self.snap1 / 'home' / 'me' / 'sub').mkdir(parents=True)
        (self.snap1 / 'home' / 'me' / 'a.txt').write_text('a\n')
        (self.snap1 / 'home' / 'me' / 'sub' / 'b.txt').write_text('b\n')
        (self.snap1 / 'etc').mkdir()
        (self.snap1 / 'etc' / 'hostname').write_text('box\n')

    def run(self, *args, check=True):
        r = subprocess.run([RESTIC, '--no-lock', *args] if args[0] in ('ls',) else [RESTIC, *args],
                           env=self.env, capture_output=True, text=True)
        if check and r.returncode != 0:
            fail(f'restic {" ".join(args)} exited {r.returncode}: {r.stderr[-600:]}')
        return r

    def backup(self, *args):
        r = self.run('backup', '--json', '--host', 'box', *args, check=False)
        if r.returncode == 3:
            # exit 3: snapshot made, some items unreadable. Allowed only for folders above the test folder (the
            # sandbox that runs the checks may refuse their extended attributes); anything inside it is a failure.
            errs = [json.loads(l) for l in r.stdout.splitlines() + r.stderr.splitlines() if '"message_type":"error"' in l]
            inside = [e for e in errs if str(self.root) in e.get('item', '') or not e.get('item')]
            if inside or not errs:
                fail(f'restic backup could not read items inside the test folder: {r.stderr[-600:]}')
        elif r.returncode != 0:
            fail(f'restic backup exited {r.returncode}: {r.stderr[-600:]}')
        out = r.stdout
        return [json.loads(l) for l in out.splitlines() if '"summary"' in l][0]

    def snapshot(self, sid):
        return [s for s in json.loads(self.run('snapshots', '--json').stdout) if s['id'].startswith(sid) or s['short_id'] == sid][0]

    def ls(self, sid):
        out = self.run('ls', '--json', sid).stdout
        return sorted(json.loads(l)['path'] for l in out.splitlines() if '"node"' in l and '"path"' in l)

    def close(self):
        shutil.rmtree(self.root, ignore_errors=True)


def strip():
    w = World()
    try:
        s1 = w.backup('--strip-prefix', str(w.snap1), str(w.snap1))
        files = w.ls(s1['snapshot_id'])
        want = ['/etc', '/etc/hostname', '/home', '/home/me', '/home/me/a.txt', '/home/me/sub', '/home/me/sub/b.txt']
        if files != want:
            fail(f'with --strip-prefix the snapshot should hold the files as on the system, got {files}')
        paths = w.snapshot(s1['snapshot_id'])['paths']
        if paths != ['/']:
            fail(f"the snapshot's paths should be ['/'], got {paths}")
        ok('backup --strip-prefix mnt/snap1 mnt/snap1: files are stored as /etc/hostname, /home/me/a.txt; paths are [/]')

        # the next night the snapshot is mounted somewhere else; the files did not change
        snap2 = w.root / 'mnt' / 'snap2'
        shutil.copytree(w.snap1, snap2, copy_function=shutil.copy2)
        for d, _, fs in os.walk(w.snap1):
            for name in [*fs, '.']:
                src = Path(d) / name
                st = src.stat()
                os.utime(snap2 / src.relative_to(w.snap1), ns=(st.st_atime_ns, st.st_mtime_ns))
        # a real LVM/ZFS snapshot keeps inode numbers; this copy cannot, so restic is told to ignore them
        s2 = w.backup('--ignore-inode', '--ignore-ctime', '--strip-prefix', str(snap2), str(snap2))
        if s2.get('files_unmodified') != 3 or s2.get('files_new') != 0:
            fail(f'the second backup from another mount point should find the first as its parent (3 unmodified, 0 new), got {s2}')
        ok('a backup of the same files mounted at mnt/snap2 finds the first one as parent: 3 files unmodified, 0 new')

        s3 = w.backup('--strip-prefix', str(w.snap1), str(w.snap1 / 'home' / 'me'))
        if w.snapshot(s3['snapshot_id'])['paths'] != ['/home/me'] or '/home/me/a.txt' not in w.ls(s3['snapshot_id']):
            fail('a target below the prefix should be stored and recorded as /home/me')
        ok('a target below the prefix (mnt/snap1/home/me) is stored and recorded as /home/me')

        w.run('restore', s1['snapshot_id'], '--target', str(w.root / 'out'))
        if (w.root / 'out' / 'home' / 'me' / 'a.txt').read_text() != 'a\n':
            fail('restore did not put home/me/a.txt in the target')
        ok('restore puts the files back as home/me/a.txt under the target')

        r = w.run('backup', '--strip-prefix', str(w.snap1 / 'etc'), str(w.snap1 / 'home'), check=False)
        if r.returncode == 0 or 'strip-prefix' not in r.stderr:
            fail(f'a target outside the prefix must be refused with a message about --strip-prefix: {r.returncode} {r.stderr[-300:]}')
        ok('a target outside the prefix is refused: ' + r.stderr.strip().splitlines()[-1][:120])
        print('OK: backup --strip-prefix stores files as if the prefix were /, and finds its parent from any mount point')
    finally:
        w.close()


def stock():
    w = World()
    try:
        s = w.backup(str(w.snap1))
        paths = w.snapshot(s['snapshot_id'])['paths']
        if paths != [str(w.snap1)]:
            fail(f'without the option the snapshot paths should be the full path, got {paths}')
        if str(w.snap1 / 'home' / 'me' / 'a.txt') not in w.ls(s['snapshot_id']):
            fail('without the option the files should keep their full paths')
        ok('without --strip-prefix: paths and files keep the full mount path, as before')
        print('OK: backups without the option are unchanged')
    finally:
        w.close()


if __name__ == '__main__':
    {'strip': strip, 'stock': stock}[sys.argv[1]]()
