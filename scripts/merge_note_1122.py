#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# V4.55.5 1122笔记合并器：dailyNotesDB + bitVocabDB + 版本号三处 + changelog
import io, json, re, shutil

WS = '/root/.openclaw/workspace/'
HTML = WS + 'index.html'
ENT = json.load(open(WS + 'agents/BIT/notes/2026-11-22_entries.json', encoding='utf-8'))
DATE = ENT['date']
SRC = ('BIT V1.0 + BIO 审查（V4.55.5 1122笔记 · 自主复习日无日历课程 · D套陷阱题回顾 + restaurant 商务宴请进阶）')

shutil.copy(HTML, '/tmp/index.html.v4554-pre1122.bak')
shutil.copy(HTML, WS + 'bit-deploy-bak/index.html.v4554.backup.20261121_1122note')

html = io.open(HTML, encoding='utf-8').read()
orig = len(html)

# ---------- 1. dailyNotesDB ----------
m = re.search(r'const dailyNotesDB = (\{.*?\n\});', html, flags=re.S)
assert m, 'dailyNotesDB not found'
db = json.loads(m.group(1))
assert DATE not in db, DATE + ' 已存在'
db[DATE] = {"date": DATE, "topicKey": "review_1122", "day": None,
            "label": "📖 自主复习日 · D套回顾 + 商务宴请进阶",
            "source": SRC, "entries": ENT['entries']}
html = html[:m.start()] + 'const dailyNotesDB = ' + json.dumps(db, ensure_ascii=False, indent=2) + ';\n' + html[m.end():]

# ---------- 2. bitVocabDB ----------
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

# ---------- 3. 归档 snippet ----------
mmdd = DATE[5:].replace('-', '')
snippet = ('// ⚠️ 源数据档案（source archive）— 数据已内联合并进 index.html 的 dailyNotesDB，'
           '禁止以 <script> 直接引用，否则 const dailyNotesDB 重复声明会导致页面白屏。\n'
           'const dailyNotesDB = ' + json.dumps({DATE: db[DATE]}, ensure_ascii=False, indent=2) + ';\n')
io.open(WS + 'bit-deploy/dailynote_%s.js' % mmdd, 'w', encoding='utf-8').write(snippet)

# ---------- 4. 版本三处 + changelog ----------
assert html.count('<title>LEO-BIR V4.55.4</title>') == 1
html = html.replace('<title>LEO-BIR V4.55.4</title>', '<title>LEO-BIR V4.55.5</title>')
old_ver = '<div class="ver">LEO-BIR V4.55.4 · 1121笔记38条 · 词23+词组9+句型6</div>'
new_ver = '<div class="ver">LEO-BIR V4.55.5 · 1122笔记39条 · 词18+词组11+句型10</div>'
assert html.count(old_ver) == 1, 'ver div'
html = html.replace(old_ver, new_ver)
old_badge = '<span class="badge">V4.55.4 / Versi</span>'
assert html.count(old_badge) == 1
html = html.replace(old_badge, '<span class="badge">V4.55.5 / Versi</span>')

anchor = '<div style="font-size:15px;font-weight:700;color:var(--success);margin-bottom:6px">V4.55.4 (2026-11-20)</div>'
assert html.count(anchor) == 1, 'changelog anchor'
log = ('<div style="font-size:15px;font-weight:700;color:var(--success);margin-bottom:6px">V4.55.5 (2026-11-21)</div>\n'
 '        <div style="font-size:12px;color:var(--text-light);margin-bottom:12px">\n'
 '        • <strong>1122每日笔记39条</strong>(词18+词组11+句型10,自主复习日无日历课程·D套回顾+商务宴请进阶): 新词8(kurusan变瘦了·KBBI核实cak口语·勿混jurusan/sederhananya简而言之·-nya副词化/corak花纹风格·batik-corak/bulu羽毛·bulu-tangkis国球/memalukan丢脸·meN-kan使动/istilah术语·借词/traktir请客·traktiran/perayaan庆典·merayakan) 覆盖10(pola/kering·kekeringan干旱·keringat形近辨析/model/kesepakatan/mempengaruhi/dugaan·diduga疑似/berkas/performa/parah/acak·soal-acak乱序防作弊) 词组11(lembar-jawaban答题卡·pensil-2B/lembar-kertas草稿纸/memperkuat-fondasi巩固基础/otak-segar清醒头脑·难题放清晨/ruang-terpisah独立厅·联动1120-terpisah/jamu-tamu款待客人·印尼待客核心/layani-tamu微笑服务/membuat-persetujuan-dengan与…达成协议/jamuan-makan-malam晚宴·国宴kenegaraan/lain-kali-giliran-Anda下次轮您请客·traktir文化/peralatan-makan餐具·环保禁一次性) 句型10(沿用1121六条复习{ketelitian主题句/海鲜禁忌/买单/总额/kartu-QRIS发票/拆账}+新4{Kami-ingin-mengundang-Bapak-untuk-jamuan-makan-malam正式邀请·atas-nama-direksi升级/Untuk-kerja-sama-yang-erat-dan-langgeng祝酒词·⚠️kerja-sama分写规范/Menu-ini-favorit-saya-Rasanya-tidak-terlalu-pedas推荐菜·照顾怕辣/Coba-ini-khas-daerah-Jangan-sungkan劝菜·sungkan人情文化核心词}) · RCO A3 39/39(kurusan-KBBI核实/jamuan-makan-malam去句点归一) · 117例句75变形行 · bitVocabDB 3408→3431<br>\n'
 '        </div>\n'
 '        ')
html = html.replace(anchor, log + anchor)

assert html.count('const dailyNotesDB = {') == 1
assert html.count('const bitVocabDB = {') == 1
assert html.count('function buildDailyNoteCardForDate') >= 1
io.open(HTML, 'w', encoding='utf-8').write(html)
print('OK bitVocabDB %d->%d (new: %s)' % (before, len(bv), ', '.join(new_words)))
print('size %d->%d (+%d)' % (orig, len(html), len(html)-orig))
