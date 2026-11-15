// RCO A3+A6 数据完整性冒烟 — V4.48.3 事故教训(trans 静默占位) + V4.41.3 结构不匹配
const fs = require('fs');
const html = fs.readFileSync('/root/.openclaw/workspace/index.html', 'utf8');
function grabObj(startMarker) {
  const s = html.indexOf(startMarker);
  if (s < 0) throw new Error('missing ' + startMarker);
  const i = html.indexOf('{', s);
  let depth = 0, instr = null, esc = false;
  for (let j = i; j < html.length; j++) {
    const c = html[j];
    if (instr) {
      if (esc) esc = false;
      else if (c === '\\') esc = true;
      else if (c === instr) instr = null;
      continue;
    }
    if (c === '"' || c === "'" || c === '`') instr = c;
    else if (c === '{') depth++;
    else if (c === '}') { depth--; if (!depth) return eval('(' + html.slice(i, j + 1) + ')'); }
  }
  throw new Error('unbalanced ' + startMarker);
}
const topicData = grabObj("const topicData = {");
const bitVocabDB = grabObj("const bitVocabDB = {");
const vocabDB = grabObj("const vocabDB = {");
const caData = grabObj("const caData = {");
const topicCalendar = grabObj("const topicCalendar = {");
const caCalendar = grabObj("const caCalendar = {");

let fail = 0;
const bad = (m) => { fail++; console.log('FAIL:', m); };
const ok = (m) => console.log('PASS:', m);

// ---------- C6 ukbi_madya_c ----------
const t = topicData['ukbi_madya_c'];
if (!t) bad('ukbi_madya_c missing');
else {
  if (t.days !== 3 || !Array.isArray(t.vocab) || t.vocab.length !== 10) bad('vocab != 10'); else ok('vocab 10/10');
  if (!Array.isArray(t.scenes) || t.scenes.length !== 3) bad('scenes != 3');
  let transMiss = 0, lineCnt = 0;
  for (const sc of t.scenes) {
    if (!Array.isArray(sc.dialogue) || sc.dialogue.length !== 5) bad('scene dialogue != 5: ' + sc.title);
    for (const d of sc.dialogue) { lineCnt++; if (!d.trans || !d.text) transMiss++; }
  }
  transMiss ? bad('scene trans 缺失 ' + transMiss + '/' + lineCnt) : ok('scenes 3×5 trans 全齐(' + lineCnt + ')');
  if (!Array.isArray(t.speeches) || t.speeches.length !== 3) bad('speeches != 3');
  else {
    let sMiss = 0;
    for (const sp of t.speeches) if (!sp.content || !sp.trans) sMiss++;
    sMiss ? bad('speeches trans 缺失 ' + sMiss) : ok('speeches 3/3 trans 全齐');
  }
  const rules = t.grammar && t.grammar.rules;
  if (!Array.isArray(rules) || rules.length !== 6) bad('grammar rules != 6: ' + (rules && rules.length)); else ok('grammar 6/6');
  const qs = t.quiz && t.quiz.questions;
  if (!Array.isArray(qs) || qs.length !== 10) bad('quiz != 10: ' + (qs && qs.length)); else ok('quiz 10/10');
  let vocabMiss = [];
  for (const v of t.vocab) {
    const w = v[0];
    if (!bitVocabDB[w] && !vocabDB[w]) vocabMiss.push(w);
  }
  vocabMiss.length ? bad('核心词双库缺失: ' + vocabMiss.join(',')) : ok('10核心词双库可解析');
}

// ---------- CA directions ----------
const d = caData['directions'];
if (!d) bad('directions missing');
else {
  for (const day of [1, 2, 3]) {
    const dd = d['day' + day];
    if (!dd) { bad('directions day' + day + ' missing'); continue; }
    const checks = [
      ['vocab', dd.vocab, 7], ['phrases', dd.phrases, 5], ['patterns', dd.patterns, 5],
      ['expressions', dd.expressions, 5], ['affixes', dd.affixes, 5], ['quiz', dd.quiz, 10]
    ];
    for (const [nm, arr, n] of checks) {
      if (!Array.isArray(arr) || arr.length !== n) { bad(`day${day} ${nm} != ${n}: ${arr && arr.length}`); continue; }
    }
    // A6: patterns 必含 cn(翻译), ex 数组, slots 数组(V4.51.1+V4.52.8 铁律)
    for (const p of dd.patterns) {
      if (!p.cn) bad(`day${day} pattern 缺cn: ${p.formula}`);
      if (!Array.isArray(p.ex) || !Array.isArray(p.slots)) bad(`day${day} pattern ex/slots 非数组: ${p.formula}`);
    }
    if (dd.patterns.every(p => p.cn)) ok(`day${day} patterns cn 全含`);
    for (const a of dd.affixes) {
      if (!Array.isArray(a.derivs) || !Array.isArray(a.examples) || a.examples.length < 2) bad(`day${day} affix 结构缺: ${a.affix}`);
    }
    ok(`day${day} ${dd.theme} 结构齐`);
    const lvlV = dd.vocab.filter(v => v.level === '基础').length + '/' + dd.vocab.filter(v => v.level === '进阶').length + '/' + dd.vocab.filter(v => v.level === '专业').length;
    ok(`day${day} vocab 等级配比 基础/进阶/专业 = ${lvlV}`);
  }
  // 词库可解析性
  let miss = [];
  for (const day of [1, 2, 3]) for (const v of d['day' + day].vocab) {
    if (!bitVocabDB[v.w] && !vocabDB[v.w]) miss.push(v.w);
  }
  miss.length ? bad('CA词汇双库缺失: ' + miss.join(',')) : ok('CA 21词双库可解析');
}

// ---------- 新词条 keyed & 可检索 ----------
for (const w of ['butir', 'menjodohkan', 'melengkapi', 'persyaratan', 'kartu-ujian', 'tugu', 'menyeberang']) {
  const e = bitVocabDB[w];
  if (!e) { bad('新词未入库: ' + w); continue; }
  if (e.word !== w) bad('新词 word 字段不匹配: ' + w);
  if (!Array.isArray(e.examples) || e.examples.length < 2) bad('新词 examples 不足: ' + w);
}
ok('新词 7 词条 keyed 校验完');

// ---------- 日历路由 ----------
for (const ds of ['2026-11-16', '2026-11-17', '2026-11-18']) {
  const tc = topicCalendar[ds], cc = caCalendar[ds];
  if (!tc || tc.topic !== 'ukbi_madya_c') bad('topicCalendar ' + ds + ' 缺失/错');
  if (!cc || cc.topic !== 'directions') bad('caCalendar ' + ds + ' 缺失/错');
}
ok('topicCalendar + caCalendar 11/16-18 双路由齐');

// ---------- 双库计数 ----------
console.log('bitVocabDB 词条数:', Object.keys(bitVocabDB).length);
console.log(fail ? ('FAIL=' + fail) : 'ALL DATA PASS');
process.exit(fail ? 1 : 0);
