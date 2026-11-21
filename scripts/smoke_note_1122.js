// RCO A3+A6 冒烟：1122笔记 39词条数据完整性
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
const note = db['2026-11-22'];
if (!note) bad('2026-11-22 笔记不存在');
else {
  const es = note.entries;
  if (es.length !== 39) bad('entries != 39: ' + es.length); else ok('39/39 词条');
  const expect = ['kurusan','sederhananya','corak','bulu','memalukan','istilah','traktir','perayaan',
   'pola','kering','model','kesepakatan','mempengaruhi','dugaan','berkas','performa','parah','acak',
   'lembar jawaban','lembar kertas','memperkuat fondasi','otak segar','ruang terpisah','jamu tamu','layani tamu','membuat persetujuan dengan','jamuan makan malam','lain kali giliran Anda','peralatan makan',
   'Ketelitian membedakan skor Madya tinggi dan rendah.','Saya tidak bisa makan [食材]. Bisa dibuat tanpa [食材]?','Permisi, minta tagihannya.','Berapa totalnya?','Bisa bayar dengan kartu/QRIS? Tolong buatkan faktur/nota.','Bisa bayar masing-masing (pisah)? Dua kartu terpisah.',
   'Kami ingin mengundang Bapak untuk jamuan makan malam.','Untuk kerjasama yang erat dan langgeng!','Menu ini favorit saya. Rasanya tidak terlalu pedas.','Coba ini, khas daerah. Jangan sungkan.'];
  const got = es.map(e => e.word);
  const missing = expect.filter(w => !got.includes(w));
  missing.length ? bad('缺词条: ' + missing.join(',')) : ok('词18+词组11+句型10 与定稿一致(39)');
  let exBad = [];
  for (const e of es) {
    if (!e.root || !e.formsNote || !e.note) exBad.push(e.word + ':字段缺');
    if (!Array.isArray(e.examples) || e.examples.length < 2) exBad.push(e.word + ':ex=' + (e.examples && e.examples.length));
    for (const ex of e.examples) {
      if (/[\u4e00-\u9fff]/.test(ex.id)) exBad.push(e.word + ':id含中文');
      if (!/^（.*）$/.test(ex.cn)) exBad.push(e.word + ':cn括号');
    }
  }
  exBad.length ? bad(exBad.join(' | ')) : ok('39条 字段+印尼语纯度+全角括号 全齐');
  if (!note.source || !note.source.includes('自主复习日')) bad('source 未标复习日');
  else ok('SRC 标注自主复习日(无日历课程)');
  const k = es.find(e => e.word === 'kurusan');
  k && k.note.includes('jurusan') && k.cn.includes('更瘦') ? ok('kurusan KBBI核实+形近辨析在库') : bad('kurusan 条目异常');
  const t = es.find(e => e.word === 'traktir');
  t && t.forms.some(f => f.form === 'traktiran') ? ok('traktir 名词化 traktiran') : bad('traktir forms 异常');
}
const newW = ['kurusan','sederhananya','corak','bulu','memalukan','istilah','traktir','perayaan'];
const miss2 = newW.filter(w => !bv[w]);
miss2.length ? bad('库缺新词: ' + miss2.join(',')) : ok('8新词全入库');
const ps = bv['pola'];
ps && ps.examples.length === 3 && ps.examples[0].scene === '题型规律' ? ok('pola 覆盖重写') : bad('pola 未重写');
const ac = bv['acak'];
ac && ac.forms.some(f => f.form === 'acak-acakan') ? ok('acak 覆盖重写(含重叠变体)') : bad('acak 未重写');
const jm = bv['jamuan makan malam'];
jm && jm.examples.length === 3 && jm.examples[1].id.includes('mengundang') ? ok('jamuan makan malam 与邀请句型联动') : bad('jamuan 条目异常');
html.includes('<title>LEO-BIR V4.55.5</title>') ? ok('title V4.55.5') : bad('title 未更新');
html.includes('V4.55.5 / Versi') ? ok('badge V4.55.5') : bad('badge 未更新');
html.includes('1122笔记39条') ? ok('ver div 更新') : bad('ver div 未更新');
html.includes('function buildDailyNoteCardForDate') ? ok('buildDailyNoteCardForDate 存在') : bad('渲染函数丢失!');
console.log(fail ? ('SMOKE RESULT: ' + fail + ' FAIL') : 'SMOKE RESULT: ALL PASS');
process.exit(fail ? 1 : 0);
