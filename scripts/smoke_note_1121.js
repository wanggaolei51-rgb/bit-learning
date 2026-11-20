// RCO A3+A6 冒烟：1121笔记 38词条数据完整性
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
const note = db['2026-11-21'];
if (!note) bad('2026-11-21 笔记不存在');
else {
  const es = note.entries;
  if (!Array.isArray(es) || es.length !== 38) bad('entries != 38: ' + (es && es.length)); else ok('38/38 词条');
  const expect = ['sesungguhnya','petunjuk','mengecoh','fakta','jebakan','tampak','menjelang','gelisa','langganan',
   'durasi','yakin','keputusan','mendekati','penguasaan','pemahaman','kemahiran','sambil','sementara','cemas','kuah','tagihan','struk','tanpa',
   'pengalihan yang cerdas','pengetahuan sendiri','sambil lalu','sambil jalan','tanpa kecuali','tanpa sadar','tanpa mengurangi','tanpa gangguan','bebas dari',
   'Ketelitian membedakan skor Madya tinggi dan rendah.','Saya tidak bisa makan [食材]. Bisa dibuat tanpa [食材]?','Permisi, minta tagihannya.','Berapa totalnya?','Bisa bayar dengan kartu/QRIS? Tolong buatkan faktur/nota.','Bisa bayar masing-masing (pisah)? Dua kartu terpisah.'];
  const got = es.map(e => e.word);
  const missing = expect.filter(w => !got.includes(w));
  missing.length ? bad('缺词条: ' + missing.join(',')) : ok('词23+词组9+句型6 与定稿一致(38)');
  let exBad = [];
  for (const e of es) {
    if (!e.root || !e.forms || !e.formsNote || !e.note) exBad.push(e.word + ':字段缺');
    if (!e.synonyms || !e.antonyms) exBad.push(e.word + ':syn/ant缺');
    if (!Array.isArray(e.examples) || e.examples.length < 2) exBad.push(e.word + ':ex=' + (e.examples && e.examples.length));
    for (const ex of e.examples) {
      if (/[\u4e00-\u9fff]/.test(ex.id)) exBad.push(e.word + ':id含中文');
      if (!/^（.*）$/.test(ex.cn)) exBad.push(e.word + ':cn括号: ' + ex.cn.slice(-12));
    }
  }
  exBad.length ? bad(exBad.join(' | ')) : ok('38条 九字段+印尼语纯度+全角括号 全齐');
  if (!note.source || !note.source.includes('ukbi_madya_d Day3')) bad('source 未挂 D3');
  else if (!note.source.includes('restaurant Day3')) bad('source 未挂 restaurant Day3');
  else ok('SRC 挂接: D3 + restaurant Day3');
  const t = es.find(e => e.word === 'tanpa');
  t && t.examples.length === 3 && t.examples[0].scene === '点餐禁忌' ? ok('tanpa 沿用1120升级版') : bad('tanpa 异常');
  const km = es.find(e => e.word === 'pemahaman');
  km && km.ipa === '/pə.ˈma.ha.man/' ? ok('pemahaman(emahaman归一) IPA正确') : bad('pemahaman IPA异常');
}
const newW = ['sesungguhnya','petunjuk','mengecoh','fakta','jebakan','tampak','menjelang','gelisa','langganan'];
const miss2 = newW.filter(w => !bv[w]);
miss2.length ? bad('库缺新词: ' + miss2.join(',')) : ok('9新词全入库');
const pg = bv['penguasaan'];
pg && pg.forms && pg.forms.length >= 4 ? ok('penguasaan 覆盖重写(4变形行)') : bad('penguasaan 未重写');
const struk = bv['struk'];
struk && struk.examples.length === 3 && struk.examples[0].scene === '报销场景' ? ok('struk 覆盖重写(3例句)') : bad('struk 未重写');
html.includes('<title>LEO-BIR V4.55.4</title>') ? ok('title V4.55.4') : bad('title 未更新');
html.includes('V4.55.4 / Versi') ? ok('badge V4.55.4') : bad('badge 未更新');
html.includes('1121笔记38条') ? ok('ver div 更新') : bad('ver div 未更新');
html.includes('function buildDailyNoteCardForDate') ? ok('buildDailyNoteCardForDate 存在') : bad('笔记渲染函数丢失!');
html.includes('function dnRich') ? ok('dnRich 存在') : bad('dnRich 丢失!');
console.log(fail ? ('SMOKE RESULT: ' + fail + ' FAIL') : 'SMOKE RESULT: ALL PASS');
process.exit(fail ? 1 : 0);
