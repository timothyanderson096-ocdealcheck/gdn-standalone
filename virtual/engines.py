"""Fetch the existing public source archives by exact release and digest."""
import hashlib
from pathlib import Path
import subprocess
import sys
sys.path.insert(0, 'files')
from demo import DIGEST

Path('releases').mkdir(exist_ok=True)
for n, expected in DIGEST.items():
    version = f'0.4.5rc{n}'
    dest = Path('releases') / f'GDN_{version}_source.zip'
    if not dest.exists():
        url = 'https://github.com/timothyanderson096-ocdealcheck/gdn-standalone/releases/download/'
        subprocess.run(['curl', '-fsSL', '--retry', '3', '--max-time', '90', url+'v'+version+'/'+dest.name, '-o', str(dest)], check=True)
    if hashlib.sha256(dest.read_bytes()).hexdigest() != expected:
        raise SystemExit(f'Unexpected source ZIP for {version}')
    print('Verified', dest)

