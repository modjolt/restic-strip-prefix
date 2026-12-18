#!/usr/bin/env bash
# Tries a download on this system: unpacks it, checks its version, and runs the mod's two checks with it.
# Usage: build/try.sh <folder with the downloads>
set -euo pipefail
dist=$(cd "$1" && pwd); here=$(cd "$(dirname "$0")/.." && pwd); work=$(mktemp -d)
case "$(uname -s)/$(uname -m)" in
  Linux/x86_64) f=restic_strip-prefix_linux_amd64 ;;
  Linux/aarch64) f=restic_strip-prefix_linux_arm64 ;;
  Darwin/x86_64) f=restic_strip-prefix_darwin_amd64 ;;
  Darwin/arm64) f=restic_strip-prefix_darwin_arm64 ;;
  *) echo "no download for $(uname -s)/$(uname -m)"; exit 1 ;;
esac
tar -xzf "$dist/$f.tar.gz" -C "$work"
v=$("$work/restic/restic" version); echo "$v"
grep -qF 'restic 0.20.0-modjolt.1 ' <<< "$v"
"$work/restic/restic" backup --help | grep -F -- '--strip-prefix'
export RESTIC_BIN="$work/restic/restic"
python3 "$here/strip-prefix/checks/strip.py" strip
python3 "$here/strip-prefix/checks/strip.py" stock
