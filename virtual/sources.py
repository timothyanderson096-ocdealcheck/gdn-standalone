"""Collect unmodified Debian source packages for the VM, including kernel and bootloader."""
import concurrent.futures as cf
import hashlib, json, subprocess, tarfile
from pathlib import Path
def valid(p, h, n):
    if not p.exists() or p.stat().st_size!=n: return False
    with p.open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()==h
def get(item):
    path,(h,n)=item
    p=Path('sources')/path
    p.parent.mkdir(parents=True, exist_ok=True)
    if valid(p,h,n): return p
    for mirror in ('https://deb.debian.org/debian/', 'https://ftp.debian.org/debian/', 'https://snapshot.debian.org/archive/debian/20261122T000000Z/'):
        part=p.with_suffix(p.suffix+'.part')
        rc=subprocess.call(['curl','-fsL','--max-time','240','--connect-timeout','15',mirror+path,'-o',str(part)])
        if rc==0 and valid(part,h,n):
            part.replace(p)
            return p
    print('Missing',path,flush=True)
    return None
if __name__=='__main__':
    manifest=json.loads(Path('sources.json').read_text())
    with cf.ThreadPoolExecutor(max_workers=6) as ex:
        files=list(ex.map(get,manifest.items()))
    if not all(files):raise SystemExit('Source set incomplete')
    with tarfile.open('../GDN-Debian-Sources.tar','w') as archive:
        for p in sorted(files):
            archive.add(p)
        archive.add('sources.json')
    print(len(files),'source files verified')

