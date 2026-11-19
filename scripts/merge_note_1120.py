#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# V4.55.3 1120笔记合并器：dailyNotesDB + bitVocabDB + 版本号三处 + changelog（沿用 merge_note_1118.py 幂等逻辑）
import json, re, io, shutil

WS = '/root/.openclaw/workspace/'
HTML = WS + 'index.html'
ENT = json.load(open(WS + 'agents/BIT/notes/2026-11-20_entries.json', encoding='utf-8'))
DATE = ENT['date']
SRC = ('BIT V1.0 + BIO 审查（V4.55.3 1120笔记 · 挂 ukbi_madya_d Day2 陷阱题与干扰项攻坚 '
       '+ CA restaurant Day2 口味与结账）')

# ---------- 0. 备份 ----------
shutil.copy(HTML, '/tmp/index.html.v4552-pre1120.bak')
shutil.copy(HTML, WS + 'bit-deploy-bak/index.html.v4552.backup.20261119_1120note')

html = io.open(HTML, encoding='utf-8').read()
orig = len(html)

# ---------- 1. dailyNotesDB 合并 ----------
m = re.search(r'const dailyNotesDB = (\{.*?\n\});', html, flags=re.S)
assert m, 'dailyNotesDB not found'
db = json.loads(m.group(1))
assert DATE not in db, DATE + ' 已存在（重复运行？）'
db[DATE] = {"date": DATE, "topicKey": "ukbi_madya_d", "day": 2,
            "label": "🎓 UKBI D套 · 第2课 · 陷阱题与干扰项攻坚",
            "source": SRC, "entries": ENT['entries']}
new_db = 'const dailyNotesDB = ' + json.dumps(db, ensure_ascii=False, indent=2) + ';\n'
html = html[:m.start()] + new_db + html[m.end():]

# ---------- 2. bitVocabDB 合并（keyed，lowercase 键，同词覆盖） ----------
m2 = re.search(r'const bitVocabDB = (\{.*?\n\});', html, flags=re.S)
assert m2, 'bitVocabDB not found'
bv = json.loads(m2.group(1))
before = len(bv)
new_words = []
for e in ENT['entries']:
    key = e['word'].lower()
    if key not in bv:
        new_words.append(e['word'])
    bv[key] = e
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
assert html.count('<title>LEO-BIR V4.55.2</title>') == 1
html = html.replace('<title>LEO-BIR V4.55.2</title>', '<title>LEO-BIR V4.55.3</title>')

old_ver = '<div class="ver">LEO-BIR V4.55.2 · 1118笔记32条 · 词16+词组11+句型5</div>'
new_ver = '<div class="ver">LEO-BIR V4.55.3 · 1120笔记25条 · 词17+词组3+句型5</div>'
assert html.count(old_ver) == 1, 'ver div not found'
html = html.replace(old_ver, new_ver)

old_badge = '<span class="badge">V4.55.2 / Versi</span>'
assert html.count(old_badge) == 1
html = html.replace(old_badge, '<span class="badge">V4.55.3 / Versi</span>')

anchor = '<div style="font-size:15px;font-weight:700;color:var(--success);margin-bottom:6px">V4.55.2 (2026-11-17)</div>'
assert html.count(anchor) == 1, 'changelog anchor not found'
log_entry = ('<div style="font-size:15px;font-weight:700;color:var(--success);margin-bottom:6px">V4.55.3 (2026-11-19)</div>\n'
 '        <div style="font-size:12px;color:var(--text-light);margin-bottom:12px">\n'
 '        • <strong>1120每日笔记25条</strong>(词17+词组3+句型5,挂ukbi_madya_d Day2陷阱题与干扰项攻坚+CA restaurant Day2口味与结账): 新词10(gerd胃食管反流·医嘱联动禁忌点餐/menandatangani签署·materai印花税/asam-lambung胃酸·naik反酸/bubur粥·bubur-ayam养胃/sengaja故意·dengan-vs-tanpa-sengaja/rencanakan计划·口语省me-/diacak-acak被随机打乱·UKBI机考soal-di-acak/maju前进·辨析canggih-vs-maju/lezat美味·餐厅评价核心/terpisah分开·bayar-terpisah拆账) 复习覆盖7全量BIT升级(tandai/tanpa/muncul/menjaga/terjadi/berkembang/canggih·修库内scene-id格式缺陷tanpa-muncul-berkembang三处) 词组3(bilangan-waktu时间数词·setengah-delapan经典陷阱/kata-kondisi条件词·jika-vs-asal-vs-kecuali/resep-rahasia秘方·rahasia-dapur) 句型5(alergi-terhadap+食物点餐保命/Memo-nya-sesuai-selera-tamu宴请确认/Saya-pesan-rendang-satu-sama-nasi-putih点单骨架/菜名+itu+diolah-dengan-cara+apa探问做法/Apa-hidangan-khas开场两连问) · RCO A3对账词17/17+词组3/3+句型5/5 · 75例句99变形行 · bitVocabDB 3386→3396<br>\n'
 '        </div>\n'
 '        <div style="font-size:15px;font-weight:700;color:var(--success);margin-bottom:6px">V4.55.2 (2026-11-19 补记)</div>\n'
 '        <div style="font-size:12px;color:var(--text-light);margin-bottom:12px">\n'
 '        • <strong>CA restaurant修复+内容升级</strong>: ①渲染器格式修复(ex字符串数组/顶层slots-reuse-cn-level/affixes加no/level统一basic-intermediate-professional——Day1白屏根因) ②三档例句差距拉开(基础=生存最短/进阶=社交润滑/专业=商务敬语谈判,冒烟断言prof>basic×1.15) ③策略文件C6_CA_CATAT升v1.4 · 冒烟67/67 PASS<br>\n'
 '        • <strong>V4.55.1 1119每日笔记35条</strong>(20词12新+8覆盖+14词组+1句型,挂ukbi_madya_d Day1+restaurant Day1,bitVocabDB 3354→3370,RCO A3对账20/20)<br>\n'
 '        </div>\n'
 '        ')
html = html.replace(anchor, log_entry + anchor)

# ---------- 5. 断言 ----------
assert html.count('const dailyNotesDB = {') == 1
assert html.count('const bitVocabDB = {') == 1
assert html.count('function buildDailyNoteCardForDate') >= 1
io.open(HTML, 'w', encoding='utf-8').write(html)
print('OK bitVocabDB %d->%d (new: %s)' % (before, len(bv), ', '.join(new_words)))
print('size %d->%d (+%d)' % (orig, len(html), len(html)-orig))
