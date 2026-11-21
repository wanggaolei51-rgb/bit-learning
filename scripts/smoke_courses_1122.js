// RCO 冒烟：V4.55.6 E套+CA话题5双课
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
const td = grabObj('const topicData = {');
const ca = grabObj('const caData = {');
const db = grabObj('const dailyNotesDB = {');
const bv = grabObj('const bitVocabDB = {');
const tcal = grabObj('const topicCalendar = {');
const ccal = grabObj('const caCalendar = {');
let fail = 0;
const bad = m => { fail++; console.log('FAIL:', m); };
const ok = m => console.log('PASS:', m);

// ===== E套 =====
const E = td.ukbi_madya_e;
if (!E) bad('topicData.ukbi_madya_e 不存在');
else {
  E.vocab.length === 10 ? ok('E套 10核心词') : bad('E套 vocab=' + E.vocab.length);
  const bcd = ['predikat','ambang','ketenangan','pemahaman','durasi','intensif','percaya diri','tenggat','semakin','cara',
   'tryout','monolog','wacana','skimming','esai','reaksi','grogi','strategi','dugaan','paragraf',
   'butir','pilihan','peserta','kartu-ujian','ruangan','pengumuman','menjodohkan','melengkapi','kriteria','persyaratan',
   'kelengkapan','perkiraan','sisa','ketepatan','menebak','pengalihan','bukti','kesimpulan','ketelitian','penguasaan'];
  const overlap = E.vocab.map(v => v[0]).filter(w => bcd.includes(w));
  overlap.length === 0 ? ok('E套与B/C/D 30词零重复') : bad('E套重复词: ' + overlap.join(','));
  E.scenes.length === 3 ? ok('E套 3场景') : bad('E套 scenes=' + E.scenes.length);
  let dAll = E.scenes.every(s => s.dialogue.length === 5 && s.dialogue.every(d => d.text && d.trans && /[\u4e00-\u9fff]/.test(d.trans)));
  dAll ? ok('E套 3×5对话+trans完整(A6)') : bad('E套对话/trans 缺陷');
  const wc = E.speeches.map(sp => sp.content.split(/\s+/).length);
  wc.every(w => w >= 50 && w <= 60) ? ok('E套短文词数 ' + wc.join('/')) : bad('E套短文词数越界: ' + wc.join('/'));
  E.speeches.every(sp => sp.trans && sp.trans.length > 20) ? ok('E套 3短文 trans 完整(A6)') : bad('E套短文 trans 缺失');
  E.grammar.rules.length === 6 ? ok('E套 6语法') : bad('E套语法=' + E.grammar.rules.length);
  E.quiz.questions.length === 15 ? ok('E套 15题') : bad('E套quiz=' + E.quiz.questions.length);
  let qOk = E.quiz.questions.every(q => q.options.length === 4 && q.a >= 0 && q.a < 4 && q.explain);
  qOk ? ok('E套 quiz 选项/答案/解析齐') : bad('E套 quiz 结构缺陷');
  let cnOk = true, zhLeak = [];
  E.scenes.forEach(s => s.dialogue.forEach(d => { if (/[\u4e00-\u9fff]/.test(d.text)) { cnOk = false; zhLeak.push(d.text.slice(0,20)); } }));
  cnOk ? ok('E套对话印尼语纯度') : bad('E套对话含中文: ' + zhLeak.join('|'));
}
// ===== CA shopping =====
const S = ca.shopping;
if (!S) bad('caData.shopping 不存在');
else {
  S.days === 3 ? ok('shopping days=3') : bad('shopping days');
  let allOk = true, detail = [];
  ['day1','day2','day3'].forEach(dk => {
    const d = S[dk];
    if (d.vocab.length !== 7) { allOk = false; detail.push(dk+'.vocab='+d.vocab.length); }
    if (d.phrases.length !== 5) { allOk = false; detail.push(dk+'.phrases='+d.phrases.length); }
    if (d.patterns.length !== 5) { allOk = false; detail.push(dk+'.patterns='+d.patterns.length); }
    if (d.expressions.length !== 5) { allOk = false; detail.push(dk+'.expr='+d.expressions.length); }
    if (d.affixes.length !== 5) { allOk = false; detail.push(dk+'.affixes='+d.affixes.length); }
    if (d.quiz.length !== 10) { allOk = false; detail.push(dk+'.quiz='+d.quiz.length); }
    d.patterns.forEach(p => { if (!p.cn || !p.formula || p.ex.length !== 3) { allOk = false; detail.push(dk+'.pat.'+p.cat); } });
    d.affixes.forEach(a => { if (a.derivs.length !== 3 || a.examples.length !== 2) { allOk = false; detail.push(dk+'.af'+a.no); } });
    d.quiz.forEach(q => { if (q.opts.length !== 4 || q.a < 0 || q.a > 3 || !q.exp) { allOk = false; detail.push(dk+'.q:'+q.q.slice(0,10)); } });
    let zh = d.vocab.every(v => v.w && v.cn && v.ipa && v.note);
    if (!zh) { allOk = false; detail.push(dk+'.vocab字段'); }
  });
  allOk ? ok('shopping 3天×(7词+5词组+5句型cn+5表达+5词缀+10题) 配比齐') : bad('shopping 配比缺陷: ' + detail.join(' | '));
}
// ===== 日历 =====
const calOk = tcal['2026-11-22'] && tcal['2026-11-22'].topic === 'ukbi_madya_e' && tcal['2026-11-22'].day === 1
  && tcal['2026-11-24'] && tcal['2026-11-24'].topic === 'ukbi_madya_e' && tcal['2026-11-24'].allDays;
