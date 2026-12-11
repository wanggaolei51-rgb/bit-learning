#!/usr/bin/env node
/**
 * audit_calendar.js — FATAL-6 日历↔数据一致性审计（钳制回退防线）
 * 2026-12-11 CA_UKBI Day11-16 事故立规：日历挂了 ≠ 数据注了，必须机械对账。
 * 用法: node audit_calendar.js [index.html路径]
 * 输出: JSON {fatal6:[...], warn8:[...]} 到 stdout
 */
const fs = require('fs');
const path = process.argv[2] || 'index.html';
const html = fs.readFileSync(path, 'utf8');
const TODAY = new Date(); TODAY.setHours(0,0,0,0);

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
    if (new Date(date + 'T00:00:00') < TODAY) continue; // 历史日期不审计（存档记录）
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

console.log(JSON.stringify({ fatal6, warn8 }));
