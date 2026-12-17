"""Boot the disk extracted from the actual appliance. Exercise both graphical demos."""
import subprocess, time
from pathlib import Path

log = Path('log')
log.unlink(missing_ok=True)
proc = subprocess.Popen(['bash', 'run.sh', '-drive', 'file=testova/GDN-disk001.vmdk,format=vmdk,if=ide,snapshot=on'], stdin=subprocess.PIPE, stdout=subprocess.DEVNULL)
offset = 0

def send(cmd):
    proc.stdin.write((cmd + '\n').encode('ascii'))
    proc.stdin.flush()

def expect(msg, seconds=240):
    global offset
    until = time.monotonic() + seconds
    while time.monotonic() < until:
        data = log.read_text(errors='replace') if log.exists() else ''
        pos = data.find(msg, offset)
        if pos >= 0:
            offset = pos + len(msg)
            print(msg, flush=True)
            return
        if 'UI error' in data[offset:] or proc.poll() is not None:
            break
        time.sleep(.3)
    raise RuntimeError('Expected '+msg+' in serial output. Last records: '+data[-800:])

try:
    expect('UI home 12')
    send('screendump home.ppm')
    for version in (12, 11):
        if version == 11:
            send('sendkey esc')
            expect('UI result 12')
            send('sendkey esc')
            expect('UI home 12')
            send('sendkey right')
            expect('UI home 11')
        send('sendkey ret')
        expect(f"PASS 0.4.5rc{version} CHECKS_PASSED ['REJECT', 'ACCEPT']")
        expect(f'UI result {version}')
        send(f'screendump result{version}.ppm')
        send('sendkey ret')
        expect(f'UI evidence {version}')
        send(f'screendump evidence{version}.ppm')
    send('sendkey q')
    expect('UI exit 11')
    send('sendkey q')
    if proc.wait(timeout=30) != 0: raise RuntimeError('Unexpected VM exit')
    for screen in ['home','result12','result11','evidence12','evidence11']:
        if Path(screen+'.ppm').stat().st_size < 1024*768*3: raise RuntimeError(screen)
    print('Graphical runs completed. Guest powered off.')
finally:
    if proc.poll() is None:
        proc.terminate()
        proc.wait(timeout=10)