calOk ? ok('topicCalendar 11-22~24 E套挂接') : bad('topicCalendar E套缺');
const ccalOk = ccal['2026-11-22'] && ccal['2026-11-22'].topic === 'shopping' && ccal['2026-11-22'].day === 1
  && ccal['2026-11-24'] && ccal['2026-11-24'].topic === 'shopping' && ccal['2026-11-24'].allDays;
ccalOk ? ok('caCalendar 11-22~24 shopping挂接') : bad('caCalendar shopping缺');
// ===== 1122笔记改挂 =====
const n22 = db['2026-11-22'];
n22 && n22.topicKey === 'ukbi_madya_e' && n22.day === 1 && n22.entries.length === 39
  ? ok('1122笔记改挂E套Day1+39条保留') : bad('1122笔记改挂异常: ' + JSON.stringify(n22 && {k:n22.topicKey,d:n22.day,n:n22.entries.length}));
// ===== bitVocabDB =====
Object.keys(bv).length === 3449 ? ok('bitVocabDB 3449') : bad('bitVocabDB=' + Object.keys(bv).length);
const newW = ['sikap','nada','implikasi','gaya','logika','rinci','tampilan','tersurat','pernyataan','narasi','motif','etalase','pedagang','pasar tradisional','menukar','keluhan','cacat','purna jual'];
const miss = newW.filter(w => !bv[w]);
miss.length === 0 ? ok('18新词全入库') : bad('缺: ' + miss.join(','));
let bitOk = true;
newW.forEach(w => { const e = bv[w]; if (!e.root || !e.formsNote || !e.note || e.examples.length !== 3) { bitOk = false; bad('BIT字段缺陷: ' + w); } });
bitOk && ok('18条BIT九字段+3例句');
bv['tersurat'] && bv['tersurat'].note.includes('tersirat') ? ok('tersurat↔tersirat辨析在库') : bad('tersurat note缺辨析');
// ===== 版本 =====
html.includes('<title>LEO-BIR V4.55.6</title>') ? ok('title V4.55.6') : bad('title');
html.includes('V4.55.6 / Versi') ? ok('badge V4.55.6') : bad('badge');
html.includes('E套+CA话题5双课 · 11-22~24') ? ok('ver div 更新') : bad('ver div');
html.includes('topicData[info.topic]') && html.includes('function renderCA(') ? ok('C5/CA渲染路由在位') : bad('渲染路由缺失');
console.log(fail ? ('SMOKE RESULT: ' + fail + ' FAIL') : 'SMOKE RESULT: ALL PASS');
process.exit(fail ? 1 : 0);
