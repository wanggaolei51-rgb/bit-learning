// Day6-10 二刷周渲染冒烟 — renderCA + renderExamQuizCard + CA 数据契约
const fs = require('fs');
const html = fs.readFileSync('/root/.openclaw/workspace/index.html', 'utf8');

// ---------- 数据抽取 ----------
function extractConst(name, endName) {
  const c0 = html.indexOf('const ' + name);
  const cc = html.indexOf('const ' + endName, c0);
  return eval('(' + html.slice(html.indexOf('{', c0), html.lastIndexOf('};', cc) + 1) + ')');
}
const caData = extractConst('caData', 'caCalendar');
const topicData = (() => {
  const c0 = html.indexOf('const topicData');
  const cc = html.indexOf('const topicCalendar', c0);
  return eval('(' + html.slice(html.indexOf('{', c0), html.lastIndexOf('};', cc) + 1) + ')');
})();

// ---------- 函数抽取 ----------
function grab(name) {
  const s = html.indexOf('function ' + name + '(');
  if (s < 0) throw new Error('missing ' + name);
  const e = html.indexOf('\nfunction ', s);
  if (e < 0) throw new Error('no end for ' + name);
  return html.slice(s, e);
}
function grabLine(name) {
  const s = html.indexOf('function ' + name + '(');
  const e = html.indexOf('\n', s);
  return html.slice(s, e);
}

// ---------- 环境 ----------
global.location = { hash: '' };
global.document = { querySelectorAll: () => [], getElementById: () => null, createElement: () => ({ style: {}, setAttribute(){}, appendChild(){} }) };
global.caInjectStyles = () => {};
global.caClickWords = (s) => String(s);
global.speak = () => {};
global.caAffixGo = () => {};
global.caWordPopup = () => {};
global.caQuizAnswers = {}; global.caQuizSubmitted = false;
global.caPick = () => {};
global.caSubmit = () => {};
global.wrapClickableWords = (s) => String(s);
global.eqPick = () => {};

const renderCA = new Function(
  'caData','caInjectStyles','caClickWords','speak','caAffixGo','caWordPopup','caQuizAnswers','caQuizSubmitted','caPick','caSubmit','location',
  grabLine('caE') + '\n' + grabLine('caLvNorm') + '\n' + grabLine('caLvBadge') + '\n' + grabLine('caLvTag') + '\n' +
  grab('caCount') + '\n' + grab('renderCA') + '\nreturn renderCA;'
)(
  caData, global.caInjectStyles, global.caClickWords, global.speak, global.caAffixGo, global.caWordPopup,
  global.caQuizAnswers, global.caQuizSubmitted, global.caPick, global.caSubmit, global.location
);

const renderExamQuizCard = new Function('wrapClickableWords', grab('renderExamQuizCard') + '\nreturn renderExamQuizCard;')(global.wrapClickableWords);

let fail = 0;
const bad = [];

