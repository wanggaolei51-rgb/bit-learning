#!/usr/bin/env node
/**
 * audit_calendar.js — FATAL-6 日历↔数据一致性审计（钳制回退防线）
 * 2026-12-11 CA_UKBI Day11-16 事故立规：日历挂了 ≠ 数据注了，必须机械对账。
 * FATAL-8 (2026-12-18): 课程核心词双库覆盖审计——BUG-1 第三次复发立规（见文件尾）。
 * 用法: node audit_calendar.js [index.html路径]
 * 输出: JSON {fatal6:[...], warn8:[...]} 到 stdout
 */
const fs = require('fs');
const path = process.argv[2] || 'index.html';
const html = fs.readFileSync(path, 'utf8');
const TODAY = new Date(); TODAY.setHours(0,0,0,0);
// AUDIT_ALL_DATES=1 时审计全部历史日期（用于存量课程补审计/修复验证）；
// 默认只审计当日及未来（部署阻断语义）。
const AUDIT_ALL = process.env.AUDIT_ALL_DATES === '1';
function skipDate(date) { return !AUDIT_ALL && new Date(date + 'T00:00:00') < TODAY; }

function grabConst(name) {
  const p = html.indexOf('const ' + name + ' = {');
  if (p < 0) return null;
  const start = html.indexOf('{', p);
  // 字符串感知平衡花括号：引号集合必须含反引号——topicData 内 quiz_answers 等
  // 值是模板字面量（V4.57.5 调试确认 38 处），漏掉会把引号配对打乱导致扫穿段尾。
  // 限制：模板内 ${...} 嵌套表达式中的引号不处理（本库数据无此形态）。
  let depth = 0, inStr = false, q = null, esc = false;
  for (let i = start; i < html.length; i++) {
    const c = html[i];
    if (inStr) {
      if (esc) esc = false;
      else if (c === '\\') esc = true;
      else if (c === q) inStr = false;
    } else {
      if (c === '"' || c === "'" || c === '`') { inStr = true; q = c; }
      else if (c === '{') depth++;
      else if (c === '}') { depth--; if (depth === 0) return html.slice(start, i + 1); }
    }
  }
  return null;
}

const fatal6 = [], warn8 = [];
// 对象为 JS 字面量（无引号键并存），JSON.parse 不适用；本地可信文件，用 Function 求值
function parseConst(name) {
  const seg = grabConst(name);
  if (!seg) throw new Error('无法定位 const ' + name);
  try { return Function('return (' + seg + ')')(); }
  catch (e) { throw new Error('const ' + name + ' 求值失败: ' + e.message); }
}
const td = parseConst('topicData');
const ca = parseConst('caData');
const tcal = parseConst('topicCalendar');
const ccal = parseConst('caCalendar');

function audit(cal, db, calName, dbName) {
  for (const [date, info] of Object.entries(cal)) {
    if (skipDate(date)) continue; // 历史日期不审计（存档记录），AUDIT_ALL_DATES=1 全量
    if (!info || typeof info.day !== 'number') continue;
    if (info.allDays) continue;
    const pack = db[info.topic];
    if (!pack) {
      fatal6.push(`${calName}[${date}] topic "${info.topic}" 在 ${dbName} 中不存在`);
      continue;
    }
    let has = false;
    if (pack.dayData && typeof pack.dayData === 'object') {
      has = String(info.day) in pack.dayData;
    } else {
      has = ('day' + info.day) in pack;
    }
    if (!has) fatal6.push(`${calName}[${date}] ${info.topic} day${info.day} 无内容（渲染将钳制回退！）`);
    if (typeof pack.days === 'number') {
      const actual = Object.keys(pack).filter(k => /^day\d+$/.test(k)).length;
      const ddActual = pack.dayData ? Object.keys(pack.dayData).length : null;
      const contentN = actual || ddActual || 0;
      if (pack.days !== contentN && contentN > 0) {
        const msg = `${dbName}.${info.topic}: days 声明 ${pack.days} ≠ 实际 dayN 内容 ${contentN}`;
        if (!warn8.includes(msg)) warn8.push(msg); // 同一包被多个日历 entry 引用时去重
      }
    }
  }
}
audit(tcal, td, 'topicCalendar', 'topicData');
audit(ccal, ca, 'caCalendar', 'caData');

