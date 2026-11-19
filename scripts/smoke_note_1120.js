// RCO A3+A6 冒烟：1120笔记 25词条数据完整性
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

const note = db['2026-11-20'];
if (!note) bad('2026-11-20 笔记不存在');
else {
  const es = note.entries;
  if (!Array.isArray(es) || es.length !== 25) bad('entries != 25: ' + (es && es.length)); else ok('25/25 词条');
  const expect = ['gerd','menandatangani','asam lambung','bubur','sengaja','rencanakan','diacak-acak','maju','lezat','terpisah',
    'tandai','tanpa','muncul','menjaga','terjadi','berkembang','canggih',
    'bilangan waktu','kata kondisi','resep rahasia',
    'alergi terhadap + [食物]','Memo-nya sudah sesuai selera tamu.','Saya pesan rendang satu, sama nasi putih.',
    '[菜名] itu diolah dengan cara apa?','Apa hidangan khas di sini? Yang paling terkenal apa?'];
  const got = es.map(e => e.word);
  const missing = expect.filter(w => !got.includes(w));
  missing.length ? bad('缺词条: ' + missing.join(',')) : ok('词/词组/句型清单与定稿一致(25)');
  let exBad = [];
  for (const e of es) {
    if (!e.root || !e.forms || !e.formsNote || !e.note) exBad.push(e.word + ':字段缺');
    if (!e.synonyms || !e.antonyms) exBad.push(e.word + ':syn/ant缺');
    if (!Array.isArray(e.examples) || e.examples.length < 2) exBad.push(e.word + ':ex=' + (e.examples && e.examples.length));
    for (const ex of e.examples) {
      if (/[\u4e00-\u9fff]/.test(ex.id)) exBad.push(e.word + ':例句id含中文');
      if (!/^（.*）$/.test(ex.cn)) exBad.push(e.word + ':cn非全角括号: ' + ex.cn.slice(-12));
    }
  }
  exBad.length ? bad(exBad.join(' | ')) : ok('25条 九字段+印尼语纯度+全角括号 全齐');
  if (!note.source || !note.source.includes('ukbi_madya_d Day2')) bad('source 未挂 ukbi_madya_d Day2');
  else if (!note.source.includes('restaurant Day2')) bad('source 未挂 restaurant Day2');
  else ok('SRC 挂接正确: ukbi_madya_d Day2 + restaurant Day2');
  // 单词条例句深度抽查：gerd 3例句 / tandai 3例句
  const gerd = es.find(e => e.word === 'gerd');
  gerd && gerd.examples.length === 3 ? ok('gerd 3例句') : bad('gerd 例句数异常');
  const t = es.find(e => e.word === 'tandai');
  t && t.examples.length === 3 ? ok('tandai(coverage) 3例句') : bad('tandai 例句数异常');
}
// bitVocabDB 并入校验：10 新词入库 + 7 覆盖词被重写
const newWords = ['gerd','menandatangani','asam lambung','bubur','sengaja','rencanakan','diacak-acak','maju','lezat','terpisah'];
const miss2 = newWords.filter(w => !bv[w]);
miss2.length ? bad('bitVocabDB 缺新词: ' + miss2.join(',')) : ok('bitVocabDB 10新词全入库');
const tanpa = bv['tanpa'];
tanpa && tanpa.examples[0].scene === '点餐禁忌' ? ok('tanpa 覆盖重写生效(修库内格式缺陷)') : bad('tanpa 未重写: ' + JSON.stringify(tanpa && tanpa.examples[0]));
const tanpaBad = tanpa && tanpa.examples.some(ex => /[\u4e00-\u9fff]/.test(ex.id));
tanpaBad ? bad('tanpa 例句id仍含中文(格式缺陷未修)') : ok('tanpa 印尼语纯度修复');
const mv = bv['muncul'];
mv && mv.examples[0].scene === '陷阱题识别' ? ok('muncul 覆盖重写生效') : bad('muncul 未重写');
// 版本号三处
html.includes('<title>LEO-BIR V4.55.3</title>') ? ok('title V4.55.3') : bad('title 未更新');
html.includes('V4.55.3 / Versi') ? ok('badge V4.55.3') : bad('badge 未更新');
html.includes('1120笔记25条') ? ok('ver div 更新') : bad('ver div 未更新');
// 函数定义防回归(V4.46.7 教训)
html.includes('function buildDailyNoteCardForDate') ? ok('buildDailyNoteCardForDate 存在') : bad('笔记渲染函数丢失!');
html.includes('function dnRich') ? ok('dnRich 存在') : bad('dnRich 丢失!');
// 1120 词条全在库中（含词组句型键）
const allKeys = newWords.concat(['bilangan waktu','kata kondisi','resep rahasia','alergi terhadap + [食物]','memo-nya sudah sesuai selera tamu.','saya pesan rendang satu, sama nasi putih.','[菜名] itu diolah dengan cara apa?','apa hidangan khas di sini? yang paling terkenal apa?']);
const miss3 = allKeys.filter(k => !bv[k]);
miss3.length ? bad('库缺键: ' + miss3.join(' | ')) : ok('18新键全入库(keyed)');
console.log(fail ? ('SMOKE RESULT: ' + fail + ' FAIL') : 'SMOKE RESULT: ALL PASS');
process.exit(fail ? 1 : 0);
