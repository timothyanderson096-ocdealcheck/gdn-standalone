"""Collect every matching guest source including SeaBIOS, plus the tested build kit."""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import zipfile

virtual = Path('../virtual')
src = Path('debian')
src.mkdir(exist_ok=True)
manifest = json.loads((virtual / 'sources.json').read_text())
manifest.update(json.loads(Path('sources-extra.json').read_text()))
(src / 'sources.json').write_text(json.dumps(manifest, sort_keys=True, indent=1))
shutil.copy2(virtual / 'sources.py', src)
subprocess.run(['python3', 'sources.py'], cwd=src, check=True)
archive = Path('../GDN-Debian-Sources.tar')
shutil.move('GDN-Debian-Sources.tar', archive)
kit = Path('../GDN-RC12-Build.zip')
with zipfile.ZipFile(kit, 'w', compression=zipfile.ZIP_DEFLATED) as z:
    for line in Path('contents.txt').read_text().splitlines():
        z.write(line, 'workbench/' + line)
    for line in (virtual/'contents.txt').read_text().splitlines():
        z.write(virtual/line, 'virtual/' + line)
    for path in (virtual / 'releases').glob('*_source.zip'):
        z.write(path,'virtual/releases/' + path.name)
    for path in Path('vendor').iterdir():
        if path.is_file():
            z.write(path,'workbench/vendor/' + path.name)
    z.write('../LICENSE','LICENSE')
    z.write('browser-test.log','workbench/browser-test.log')
    for path in Path('runtime/usr/share/doc').glob('*/copyright'):
        if path.is_file():
            z.write(path,'notices/' + path.parent.name + '/copyright')
    z.write(virtual/'host/usr/share/doc/seabios/copyright','notices/seabios/copyright')
    for p in Path('runtime/usr/share/common-licenses').iterdir():
        if p.is_file():
            z.write(p,'notices/common-licenses/' + p.name)
with zipfile.ZipFile(kit) as archive_file:
    if archive_file.testzip():
        raise RuntimeError('Invalid source kit')
browser = Path('../GDN-RC12.html')
portable = Path('../GDN-RC12.zip')
with zipfile.ZipFile(portable, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=2) as z:
    z.write(browser, browser.name)
with zipfile.ZipFile(portable) as z:
    assert z.read(browser.name) == browser.read_bytes()
with Path('../SHA256SUMS.txt').open('w') as sums:
    for path in (browser, portable, kit, archive):
        with path.open('rb') as f:
            print(hashlib.file_digest(f,'sha256').hexdigest(),path.name,sep='  ',file=sums)
