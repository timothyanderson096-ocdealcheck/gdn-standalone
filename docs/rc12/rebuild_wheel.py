import base64,hashlib,sys,zipfile
from pathlib import Path
def wheel(source, out):
    prefix='gdn-standalone-0.4.5rc12/'
    info='gdn_standalone-0.4.5rc12.dist-info/'
    with zipfile.ZipFile(source) as src, zipfile.ZipFile(out, 'x', compression=zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        records=[]
        def put(name,data,mode=0o100644):
            zi=zipfile.ZipInfo(name, (2026,12,14,0,0,0))
            zi.external_attr=mode<<16
            zi.compress_type=zipfile.ZIP_DEFLATED
            z.writestr(zi,data,compresslevel=6)
            records.append(name+',sha256='+base64.urlsafe_b64encode(hashlib.sha256(data).digest()).decode().rstrip('=')+','+str(len(data))+'\n')
        def read(name): return src.read(prefix+name)
        def names(folder): return sorted(n[len(prefix):] for n in src.namelist() if n.startswith(prefix+folder))
        for n in names('gdn_agent/'):
            if n.endswith('.py'): put(n,read(n))
        for n in ['LICENSE','NOTICE']: put(info+'licenses/'+n,read(n))
        for n in names('review_demo/'):
            if n.endswith('.py') or n in ('review_demo/local-model.example.json','review_demo/profile.json'): put(n,read(n))
        put(info+'METADATA',b'Metadata-Version: 2.4\nName: gdn-standalone\nVersion: 0.4.5rc12\nSummary: Engineering verification controller (Phase One developer preview)\nAuthor: Timothy Anderson\nLicense-Expression: Apache-2.0\nRequires-Python: >=3.11\nDescription-Content-Type: text/markdown\nLicense-File: LICENSE\nLicense-File: NOTICE\nDynamic: license-file\n\n'+read('README.md'))
        put(info+'WHEEL',b'Wheel-Version: 1.0\nGenerator: setuptools (82.0.1)\nRoot-Is-Purelib: true\nTag: py3-none-any\n\n')
        put(info+'entry_points.txt',b'[console_scripts]\ngdn = gdn_agent.cli:main\n')
        put(info+'top_level.txt',b'gdn_agent\nreview_demo\n')
        put(info+'RECORD',(''.join(records)+info+'RECORD,,\n').encode(),0o100664)
if __name__=='__main__':
    wheel(Path(sys.argv[1]),Path(sys.argv[2]))
