#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# V4.55.4 1121笔记合并器：dailyNotesDB + bitVocabDB + 版本号三处 + changelog
import io, json, re, shutil

WS = '/root/.openclaw/workspace/'
HTML = WS + 'index.html'
ENT = json.load(open(WS + 'agents/BIT/notes/2026-11-21_entries.json', encoding='utf-8'))
DATE = ENT['date']
SRC = ('BIT V1.0 + BIO 审查（V4.55.4 1121笔记 · 挂 ukbi_madya_d Day3 提分冲刺与临场策略 '
       '+ CA restaurant Day3 商务宴请）')

# ---------- 0. 备份 ----------
shutil.copy(HTML, '/tmp/index.html.v4553-pre1121.bak')
shutil.copy(HTML, WS + 'bit-deploy-bak/index.html.v4553.backup.20261120_1121note')

html = io.open(HTML, encoding='utf-8').read()
orig = len(html)

# ---------- 1. dailyNotesDB ----------
m = re.search(r'const dailyNotesDB = (\{.*?\n\});', html, flags=re.S)
assert m, 'dailyNotesDB not found'
db = json.loads(m.group(1))
assert DATE not in db, DATE + ' 已存在'
db[DATE] = {"date": DATE, "topicKey": "ukbi_madya_d", "day": 3,
            "label": "🎓 UKBI D套 · 第3课 · 提分冲刺与临场策略",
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
assert html.count('<title>LEO-BIR V4.55.3</title>') == 1
html = html.replace('<title>LEO-BIR V4.55.3</title>', '<title>LEO-BIR V4.55.4</title>')
old_ver = '<div class="ver">LEO-BIR V4.55.3 · 1120笔记25条 · 词17+词组3+句型5</div>'
new_ver = '<div class="ver">LEO-BIR V4.55.4 · 1121笔记38条 · 词23+词组9+句型6</div>'
assert html.count(old_ver) == 1, 'ver div'
html = html.replace(old_ver, new_ver)
old_badge = '<span class="badge">V4.55.3 / Versi</span>'
assert html.count(old_badge) == 1
html = html.replace(old_badge, '<span class="badge">V4.55.4 / Versi</span>')

anchor = '<div style="font-size:15px;font-weight:700;color:var(--success);margin-bottom:6px">V4.55.3 (2026-11-19)</div>'
assert html.count(anchor) == 1, 'changelog anchor'
log = ('<div style="font-size:15px;font-weight:700;color:var(--success);margin-bottom:6px">V4.55.4 (2026-11-20)</div>\n'
 '        <div style="font-size:12px;color:var(--text-light);margin-bottom:12px">\n'
 '        • <strong>1121每日笔记38条</strong>(词23+词组9+句型6,挂ukbi_madya_d Day3提分冲刺与临场策略+CA restaurant Day3商务宴请): 新词9(sesungguhnya其实·正式副词/petunjuk提示·pe-an名词化/mengecoh误导·D套核心动词/fakta事实·berfakta/jebakan陷阱·soal-jebakan/tampak看似·jawaban-tampak-benar/menjelang临近日·大事件前夕/gelisa焦躁·gelisah变体/langganan常客·pelanggan客户) 复习覆盖14(durasi/yakin/keputusan/mendekati/penguasaan⚠️勿混pengusaha/pemahaman/kemahiran/sambil/sementara/cemas/tanpa沿用1120版/kuah/tagihan/struk) 词组9(pengalihan-yang-cerdas精巧干扰·D套术语/pengetahuan-sendiri自身认知·tes不考场外知识/sambil-lalu顺路/sambil-jalan边走边/tanpa-kecuali无一例外/tanpa-sadar不知不觉/tanpa-mengurangi恕我直言客套/tanpa-gangguan无干扰/bebas-dari免于·不含坚果) 句型6(Ketelitian-membedakan-skor-Madya-tinggi-dan-rendah主题句·呼应1120-ketelitian/我不能吃[食材]能做不加[食材]的吗·海鲜禁忌保命/Permisi-minta-tagihannya买单开场/Berapa-totalnya总额确认/Bisa-bayar-dengan-kartu-QRIS-Tolong-buatkan-faktur-nota商务票据/Bisa-bayar-masing-masing-Dua-kartu-terpisah拆账·联动1120-terpisah) · RCO A3对账23/23+9/9+6/6(emahaman归一pemahaman) · 114例句91变形行 · bitVocabDB 3384→3408<br>\n'
 '        </div>\n'
 '        ')
html = html.replace(anchor, log + anchor)

# ---------- 5. 断言 ----------
assert html.count('const dailyNotesDB = {') == 1
assert html.count('const bitVocabDB = {') == 1
assert html.count('function buildDailyNoteCardForDate') >= 1
io.open(HTML, 'w', encoding='utf-8').write(html)
print('OK bitVocabDB %d->%d (new: %s)' % (before, len(bv), ', '.join(new_words)))
print('size %d->%d (+%d)' % (orig, len(html), len(html)-orig))
