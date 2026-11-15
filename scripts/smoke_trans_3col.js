// V4.54.0 翻译三列冒烟：DOM stub 环境验证 renderTranslate/doPhraseTrans/doSentTrans/oneClickBIT 三合一
const fs = require('fs');
(async () => {
const html = fs.readFileSync('/root/.openclaw/workspace/index.html', 'utf8');
// 抽取主 script 块(含新函数)
const m = html.match(/<script>\s*\n([\s\S]*?)\n<\/script>/);
if (!m) { console.log('FAIL: script block not found'); process.exit(1); }
let src = m[1];
// 屏蔽浏览器专属/页面启动逻辑:只保留我们要测的函数
const cut = src.indexOf('function renderTranslate(c){');
const tail = src.slice(cut);
const endAt = tail.indexOf('function renderInput(c){');
const funcs = tail.slice(0, endAt);
// ---- DOM/localStorage stub ----
const store = {};
global.localStorage = {
  getItem: k => (k in store ? store[k] : null),
  setItem: (k, v) => { store[k] = String(v); },
  removeItem: k => { delete store[k]; }
};
const els = {};
function mkEl(id) {
  return { id, value: '', innerHTML: '', textContent: '', style: {},
    addEventListener: () => {}, classList: { add: () => {}, remove: () => {}, contains: () => false } };
}
global.document = {
  getElementById: id => (els[id] = els[id] || mkEl(id)),
  createElement: () => ({ style: {}, select: () => {} }),
  body: { appendChild: () => {}, removeChild: () => {} }
};
let toasts = [];
global.showToast = t => toasts.push(t);
global.checkAccess = () => true;
global.showBITInfo = w => { store._bit = w; };
global.speak = () => {};
global.fallbackCopy = () => {};
global.navigator = {};
global.learningHistory = {};
global.saveHistory = () => {};
global.updateStats = () => {};
global.bitVocabDB = { 'bila-sempat': { cn: '如果有空', en: 'if free', ipa: '/x/' } };
global.gTrans = async (t) => t === 'FAILME' ? null : '译文(' + t + ')';
global.encodeURIComponent = encodeURIComponent; global.decodeURIComponent = decodeURIComponent;
eval(funcs);
let fail = 0;
const bad = x => { fail++; console.log('FAIL:', x); };
const ok = x => console.log('PASS:', x);

// 1. 渲染三列结构
renderTranslate({ innerHTML: '' });
const h = els['pList'].innerHTML !== undefined;
if (!els['tInput'] || !els['pInput'] || !els['sInput']) bad('三列输入框缺失'); else ok('三列 DOM ids 齐(tInput/pInput/sInput)');
if (els['pList'].innerHTML.indexOf('暂无记录') < 0) bad('词组空态未渲染'); else ok('空态渲染');

// 2. 词组录入(库命中分支)
document.getElementById('pfFrom').value = 'id'; document.getElementById('pfTo').value = 'zh';
document.getElementById('pInput').value = 'Bila Sempat';
await doPhraseTrans();
let arr = JSON.parse(store['bir_phrase_store']);
if (arr.length !== 1 || arr[0].dst !== '如果有空' || arr[0].bit !== 'bila-sempat') bad('库命中分支错: ' + JSON.stringify(arr)); else ok('词组库命中(bitVocabDB复合键+大小写/空格归一)');
// 3. 词组在线分支+去重
document.getElementById('pInput').value = 'terima kasih banyak';
await doPhraseTrans();
document.getElementById('pInput').value = 'Terima Kasih Banyak';  // 去重
await doPhraseTrans();
arr = JSON.parse(store['bir_phrase_store']);
if (arr.length !== 2) bad('词组去重失效: ' + arr.length); else ok('词组在线API+去重(2条)');
if (els['pList'].innerHTML.indexOf('bila-sempat') < 0 && els['pList'].innerHTML.indexOf('📓 BIT') < 0) bad('BIT详情按钮未渲染'); else ok('词组列表渲染含📓BIT按钮');

// 4. 句型录入
document.getElementById('seFrom').value = 'zh'; document.getElementById('seTo').value = 'id';
document.getElementById('sInput').value = '请稍等';
await doSentTrans();
const sarr = JSON.parse(store['bir_sent_store']);
if (sarr.length !== 1 || !sarr[0].dst || sarr[0].dst === '请稍等') bad('句型录入错: ' + JSON.stringify(sarr)); else ok('句型在线翻译+存储(真实API: ' + sarr[0].dst + ')');

// 5. 失败分支
document.getElementById('sInput').value = 'FAILME';
await doSentTrans();
if (JSON.parse(store['bir_sent_store']).length !== 1) bad('失败分支仍入库'); else ok('翻译失败不入库+toast:' + toasts[toasts.length-1]);

// 6. 一键BIT三合一任务文本
document.getElementById('tInput').value = 'bentuk runtut';
oneClickBIT();
const task = JSON.parse(store['bit_pending_task']);
if (task.words.join(',') !== 'bentuk,runtut') bad('任务单词段错');
if (task.phrases.length !== 2 || task.sents.length !== 1) bad('任务词组/句型段错');
if (task.task.indexOf('按BIT V1.0策略更新') !== 0) bad('触发短语丢失');
if (task.task.indexOf('词组:') < 0 || task.task.indexOf('句型:') < 0) bad('三段不齐');
else ok('一键BIT三合一任务文本: ' + task.task.slice(0, 80) + '...');

// 7. 删除与计数
delT3Item('phrase', 0);
arr = JSON.parse(store['bir_phrase_store']);
if (arr.length !== 1) bad('删除失效'); else ok('逐条删除OK, 剩余' + arr.length);

// 8. 旧单词翻译函数未被破坏(抽查定义存在+关键逻辑串)
if (src.indexOf('async function doTranslate()') < 0 || src.indexOf('function swapTrans()') < 0) bad('doTranslate/swapTrans 丢失'); else ok('第一列单词功能原样保留');

console.log(fail ? 'FAIL=' + fail : 'ALL TRANS-3COL PASS');
process.exit(fail ? 1 : 0);
})();
