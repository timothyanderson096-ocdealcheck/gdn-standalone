#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
if [ -e root ] || [ -e base.zst ]; then echo "Extract a fresh copy of the build kit before rebuilding." >&2; exit 1; fi
mkdir -p deb repo image
python3 -B engines.py
python3 fetch.py $(cat guestlist hostlist)
python3 extract.py
ln -sf "$PWD"/host/usr/share/seabios/*bin host/usr/share/qemu/
bash assemble.sh
source tools.sh
qemu-img convert -f raw -O vmdk -o subformat=streamOptimized,adapter_type=ide vm.raw GDN-disk001.vmdk
python3 package.py
qemu-img compare -f raw -F vmdk vm.raw testova/GDN-disk001.vmdk
