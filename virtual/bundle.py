"""Collect the matching engine sources, notices, build scripts and tested manifest."""
from pathlib import Path
from hashlib import file_digest
import zipfile
import json

ova = Path('../GDN-Virtual-Preview.ova')
tar = Path('../GDN-Debian-Sources.tar')
kit = Path('../GDN-Linux-Build.zip')
log = Path('log').read_text()
for version in (12, 11):
    if f"PASS 0.4.5rc{version} CHECKS_PASSED ['REJECT', 'ACCEPT']" not in log:
        raise RuntimeError('Boot test required for both releases')
if not tar.is_file():
    raise RuntimeError('Run sources.py before bundling')

with zipfile.ZipFile(kit,'w',compression=zipfile.ZIP_DEFLATED) as z:
    def add(path, name=None):
        z.write(path, 'virtual/'+str(name or path))
    for item in Path('contents.txt').read_text().splitlines():
        add(item)
    for p in Path('releases').glob('GDN*_source.zip'):
        add(p)
    for p in Path('root/usr/share/doc').glob('*/copyright'):
        if p.is_file():
            add(p, 'notices/'+p.parent.name+'/copyright')
    for p in Path('root/usr/share/common-licenses').glob('*'):
        if p.is_file():
            add(p,'notices/common-licenses/'+p.name)
    for item in ['GDN.ovf','GDN.mf','log']:
        add(item,'tested/'+item)
with zipfile.ZipFile(kit) as archive:
    if archive.testzip() is not None: raise RuntimeError('Invalid build kit')
with Path('../SHA256SUMS.txt').open('w') as f:
    for p in (ova, kit, tar):
        with p.open('rb') as src: digest=file_digest(src,'sha256').hexdigest()
        print(digest+'  '+p.name,file=f)

