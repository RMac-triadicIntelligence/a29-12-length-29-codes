#!/usr/bin/env python3
"""Headless-Chrome test of index.html. usage (from the docs folder): python3 tests/browser_test.py [--shot out.png]
Injects a driver script into a temporary copy of the page (index.html itself is not touched),
clicks the real buttons, and prints the results."""
import json, os, re, subprocess, sys, tempfile, pathlib
D = pathlib.Path(__file__).resolve().parent.parent
chrome = os.environ.get('CHROME', 'google-chrome')
driver = r"""
<script>
(async function(){
  const out={checks:[]}; const $=id=>document.getElementById(id); const sleep=ms=>new Promise(r=>setTimeout(r,ms));
  const T=(n,ok,d)=>out.checks.push({name:n,ok:!!ok,detail:d||''});
  const until=async(f,ms=15000)=>{const t0=Date.now(); while(!f()){ if(Date.now()-t0>ms) return false; await sleep(20);} return true;};
  const SPEC={c88:{n:88,w:11,pairs:'3,828',prof:'2,203|89|1,384|18|134|0',file:'b30fd5512eee7584eebc436dd6ba9a092bef23bb0e56ea93888d96c51abecf96',list:'4421c91c99d85d2b27be8992123631993546a0e220cdb6f2155ca6a985436c04'},
              c124:{n:124,w:12,pairs:'7,626',prof:'3,965|65|3,117|27|452|0|0',file:'d858bb1e1f63242313626cf7b5e94d4d5d461666b45ef417869700ca7c579a66',list:'6d8ad1350b918c5342d942cf5edd369bb4f33ce02586f909d2868238abf0b24a'}};
  try{
    T('page is ready (scripts ran without error)', await until(()=>window.__demoReady));
    T('page has no external resources', !document.querySelector('link[href^=http],script[src],img[src^=http],link[rel=stylesheet]'));
    T('byline present', document.body.textContent.includes('Rusty Williams McMurray · Soulshine'));
    T('Brouwer listing and credit line present', document.body.textContent.includes('December 6, 2026')&&document.body.textContent.includes('Mur: Rusty McMurray, email 2026-12-06'));
    T('no priority claim: says "No priority is claimed"', document.body.textContent.includes('No priority is claimed'));
    for(const k of ['c88','c124']){ const S=SPEC[k];
      $(k+'-watch').checked=false; $(k+'-verify').click();
      T(S.n+': verify finished', await until(()=>window['__verifyDone_'+k]));
      T(S.n+': state says all checks passed', $(k+'-state').textContent==='all checks passed', $(k+'-state').textContent);
      T(S.n+': words card = '+S.n+' words', $(k+'-cWords').textContent.includes(S.n+' words')&&$(k+'-cWords').className.includes('ok'));
      T(S.n+': weight and distinct cards ok', $(k+'-cWeight').className.includes('ok')&&$(k+'-cDistinct').className.includes('ok'));
      T(S.n+': distance card shows 12', $(k+'-cDist').textContent.includes('12')&&$(k+'-cDist').className.includes('ok'));
      const cells=[...$(k+'-prof').querySelectorAll('tbody tr')[0].children].slice(1).map(c=>c.textContent);
      T(S.n+': profile row = '+S.prof, cells.join('|')===S.prof, cells.join('|'));
      T(S.n+': progress shows '+S.pairs+' of '+S.pairs, $(k+'-prog').textContent.startsWith(S.pairs+' of '+S.pairs), $(k+'-prog').textContent);
      T(S.n+': file SHA-256 shows '+S.file.slice(0,8)+'… and "matches"', $(k+'-shaFile').textContent.includes(S.file)&&/ matches/.test($(k+'-shaFile').textContent), $(k+'-shaFile').textContent);
      T(S.n+': word-list SHA-256 shows '+S.list.slice(0,8)+'… and "matches"', $(k+'-shaList').textContent.includes(S.list)&&/ matches/.test($(k+'-shaList').textContent), $(k+'-shaList').textContent);
    }
    // the hero button runs both, in watch mode
    window.__verifyDone=false; window.__verifyDone_c88=false; window.__verifyDone_c124=false; $('c88-watch').checked=true; $('c124-watch').checked=true;
    $('goVerify').click(); await sleep(50); const mid=$('c88-bar').style.width;
    T('watch mode shows partial progress mid-run', parseFloat(mid)<100, mid);
    T('"Verify both" finishes both codes', await until(()=>window.__verifyDone,30000)&&$('c88-state').textContent==='all checks passed'&&$('c124-state').textContent==='all checks passed');
    // try to break it, on the 88
    $('bCheck').click(); T('break box (88): untouched list accepted', $('bOut').textContent.includes('Accepted: 88 words')&&$('bOut').textContent.includes('original'), $('bOut').textContent.slice(0,120));
    $('bWord').value=17; $('bBit').value=3; $('bFlip').click();
    T('break box (88): one flipped bit is rejected for weight', $('bOut').textContent.includes('Rejected')&&/Word #17 has weight (10|12)/.test($('bOut').textContent), $('bOut').textContent.slice(0,200));
    $('bReset').click(); $('bCheck').click(); T('reset restores acceptance', $('bOut').textContent.includes('Accepted: 88 words'));
    $('bWord').value=40; $('bSwap').click();
    T('break box: weight-keeping swap reports what it did and a verdict', /Moved a 1/.test($('bOut').textContent)&&/still 11/.test($('bOut').textContent)&&/(Accepted|Rejected)/.test($('bOut').textContent), $('bOut').textContent.slice(0,220));
    $('bReset').click(); $('bDup').click(); T('break box: repeated word is rejected', $('bOut').textContent.includes('Rejected')&&/repeated/.test($('bOut').textContent), $('bOut').textContent.slice(0,160));
    $('bReset').click(); $('bWord').value=5; $('bDrop').click(); T('break box: deleting a word gives a valid 87', $('bOut').textContent.includes('Accepted: 87 words'), $('bOut').textContent.slice(0,200));
    $('box').value='$BASE=16\n001329AE\nnot-a-word\n'; $('bCheck').click(); T('break box: junk line rejected with its line number', /line 3/.test($('bOut').textContent), $('bOut').textContent.slice(0,120));
    $('box').value='001329AE\n001329AE\n'; $('bCheck').click(); T('break box: pasted two identical words rejected', $('bOut').textContent.includes('Rejected'));
    $('box').value='40000FFE\n001329AE\n'; $('bCheck').click(); T('break box: a word past 29 places is rejected', $('bOut').textContent.includes('Rejected')&&/past 29/.test($('bOut').textContent), $('bOut').textContent.slice(0,160));
    // switch to the 124
    $('pick-c124').click(); $('bCheck').click(); T('break box (124): untouched list accepted', $('bOut').textContent.includes('Accepted: 124 words'), $('bOut').textContent.slice(0,120));
    $('bWord').value=60; $('bBit').value=20; $('bFlip').click();
    T('break box (124): flipped bit rejected for weight 12', /Word #60 has weight (11|13) \(needs exactly 12\)/.test($('bOut').textContent), $('bOut').textContent.slice(0,200));
    T('heatmaps drawn', $('heat-c88').width===880&&$('heat-c124').width===868&&$('heat-c88').height===246);
    // leave a nice state for the screenshot: back to the 88, flip one bit
    $('pick-c88').click(); $('bWord').value=17; $('bBit').value=3; $('bFlip').click();
  }catch(e){ out.error=String(e&&e.stack||e); }
  const pre=document.createElement('pre'); pre.id='TESTOUT'; pre.textContent=JSON.stringify(out); pre.style.display='none'; document.body.appendChild(pre);
  document.title='DONE';
})();
</script>
"""
def run(extra, tmp):
    return subprocess.run([chrome,'--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files',
        '--virtual-time-budget=40000']+extra+['file://'+str(tmp)],capture_output=True,text=True,timeout=180)
