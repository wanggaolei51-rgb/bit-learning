# -*- coding: utf-8 -*-
"""RCO A3+A7 审计 v2: 按题干文本匹配源题(消除跨科编号歧义)"""
import json, re, sys
from collections import Counter

WS = '/root/.openclaw/workspace'
html = open(f'{WS}/index.html', encoding='utf-8').read()
SRC = json.load(open(f'{WS}/agents/UKBI/ukbi_pack1.json', encoding='utf-8'))

def extract_obj(h, s):
    d = 0; i = s
    while True:
        c = h[i]
        if c == '{': d += 1
        elif c == '}': d -= 1
        if d == 0: break
        i += 1
    return h[s:i+1]

def locate_keyed(key, title_pat):
    m = re.search(rf'"{key}"\s*:\s*(\{{[^{{]*?"title"\s*:\s*"{title_pat})', html)
    return json.loads(extract_obj(html, m.start(1)))

t5 = locate_keyed('ukbi_pack1', 'UKBI真题')
ca = locate_keyed('ukbi_pack1', 'CA·UKBI')

L2I = {'A':0,'B':1,'C':2,'D':3}
def strip_opts(opts): return [re.sub(r'^[A-D]\.\s*', '', o) for o in opts]

# 全源题库扁平索引: 题干文本 → (源题, 科目, 全局编号)
allsrc = {}
def add(sec, q, gno=None):
    key = q['q'].strip()
    allsrc.setdefault(key, []).append((q, sec, gno if gno else q['no']))
for q in SRC['listening']['questions']: add('listening', q)
for q in SRC['grammar']['questions']: add('grammar', q)
base = 0
for p in SRC['reading']['passages']:
    for q in p['questions']:
        add('reading', q, base + q['no'])
    base += len(p['questions'])

fails = []
n_ok = 0
def check(q, tag):
    global n_ok
    hits = allsrc.get(q['q'].strip())
    if not hits:
        fails.append(f"{tag}: 题干在源题库中不存在 no={q.get('no')}: {q['q'][:70]}")
        return
    # 可能多题同文, 找选项也完全一致的
    exact = [h for h in hits if strip_opts(h[0]['opts']) == q['opts']]
    if not exact:
        fails.append(f"{tag}: 选项与任何同文源题不一致 no={q.get('no')}: {q['q'][:60]}")
        return
    srcq, sec, gno = exact[0]
    if q['a'] != L2I[srcq['answer']]:
        fails.append(f"{tag}: 答案错 no={q.get('no')} 注入={q['a']} 源={L2I[srcq['answer']]} ({sec}{gno})")
        return
    n_ok += 1

for dk in ['6','7','8','9','10']:
    for q in t5['examQuiz'][dk]['questions']: check(q, f'C5 d{dk}')
for dk in ['day6','day7','day8','day9','day10']:
    for q in ca[dk]['quiz']:
        check(q, f'CA {dk}')
        if 'exp' not in q or not q['exp']:
            fails.append(f"CA {dk}: no={q['no']} 缺 exp")

print(f"A7 保真核对: {n_ok} 题题干+选项+答案与源完全一致")

# 同日重叠 / 周重叠
for dd, ck in [(6,'day6'),(7,'day7'),(8,'day8'),(9,'day9'),(10,'day10')]:
    a = {q['q'][:40] for q in t5['examQuiz'][str(dd)]['questions']}
    b = {q['q'][:40] for q in ca[ck]['quiz']}
    ov = a & b
    print(f"Day{dd} C5∩CA 重叠: {len(ov)}")
for dd in range(6, 11):
    wk2 = {q['q'][:40] for q in t5['examQuiz'][str(dd)]['questions']}
    wk1 = {q['q'][:40] for q in t5['examQuiz'][str(dd-5)]['questions']}
    print(f"Day{dd} vs wk1 Day{dd-5} 重叠: {len(wk2 & wk1)}")

# 首周 CA day1-5 与二刷周文本重叠率
for d1, d2 in [('day1','day6'),('day2','day7'),('day3','day8'),('day4','day9'),('day5','day10')]:
    a = {q['q'][:40] for q in ca[d1]['quiz']}
    b = {q['q'][:40] for q in ca[d2]['quiz']}
    print(f"CA {d1}∩{d2}: {len(a & b)}/{len(b)}")

if fails:
    print(f"\n❌ {len(fails)} 处问题:")
    for f in fails[:12]: print(' -', f)
    sys.exit(1)
print("\n✅ RCO A7 PASS — 94 题全部与官方源一致")
