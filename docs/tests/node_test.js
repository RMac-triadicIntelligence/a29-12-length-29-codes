// Runs the page's own logic (the <script id="logic"> block of ../index.html) under node.
// usage: node tests/node_test.js     (from the docs folder)
const fs = require('fs'), path = require('path'), vm = require('vm'), crypto = require('crypto');
const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');
const src = html.match(/<script id="logic">([\s\S]*?)<\/script>/)[1];
const sandbox = { module: { exports: {} }, console, TextEncoder, Uint8Array, DataView, Math, Promise };
vm.createContext(sandbox); vm.runInContext(src, sandbox);
const Demo = sandbox.module.exports;
let pass = 0, fail = 0;
function t(name, ok, detail) { (ok ? pass++ : fail++); console.log((ok ? 'PASS ' : 'FAIL ') + name + (detail ? '  ' + detail : '')); }
const SPEC = { c88: { fn: 'A29_12_11_88_McMurray.txt', n: 88, w: 11, pairs: 3828, prof: { 12: 2203, 14: 89, 16: 1384, 18: 18, 20: 134 },
                      file: 'b30fd5512eee7584eebc436dd6ba9a092bef23bb0e56ea93888d96c51abecf96', list: '4421c91c99d85d2b27be8992123631993546a0e220cdb6f2155ca6a985436c04' },
               c124: { fn: 'A29_12_12_124_McMurray.txt', n: 124, w: 12, pairs: 7626, prof: { 12: 3965, 14: 65, 16: 3117, 18: 27, 20: 452 },
                      file: 'd858bb1e1f63242313626cf7b5e94d4d5d461666b45ef417869700ca7c579a66', list: '6d8ad1350b918c5342d942cf5edd369bb4f33ce02586f909d2868238abf0b24a' } };
const pc = x => { let c = 0; x = x >>> 0; while (x) { c += x & 1; x >>>= 1; } return c; };
const chain = [];
for (const k of ['c88', 'c124']) {
  const S = SPEC[k], fileText = fs.readFileSync(path.join(__dirname, '..', 'data', S.fn), 'utf8');
  const embedded = html.match(new RegExp('<script type="text/plain" id="file-' + k + '">([\\s\\S]*?)</script>'))[1];
  t(`${S.n}: embedded file text is byte-identical to data/ file`, embedded === fileText);
  t(`${S.n}: data/ file SHA-256 = ${S.file.slice(0, 8)}… (repo at 10a32c3)`, crypto.createHash('sha256').update(fileText).digest('hex') === S.file);
  const P = Demo.parseWords(embedded); t(`${S.n}: parses ${S.n} words, no errors`, P.words.length === S.n && P.errors.length === 0, P.words.length + ' words');
  const st = Demo.checkAll(P.words, 12, S.w, 29);
  t(`${S.n}: weight ${S.w} for every word, all inside 29 bits`, st.badWeight.length === 0 && st.tooLong.length === 0);
  t(`${S.n}: all words distinct`, st.dups === 0);
  t(`${S.n}: ${S.pairs.toLocaleString('en-US')} pairs checked`, st.pairs === S.pairs, String(st.pairs));
  t(`${S.n}: minimum distance 12, no violations`, st.min === 12 && st.viol === 0);
  t(`${S.n}: distance profile matches README`, Demo.profileMatches(st, k) && JSON.stringify(Demo.profile(st)) === JSON.stringify(S.prof), JSON.stringify(Demo.profile(st)));
  t(`${S.n}: incremental stepping gives the same answer`, (() => { const s = Demo.startCheck(P.words, 12, S.w, 29); let i = 0; while (!s.step(60)) i++; return s.pairs === S.pairs && JSON.stringify(s.hist) === JSON.stringify(st.hist) && i > 20; })());
  t(`${S.n}: independent popcount cross-check on all pairs`, (() => { const h = {}; for (let i = 0; i < P.words.length; i++) for (let j = i + 1; j < P.words.length; j++) { const d = pc(P.words[i] ^ P.words[j]); h[d] = (h[d] || 0) + 1; } return JSON.stringify(h) === JSON.stringify(S.prof); })());
  t(`${S.n}: SHA-256 fallback matches node crypto`, Demo.sha256Bytes(Buffer.from(fileText)) === S.file);
  const flip = (w, i, b) => { const a = w.slice(); a[i] = (a[i] ^ (1 << b)) >>> 0; return a; };
  let allRejected = true, tried = 0; for (let i = 0; i < P.words.length; i += 5) for (const b of [0, 7, 14, 28]) { tried++; if (Demo.checkAll(flip(P.words, i, b), 12, S.w, 29).ok()) allRejected = false; }
  t(`${S.n}: every single-bit flip tried (${tried}) is rejected`, allRejected);
  const dup = P.words.slice(); dup[1] = dup[0]; t(`${S.n}: a repeated word is rejected`, !Demo.checkAll(dup, 12, S.w, 29).ok());
  t(`${S.n}: deleting a word leaves a valid ${S.n - 1}`, Demo.checkAll(P.words.slice(1), 12, S.w, 29).ok());
  const far = P.words.slice(); far[0] = (far[0] | (1 << 30)) >>> 0; far[0] = (far[0] ^ (1 << (31 - Math.clz32(far[0] & 0x1FFFFFFF)))) >>> 0;
  t(`${S.n}: a word using bit 30 is rejected even at the right weight`, pc(far[0]) === S.w && Demo.checkAll(far, 12, S.w, 29).tooLong.length === 1);
  chain.push(() => Demo.sha256Text(fileText).then(h => t(`${S.n}: page SHA-256 of file = ${S.file.slice(0, 8)}…`, h === S.file, h))
    .then(() => Demo.sha256Text(Demo.listHash(P.words))).then(h => t(`${S.n}: page SHA-256 of sorted word list = ${S.list.slice(0, 8)}…`, h === S.list, h)));
}
t('bad line is reported with its line number', (() => { const P = Demo.parseWords('$BASE=16\n001329AE\nnot-a-word\n'); return P.errors.length === 1 && P.errors[0].line === 3; })());
chain.reduce((p, f) => p.then(f), Promise.resolve()).then(() => { console.log(`\n${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0); });
