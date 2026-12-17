import json, hashlib, sys, concurrent.futures as cf, subprocess as sp, pathlib, os,time
P=pathlib.Path
db=json.load(open('repo/db'))
def get(p):
 a=db[p];dest=P('deb')/(p+'.deb')
 if not dest.exists() or hashlib.sha256(dest.read_bytes()).hexdigest()!=a['SHA256']:
  tmp=dest.with_suffix('.part')
  for server in ['deb.debian.org','ftp.debian.org','deb.debian.org']:
   u='https://'+server+'/debian/'+a['Filename']
   r=sp.run(['curl','-fsSL','--max-time','100','--connect-timeout','15',u,'-o',str(tmp)],capture_output=True)
   if r.returncode==0 and hashlib.sha256(tmp.read_bytes()).hexdigest()==a['SHA256']:
    tmp.rename(dest);break
  else: print('ERROR',p,r.stderr[:150],tmp.stat().st_size if tmp.exists() else '',a['Size'],flush=True);return False
 print('OK',p,flush=True)
 return True
if __name__=='__main__':
 with cf.ThreadPoolExecutor(max_workers=10) as ex: res=list(ex.map(get,sorted(set(sys.argv[1:]))))
 sys.exit(0 if all(res) else 1)
