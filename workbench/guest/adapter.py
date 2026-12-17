"""Manual hand-off for RC12. No provider, shell, network or model call."""
import json
import sys

request = json.load(sys.stdin)['request']
job = json.load(open('/job.json'))
name = job['name']
stage = request['stage']
out = {k: request[k] for k in ('request_id', 'starting_sha256')}
if stage == 'plan':
    out.update(profile_sha256=request['profile_sha256'], disposition='READY',
               objective=job['task'], allowed_files=[name],
               requirements=[dict(statement=c['description'], check_ids=[c['id']])
                             for c in request['mandatory_checks']])
elif stage == 'finding':
    out.update(check_id='repair', claim=job['task'])
elif stage == 'candidate':
    src = request['sources'][name]
    if src['text'] != job['before']:
        raise ValueError('Original changed after review')
    out.update(explanation='Apply the complete user-supplied revision.',
               patches=[dict(path=name, sha256=src['sha256'], before=src['text'], after=job['after'])])
elif stage == 'review':
    change = request['changes'][name]
    if change['before'] != job['before'] or change['after'] != job['after']:
        raise ValueError('Review does not cover this revision')
    decision = job['decision']
    concerns = []
    if decision == 'REJECT':
        concerns.append(dict(path=name, concern=job['summary'],
                             suggested_check='Reproduce the reported concern before accepting a new revision.'))
    out.update(profile_sha256=request['profile_sha256'], baseline_sha256=request['baseline_sha256'],
               disposition=decision, summary=job['summary'], findings=concerns)
else:
    raise ValueError('Unknown phase')
print(json.dumps(out))
