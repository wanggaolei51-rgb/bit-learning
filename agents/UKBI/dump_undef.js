// dump renderCA day6 输出中 undefined 上下文
const fs = require('fs');
const html = fs.readFileSync('/root/.openclaw/workspace/index.html', 'utf8');
function extractConst(name, endName) {
  const c0 = html.indexOf('const ' + name);
  const cc = html.indexOf('const ' + endName, c0);
  return eval('(' + html.slice(html.indexOf('{', c0), html.lastIndexOf('};', cc) + 1) + ')');
}
const caData = extractConst('caData', 'caCalendar');
function grab(name) { const s = html.indexOf('function ' + name + '('); const e = html.indexOf('\nfunction ', s); return html.slice(s, e); }
function grabLine(name) { const s = html.indexOf('function ' + name + '('); const e = html.indexOf('\n', s); return html.slice(s, e); }
global.location = { hash: '' };
global.document = { querySelectorAll: () => [], getElementById: () => null, createElement: () => ({ style: {}, setAttribute(){}, appendChild(){} }) };
global.caInjectStyles = () => {}; global.caClickWords = (s) => String(s); global.speak = () => {};
global.caAffixGo = () => {}; global.caWordPopup = () => {}; global.caQuizAnswers = {}; global.caQuizSubmitted = false;
global.caPick = () => {}; global.caSubmit = () => {};
const renderCA = new Function('caData','caInjectStyles','caClickWords','speak','caAffixGo','caWordPopup','caQuizAnswers','caQuizSubmitted','caPick','caSubmit','location',
  grabLine('caE') + '\n' + grabLine('caLvNorm') + '\n' + grabLine('caLvBadge') + '\n' + grabLine('caLvTag') + '\n' + grab('caCount') + '\n' + grab('renderCA') + '\nreturn renderCA;'
)(caData, global.caInjectStyles, global.caClickWords, global.speak, global.caAffixGo, global.caWordPopup, global.caQuizAnswers, global.caQuizSubmitted, global.caPick, global.caSubmit, global.location);
const el = { innerHTML: '' };
renderCA(el, 'ukbi_pack1', 6, true);
const h = el.innerHTML;
let i = -1;
while ((i = h.indexOf('undefined', i + 1)) >= 0) {
  console.log('--- @' + i + ' ---');
  console.log(h.slice(Math.max(0, i - 220), i + 60).replace(/\n/g, '⏎'));
  if (i > 60000) break;
}
console.log('total undefined count:', (h.match(/undefined/g) || []).length);
