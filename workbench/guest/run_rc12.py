"""Prepare an approved two-example Python task for unmodified GDN 0.4.5rc12."""
import base64
import hashlib
import io
import json
from pathlib import Path
import re
import shutil
import sys
import traceback
import zipfile

sys.path.insert(0, '/gdn-standalone-0.4.5rc12')
from gdn_agent import supervisor
from gdn_agent.core import tree_digest
from gdn_agent.doctor import inspect_workflow
from gdn_agent.evidence import audit


def normal(value):
    return json.dumps(value, allow_nan=False, sort_keys=True, ensure_ascii=True, separators=(',', ':'))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def prepare(j):
    name = j['name']
    src = Path('source')
    src.mkdir()
    require(j['decision'] in ('ACCEPT', 'REJECT', 'NEEDS_REVIEW'), 'Review required')
    require(0 < len(j['summary'].strip()) <= 1800, 'Enter a short review')
    require(0 < len(j['task'].strip()) <= 1500, 'Describe one change')
    require(j['function'].isascii() and j['function'].isidentifier(), 'Check function name')
    require(len(j['helpers']) <= 7 and name not in j['helpers'], 'Check module list')
    for filename, text in {**j['helpers'], name: j['before']}.items():
        require(re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]{0,79}\.py', filename), 'Use simple Python filenames')
        require(len(text.encode()) <= 32768, 'Module too large')
        compile(text, filename, 'exec')
        (src / filename).write_text(text)
    compile(j['after'], name, 'exec')
    require(len(j['after'].encode()) <= 32768 and j['before'] != j['after'], 'Check replacement')
    script = Path('check.py')
    shutil.copyfile('/check.py', script)
    checks = []
    for key, code in [('repair', 1), ('preserve', 0)]:
        args, result = j[key]
        require(isinstance(args, list), 'Supply the arguments as a list')
        args, result = normal(args), normal(result)
        require(max(len(args), len(result)) <= 650, 'Use shorter examples')
        checks.append(dict(id=key, description=f'{key} | {j["function"]} with {args} should return {result}',
                           script='check.py', args=[key, name, j['function'], args, result],
                           baseline_exit=code, baseline_contains=('FAIL ' if code else 'PASS ') + key,
                           candidate_contains='PASS ' + key, timeout_seconds=120))
    require(j['repair'][0] != j['preserve'][0], 'Use distinct examples')
    profile = dict(schema_version=2, source='source', allowed_files=[name],
                   contexts={name: [1, len(j['before'].splitlines())]},
                   scripts={'check.py': hashlib.sha256(script.read_bytes()).hexdigest()},
                   checks=checks, max_attempts=1, max_parallel_checks=2,
                   builder_timeout_seconds=540, source_sha256=tree_digest(src.resolve()))
    workers = {'schema_version': 2}
    for role in ('planner', 'builder', 'reviewer'):
        workers[role] = dict(kind='command', model='MANUAL_' + role.upper() + '_NO_INFERENCE',
                             timeout_seconds=180, argv=['{python}', '-ISB', '/adapter.py'])
    for target, content in [('profile.json', profile), ('workers.json', workers)]:
        Path(target).write_text(normal(content))


def observations(items):
    result = []
    for c in items:
        path = Path(c['log'])
        detail = ''
        if path.is_relative_to('/work/job') and path.is_file():
            with path.open(errors='replace') as f:
                detail = f.read(900).strip()
        result.append(dict(id=c['id'], observed=c['returncode'], status=c['status'], detail=detail))
    return result


def execute(j):
    prepare(j)
    profile, config = Path('profile.json'), Path('workers.json')
    Path('ready').touch()
    # Same preflight and supervisor as gdn run. Allow more time for CPU emulation.
    pre = inspect_workflow(config, profile, timeout=90)
    if pre['status'] != 'WORKFLOW_PREFLIGHT_PASSED_NOT_INFERENCE':
        return dict(status='BLOCKED', reason=' | '.join(pre['blockers'])[:800])
    root = supervisor.initialize(Path('job'), j['task'], profile, config, 300)
    result = supervisor.advance(root, trust=True, one_stage=False)
    require(result.get('publication_authorized') is False, 'Unexpected authority')
    Path('done').touch()
    out = dict(result, provider_calls=0, review_source='Manual entry. Identity and independence unverified.')
    folder = Path('job/stage-01')
    manifest = folder / 'execution/manifest.json'
    if manifest.is_file():
        m = json.loads(manifest.read_text())
        out['baseline'] = observations(m.get('baseline_checks', []))
        out['reason'] = m.get('reason') or result.get('reason') or ''
        if m.get('attempts'):
            a = m['attempts'][-1]
            out['candidate'] = observations(a.get('checks', []))
            out['review'] = (a.get('review') or {}).get('disposition')
    if result.get('bundle_sha256'):
        out['audit'] = audit(folder.resolve(), result['bundle_sha256'])['status']
    if result['status'] == 'CHECKS_PASSED':
        require(out.get('audit') == 'AUDIT_CONSISTENT' and out.get('review') == 'ACCEPT'
                and j['decision'] == 'ACCEPT', 'Unconfirmed review or evidence')
        require((folder / 'execution/attempt-01/candidate' / j['name']).read_bytes() == j['after'].encode(),
                'Candidate changed')
        require((Path('source') / j['name']).read_bytes() == j['before'].encode(), 'Source changed')
    data = io.BytesIO()
    with zipfile.ZipFile(data, 'w', zipfile.ZIP_DEFLATED, compresslevel=3, strict_timestamps=False) as z:
        z.writestr('result.json', json.dumps(out, indent=2))
        z.writestr('input.json', normal(j))
        z.writestr('preflight.json', normal(pre))
        for path in [Path('profile.json'), Path('workers.json'), Path('check.py'), Path('/adapter.py')]:
            z.write(path, 'configuration/' + path.name)
        total = 0
        for p in sorted(folder.rglob('*')):
            require(not p.is_symlink() and (p.is_dir() or p.is_file()), 'Invalid evidence entry')
            total += p.stat().st_size
            require(total <= 6 << 20, 'Evidence too large. Reduce printed output.')
            z.write(p, 'evidence/' + str(p.relative_to(folder)))
    require(data.tell() < 1 << 20, 'Evidence too large. Reduce printed output.')
    out['archive'] = base64.b64encode(data.getvalue()).decode('ascii')
    return out


try:
    reply = execute(json.loads(Path('/job.json').read_text()))
except Exception as exc:
    reply = dict(status='STOPPED', reason=f'{type(exc).__name__} · {str(exc)[:500]}',
                 diagnostic=traceback.format_exc()[-950:])
Path('response').write_text(normal(reply))