// ---------- CA day6-10 渲染 ----------
const CA_DAYS = { 6: 10, 7: 10, 8: 10, 9: 8, 10: 5 };
for (let d = 6; d <= 10; d++) {
  try {
    const el = { innerHTML: '' };
    renderCA(el, 'ukbi_pack1', d, true);
    const h = el.innerHTML;
    const checks = [
      ['CA 进阶', h.includes('CA 进阶')],
      ['词汇块', h.includes('① 词汇')],
      ['句型块', h.includes('③ 万能句型')],
      ['词缀块', h.includes('⑤ 词缀专项')],
      ['测验块', h.includes('⑥ 每日一测')],
      ['quiz题数', (h.match(/class="caq-opt/g) || []).length === CA_DAYS[d] * 4],
      ['非空', h.length > 6000],
      ['无undefined', !h.includes('undefined')],
      ['无NaN', !h.includes('NaN')],
    ];
    const b = checks.filter(c => !c[1]);
    if (b.length) { fail++; console.log('CA day' + d + ' FAIL:', b.map(x => x[0]).join(',')); }
    else console.log('CA day' + d + ' render PASS · len=' + h.length + ' · quiz=' + CA_DAYS[d]);
  } catch (e) { fail++; console.log('CA day' + d + ' THROW:', e.message); }
}

// ---------- C5 examQuiz 6-10 渲染 ----------
const t5 = topicData['ukbi_pack1'];
const EQ_N = { 6: 8, 7: 9, 8: 10, 9: 10, 10: 8 };
for (let d = 6; d <= 10; d++) {
  try {
    const h = renderExamQuizCard(t5.examQuiz[String(d)]);
    const qCount = (h.match(/eqPick\('/g) || []).length / 4; // 每题4按钮
    const checks = [
      ['标题', h.includes(t5.examQuiz[String(d)].title.slice(0, 10))],
      ['题数', qCount === EQ_N[d]],
      ['溯源no', (h.match(/原题 no\./g) || []).length === EQ_N[d]],
      ['无undefined', !h.includes('undefined')],
      ['解析块', h.includes('💡')],
    ];
    const b = checks.filter(c => !c[1]);
    if (b.length) { fail++; console.log('C5 examQuiz d' + d + ' FAIL:', b.map(x => x[0]).join(',')); }
    else console.log('C5 examQuiz d' + d + ' PASS · 题数=' + qCount);
  } catch (e) { fail++; console.log('C5 examQuiz d' + d + ' THROW:', e.message); }
}

// ---------- CA 数据契约 ----------
for (let d = 6; d <= 10; d++) {
  const dd = caData['ukbi_pack1']['day' + d];
  const probs = [];
  if (dd.vocab.length !== 7) probs.push('vocab!=' + dd.vocab.length);
  if (dd.patterns.length !== 5) probs.push('patterns!=5');
  if (dd.expressions.length !== 5) probs.push('expr!=5');
  if (dd.affixes.length !== 10) probs.push('affixes!=10');
  for (const a of dd.affixes) for (const e of (a.examples || [])) {
    if (typeof e !== 'object' || typeof e.id !== 'string' || typeof e.cn !== 'string') probs.push('affix example非{id,cn}:' + a.affix);
  }
  for (const q of dd.quiz) if (!q.exp || !q.no) probs.push('quiz缺exp/no:' + q.no);
  if (probs.length) { fail++; console.log('CA契约 day' + d + ' FAIL:', probs.join('; ')); }
  else console.log('CA契约 day' + d + ' PASS');
}
// C5 dayData 契约
for (let d = 6; d <= 10; d++) {
  const dd = t5.dayData[String(d)];
  const probs = [];
  if (dd.vocab.length !== 10) probs.push('vocab!=10');
  if (dd.scenes.length !== 3) probs.push('scenes!=3');
  if (dd.speeches.length !== 1) probs.push('speeches!=1');
  if (dd.grammar.rules.length !== 6) probs.push('rules!=6');
  for (const sp of dd.speeches) for (const s of (sp.sentences || [])) if (!s.trans) probs.push('speech句缺trans');
  if (probs.length) { fail++; console.log('C5契约 d' + d + ' FAIL:', probs.join('; ')); }
  else console.log('C5契约 d' + d + ' PASS');
}
// 双库: BITNEW 5词入 bitVocabDB
const _b0 = html.indexOf('const bitVocabDB');
const bvd = eval('(' + html.slice(html.indexOf('{', _b0), html.indexOf('\n', _b0)).replace(/;\s*$/, '') + ')');
for (const w of ['berlatar', 'interaktif', 'genre', 'berteduh', 'konversi']) {
  if (!bvd[w]) { fail++; console.log('bitVocabDB 缺 ' + w); }
  else if (!bvd[w].ipa || !bvd[w].cn || !bvd[w].forms || !bvd[w].examples) { fail++; console.log(w + ' 字段不全'); }
}
console.log('bitVocabDB 5新词双库校验 PASS (total=' + Object.keys(bvd).length + ')');

console.log(fail ? ('FAIL=' + fail) : 'ALL SMOKE PASS');
process.exit(fail ? 1 : 0);
