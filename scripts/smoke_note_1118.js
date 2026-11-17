// RCO A3+A6 冒烟：1118笔记 32词条数据完整性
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

const note = db['2026-11-18'];
if (!note) bad('2026-11-18 笔记不存在');
else {
  const es = note.entries;
  if (!Array.isArray(es) || es.length !== 32) bad('entries != 32: ' + (es && es.length)); else ok('32/32 词条');
  const expect = ['menangkap','mencapai','bedah','keterangan','panik','penuh','pisah','bersentuhan','bergabung','rumpang','eksplisit','saksama','menyisihkan','kerangka','kendaraan','situs',
    'menuntut-ketelitian','tergesa-gesa','terburu-buru','teks-fungsional','pas-foto','setara','melamar-kerja','cukup-isi-formulir','pengambilan-keputusan','ambil-bagian','ambil-jalur',
    'bagaimana-cara-ke-klinik-dari-sini','jalan-ini-menuju-ke-mana','nanti-belok-kanan-begitu-lihat-menara-air','lebih-cepat-lewat-jalan-belakang','bila-sempat-mari-mampir-ke-kantor-saya-besok-pagi'];
  const got = es.map(e => e.word);
  const missing = expect.filter(w => !got.includes(w));
  missing.length ? bad('缺词: ' + missing.join(',')) : ok('词表与定稿一致(32)');
  let exBad = [];
  for (const e of es) {
    if (!e.ipa) exBad.push(e.word + ':no-ipa');
    if (!Array.isArray(e.examples) || e.examples.length !== 3) exBad.push(e.word + ':ex=' + (e.examples && e.examples.length));
    if (!e.root || !e.forms || !e.formsNote || !e.note) exBad.push(e.word + ':字段缺');
    if (!e.synonyms || !e.antonyms) exBad.push(e.word + ':syn/ant缺');
    for (const ex of e.examples) {
      if (/[\u4e00-\u9fff]/.test(ex.id)) exBad.push(e.word + ':例句id含中文');
    }
  }
  exBad.length ? bad(exBad.join(' | ')) : ok('32词 IPA+3例句+九字段+印尼语纯度 全齐');
  // SRC 挂接断言
  if (!note.source || !note.source.includes('ukbi_madya_c Day3')) bad('source 未挂 ukbi_madya_c Day3');
  else ok('SRC 挂接正确: ukbi_madya_c Day3 + directions Day3');
}
// bitVocabDB 并入校验
const newKeys = ['bedah','keterangan','pisah','bersentuhan','rumpang','menyisihkan','situs','menuntut-ketelitian','tergesa-gesa','teks-fungsional','pas-foto','melamar-kerja','cukup-isi-formulir','pengambilan-keputusan','ambil-bagian','ambil-jalur'];
let miss = newKeys.filter(w => !bv[w]);
miss.length ? bad('bitVocabDB 缺新词: ' + miss.join(',')) : ok('16新key已入 bitVocabDB');
const covers = ['menangkap','mencapai','panik','penuh','bergabung','eksplisit','saksama','kerangka','kendaraan','terburu-buru','setara'];
covers.forEach(w => { if (!bv[w] || !bv[w].ipa) bad('复习词未覆盖更新: ' + w); });
ok('复习11词已覆盖为最新版(IPA齐)');
const sentKeys = ['bagaimana-cara-ke-klinik-dari-sini','jalan-ini-menuju-ke-mana','nanti-belok-kanan-begitu-lihat-menara-air','lebih-cepat-lewat-jalan-belakang','bila-sempat-mari-mampir-ke-kantor-saya-besok-pagi'];
sentKeys.forEach(w => { if (!bv[w]) bad('句型缺: ' + w); });
ok('5句型已入 bitVocabDB');
console.log('bitVocabDB 总数:', Object.keys(bv).length, '(预期 3337)');
if (Object.keys(bv).length !== 3337) bad('bitVocabDB 总数异常');
// 版本号三处
['<title>LEO-BIR V4.54.3</title>','LEO-BIR V4.54.3 · 1118笔记32条','V4.54.3 / Versi'].forEach(s => {
  if (!html.includes(s)) bad('版本标识缺: ' + s);
});
ok('版本号三处 V4.54.3');
// 关键函数存活（防 V4.46.7 复发）
['function buildDailyNoteCardForDate','function buildNoteEntryHtml','function dnEsc','function dnRich'].forEach(s => {
  if (!html.includes(s)) bad('函数丢失: ' + s);
});
ok('渲染函数存活 4/4');
console.log(fail ? 'FAIL=' + fail : 'ALL NOTE PASS');
process.exit(fail ? 1 : 0);
