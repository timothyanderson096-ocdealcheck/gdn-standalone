"""PID 1. Keep the serial console separate from project output."""
import os
import resource
import sys
import time

os.chdir('/work')
os.umask(0o077)
pid = os.fork()
if pid == 0:
    os.setgroups([])
    os.setgid(1000)
    os.setuid(1000)
    for key, limit in [(resource.RLIMIT_NPROC, 96), (resource.RLIMIT_CORE, 0),
                       (resource.RLIMIT_FSIZE, 12 << 20), (resource.RLIMIT_NOFILE, 256),
                       (resource.RLIMIT_CPU, 320), (resource.RLIMIT_AS, 448 << 20)]:
        resource.setrlimit(key, (limit, limit))
    os.dup2(os.open('/dev/null', os.O_RDONLY), 0)
    os.dup2(os.open('diagnostic', os.O_WRONLY | os.O_CREAT, 0o600), 1)
    os.dup2(1, 2)
    os.execv(sys.executable, [sys.executable, '-IBu', '/run_rc12.py'])
last = ''
while True:
    dead, status = os.waitpid(-1, os.WNOHANG)
    if dead == pid:
        break
    for marker, name in [('done', 'archive'), ('job/stage-01/execution/attempt-01/checks', 'candidate'),
                         ('job/stage-01/execution/attempt-01', 'builder'),
                         ('job/stage-01/execution', 'baseline'), ('job', 'plan'),
                         ('ready', 'preflight'), ('.', 'start')]:
        if os.path.exists(marker):
            if name != last:
                print('GDN-STEP', name, flush=True)
                last = name
            break
    time.sleep(.45)
if status == 0 and os.path.isfile('response'):
    data = open('response', 'rb').read(2 << 20)
    print('GDN-RESULT', data.decode('ascii'), flush=True)
else:
    import json
    print('GDN-RESULT', json.dumps(dict(status='STOPPED', reason='Guest stopped. Check input sizes and browser memory.',
          diagnostic=open('diagnostic', errors='replace').read(1200))), flush=True)
print('GDN-END', flush=True)
time.sleep(120)
