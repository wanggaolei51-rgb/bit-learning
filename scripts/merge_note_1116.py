#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# V4.53.1 1116笔记合并器：dailyNotesDB + bitVocabDB + 版本号（沿用 md_to_dailynote.py 幂等逻辑）
import json, re, io

WS = '/root/.openclaw/workspace/'
HTML = WS + 'index.html'
ENT = json.load(open(WS + 'agents/BIT/notes/2026-11-16_entries.json', encoding='utf-8'))
DATE = ENT['date']
SRC = 'BIT V1.0 + BIO 审查（V4.53.1 1116笔记 · 挂 ukbi_madya_c Day1 听力题型精讲 + directions Day1 问路基础）'

html = io.open(HTML, encoding='utf-8').read()
orig = len(html)

# ---------- 1. dailyNotesDB 合并 ----------
m = re.search(r'const dailyNotesDB = (\{.*?\n\});\n', html, flags=re.S)
assert m, 'dailyNotesDB not found'
db = json.loads(m.group(1))
assert DATE not in db, DATE + ' 已存在（重复运行？）'
db[DATE] = {"source": SRC, "entries": ENT['entries']}
new_db = 'const dailyNotesDB = ' + json.dumps(db, ensure_ascii=False, indent=2) + ';\n'
html = html[:m.start()] + new_db + html[m.end():]

# ---------- 2. bitVocabDB 合并（keyed，lowercase 键，同词覆盖） ----------
m2 = re.search(r'const bitVocabDB = (\{.*?\n\});', html, flags=re.S)
assert m2, 'bitVocabDB not found'
bv = json.loads(m2.group(1))
before = len(bv)
for e in ENT['entries']:
    bv[e['word'].lower()] = e
bv_js = ('// ===== BIT 详解库 bitVocabDB V4.31.0 新增:按词组织的累积详解库,'
         '转换器 scripts/md_to_dailynote.py 在写入每日笔记时自动并入新词条;'
         '批量生成由 BIT→BIO 流程灌入 =====\n'
         'const bitVocabDB = ' + json.dumps(bv, ensure_ascii=False, indent=2) + ';\n')
html = html[:m2.start()] + bv_js + html[m2.end():]

# ---------- 3. 归档 snippet（bit-deploy/） ----------
mmdd = DATE[5:].replace('-', '')
snippet = ('// ⚠️ 源数据档案（source archive）— 数据已内联合并进 index.html 的 dailyNotesDB，'
           '禁止以 <script> 直接引用，否则 const dailyNotesDB 重复声明会导致页面白屏。\n'
           'const dailyNotesDB = ' + json.dumps({DATE: db[DATE]}, ensure_ascii=False, indent=2) + ';\n')
io.open(WS + 'bit-deploy/dailynote_%s.js' % mmdd, 'w', encoding='utf-8').write(snippet)

# ---------- 4. 版本号三处 + changelog ----------
assert html.count('<title>LEO-BIR V4.53.0</title>') == 1
html = html.replace('<title>LEO-BIR V4.53.0</title>', '<title>LEO-BIR V4.53.1</title>')
old_ver = '<div class="ver">LEO-BIR V4.53.0 · 1116-18双课 · UKBI C套 + CA地图问路</div>'
new_ver = '<div class="ver">LEO-BIR V4.53.1 · 1116笔记19词 · UKBI C套Day1 + CA问路Day1</div>'
assert html.count(old_ver) == 1, 'ver div not found'
html = html.replace(old_ver, new_ver)
old_badge = '<span class="badge">V4.53.0 / Versi</span>'
assert html.count(old_badge) == 1
html = html.replace(old_badge, '<span class="badge">V4.53.1 / Versi</span>')

anchor = '<div style="font-size:15px;font-weight:700;color:var(--success);margin-bottom:6px">V4.53.0 (2026-11-15)</div>'
assert html.count(anchor) == 1, 'changelog anchor not found'
log_entry = ('<div style="font-size:15px;font-weight:700;color:var(--success);margin-bottom:6px">V4.53.1 (2026-11-15)</div>\n'
 '        <div style="font-size:12px;color:var(--text-light);margin-bottom:12px">\n'
 '        • <strong>1116每日笔记19词</strong>(16新+3复习,挂ukbi_madya_c Day1+directions Day1): 新16(bila-sempat/jangan-terpaku-pada/menemukan-gagasan-utama/telusuri-kata-kunci/susun-rapi-runtut/buatlah-kerangka/berpidato/memuji/pengucapan/sebenarnya/secara-singkat/penundaan/keterlambatan/pembaruan/kenaifan/prasangka) · 复习覆盖3(bentuk/kalimat-pemantik/perilaku) · 归一: bila-sempat-sempat去重/Jangan·Buatlah·Penundaan小写归一/rutut→runtut勘误/sebenarnya-pengucapan拆分(pengucapan独立词条) · bitVocabDB 3289→3305 · RCO A3对账19/19 · 19词全量IPA+每词3例句(写作口语备考+园区商务语境)<br>\n'
 '        </div>\n'
 '        ')
html = html.replace(anchor, log_entry + anchor)

# ---------- 5. 断言 ----------
assert html.count('const dailyNotesDB = {') == 1
assert html.count('const bitVocabDB = {') == 1
assert html.count('function buildDailyNoteCardForDate') >= 1
io.open(HTML, 'w', encoding='utf-8').write(html)
print('OK bitVocabDB %d->%d size %d->%d (+%d)' % (before, len(bv), orig, len(html), len(html)-orig))
