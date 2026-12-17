"""Assemble one offline HTML application with a fresh in-memory Linux guest per run."""
import base64
import html
from pathlib import Path as P
import subprocess as sp
import zipfile
import io

virtual = P('../virtual')
bios = virtual / 'host/usr/share/seabios'
P('guest/init').chmod(0o755)
files = sorted(P('guest').iterdir())
assert {p.name for p in files} == {'init', 'adapter.py', 'boot.py', 'check.py', 'run_rc12.py'}
cpio = sp.run(['../../virtual/host/usr/bin/cpio', '--quiet', '-o', '--owner=0:0', '-H', 'newc'],
              input=''.join(p.name + '\n' for p in files).encode(), cwd='guest', check=True, stdout=sp.PIPE)
app = sp.run(['zstd', '-q', '-3', '-c'], input=cpio.stdout, check=True, stdout=sp.PIPE).stdout
vendor = P('vendor')
engine = P('runtime/gdn-standalone-0.4.5rc12')
notices = [engine / 'NOTICE', engine / 'LICENSE', vendor / 'LICENSE', vendor / 'LICENSE.MIT',
           vendor / 'SoftFloat.txt', virtual / 'host/usr/share/doc/seabios/copyright']
licences = io.BytesIO()
with zipfile.ZipFile(licences, 'w', zipfile.ZIP_DEFLATED) as z:
    for p in notices:
        z.write(p, str(p).removeprefix('../'))
    for p in sorted(list(P('runtime/usr/share/doc').glob('*/copyright')) + list(P('runtime/usr/share/common-licenses').glob('*'))):
        if p.is_file():
            z.write(p, str(p))
    z.writestr('v86-zstd.txt', 'Copyright (c) 2016-2020, Yann Collet, Facebook, Inc.\nAll rights reserved.\n' +
               P('runtime/usr/share/doc/libzstd1/copyright').read_text().split('\nLicense: BSD-3-clause\n')[-1].split('\n\n')[0])

assets = {'emulator': (vendor / 'libv86.js').read_bytes() + b'\n' + P('vm.js').read_bytes(),
          'wasm': (vendor / 'v86.wasm').read_bytes(), 'bios': (bios / 'bios.bin').read_bytes(),
          'video': (bios / 'vgabios-stdvga.bin').read_bytes(), 'kernel': (virtual / 'image/linux').read_bytes(),
          'ram': P('runtime.zst').read_bytes() + app, 'licences': licences.getvalue()}
page = P('index.html').read_text().replace('@@STYLE@@', P('style.css').read_text())
page = page.replace('@@NOTICE@@', html.escape('\n\n'.join(p.read_text() for p in notices[2:5])))
logic = P('launch.js').read_text() + '\n' + P('ui.js').read_text()
assert '</script' not in logic.lower() and '@@ASSETS@@' in page
page = page.replace('@@SCRIPT@@', logic)
head, foot = page.split('@@ASSETS@@')
with P('../GDN-RC12.html').open('wb') as f:
    f.write(head.encode())
    for name, blob in assets.items():
        f.write(f'<script type="application/octet-stream" id="bin-{name}">'.encode())
        f.write(base64.b64encode(blob))
        f.write(b'</script>\n')
    f.write(foot.encode())
print('Built GDN-RC12.html', P('../GDN-RC12.html').stat().st_size)
