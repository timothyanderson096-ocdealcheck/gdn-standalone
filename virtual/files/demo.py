"""Run only the two named, checksum-pinned GDN demonstration releases."""
import hashlib,json,os,subprocess,sys,tempfile,zipfile
from pathlib import Path
DIGEST={12:'2900ac8b1ceea1030f7e70d649438ca377a609a196f63e008cdafa4fff6e2563',11:'0bf43880fdc62d2ea717b7ce612305e6f136cee92bc9590ff998640d1566a8e5'}
FINAL='b0775379717fe058554ec259a0c38e4490e5bcce9bf4eeecefb14b340301356d'
def need(ok,msg):
    if not ok:raise ValueError(msg)
def checked(n):
    f=Path(f'/pkgs/GDN_0.4.5rc{n}_source.zip')
    need(hashlib.sha256(f.read_bytes()).hexdigest()==DIGEST[n],'The source archive does not match the published hash.')
    return f
def inspect(result,job):
    need(result.get('status')=='CHECKS_PASSED' and result.get('attempt')==2,'The expected two attempts did not finish.')
    need(result['demonstration']=='SCRIPTED_NOT_AI' and result['inference_performed'] is False and
         result['human_review_required'] is True and result['publication_authorized'] is False,'Unexpected review or publication flags.')
    base=job/'stage-02'
    need(str(base)==result['bundle'] and len(bytes.fromhex(result['bundle_sha256']))==32,'The evidence reference is incomplete.')
    data=json.loads((base/'execution/manifest.json').read_text())
    attempts=data['attempts']
    need(len(attempts)==2 and data['candidate_sha256']==result['candidate_sha256']==FINAL,'Unexpected final candidate.')
    lines=[]
    for i,a in enumerate(attempts,1):
        c=a['candidate_sha256']
        rev=a['review']
        need(i==a['number'] and rev['candidate_sha256']==c and rev['disposition']==('REJECT' if i==1 else 'ACCEPT'),'Review and candidate disagree.')
        need(len(a['checks'])==2 and {x['id'] for x in a['checks']}=={'controls','remainder'} and all(x['artifact_sha256']==c and x['status']=='PASS' for x in a['checks']),'Unexpected test results.')
        lines.append((base/f'execution/attempt-{i:02d}/candidate/batching.py').read_text().splitlines()[4].strip())
    need(attempts[-1]['candidate_sha256']==FINAL and 'isinstance(size, int)' in lines[0] and 'type(size) is not int' in lines[1],'Unexpected candidate source.')
    return {'result':result,'lines':lines,'attempts':attempts}
def run(n,on_state):
    need(os.geteuid()!=0,'The demonstration requires a non-root user.')
    need({p.name for p in Path('/sys/class/net').iterdir()}=={'lo'},'Unexpected network interface. Disconnect all network adapters.')
    on_state(0)
    source=checked(n)
    v=f'0.4.5rc{n}'
    import shutil
    work=Path("/work/session")
    if work.exists():shutil.rmtree(work)
    work.mkdir(mode=0o700)
    return execute(work,source,v,on_state)
def execute(work,source,v,on_state):
    with zipfile.ZipFile(source) as archive:archive.extractall(work)
    root=work/('gdn-standalone-'+v)
    def call(*args):
        p=subprocess.run([sys.executable,'-E','-s','-B','-m','gdn_agent',*args],cwd=root,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
        (work/(args[0]+'.log')).write_text(p.stdout+'\n'+p.stderr)
        if p.returncode:
            try:
                err=json.loads(p.stdout)
                msg=err.get('reason') or ' '.join(err.get('blockers',[])) or err.get('status')
            except Exception:msg=p.stderr[-240:]
            raise RuntimeError(f'{args[0]} stopped. {msg}')
        return p.stdout.strip()
    need(call('--version')==v,'The engine version differs from the selected release.')
    on_state(1)
    health=json.loads(call('doctor','--json'))
    need(health['status']=='PARTIAL_PREFLIGHT_PASSED' and all(x=='PASS' for x in health['host']['checks'].values()),'Linux readiness check failed.')
    on_state(2)
    job=work/'job'
    result=json.loads(call('demo','--job',str(job),'--trust-job','--json'))
    on_state(3)
    view=inspect(result,job)
    view['health']=health['host']
    print('PASS',v,result['status'],[a['review']['disposition'] for a in view['attempts']],result['elapsed_seconds_observed'],result['bundle_sha256'],flush=True)
    return view
