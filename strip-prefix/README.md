<!-- modjolt:generated start -->

# restic/restic: restic backup --strip-prefix DIR: files under DIR are stored in the snapshot…

**Author not named**

A community mod. Not reviewed by ModJolt. Not endorsed by restic.

restic backup --strip-prefix DIR: files under DIR are stored in the snapshot as if DIR were /, and the snapshot's paths record the stripped paths, so backups of an LVM/ZFS/btrfs snapshot mounted anywhere look like the live system and find their parent

![A terminal: restic backup with --strip-prefix stores /tmp/backup-snapshot as /, so restic ls shows /etc/hostname and /home/amy/notes.txt; after the folder moves to /tmp/snapshot-tuesday the next backu](evidence/strip-prefix.png)

_A terminal: restic backup with --strip-prefix stores /tmp/backup-snapshot as /, so restic ls shows /etc/hostname and /home/amy/notes.txt; after the folder moves to /tmp/snapshot-tuesday the next backu (mod content `87f0b924ec69`, 2026-12-18)._

## Use

**1.** Once, in Claude Code:

```text
/plugin install modjolt --marketplace modjolt/modjolt
```

**2.** There is no link to paste. The request appears when the mod is published. Until then this copy is the mod.

To run it yourself: approve it in your own terminal, then `modjolt use`.

Nothing from the mod runs until you approve it in your own terminal. ModJolt is tested with Node.js 20, 22 and 24.

## Share

Nothing is sent until you approve a publish plan in your own terminal. The repository would be under your GitHub account. The description would not call it an official ModJolt mod.

## Where it runs, and what was checked

| | Application runtime | Check record |
|---|---|---|
| macOS | Native. The checks ran the app on the host. | Code: commit `9c88ff768f10` (from tag `v0.20.0`), mod content `87f0b924ec69`. Environment: macOS 27.3 (Apple silicon), on the host. Checks: strip-prefix passed, stock-unchanged passed. Date: 2026-12-18. ModJolt 0.4.0-rc.6. |
| Linux | Not recorded. | Not recorded. |

ModJolt has not reviewed this mod. The author's own verification is not assumed: ModJolt runs every check again on your machine when you import it.

## What it does and does not do

It changes these files of restic/restic at commit `9c88ff768f10` (from tag `v0.20.0`):

- `changelog/unreleased/issue-2092`
- `cmd/restic/cmd_backup.go`
- `doc/040_backup.rst`
- `internal/archiver/archiver.go`
- `internal/archiver/archiver_test.go`
- `internal/archiver/scanner.go`
- `internal/archiver/tree.go`
- `internal/archiver/tree_test.go`

| Check | What it shows | Command |
|---|---|---|
| `strip-prefix` | proof: failed without the mod, passed with it | `python3 "$MODJOLT_CHECKS/strip.py" strip` |
| `stock-unchanged` | guard: passed with and without the mod | `python3 "$MODJOLT_CHECKS/strip.py" stock` |

Flagged by the automatic screen (shown again before you approve):

- names a new network address: github.com (changelog/unreleased/issue-2092)

It does not touch your existing copies of restic or their data: your agent fetches a fresh copy. Undo restores code, not data the app stored while the mod ran. A check proves the behaviour it tests, not that the code is safe.

**Safety.** Someone else's code. Its checks, dependency install and build then run in the operating system's sandbox and with no network (the dependency download alone reaches package hosts, pinned by the lock file, and runs nothing; the rest of the install and builds then run sandboxed without network). The app then runs with your own rights.

## Licence

- Upstream: [restic/restic](https://github.com/restic/restic), BSD; its licence file: [UPSTREAM-LICENSE](UPSTREAM-LICENSE) (`LICENSE`). The change follows the upstream licence.
- This repository's own files (checks, docs) are MIT ([LICENSE](LICENSE)), unless their creator says otherwise.
- Independent of the restic/restic project. Licence notices stay if the credit below is removed.

<!-- modjolt:generated end -->

Made with [ModJolt](https://github.com/modjolt/modjolt). This line may be removed. The licence notice stays.
