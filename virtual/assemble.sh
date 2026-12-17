#!/bin/bash
set -euo pipefail
source tools.sh
mkdir -p image
chmod 755 files/init
if [ ! -f base.zst ]; then
 python3 root.py
 (cd root;find . -print0 |LC_ALL=C sort -z|cpio -o -0 --owner=0:0 -H newc --quiet |zstd -4 -T3 -o ../base.zst -f)
fi
(cd files;find . -print0|LC_ALL=C sort -z|cpio -o -0 --owner=0:0 -H newc --quiet |zstd -3 -q -o ../app.zst -f)
cat base.zst app.zst >image/initrd
cp guest/boot/vmlinuz-* image/linux
cat >image/syslinux.cfg <<'EOF'
DEFAULT gdn
PROMPT 0
TIMEOUT 1
LABEL gdn
  SAY OC Labs  /  Starting the offline GDN demonstration...
  KERNEL linux
  APPEND initrd=initrd vga=792 quiet vt.global_cursor_default=0 consoleblank=0 loglevel=3 console=tty0 panic=0
EOF
dd if=/dev/zero of=vm.raw bs=1M count=0 seek=80 status=none
python3 - <<'PY'
import struct
with open('vm.raw','r+b') as f:
 f.write(open('host/usr/lib/syslinux/mbr/mbr.bin','rb').read()[:440])
 f.seek(446)
 f.write(struct.pack('<B3sB3sII',128,b'\x20\x21\x00',14,b'\xfe\xff\xff',2048,80*2048-2048))
 f.seek(510);f.write(b'\x55\xaa')
PY
mformat -i vm.raw@@1048576 -H 2048 -h 255 -s 63 -T 161792 -v GDN_DEMO ::
syslinux -i -t 1048576 vm.raw
mcopy -i vm.raw@@1048576 image/{linux,initrd,syslinux.cfg} ::
