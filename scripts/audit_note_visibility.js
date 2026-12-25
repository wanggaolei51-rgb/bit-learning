// audit_note_visibility.js — 日记可见性全量扫描（V4.57.8 立规，防"课时测试有、主页没有"复发）
// 用法: node scripts/audit_note_visibility.js → 输出 PASS=n FAIL=n + 失败日期清单；FAIL>0 时 exit 1（部署阻断）
// 铁律: dailyNotesDB 每一条日期在主页 renderDateDetail 必须可见（日记 CATAT tab 或纯笔记卡）
// V4.58.0 增补: 覆盖层检查 —— 文件底部 override（originalRenderCalHTML/originalAttachCalEvents 遮蔽声明）是运行时 live 代码，
// 必须同样含 dailyNotesDB 判定，否则声明级修复被遮蔽（12-14 点击无反应事故根因，第3次复发）
const fs = require('fs');
const path = require('path');
const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');
const blocks = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)];
const src = blocks[0][1];

// —— 覆盖层检查（FATAL，部署阻断）——
const ovChecks = [
  { name: 'renderCalHTML', re: /renderCalHTML\s*=\s*function/g },
  { name: 'attachCalEvents', re: /attachCalEvents\s*=\s*function/g },
];
let ovFail = [];
for (const ov of ovChecks) {
  const hits = [...html.matchAll(ov.re)].map(mm => mm.index);
  if (!hits.length) continue; // 无覆盖层时由下方渲染扫描兜底
  const seg = html.slice(hits[hits.length - 1], hits[hits.length - 1] + 4000);
  const end = seg.indexOf('\n};');
  const body = end > 0 ? seg.slice(0, end) : seg;
  if (!body.includes('dailyNotesDB')) ovFail.push(ov.name + ' 覆盖层缺 dailyNotesDB 判定');
}
if (ovFail.length) {
  console.log('覆盖层检查: FAIL [' + ovFail.join(' | ') + ']');
  process.exit(1);
}

function extractBrace(startIdx) {
  let i = src.indexOf('{', startIdx), depth = 0, inStr = false, q = '', esc = false;
  for (let j = i; j < src.length; j++) {
    const c = src[j];
    if (inStr) { if (esc) esc = false; else if (c === '\\') esc = true; else if (c === q) inStr = false; continue; }
    if (c === '"' || c === "'" || c === '`') { inStr = true; q = c; continue; }
    if (c === '{') depth++; else if (c === '}') { depth--; if (depth === 0) return src.slice(i, j + 1); }
  }
  throw new Error('brace mismatch');
}
function extractDB(name) { return extractBrace(src.indexOf('const ' + name + ' = {')); }

const dailyNotesDB = eval('(' + extractDB('dailyNotesDB') + ')');
const topicCalendar = eval('(' + extractDB('topicCalendar') + ')');
const caCalendar = eval('(' + extractBrace(src.indexOf('caCalendar = {')) + ')');
const learningHistory = {};

// —— 渲染期类型断言（V4.61.10 RCO 立规）——
// 事故链: 12-24 批次日记 entries 的 forms/examples/synonyms/antonyms 为字符串型，三件套全绿灯但
// buildNoteEntryHtml 的 .map() 上线即 TypeError 白屏（12-26 RCO FATAL 拦截）。
// 防线: 凡渲染器 .map 消费的字段，存在时必须为数组，否则 FATAL 部署阻断。
const TYPE_FIELDS = ['forms', 'synonyms', 'antonyms', 'examples'];
let typeFail = [];
for (const [dt, e] of Object.entries(dailyNotesDB)) {
  for (const en of (e.entries || [])) {
    for (const f of TYPE_FIELDS) {
      if (en[f] !== undefined && !Array.isArray(en[f])) typeFail.push(dt + '·' + (en.word || '?') + '·' + f + '=' + typeof en[f]);
    }
  }
}
if (typeFail.length) {
  console.log('渲染期类型断言: FAIL [' + typeFail.join(' | ') + ']');
  process.exit(1);
}

const cut = src.indexOf('function renderDateDetail');
const funcs = src.slice(cut, src.indexOf('function renderTranslate', cut));
const els = {};
function mkEl(id) { return { id, innerHTML: '', style: {}, querySelector: () => null }; }
global.document = { getElementById: id => els[id] || (els[id] = mkEl(id)) };
global.getTopicForDate = ds => topicCalendar[ds] || null;
global.getVideoDB = () => null;
global.navigate = () => {}; global.ddTab = () => {};
global.renderTopicDetail = el => { el.innerHTML = 'C5'; };
global.renderCAInto = el => { el.innerHTML = 'CA'; };
global.showToast = () => {}; global.goBack = () => {};
// buildDailyNoteCardForDate 真实存在于 block0 顶层；此处仅 stub 控制流返回值用于断言可见性
global.buildDailyNoteCardForDate = ds => '<div>Catatan Harian ' + ds + '</div>';
eval(funcs);

let pass = 0; const fail = [];
for (const ds of Object.keys(dailyNotesDB).sort()) {
  const c = mkEl('s' + ds);
  try { renderDateDetail(c, ds); } catch (e) { fail.push(ds + ' ERR:' + e.message.slice(0, 50)); continue; }
  if (c.innerHTML.includes('日记 CATAT') || c.innerHTML.includes('Catatan Harian')) pass++;
  else fail.push(ds);
}
console.log('日记可见性全量扫描: PASS=' + pass + ' FAIL=' + fail.length + (fail.length ? ' [' + fail.join(', ') + ']' : ''));
process.exit(fail.length ? 1 : 0);
