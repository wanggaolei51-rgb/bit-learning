// RCO A3+A6 冒烟：1116笔记 19词条数据完整性
const fs = require('fs');
const html = fs.readFileSync('/root/.openclaw/workspace/index.html', 'utf8');
function grabObj(marker) {
  const s = html.indexOf(marker);
  if (s < 0) throw new Error('missing ' + marker);
  const i = html.indexOf('{', s);
  let depth = 0, instr = null, esc = false;
  for (let j = i; j < html.length; j++) {
    const c = html[j];
    if (instr) { if (esc) esc = false; else if (c === '\\') esc = true; else if (c === instr) instr = null; continue; }
    if (c === '"' || c === "'" || c === '`') instr = c;
    else if (c === '{') depth++;
    else if (c === '}') { depth--; if (!depth) return eval('(' + html.slice(i, j + 1) + ')'); }
  }
  throw new Error('unbalanced');
}
const db = grabObj('const dailyNotesDB = {');
const bv = grabObj('const bitVocabDB = {');
let fail = 0;
const bad = m => { fail++; console.log('FAIL:', m); };
const ok = m => console.log('PASS:', m);

const note = db['2026-11-16'];
if (!note) bad('2026-11-16 笔记不存在');
else {
  const es = note.entries;
  if (!Array.isArray(es) || es.length !== 19) bad('entries != 19: ' + (es && es.length)); else ok('19/19 词条');
  const expect = ['bentuk','bila-sempat','jangan-terpaku-pada','menemukan-gagasan-utama','telusuri-kata-kunci','susun-rapi-runtut','buatlah-kerangka','berpidato','memuji','pengucapan','sebenarnya','secara-singkat','penundaan','keterlambatan','pembaruan','kenaifan','prasangka','kalimat-pemantik','perilaku'];
  const got = es.map(e => e.word);
  const missing = expect.filter(w => !got.includes(w));
  missing.length ? bad('缺词: ' + missing.join(',')) : ok('词表与定稿一致(19)');
  let exBad = [];
  for (const e of es) {
    if (!e.ipa) exBad.push(e.word + ':no-ipa');
    if (!Array.isArray(e.examples) || e.examples.length !== 3) exBad.push(e.word + ':ex=' + (e.examples && e.examples.length));
    if (!e.root || !e.forms || !e.formsNote || !e.note) exBad.push(e.word + ':字段缺');
    if (!e.synonyms || !e.antonyms) exBad.push(e.word + ':syn/ant缺');
  }
  exBad.length ? bad(exBad.join(' | ')) : ok('19词 IPA+3例句+九字段全齐');
}
// bitVocabDB 并入校验
const expect16 = ['bila-sempat','jangan-terpaku-pada','menemukan-gagasan-utama','telusuri-kata-kunci','susun-rapi-runtut','buatlah-kerangka','berpidato','memuji','pengucapan','sebenarnya','secara-singkat','penundaan','keterlambatan','pembaruan','kenaifan','prasangka'];
let miss = expect16.filter(w => !bv[w]);
miss.length ? bad('bitVocabDB 缺新词: ' + miss.join(',')) : ok('16新词已入 bitVocabDB');
const rev = ['bentuk','kalimat-pemantik','perilaku'];
rev.forEach(w => { if (!bv[w] || !bv[w].ipa) bad('复习词未覆盖更新: ' + w); });
ok('复习3词已覆盖为最新版(IPA齐)');
console.log('bitVocabDB 总数:', Object.keys(bv).length);
console.log(fail ? 'FAIL=' + fail : 'ALL NOTE PASS');
process.exit(fail ? 1 : 0);
