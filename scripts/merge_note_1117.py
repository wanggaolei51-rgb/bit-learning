#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# V4.54.2 1117笔记合并器：dailyNotesDB + bitVocabDB + 版本号（沿用 merge_note_1116.py 幂等逻辑）
import json, re, io

WS = '/root/.openclaw/workspace/'
HTML = WS + 'index.html'
ENT = json.load(open(WS + 'agents/BIT/notes/2026-11-17_entries.json', encoding='utf-8'))
DATE = ENT['date']
SRC = 'BIT V1.0 + BIO 审查（V4.54.2 1117笔记 · 挂 ukbi_madya_c Day2 应用文阅读与写作 + directions Day2 距离与交通）'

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
assert html.count('<title>LEO-BIR V4.54.1</title>') == 1
html = html.replace('<title>LEO-BIR V4.54.1</title>', '<title>LEO-BIR V4.54.2</title>')
old_ver = '<div class="ver">LEO-BIR V4.54.1 · 翻译三列 · 词组+句型+三合一BIT</div>'
new_ver = '<div class="ver">LEO-BIR V4.54.2 · 1117笔记26条 · 词15+词组6+句型5</div>'
assert html.count(old_ver) == 1, 'ver div not found'
html = html.replace(old_ver, new_ver)
old_badge = '<span class="badge">V4.54.0 / Versi</span>'
assert html.count(old_badge) == 1
html = html.replace(old_badge, '<span class="badge">V4.54.2 / Versi</span>')

anchor = '<div style="font-size:15px;font-weight:700;color:var(--success);margin-bottom:6px">V4.54.0 (2026-11-15)</div>'
assert html.count(anchor) == 1, 'changelog anchor not found'
log_entry = ('<div style="font-size:15px;font-weight:700;color:var(--success);margin-bottom:6px">V4.54.2 (2026-11-16)</div>\n'
 '        <div style="font-size:12px;color:var(--text-light);margin-bottom:12px">\n'
 '        • <strong>1117每日笔记26条</strong>(15词+6词组+5句型,挂ukbi_madya_c Day2+directions Day2): 新词5(kebetulan巧合/bertepatan恰逢/disengaja故意/canggih先进/jaraknya其距离) 复习覆盖10(lomba/syarat/bukti/takdir/ukuran/memenuhi/ketentuan/keuntungan/gerbang/benda全量BIT升级3例句) 词组6(kata-ganti代词/butir-telur一个鸡蛋/helai-rambut一根头发/memenuhi-kriteria符合标准/persis-di-depan-tugu就在碑前/keuntungan-dan-kerugian利弊) 句型5(问路三式Bagaimana-cara/Jalan-ini-menuju/Nanti-belok-kanan-begitu-lihat-menara-air+走近路Lebih-cepat-lewat-jalan-belakang+客套邀请Bila-sempat-mari-mampir,全部directions Day2语境) · bitVocabDB 3305→3321 · RCO A3对账26/26 PASS<br>\n'
 '        • <strong>V4.54.1</strong>(2026-11-16 晨): 翻译中心语言切换行对齐修复(单词列select+⇄+select换行→nowrap+flex等宽)<br>\n'
 '        </div>\n'
 '        ')
html = html.replace(anchor, log_entry + anchor)

# ---------- 5. 断言 ----------
assert html.count('const dailyNotesDB = {') == 1
assert html.count('const bitVocabDB = {') == 1
assert html.count('function buildDailyNoteCardForDate') >= 1
io.open(HTML, 'w', encoding='utf-8').write(html)
print('OK bitVocabDB %d->%d size %d->%d (+%d)' % (before, len(bv), orig, len(html), len(html)-orig))
