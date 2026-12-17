from pathlib import Path
import os,time,sys,resource,traceback
# Log only to RAM by default. An attached UART can receive the test transcript.
try:
 if any(line.startswith('0: uart:16550') for line in Path('/proc/tty/driver/serial').read_text().splitlines()):
  fd=os.open('/dev/ttyS0',os.O_WRONLY|os.O_NOCTTY|os.O_NONBLOCK)
  os.dup2(fd,1)
  os.close(fd)
except OSError:pass
print("GDN boot")
time.sleep(.55)
print('display',list(Path('/dev').glob('fb*')), 'inputs',list(Path('/dev/input').glob('*')))
if Path('/dev/fb0').exists():
 for p in ('bits_per_pixel','virtual_size','stride','name'):
  print(p,Path('/sys/class/graphics/fb0',p).read_text().strip())
for f in (Path('/dev/fb0'),*Path('/dev/input').glob('event*')):
 if f.exists():os.chown(f,1000,1000)
os.chdir('/work')
pid=os.fork()
if pid==0:
 os.setgroups([]);os.setgid(1000);os.setuid(1000)
 for k,v in [(resource.RLIMIT_NPROC,128),(resource.RLIMIT_CORE,0),(resource.RLIMIT_FSIZE,48*1024*1024),(resource.RLIMIT_NOFILE,256)]:
  resource.setrlimit(k,(v,v))
 os.umask(0o077)
 os.execv(sys.executable,[sys.executable,'-B','-u','/start.py'])
while True:
 try:
  dead,st=os.wait()
  if dead==pid:break
 except InterruptedError:continue
if st!=0:
 print('GDN stopped. See serial log.',st);time.sleep(90)
os.execv('/bin/busybox',['busybox','poweroff','-f'])
