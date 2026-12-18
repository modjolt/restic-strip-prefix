restic 0.20.0 with one change: `restic backup --strip-prefix DIR` stores the files below `DIR` as if `DIR` were `/`, and records the snapshot's paths without it. Back up an LVM, ZFS or btrfs snapshot mounted anywhere, and the next backup still finds its parent. See [the mod's page](https://github.com/modjolt/restic-strip-prefix) for what it does and does not do.

Built from restic's source at v0.20.0 (`9c88ff76`) and [the patch in this repository](https://github.com/modjolt/restic-strip-prefix/blob/main/strip-prefix/patch.diff) by [a public workflow](https://github.com/modjolt/restic-strip-prefix/blob/main/.github/workflows/release.yml), which runs restic's own tests for the changed code, then the mod's checks with each download on Linux x64, Linux ARM64 and macOS Intel. The macOS Apple silicon file was tried the same way on an Apple silicon Mac by hand, because GitHub had no Apple silicon runners free on release day. The ARMv7 file (Raspberry Pi with a 32-bit system) is built the same way but not tried. `gh attestation verify <file> --repo modjolt/restic-strip-prefix` shows where a file was built.

| File | For |
|---|---|
| `restic_strip-prefix_linux_amd64.tar.gz` | Linux, x64 |
| `restic_strip-prefix_linux_arm64.tar.gz` | Linux, ARM64 (Raspberry Pi with a 64-bit system, ARM servers) |
| `restic_strip-prefix_linux_armv7.tar.gz` | Linux, ARMv7 |
| `restic_strip-prefix_darwin_arm64.tar.gz` | macOS, Apple silicon |
| `restic_strip-prefix_darwin_amd64.tar.gz` | macOS, Intel |

Put this `restic` next to yours or in place of it; repositories stay fully compatible with stock restic in both directions, since the option only changes which paths a new snapshot records. `restic version` says `0.20.0-modjolt.1`. There is no Windows build: the option is not available on Windows.

On a Mac, a file downloaded in a browser needs `xattr -d com.apple.quarantine restic` before it starts.

Not made or endorsed by restic's maintainers. restic is BSD-2-Clause; the source of this build is restic v0.20.0 plus the patch linked above.
