# restic, with backup --strip-prefix

<!-- modjolt:generated start -->
<img src="images/modjolt-mark.png" alt="ModJolt" width="160">

**Official [ModJolt](https://github.com/modjolt/modjolt) mod.** ModJolt: you describe the feature you want in an app, Claude Code builds it, and ModJolt keeps it working when the app updates. Not endorsed by restic's maintainers.

![A terminal: restic backup with --strip-prefix stores /tmp/backup-snapshot as /, so restic ls shows /etc/hostname and /home/amy/notes.txt; after the folder moves to /tmp/snapshot-tuesday the next backup uses the first as parent with 3 files unmodified, and both snapshots list / as their path](images/strip-prefix.png)

Back up a filesystem snapshot (LVM, ZFS, btrfs) mounted at `/mnt/backup-snapshot` and store it as if it were the live system: `restic backup --strip-prefix /mnt/backup-snapshot /mnt/backup-snapshot` keeps `/home/amy/notes.txt` as `/home/amy/notes.txt`, not `/mnt/backup-snapshot/home/amy/notes.txt`. The snapshot's path is recorded as `/`, so the next backup finds its parent even when the snapshot is mounted somewhere else, and only reads what changed. For [restic](https://github.com/restic/restic) 0.20.0.

**Get it.** One `restic` binary, next to yours or in place of it; your repositories stay readable by stock restic. On Linux x64:

```bash
curl -fsSL https://github.com/modjolt/restic-strip-prefix/releases/download/v1/restic_strip-prefix_linux_amd64.tar.gz | tar xz && ./restic/restic version
```

[All downloads](https://github.com/modjolt/restic-strip-prefix/releases/latest): Linux x64, ARM64 and ARMv7, macOS Apple silicon and Intel.

**Asked for in** [restic #2092](https://github.com/restic/restic/issues/2092) ([our answer](https://github.com/restic/restic/issues/2092#issuecomment-7838915342)).

## Install

**Runs on macOS.** Not tried on Linux yet.

**1.** Once, in Claude Code:

```text
/plugin install modjolt --marketplace modjolt/modjolt
```

**2.** Paste:

```text
Give me restic/restic with this exact mod: https://github.com/modjolt/restic-strip-prefix/tree/a1fd43f006b3f54abeef72a87a8644946eba9b45/strip-prefix and nothing else. Use ModJolt from its Claude Code plugin; if ModJolt is not installed, stop and ask me to run /plugin install modjolt --marketplace modjolt/modjolt first. Use a fresh copy of the restic version the mod names. Show me what the mod changes and stop for my own approval before any third-party code runs. Then open the working app.
```

Nothing from the mod runs until you approve it in your own terminal. The link is pinned to commit `a1fd43f006b3f54abeef72a87a8644946eba9b45`.

## What it does and does not do

`restic backup` gets one option, `--strip-prefix DIR`.

- Files below `DIR` are stored as if `DIR` were `/`. Backing up `DIR` itself gives a snapshot whose path is `/`.
- A target below `DIR`, such as `/mnt/backup-snapshot/home`, is stored and recorded as `/home`.
- The parent snapshot is looked up by the stripped paths, so a new mount point each night still finds the last backup.
- A target outside `DIR` is refused with a message, and nothing is saved.
- Exclude patterns still match the paths as they are on disk.
- Restore, `ls`, `find`, `diff` and `mount` see the stripped paths, with nothing new to learn.

Limits: not on Windows, and not together with `--stdin`. A real filesystem snapshot keeps inode numbers between mounts; if yours does not (for example a fresh copy), add `--ignore-inode` so unchanged files are not read again. It is the design a restic maintainer suggested in the thread (an option on `backup`); earlier attempts were [#3200](https://github.com/restic/restic/pull/3200) (`--set-path`) and [#4604](https://github.com/restic/restic/pull/4604) (`rewrite`). With this mod you do not need the bind-mount or chroot workarounds from the thread.

**Create.** Ask Claude to extend this mod and keep these checks. That stays on your machine until you share it.

**Share.** A mod you publish is a community mod under your name. It is not an official ModJolt mod.

## Checks and the tested code

| | Application runtime | Check record |
|---|---|---|
| macOS | Native. | 2026-12-18, on a Mac. Code: restic v0.20.0, mod tree `a1fd43f006b3f54abeef72a87a8644946eba9b45`. Evidence: `strip-prefix/images/strip-prefix.png` in that tree. Checks: `strip-prefix` and `stock-unchanged`. |
| Linux | The app can run on Linux. | Not recorded. |

Needs Go 1.26 or newer. The checks need Python 3.8 or newer. The download at the top needs neither Go nor ModJolt.

## Licence

Independent mod, not endorsed by restic's maintainers; the code change follows restic's BSD-2-Clause licence ([UPSTREAM-LICENSE](strip-prefix/UPSTREAM-LICENSE)); this repository's own files (checks, docs) are MIT ([LICENSE](LICENSE)).

Made with [ModJolt](https://github.com/modjolt/modjolt). Make the feature. Keep the change. Share the feature, not the fork.
<!-- modjolt:generated end -->
