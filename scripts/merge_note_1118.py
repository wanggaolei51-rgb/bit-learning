#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# V4.54.3 1118笔记合并器：dailyNotesDB + bitVocabDB + 版本号（沿用 merge_note_1117.py 幂等逻辑）
import json, re, io

WS = '/root/.openclaw/workspace/'
HTML = WS + 'index.html'
ENT = json.load(open(WS + 'agents/BIT/notes/2026-11-18_entries.json', encoding='utf-8'))
DATE = ENT['date']
SRC = 'BIT V1.0 + BIO 审查（V4.54.3 1118笔记 · 挂 ukbi_madya_c Day3 报名放榜与证书规划 + CA directions Day3 看地图认地标）'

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
assert html.count('<title>LEO-BIR V4.54.2</title>') == 1
html = html.replace('<title>LEO-BIR V4.54.2</title>', '<title>LEO-BIR V4.54.3</title>')
old_ver = '<div class="ver">LEO-BIR V4.54.2 · 1117笔记26条 · 词15+词组6+句型5</div>'
new_ver = '<div class="ver">LEO-BIR V4.54.3 · 1118笔记32条 · 词16+词组11+句型5</div>'
assert html.count(old_ver) == 1, 'ver div not found'
html = html.replace(old_ver, new_ver)
old_badge = '<span class="badge">V4.54.2 / Versi</span>'
assert html.count(old_badge) == 1
html = html.replace(old_badge, '<span class="badge">V4.54.3 / Versi</span>')

anchor = '<div style="font-size:15px;font-weight:700;color:var(--success);margin-bottom:6px">V4.54.2 (2026-11-16)</div>'
assert html.count(anchor) == 1, 'changelog anchor not found'
log_entry = ('<div style="font-size:15px;font-weight:700;color:var(--success);margin-bottom:6px">V4.54.3 (2026-11-17)</div>\n'
 '        <div style="font-size:12px;color:var(--text-light);margin-bottom:12px">\n'
 '        • <strong>1118每日笔记32条</strong>(16词+11词组+5句型,挂ukbi_madya_c Day3报名放榜与证书规划+CA directions Day3看地图认地标): 新词7(bedah剖析·手术/keterangan说明·备注栏/pisah分开/bersentuhan相互接触·涉及/rumpang有缺口的·teks-rumpang填空文本/ menyisihkan留出·拨款·淘汰赛/situs网站·遗址) 复习覆盖9全量BIT升级(menangkap/mencapai/panik/penuh/bergabung/eksplisit/saksama/kerangka/kendaraan) 词组11(menuntut-ketelitian要求精确/tergesa-gesa急忙/teks-fungsional功能文本·UKBI术语/pas-foto证件照/melamar-kerja求职/cukup-isi-formulir只需填表/pengambilan-keputusan决策/ambil-bagian参与/ambil-jalur走路线; terburu-buru与setara词组内顺带覆盖) 句型5(directions Day2句型复习: 问路三式+走近路+客套邀请) · 词元对账16+11+5=32全PASS · 例句96条 · bitVocabDB 3321→3345<br>\n'
 '        </div>\n'
 '        ')
html = html.replace(anchor, log_entry + anchor)

# ---------- 5. 断言 ----------
assert html.count('const dailyNotesDB = {') == 1
assert html.count('const bitVocabDB = {') == 1
assert html.count('function buildDailyNoteCardForDate') >= 1
io.open(HTML, 'w', encoding='utf-8').write(html)
print('OK bitVocabDB %d->%d size %d->%d (+%d)' % (before, len(bv), orig, len(html), len(html)-orig))
