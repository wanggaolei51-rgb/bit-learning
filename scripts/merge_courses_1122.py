#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# V4.55.6 双课合并器：topicData(+ukbi_madya_e) + caData(+shopping) + 双日历 + 1122笔记改挂 + bitVocabDB(+18) + 版本
import io, json, re, shutil

WS = '/root/.openclaw/workspace/'
HTML = WS + 'index.html'
E = json.load(open(WS + 'agents/BIT/courses/ukbi_madya_e.json', encoding='utf-8'))
CA = json.load(open(WS + 'agents/BIT/courses/ca_shopping.json', encoding='utf-8'))
BIT = json.load(open(WS + 'agents/BIT/notes/course_1122_bit.json', encoding='utf-8'))

shutil.copy(HTML, '/tmp/index.html.v4555-pre-courses.bak')
shutil.copy(HTML, WS + 'bit-deploy-bak/index.html.v4555.backup.20261121_courses')

html = io.open(HTML, encoding='utf-8').read()
orig = len(html)

def sub1(anchor, repl, tag):
    global html
    assert html.count(anchor) == 1, 'anchor not unique: ' + tag
    html = html.replace(anchor, repl)

# ---------- 1. topicData + ukbi_madya_e ----------
e_json = json.dumps({"ukbi_madya_e": E}, ensure_ascii=False, indent=1)
e_json = e_json[len('{'):-len('}')].strip().rstrip(',')
sub1('\n  }\n};\n\n  const topicCalendar = {',
     '\n  },\n' + e_json + '\n};\n\n  const topicCalendar = {', 'topicData tail')

# ---------- 2. caData + shopping ----------
ca_json = json.dumps({"shopping": CA}, ensure_ascii=False, indent=1)
ca_json = ca_json[len('{'):-len('}')].strip().rstrip(',')
sub1('\n}\n,};\n\nconst caCalendar = {',
     '\n}\n,\n' + ca_json + '\n,};\n\nconst caCalendar = {', 'caData tail')

# ---------- 3. topicCalendar 11-22~24 ----------
cal_e = ('"2026-11-22": {"topic": "ukbi_madya_e", "day": 1, "label": "🎓 UKBI E套 · 第1课 · 听力推断：态度与语气"},\n'
         '"2026-11-23": {"topic": "ukbi_madya_e", "day": 2, "label": "🎓 UKBI E套 · 第2课 · 长难句与指代追踪"},\n'
         '"2026-11-24": {"topic": "ukbi_madya_e", "day": 3, "label": "🎓 UKBI E套 · 第3课 · 写作风格与叙述连贯", "allDays": true}')
sub1('"2026-11-21": {"topic": "ukbi_madya_d", "day": 3, "label": "🎓 UKBI D套 · 第3课 · 提分冲刺与临场策略", "allDays": true}};',
     '"2026-11-21": {"topic": "ukbi_madya_d", "day": 3, "label": "🎓 UKBI D套 · 第3课 · 提分冲刺与临场策略", "allDays": true},\n'
     + cal_e + '};', 'topicCalendar tail')

# ---------- 4. caCalendar 11-22~24 ----------
cal_ca = ('"2026-11-22": {"topic": "shopping", "day": 1, "label": "🛍️ CA进阶 · 话题5 购物消费 Day1 商场选购"},\n'
          '"2026-11-23": {"topic": "shopping", "day": 2, "label": "🛍️ CA进阶 · 话题5 购物消费 Day2 价格与议价"},\n'
          '"2026-11-24": {"topic": "shopping", "day": 3, "label": "🛍️ CA进阶 · 话题5 购物消费 Day3 退换与售后", "allDays": true}')
sub1('"label": "🍽️ CA进阶 · 话题4 餐饮点餐 Day3 商务宴请",\n  "allDays": true\n }};',
     '"label": "🍽️ CA进阶 · 话题4 餐饮点餐 Day3 商务宴请",\n  "allDays": true\n },\n'
     + cal_ca + '\n};', 'caCalendar tail')

# ---------- 5. dailyNotesDB 1122 改挂新课程 ----------
m = re.search(r'const dailyNotesDB = (\{.*?\n\});', html, flags=re.S)
assert m, 'dailyNotesDB not found'
db = json.loads(m.group(1))
n22 = db['2026-11-22']
n22['topicKey'] = 'ukbi_madya_e'
n22['day'] = 1
n22['label'] = '🎓 UKBI E套 · 第1课 · 听力推断：态度与语气 + 🛍️ CA 话题5 Day1 商场选购'
n22['source'] = ('BIT V1.0 + BIO 审查（V4.55.6 1122笔记 · 挂 ukbi_madya_e Day1 听力推断：态度与语气 + CA shopping 话题5 Day1 商场选购）')
html = html[:m.start()] + 'const dailyNotesDB = ' + json.dumps(db, ensure_ascii=False, indent=2) + ';\n' + html[m.end():]

