"""Exercise the actual release HTML from disk with browser networking offline."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import hashlib
import json
import os
import platform
import sys
import tempfile
import time
import zipfile

page = Path('../GDN-RC12.html').resolve()
print(platform.system(),platform.machine(),page.name,hashlib.sha256(page.read_bytes()).hexdigest(),flush=True)
original = 'from factors import HOURS\n\ndef days(value):\n    return value * 12\n'
fixed = original.replace('* 12', '* HOURS')
support = 'HOURS = 24\n'


def test(p, mode, tmp):
    p.goto(page.as_uri())
    p.locator('#sample').wait_for()
    p.click('#custom')
    assert p.input_value('#assistant') == 'ChatGPT'
    for option in ['Gemini','Other','No assistant','Claude']:
        p.select_option('#assistant', option)
        assert p.is_visible('#openChat') == (option in ['Gemini','Claude'])
    p.click('#write')
    assert p.is_visible('#invalid')
    if mode == 'sample':
        p.click('#homeBtn')
        p.click('#sample')
    else:
        p.set_input_files('#file', dict(name='hours.py',mimeType='text/plain',buffer=original.encode()))
        p.locator('#before').focus()
        for _ in range(50):
            if p.input_value('#before') == original:
                break
            p.wait_for_timeout(100)
        assert p.input_value('#before') == original
        p.locator('#original details summary').click()
        p.set_input_files('#extra', dict(name='factors.py',mimeType='text/plain',buffer=support.encode()))
        p.get_by_text('factors.py',exact=True).first.wait_for()
        p.fill('#task', 'Return hours for whole days including zero.')
        p.click('#fixPrompt')
        p.locator('#reply').wait_for(state='visible')
        p.wait_for_timeout(250)
        if p.is_visible('#manual'):
            assert 'HOURS = 24' in p.input_value('#copyText')
            p.click('#copied')
        p.fill('#reply','missing fields')
        p.click('#parse')
        assert p.is_visible('#invalid')
        answer = fixed if mode != 'wrong' else original.replace('* 12','* 13')
        header = dict(function='days',fixArgs=[2],fixExpected=48,keepArgs=[0],keepExpected=0)
        p.fill('#reply',json.dumps(header) + '\n' + chr(96)*3 + 'python\n' + answer + chr(96)*3)
        p.click('#parse')
        assert p.input_value('#after') == answer
        p.click('#compare')
        p.click('#run')
        assert p.is_visible('#invalid')
        p.select_option('#decision','ACCEPT')
        p.fill('#summary','Draft')
        p.check('#trust')
        p.click('#review button[data-step="1"]')
        p.fill('#keepArgs','[0,0]')
        assert not p.is_checked('#trust') and p.input_value('#decision') == ''
        p.fill('#keepArgs','[0]')
        p.click('#compare')
        p.select_option('#decision','REJECT' if mode == 'reject' else 'ACCEPT')
        p.fill('#summary','Offline test review for this proposed conversion.')
        p.check('#trust')
        p.click('#run')
    start = time.monotonic()
    p.locator('#result').wait_for(state='visible',timeout=630000)
    print(mode, p.inner_text('#resultLabel'), p.inner_text('#interpretation')[:220],flush=True)
    report = json.loads(p.text_content('#raw'))
    assert report['publication_authorized'] is False
    good = mode in ('sample','custom')
    assert report['status'] == ('CHECKS_PASSED' if good else 'BLOCKED'), report
    assert [x['observed'] for x in report['baseline']] == [1,0] or {x['id']:x['observed'] for x in report['baseline']} == {'repair':1,'preserve':0}
    assert report['review'] == ('REJECT' if mode=='reject' else 'ACCEPT')
    assert all(x['status']=='PASS' for x in report['candidate']) == (mode!='wrong')
    assert p.is_visible('#candidate') == good
    with p.expect_download() as saved:
        p.click('#evidence')
    archive = tmp / 'evidence.zip'
    saved.value.save_as(archive)
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        assert json.loads(z.read('result.json')) == report
        if mode != 'sample':
            assert z.read('evidence/intake-source/hours.py').decode() == original
            assert z.read('evidence/execution/attempt-01/candidate/factors.py').decode() == support
        if good:
            assert report['audit'] == 'AUDIT_CONSISTENT'
            assert len(report['bundle_sha256']) == 64
            if Path('runtime').exists():
                sys.path.insert(0,str(Path('runtime/gdn-standalone-0.4.5rc12').resolve()))
                from gdn_agent.evidence import audit
                z.extractall(tmp)
                assert audit(tmp/'evidence',report['bundle_sha256'])['status']=='AUDIT_CONSISTENT'
                print('Export independently audited', flush=True)
            with p.expect_download() as proposed:
                p.click('#candidate')
            proposed.value.save_as(tmp/'candidate.py')
            assert (tmp/'candidate.py').read_text() == json.loads(z.read('input.json'))['after']
    print(mode, 'OK', round(time.monotonic()-start,1),flush=True)


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.environ.get('CHROME_PATH'))
    print('Chromium',browser.version,flush=True)
    browser_errors, external = [], []
    p = browser.new_page(offline=True,accept_downloads=True)
    p.set_default_timeout(10000)
    p.on('pageerror',lambda e:browser_errors.append(str(e)[:300]))
    p.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
    for mode in sys.argv[1:] or ['custom', 'reject', 'wrong', 'sample']:
        with tempfile.TemporaryDirectory() as tmp:
            test(p,mode,Path(tmp))
    assert not browser_errors, browser_errors
    assert not external, external
    print('No page errors or HTTP requests',flush=True)
    browser.close()