// ── FATAL-7 (2026-12-17 Kaidah 事故立规): CA 渲染器字段完整性 ──
// 事故: caData.ukbi_kaidah dayN 缺 expressions → renderCA 抛 TypeError
// → renderDateDetail 页签 forEach 中断 → CA 与后续页签(含百词斩)全部空白。
// renderCA 硬消费六个数组字段（含 d.expressions.map / caCount），缺一即崩。
const CA_REQUIRED = ['vocab', 'phrases', 'patterns', 'expressions', 'affixes', 'quiz'];
const fatal7 = [], warn9 = [];
for (const [date, info] of Object.entries(ccal)) {
  if (skipDate(date)) continue;
  if (!info || typeof info.day !== 'number' || info.allDays) continue;
  const pack = ca[info.topic];
  if (!pack) continue; // fatal6 已报
  ['title', 'icon', 'days', 'level'].forEach(f => {
    if (pack[f] === undefined || pack[f] === null || pack[f] === '')
      fatal7.push(`caData.${info.topic}.${f} 缺失（renderCA 头部渲染将异常）`);
  });
  const day = pack['day' + info.day];
  if (!day) continue; // fatal6 已报
  CA_REQUIRED.forEach(f => {
    if (!Array.isArray(day[f]) || day[f].length === 0)
      fatal7.push(`caData.${info.topic}.day${info.day}.${f} 缺失或为空（renderCA 将抛 TypeError → 页签面板连环空白）`);
  });
}
// C5 pack 渲染器(renderPackDay)虽对各块有 if 守卫不崩溃，但整块缺失=空课程，WARN 级
for (const [date, info] of Object.entries(tcal)) {
  if (skipDate(date)) continue;
  if (!info || typeof info.day !== 'number' || info.allDays) continue;
  const pack = td[info.topic];
  if (!pack || !pack.dayData) continue;
  const dd = pack.dayData[String(info.day)];
  if (!dd) continue;
  ['grammar', 'vocab', 'scenes', 'speeches'].forEach(f => {
    const v = dd[f];
    const empty = f === 'grammar'
      ? (!v || !Array.isArray(v.rules) || v.rules.length === 0)
      : (!Array.isArray(v) || v.length === 0);
    if (empty) warn9.push(`topicData.${info.topic}.dayData[${info.day}].${f} 缺失或为空（renderPackDay 该区块不渲染）`);
  });
}

// ── FATAL-8 (2026-12-18 BUG-1 复发立规): 课程核心词双库覆盖审计 ──
// 事故: ukbi_kaidah Day1/Day2 (V4.58.3) 上线时 11 个核心词未注入 vocabDB/bitVocabDB，
// 词卡渲染落入"双库缺失"兜底分支——用户点击无 BIT 弹窗。BUG-1 型缺陷第三次复发
// （前史: 2026-07-31 C4 生词同步、2026-10-01 生词本同步缺失）。
// 立规: 日历挂接课程当日 dayData.vocab 每个核心词必须在 vocabDB 或 bitVocabDB
// 至少其一存在完整词条，缺一词即 FATAL 阻断部署。
const fatal8 = [];
const vd = parseConst('vocabDB');
const bv = parseConst('bitVocabDB');
for (const [date, info] of Object.entries(tcal)) {
  if (skipDate(date)) continue;
  if (!info || typeof info.day !== 'number' || info.allDays) continue;
  const pack = td[info.topic];
  if (!pack || !pack.dayData) continue;
  const dd = pack.dayData[String(info.day)];
  if (!dd || !Array.isArray(dd.vocab)) continue;
  dd.vocab.forEach(row => {
    const w = String(Array.isArray(row) ? row[0] : row).trim().toLowerCase();
    if (!w) return;
    if (!vd[w] && !bv[w]) fatal8.push(`topicCalendar[${date}] ${info.topic} day${info.day} 核心词 "${w}" 双库缺失（词卡点击无 BIT 弹窗，BUG-1 型缺陷）`);
  });
}

console.log(JSON.stringify({ fatal6, fatal7, fatal8, warn8, warn9 }));
