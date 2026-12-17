from fetch import *
for listname,out in [('hostlist','host'),('guestlist','guest')]:
 P(out).mkdir(exist_ok=True)
 for pkg in open(listname).read().split():
  f=P('deb',pkg+'.deb')
  tag=P('deb',out+'_'+pkg)
  if f.exists() and not tag.exists():
   assert hashlib.sha256(f.read_bytes()).hexdigest()==db[pkg]['SHA256']
   sp.run(['dpkg-deb','-x',f,out],check=True)
   tag.touch()
