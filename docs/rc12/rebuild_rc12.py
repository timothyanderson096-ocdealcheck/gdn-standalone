import argparse, hashlib, json, subprocess, tempfile, zipfile
from pathlib import Path
BASE_SHA = '0bf43880fdc62d2ea717b7ce612305e6f136cee92bc9590ff998640d1566a8e5'
PATCH_SHA = '79327f981118149e4cfc2c6d52601a6043a68863136179ac0b97ba6d5a022f67'
MANIFEST_SHA = 'dffe860c8bcfb8c20212c263cdfa5ada59971b06758c924f280e3db926ff8645'
def digest(data):
    return hashlib.sha256(data).hexdigest()
def main():
    p = argparse.ArgumentParser()
    p.add_argument('rc11', type=Path)
    p.add_argument('patch', type=Path)
    p.add_argument('output', type=Path)
    a = p.parse_args()
    if digest(a.rc11.read_bytes()) != BASE_SHA or digest(a.patch.read_bytes()) != PATCH_SHA:
        raise SystemExit('Baseline or patch SHA-256 mismatch; refusing to build.')
    with tempfile.TemporaryDirectory() as tmp:
        with zipfile.ZipFile(a.rc11) as z:
            z.extractall(tmp)
        root = Path(tmp) / 'gdn-standalone-0.4.5rc11'
        subprocess.run(['git', 'apply', '--check', str(a.patch.resolve())], cwd=root, check=True)
        subprocess.run(['git', 'apply', str(a.patch.resolve())], cwd=root, check=True)
        manifest = {'acceptance_baseline': 'RC12-public-RC11-derived-developer-preview',
                    'controller_version': '0.4.5rc12',
                    'files': {f.relative_to(root).as_posix(): digest(f.read_bytes())
                              for f in sorted(root.rglob('*')) if f.is_file() and f.name != 'SOURCE_MANIFEST.json'}}
        data = (json.dumps(manifest, indent=2, sort_keys=True) + '\n').encode()
        if digest(data) != MANIFEST_SHA:
            raise SystemExit('Reconstructed source differs from verified RC12 manifest.')
        (root / 'SOURCE_MANIFEST.json').write_bytes(data)
        with zipfile.ZipFile(a.output, 'x', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
            for f in sorted(root.rglob('*')):
                if f.is_file():
                    zi = zipfile.ZipInfo('gdn-standalone-0.4.5rc12/' + f.relative_to(root).as_posix(), date_time=(2026,12,14,0,0,0))
                    zi.external_attr = 0o100644 << 16
                    zi.compress_type = zipfile.ZIP_DEFLATED
                    z.writestr(zi, f.read_bytes(), compresslevel=9)
    print(digest(a.output.read_bytes()), a.output)
if __name__ == '__main__':
    main()
