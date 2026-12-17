from fetch import *
import shutil,lzma,re
root=P('root')
src=P('guest')
root.mkdir(exist_ok=True)
def clone(path,dest=None):
 s=src/path; d=root/(dest or path)
 d.parent.mkdir(exist_ok=True,parents=True)
 if s.is_dir():shutil.copytree(s,d,symlinks=True,dirs_exist_ok=True)
 elif s.is_symlink():
  if not d.is_symlink():d.symlink_to(os.readlink(s))
 else:shutil.copy2(s,d)
for x in ['usr/bin','usr/share','dev','proc','sys','tmp','work','etc','run','root','app','pkgs','libmods','var/empty','usr/lib/git-core','usr/share/git-core/templates','usr/share/doc']: (root/x).mkdir(parents=True,exist_ok=True)
for k,v in {'bin':'usr/bin','sbin':'usr/bin','lib':'usr/lib','lib64':'usr/lib64','usr/bin/sh':'busybox','usr/bin/python3':'python3.13','usr/bin/python':'python3.13'}.items():
 if not (root/k).is_symlink():(root/k).symlink_to(v)
for p in ['usr/lib64','usr/lib/x86_64-linux-gnu','usr/lib/python3.13','usr/lib/python3/dist-packages/PIL','usr/bin/git','usr/bin/python3.13','usr/bin/busybox','usr/bin/unshare','usr/share/git-core/templates']:clone(p)
for f in ['DejaVuSans.ttf','DejaVuSans-Bold.ttf','DejaVuSansMono.ttf']:clone('usr/share/fonts/truetype/dejavu/'+f,'app/'+f)
for lib in ['evdev','psmouse']:
 s=next(src.glob('usr/lib/modules/**/'+lib+'.ko.xz'))
 (root/'libmods'/(lib+'.ko')).write_bytes(lzma.decompress(s.read_bytes()))
for f in (src/'usr/share/doc').glob('*/copyright'):
 if not f.is_symlink():clone(f.relative_to(src))
clone("usr/share/common-licenses")
for name in ("syslinux","syslinux-common"):
 d=root/"usr/share/doc"/name; d.mkdir(exist_ok=True); shutil.copy2(P("host/usr/share/doc")/name/"copyright",d/"copyright")
for n,t in [('passwd','root:x:0:0::/root:/bin/false\ndemo:x:1000:1000:GDN:/work:/bin/false\n'),('group','root:x:0:\ndemo:x:1000:\n'),('hosts','127.0.0.1 localhost gdn\n'),('nsswitch.conf','passwd: files\ngroup: files\nhosts: files\n')]:
 (root/'etc'/n).write_text(t)
for n,h in [('11','0bf43880fdc62d2ea717b7ce612305e6f136cee92bc9590ff998640d1566a8e5'),('12','2900ac8b1ceea1030f7e70d649438ca377a609a196f63e008cdafa4fff6e2563')]:
 f=P('releases')/('GDN_0.4.5rc'+n+'_source.zip')
 assert hashlib.sha256(f.read_bytes()).hexdigest()==h
 shutil.copy2(f,root/'pkgs'/f.name)
for f in (root/'usr/lib/python3.13').glob('**/__pycache__'):shutil.rmtree(f)
for f in (root/'usr/lib/x86_64-linux-gnu').glob('*.a'):f.unlink()
for f in root.rglob('*'):
 if f.is_symlink():continue
 if f.is_file():f.chmod(0o755 if os.access(f,os.X_OK) else 0o644)
 elif f.is_dir():f.chmod(0o755)
for f in list((root/'usr/lib/x86_64-linux-gnu').glob('*.so.*'))+list((root/'usr/lib/python3/dist-packages/PIL').glob('*.so')):
 if f.is_symlink():continue
 for lib in re.findall(r'Shared library: \[(.*?)\]',sp.run(['readelf','-d',f],capture_output=True,text=True).stdout):
  if not (root/'lib/x86_64-linux-gnu'/lib).exists():print(f.name,'missing',lib)