# ---------- 6. bitVocabDB +18 ----------
m2 = re.search(r'const bitVocabDB = (\{.*?\n\});', html, flags=re.S)
assert m2, 'bitVocabDB not found'
bv = json.loads(m2.group(1))
before = len(bv)
added = []
dup_warn = []
for e in BIT['entries']:
    k = e['word'].lower()
    if k in bv:
        dup_warn.append(k)
    else:
        added.append(e['word'])
    bv[k] = e
bv_js = ('// ===== BIT 详解库 bitVocabDB V4.31.0 新增:按词组织的累积详解库,'
         '转换器 scripts/md_to_dailynote.py 在写入每日笔记时自动并入新词条;'
         '批量生成由 BIT→BIO 流程灌入 =====\n'
         'const bitVocabDB = ' + json.dumps(bv, ensure_ascii=False, indent=2) + ';\n')
html = html[:m2.start()] + bv_js + html[m2.end():]

# ---------- 7. 版本三处 + changelog ----------
sub1('<title>LEO-BIR V4.55.5</title>', '<title>LEO-BIR V4.55.6</title>', 'title')
sub1('<div class="ver">LEO-BIR V4.55.5 · 1122笔记39条 · 词18+词组11+句型10</div>',
     '<div class="ver">LEO-BIR V4.55.6 · E套+CA话题5双课 · 11-22~24</div>', 'ver div')
sub1('<span class="badge">V4.55.5 / Versi</span>', '<span class="badge">V4.55.6 / Versi</span>', 'badge')

anchor = '<div style="font-size:15px;font-weight:700;color:var(--success);margin-bottom:6px">V4.55.5 (2026-11-21)</div>'
assert html.count(anchor) == 1, 'changelog anchor'
log = ('<div style="font-size:15px;font-weight:700;color:var(--success);margin-bottom:6px">V4.55.6 (2026-11-21)</div>\n'
 '        <div style="font-size:12px;color:var(--text-light);margin-bottom:12px">\n'
 '        • <strong>E套+CA话题5双课上线</strong>(11-22~24,C6_CA_CATAT v1.3配比): ⚡C6 ukbi_madya_e UKBI E套模拟(题库E卷·与前3套B/C/D共30词零重复校验PASS) — Day1听力推断态度与语气/Day2长难句与指代追踪/Day3写作风格与叙述连贯 · 10核心词(sikap态度·题眼/nada语气·线索/implikasi隐含意义/gaya风格·审题/logika逻辑/rinci详细/tampilan呈现/tersurat字面↔tersirat/pernyataan陈述/narasi叙述·开端-冲突-结局) + 3场景×5句 + 3短文50-56词 + 6语法(情感标记词sayangnya/回指-nya/selain-itu/meskipun/terlihat-terasa/引用格式) + 15题quiz · 💼CA话题5 shopping购物消费(顺延话题4 restaurant) — Day1商场选购/Day2价格与议价/Day3退换与售后 · 3天各7词+5词组+5句型(带cn翻译)+5表达+5词缀+10题 · 日历双挂接C5+CA同屏 · 1122笔记改挂E套Day1+shopping Day1 · bitVocabDB 3431→3449(+18:E套10+CA新8{motif/etalase/pedagang/pasar-tradisional/menukar/keluhan/cacat/purna-jual}) · RCO A3词表零重复PASS · 冒烟全PASS<br>\n'
 '        </div>\n'
 '        ')
html = html.replace(anchor, log + anchor)

assert html.count('const topicData = {') == 1
assert html.count('const caData = {') == 1
assert html.count('const dailyNotesDB = {') == 1
assert html.count('const bitVocabDB = {') == 1
assert html.count('"ukbi_madya_e"') >= 2
assert html.count('"shopping": {') >= 1
io.open(HTML, 'w', encoding='utf-8').write(html)
print('OK bitVocabDB %d->%d (new: %s)' % (before, len(bv), ', '.join(added)))
if dup_warn:
    print('WARN 覆盖已存在键:', ', '.join(dup_warn))
print('size %d->%d (+%d)' % (orig, len(html), len(html)-orig))
