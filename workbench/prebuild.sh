#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
test ! -e runtime
mkdir runtime
cp -a ../virtual/root/. runtime/
python3 - <<'PY'
from pathlib import Path
import hashlib, zipfile
f=Path("runtime/pkgs/GDN_0.4.5rc12_source.zip")
assert hashlib.sha256(f.read_bytes()).hexdigest()=="2900ac8b1ceea1030f7e70d649438ca377a609a196f63e008cdafa4fff6e2563"
with zipfile.ZipFile(f) as z:
    z.extractall("runtime")
PY
# Build guest bytecode with the exact interpreter that will use it.
lib="$PWD/runtime/usr/lib/x86_64-linux-gnu"
PYTHONHOME="$PWD/runtime/usr" "$lib/ld-linux-x86-64.so.2" --library-path "$lib" runtime/usr/bin/python3 -S -B -m compileall -q -s runtime -p / --invalidation-mode timestamp runtime/usr/lib/python3.13 runtime/gdn-standalone-0.4.5rc12/gdn_agent
(cd runtime;find . -print0 | LC_ALL=C sort -z | ../../virtual/host/usr/bin/cpio --quiet -o -0 --owner=0:0 -H newc | zstd -6 -T2 -q -o ../runtime.zst -f)
