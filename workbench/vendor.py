"""Pin v86_64 release assets. The offline source kit includes these inputs."""
from pathlib import Path
import hashlib
import subprocess
import tarfile

commit = 'c394574477b57eadfc859f593b4aecb08fa37cb6'
url = 'https://github.com/portlandhodl/v86_64/releases/download/latest/'
items = {
    'libv86.js': ('135db10e8b0e045747d8962664f0dfd9260f1f7ee6483b8396cdde29bb2a9be7', url + 'libv86.js'),
    'v86.wasm': ('fc9e655c68eaf8aed50ccf987897bfb211ae793832b498a6d9c6a4733618ad2b', url + 'v86.wasm'),
    'true.tgz': ('6585d3bea64ea07b94417033ecaec85630a2cd32e452fa9b5e4016ccbfcc7edc',
                 'https://codeload.github.com/portlandhodl/v86_64/tar.gz/' + commit)
}
directory = Path('vendor')
directory.mkdir(exist_ok=True)
for name, (digest, remote) in items.items():
    dest = directory / name
    if not dest.exists():
        subprocess.run(['curl', '-fLsS', '--retry', '4', '--max-time', '120', remote, '-o', str(dest)], check=True)
    if hashlib.sha256(dest.read_bytes()).hexdigest() != digest:
        raise SystemExit('Upstream input differs. Use the matching release build kit for ' + name)
with tarfile.open(directory / 'true.tgz') as tar:
    def read(path):
        return tar.extractfile('v86_64-' + commit + '/' + path).read().decode()
    for name in ['LICENSE', 'LICENSE.MIT']:
        (directory / name).write_text(read(name))
    softfloat = read('lib/softfloat/softfloat.c').split('*/', 2)[1]
    if 'The Regents' not in softfloat or 'LIABILITY' not in softfloat:
        raise SystemExit('SoftFloat notice missing')
    (directory / 'SoftFloat.txt').write_text(softfloat + '*/\n')
