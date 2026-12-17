# GDN Linux preview · build and verification

This directory builds a graphical, offline demonstration using both unmodified GDN 0.4.5rc12 and 0.4.5rc11 public source archives. RC12 is selected first. The builder and reviewer in the example are scripted. It does not run a language model, load personal projects or publish changes.

## Try the appliance

On an Intel or AMD 64-bit PC, use Oracle VirtualBox to import **GDN-Virtual-Preview.ova**. Use legacy BIOS, the IDE boot disk, 2 CPUs, 1 GiB RAM and a VESA display. Leave networking, shared folders and clipboard integration disabled. No guest additions are needed. Verify the SHA-256 against the checksum file from the same build.

Press **Enter** to run. Press **I** to inspect the example or an arrow key to change release. From the result, **Enter** opens the evidence and then the system checks. **Esc** goes back. Capture the evidence you need before another run or shutdown. Press **Q** twice after the run to power off. Avoid saving the VM state if you want a clean restart.

The session runs as UID 1000 in a temporary filesystem. The program expects only loopback networking. The host provides isolation. These checks cannot certify the host configuration, isolation or general correctness.

## Build on Debian 13 amd64

Use a fresh checkout in a writable directory with 5 GiB free. The host needs Bash, Python 3.11+, curl, ca-certificates, dpkg-deb, binutils, zstd, coreutils, findutils and the runtime libraries for QEMU and mtools. Installing the Debian qemu-system-x86, qemu-utils, mtools and syslinux packages supplies their library dependencies. Work as an ordinary user. Inspect the scripts before executing them.

From the parent of this directory, run the following commands. The build downloads and verifies pinned packages, extracts them locally, builds a BIOS disk and compares it to the disk recovered from the OVA. It writes the OVA in the parent directory. Use a fresh parent directory to avoid overwriting earlier results.

```sh
cd virtual
bash build.sh
python3 smoke.py
```

The second command in Python boots the recovered disk in QEMU software emulation, selects both releases and checks for two passes, each with REJECT then ACCEPT. It opens both evidence views and shuts down. It can take several minutes. This check does not test a VirtualBox desktop import. Disk IDs and file timestamps can vary between builds. Use the checksums from the same build.

## Source and notices

The installer files and graphical launcher in this directory follow the repository licence. Upstream software retains its own terms. The build kit includes the GDN source archives, build scripts, guest notices and test transcript. The separate **GDN-Debian-Sources.tar** contains the matching Debian source packages, including the Linux kernel, signed kernel packaging, BusyBox and Syslinux. Keep the source files and notices available alongside the appliance.

```sh
python3 sources.py
python3 bundle.py
cd ..
sha256sum -c SHA256SUMS.txt
```

The scripts verify every source file against sources.json. The binary package manifest is repo/db. Both were derived from Debian 13.8 trixie main, signed index dated 21 November 2026. The SHA-256 values of binary-amd64/Packages.xz and source/Sources.xz are recorded below.

```text
be3d7d96a040eda0505c1808cccc67f183bbc05dff0842c50f88e6c396557412  binary-amd64/Packages.xz
b449439c113900c8607c1005f7a1ec0704d0f3b7376ba312b2150c79e4e4e06c  source/Sources.xz
```

If a mirror retires a binary, place the exact archived .deb in deb/ under its package name followed by .deb. A build kit already contains both engine source ZIPs. Use a fresh copy of the build kit for each build. To reuse the Debian source archive, extract it into an empty directory, then copy the sources directory beside sources.py. Keep the original sources.json for verification.
