#!/bin/bash
set -eu
source tools.sh
exec qemu-system-x86_64 -L "$PWD"/host/usr/share/qemu -m 1024 -smp 2 -cpu max -machine pc,accel=tcg -nic none -vga std -display none -monitor stdio -serial file:log -no-reboot "$@"
