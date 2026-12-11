#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
audit_bitvocab.py — bitVocabDB 全库质量审计（部署前必跑，RCO 防线）
用法: python3 audit_bitvocab.py [index.html路径]
退出码: 0 = 通过(无致命缺陷)；1 = 存在致命缺陷

铁律（V4.56.1 起，2026-12-11 由 71 词空 mean 事故立规）：
  FATAL 1: forms 内任何 mean 为空 → 部署阻断
  FATAL 2: forms 内 pos == "变形"（占位符未填） → 部署阻断
  FATAL 3: form 字段含编辑残留（"?" 或 "—" 或 "无/少用" 类备注） → 部署阻断
  FATAL 6: 日历指向的课程 day 在数据包中不存在（钳制回退事故，2026-12-11 CA Day11-16 立规） → 部署阻断
  WARN  4: note 为空（允许但提示）
  WARN  5: examples < 3（允许但提示）
  WARN  8: 包 days 声明计数与实际 dayN 内容数不符（允许但提示，可能藏钳制风险）
"""
import json, re, sys

def extract_db(html):
    start = html.find('const bitVocabDB = {')
    if start < 0:
        print('FATAL: 未找到 const bitVocabDB'); sys.exit(1)
    start += len('const bitVocabDB = ')
    depth, i = 0, start
    while i < len(html):
        c = html[i]
        if c == '{': depth += 1
        elif c == '}':
            depth -= 1
            if depth == 0: break
        i += 1
    return html[start:i+1], start, i+1

def extract_const(html, name):
    """字符串感知的平衡花括号提取（const NAME = {...}）"""
    p = html.find('const ' + name + ' = {')
    if p < 0: return None
    start = html.index('{', p)
    depth, i = 0, start
    in_str, q, esc = False, None, False
    while i < len(html):
        c = html[i]
        if in_str:
            if esc: esc = False
            elif c == '\\': esc = True
            elif c == q: in_str = False
        else:
            if c in '"\'': in_str, q = True, c
            elif c == '{': depth += 1
            elif c == '}':
                depth -= 1
                if depth == 0: return html[start:i+1]
        i += 1
    return None

def extract_subobj(seg, key):
    """在对象段内提取 键:{...} 的子段（键可有/无引号）"""
    m = re.search(r'(?<![\w"])"?' + re.escape(key) + r'"?\s*:\s*\{', seg)
    if not m: return None
    start = seg.index('{', m.start())
    depth, i = 0, start
    in_str, q, esc = False, None, False
    while i < len(seg):
        c = seg[i]
        if in_str:
            if esc: esc = False
            elif c == '\\': esc = True
            elif c == q: in_str = False
        else:
            if c in '"\'': in_str, q = True, c
            elif c == '{': depth += 1
            elif c == '}':
                depth -= 1
                if depth == 0: return seg[start:i+1]
        i += 1
    return None

def audit_calendar(html):
    """FATAL-6: 日历 ↔ 数据一致性（钳制回退防线）
    由 audit_calendar.js 执行（JS 解析器与原渲染器同构，杜绝解析歧义）"""
    import subprocess, os
    script = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audit_calendar.js')
    path = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
    r = subprocess.run(['node', script, path], capture_output=True, text=True, timeout=300)
    if r.returncode != 0:
        return [f'audit_calendar.js 执行失败: {r.stderr.strip()[:200]}'], []
    out = json.loads(r.stdout)
    return out.get('fatal6', []), out.get('warn8', [])

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
    html = open(path, encoding='utf-8').read()
    raw, s, e = extract_db(html)
    try:
        db = json.loads(raw)
    except Exception as ex:
        print('FATAL: bitVocabDB JSON 解析失败:', ex); sys.exit(1)

    fatal1, fatal2, fatal3 = [], [], []
    warn4, warn5 = [], []
    for w, ent in db.items():
        forms = ent.get('forms', []) or []
        for f in forms:
            fm = f.get('form', '') or ''
            mean = (f.get('mean') or '').strip()
            pos = (f.get('pos') or '').strip()
            if not mean:
                fatal1.append((w, fm))
            if pos == '变形':
                fatal2.append((w, fm))
            if '?' in fm or '—' in fm or '无' in fm or '少用' in fm:
                fatal3.append((w, fm))
        if not (ent.get('note') or '').strip():
            warn4.append(w)
        if len(ent.get('examples', []) or []) < 3:
            warn5.append(w)

    print(f'总词条: {len(db)}')
    ok = True
    if fatal1:
        ok = False
        print(f'\n[FATAL-1] forms mean 空 ({len(fatal1)}处/{len(set(w for w,_ in fatal1))}词):')
        for w, fm in fatal1: print(f'   - {w} :: {fm}')
    if fatal2:
        ok = False
        print(f'\n[FATAL-2] forms pos=变形 占位 ({len(fatal2)}处):')
        for w, fm in fatal2: print(f'   - {w} :: {fm}')
    if fatal3:
        ok = False
        print(f'\n[FATAL-3] form 字段含编辑残留 ({len(fatal3)}处):')
        for w, fm in fatal3: print(f'   - {w} :: {fm}')
    print(f'\n[WARN-4] note 空: {len(warn4)} 词')
    print(f'[WARN-5] 例句<3: {len(warn5)} 词')

    # FATAL-6 日历↔数据一致性（钳制回退防线）
    fatal6, warn8 = audit_calendar(html)
    if fatal6:
        ok = False
        print(f'\n[FATAL-6] 日历指向无内容 day（钳制回退）({len(fatal6)}处):')
        for line in fatal6: print('   -', line)
    if warn8:
        print(f'\n[WARN-8] days 声明≠实际内容数 ({len(warn8)}处):')
        for line in warn8: print('   -', line)

    print('\n=== 结果:', 'PASS ✅' if ok else 'FAIL ❌ 部署阻断 ===')
    sys.exit(0 if ok else 1)

if __name__ == '__main__':
    main()
