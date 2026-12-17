#!/bin/bash
# Run in a fresh source checkout on amd64 Linux.
set -euo pipefail
cd "$(dirname "$0")"
python3 -B vendor.py
(
  cd ../virtual
  mkdir -p deb repo image
  python3 -B engines.py
  python3 -B fetch.py $(cat guestlist) seabios syslinux syslinux-common cpio
  python3 -B extract.py
  python3 -B root.py
  cp guest/boot/vmlinuz-* image/linux
)
bash prebuild.sh
python3 -B pack.py
