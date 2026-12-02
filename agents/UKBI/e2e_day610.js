// E2E: renderDateDetail 双渲染冒烟 (12-01~12-05) — 标签路由 + 真实 renderCA
const fs = require('fs');
const html = fs.readFileSync('/root/.openclaw/workspace/index.html', 'utf8');
function grab(name) { const s = html.indexOf('function ' + name + '('); const e = html.indexOf('\nfunction ', s); return html.slice(s, e); }
function grabLine(name) { const s = html.indexOf('function ' + name + '('); const e = html.indexOf('\n', s); return html.slice(s, e); }
function ex(name, endName) { const c0 = html.indexOf('const ' + name); const cc = html.indexOf('const ' + endName, c0); return eval('(' + html.slice(html.indexOf('{', c0), html.lastIndexOf('};', cc) + 1) + ')'); }
function exUntil(name) { const c0 = html.indexOf('const ' + name); const s0 = html.indexOf('{', c0); let depth = 0, instr = null, i = s0; for (; i < html.length; i++) { const ch = html[i]; if (instr) { if (ch === '\\') i++; else if (ch === instr) instr = null; continue; } if (ch === '"' || ch === "'") { instr = ch; continue; } if (ch === '{') depth++; else if (ch === '}') { depth--; if (depth === 0) break; } } return eval('(' + html.slice(s0, i + 1) + ')'); }
const caData = ex('caData', 'caCalendar');
const topicData = ex('topicData', 'topicCalendar');
const topicCalendar = exUntil('topicCalendar');
const caCalendar = exUntil('caCalendar');
const els = {};
global.document = {
  getElementById: (id) => (els[id] = els[id] || { innerHTML: '', querySelector: () => null }),
  querySelectorAll: () => [],
  createElement: () => ({ style: {}, setAttribute() {}, appendChild() {} })
};
global.location = { hash: '' };
global.learningHistory = {};
global.getVideoDB = () => ({});
global.getTopicForDate = (ds) => topicCalendar[ds];
global.renderVideoBanner = () => '';
global.ddTab = () => {};
global.goBack = () => {};
global.showDateStudyRecord = () => {};
global.renderCADate = () => {};
global.renderTopicDetail = (el, ds, tc) => { el.innerHTML = 'C5TOPIC_OK day=' + tc.day + ' topic=' + tc.topic + ' quiz=' + (topicData[tc.topic] && topicData[tc.topic].examQuiz ? topicData[tc.topic].examQuiz[String(tc.day)].questions.length : '?'); };
global.caInjectStyles = () => {}; global.caClickWords = s => String(s); global.speak = () => {}; global.caAffixGo = () => {}; global.caWordPopup = () => {};
global.caQuizAnswers = {}; global.caQuizSubmitted = false; global.caPick = () => {}; global.caSubmit = () => {};
global.wrapClickableWords = s => String(s); global.eqPick = () => {};
const fn = new Function('caData', 'topicData', 'topicCalendar', 'caCalendar', 'learningHistory', 'getVideoDB', 'getTopicForDate', 'document', 'location', 'renderVideoBanner', 'ddTab', 'goBack', 'showDateStudyRecord', 'renderCADate', 'renderTopicDetail', 'caInjectStyles', 'caClickWords', 'speak', 'caAffixGo', 'caWordPopup', 'caQuizAnswers', 'caQuizSubmitted', 'caPick', 'caSubmit', 'wrapClickableWords', 'eqPick',
  grabLine('caE') + '\n' + grabLine('caLvNorm') + '\n' + grabLine('caLvBadge') + '\n' + grabLine('caLvTag') + '\n' + grab('caCount') + '\n' + grab('renderCA') + '\nfunction renderCAInto(el,topic,day){renderCA(el,topic,day,true);}\n' + grab('renderDateDetail') + '\nreturn renderDateDetail;'
)(caData, topicData, topicCalendar, caCalendar, global.learningHistory, global.getVideoDB, global.getTopicForDate, global.document, global.location, global.renderVideoBanner, global.ddTab, global.goBack, global.showDateStudyRecord, global.renderCADate, global.renderTopicDetail, global.caInjectStyles, global.caClickWords, global.speak, global.caAffixGo, global.caWordPopup, global.caQuizAnswers, global.caQuizSubmitted, global.caPick, global.caSubmit, global.wrapClickableWords, global.eqPick);
let fail = 0;
for (const ds of ['2026-12-01', '2026-12-02', '2026-12-03', '2026-12-04', '2026-12-05']) {
  for (const k in els) delete els[k];
  const el = { innerHTML: '' };
  try {
    fn(el, ds);
    const c5 = els['ddp-c5'] ? els['ddp-c5'].innerHTML : '';
    const ca = els['ddp-ca'] ? els['ddp-ca'].innerHTML : '';
    const tabOk = el.innerHTML.includes('📚 C5 课程') && el.innerHTML.includes('🚀 CA 进阶');
    const c5ok = c5.startsWith('C5TOPIC_OK');
    const caok = ca.includes('CA 进阶') && ca.includes('每日一测') && !ca.includes('undefined') && ca.length > 5000;
    console.log(ds, tabOk ? '双标签✓' : '双标签✗', c5ok ? 'C5路由✓(' + c5.slice(12, 30) + ')' : 'C5✗', caok ? 'CA渲染✓ len=' + ca.length : 'CA✗ len=' + ca.length);
    if (!tabOk || !c5ok || !caok) fail++;
  } catch (e) { console.log(ds, 'THROW:', e.message.slice(0, 120)); fail++; }
}
console.log(fail ? ('E2E FAIL=' + fail) : 'E2E 5天双渲染 PASS');
process.exit(fail ? 1 : 0);