def main():
    html = (D/'index.html').read_text()
    assert '</body>' in html
    tmpd = pathlib.Path(tempfile.mkdtemp())
    tmp = tmpd/'index_under_test.html'; tmp.write_text(html.replace('</body>', driver+'</body>'))
    r = run(['--dump-dom'], tmp)
    m = re.search(r'<pre id="TESTOUT"[^>]*>(.*?)</pre>', r.stdout, re.S)
    if not m: print('FAIL no test output; stderr tail:', r.stderr[-800:]); sys.exit(2)
    import html as H
    res = json.loads(H.unescape(m.group(1)))
    bad = 0
    for c in res['checks']:
        print(('PASS ' if c['ok'] else 'FAIL ')+c['name']+(('  -> '+c['detail'][:160]) if c['detail'] and not c['ok'] else ''))
        bad += (not c['ok'])
    if res.get('error'): print('ERROR', res['error']); bad += 1
    print(f"\n{sum(c['ok'] for c in res['checks'])} passed, {bad} failed")
    if '--shot' in sys.argv:
        out = pathlib.Path(sys.argv[sys.argv.index('--shot')+1]).resolve()
        run(['--screenshot='+str(out),'--window-size=1200,3600'], tmp)
        print('screenshot', out, out.exists())
    sys.exit(1 if bad else 0)
main()
