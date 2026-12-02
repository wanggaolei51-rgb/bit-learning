#!/usr/bin/env python3
"""PACK1 注入器 V2：topicData.ukbi_pack1(dayData驱动) + caData.ukbi_pack1 + bitVocabDB 37条 + 双日历 11-26~30
渲染侧已加 renderPackDay + dayData 分支 + CA readingPassage（TSO 先行完成）"""
import json, sys

WS = "/root/.openclaw/workspace"
html = open(f"{WS}/index.html", encoding="utf8").read()
c5 = json.load(open(f"{WS}/agents/UKBI/c5_pack1_content.json", encoding="utf8"))
ca = json.load(open(f"{WS}/agents/UKBI/ca_pack1_content.json", encoding="utf8"))

def js(obj):
    return json.dumps(obj, ensure_ascii=False)

def block_end(s, open_idx):
    d = 0
    for k in range(open_idx, len(s)):
        ch = s[k]
        if ch == '{': d += 1
        elif ch == '}':
            d -= 1
            if d == 0: return k
    raise RuntimeError("unbalanced")

# ---------- 1. 构造 topicData.ukbi_pack1 ----------
wm = c5["writingModel"]
model_speech = {
    "day": 5, "title": "写作满分范文 · Karangan Model Hujan Buatan",
    "icon": "🏆", "words": c5.get("wordCount", 207), "time": 180,
    "content": "\n\n".join(wm["paragraphs"]),
    "trans": "【写作范文】第一段：人工降雨是让天下雨的技术——旱季缺水时的解决办法。第二段：三大益处——助农抗旱、净化空气、预防山火，还能增加清水供应。第三段：这项技术重要且有益，应继续发展，希望更多地区受益。"
}

# dayData：按天 {grammar:{title,rules,examples}, vocab, scenes, speeches}
dayData = {}
all_vocab, all_scenes, all_speeches, all_rules = [], [], [], []
for d in range(1, 6):
    dd = c5[f"day{d}"]
    speeches_d = list(dd["speeches"])
    if d == 5:
        speeches_d = speeches_d + [model_speech]
    dayData[str(d)] = {
        "grammar": {"title": f"Day {d} · 本课语法考点 / Tata Bahasa", "rules": dd["grammar"], "examples": []},
        "vocab": dd["vocab"],
        "scenes": dd["scenes"],
        "speeches": speeches_d,
    }
    all_vocab.extend(dd["vocab"])
    all_scenes.extend(dd["scenes"])
    all_speeches.extend(dd["speeches"])
    for r in dd["grammar"]:
        rr = dict(r); rr["name"] = f"Day{d} · " + rr["name"]
        all_rules.append(rr)

topic = {
    "title": c5["title"], "icon": c5["icon"], "days": 5,
    "vocab": all_vocab, "scenes": all_scenes, "speeches": all_speeches,
    "grammar": {"title": "UKBI第1套考点语法 / Tata Bahasa Paket 1", "rules": all_rules},
    "examQuiz": {str(d): c5[f"day{d}"]["examQuiz"] for d in range(1, 6)},
    "dayData": dayData,
}

# ---------- 2. 构造 caData.ukbi_pack1 ----------
def norm_passage(arr):
    if isinstance(arr, dict): return arr
    return {"title": " · ".join(p["title"] for p in arr), "text": "\n\n---\n\n".join(p["text"] for p in arr)}
ca_topic = {
    "title": ca["title"], "icon": ca["icon"], "level": ca["level"], "days": 5,
    "day1": ca["day1"], "day2": ca["day2"], "day3": ca["day3"],
    "day4": ca["day4"], "day5": ca["day5"],
}
for d in range(1, 6):
    dd = ca_topic[f"day{d}"]
    if "readingPassage" in dd:
        dd["readingPassage"] = norm_passage(dd["readingPassage"])

# ---------- 3. bitVocabDB 追加 ----------
new_words = c5.get("bitEntries", [])
if not new_words:
    print("FATAL: bitEntries 空"); sys.exit(1)

# ---------- 执行注入 ----------
# topicData:插在 "ukbi_madya_e":{ 块尾后
i = html.index('"ukbi_madya_e": {')
oe = html.index("{", i)
te = block_end(html, oe)
html = html[:te+1] + ',"ukbi_pack1":' + js(topic) + html[te+1:]
print(f"topicData.ukbi_pack1 注入 @块尾{te} ({len(js(topic))}字符)")

# caData:插在 "shopping":{ 块尾后
i = html.index('"shopping": {')
oe = html.index("{", i)
te = block_end(html, oe)
html = html[:te+1] + ',"ukbi_pack1":' + js(ca_topic) + html[te+1:]
print(f"caData.ukbi_pack1 注入 @块尾{te} ({len(js(ca_topic))}字符)")

# bitVocabDB:库尾 } 前
i = html.index('const bitVocabDB = {')
oe = html.index("{", i)
te = block_end(html, oe)
addition = "," + ",".join(f'{json.dumps(e["word"], ensure_ascii=False)}:{js({k: v for k, v in e.items() if k != "word"})}' for e in new_words)
html = html[:te] + addition + html[te:]
print(f"bitVocabDB +{len(new_words)}条 @库尾{te}")

# ---------- 4. 日历 ----------
topic_cal = {
    "2026-11-26": ("ukbi_pack1", 1, "🅿️1 UKBI第1套 · Day1 听力对话20题"),
    "2026-11-27": ("ukbi_pack1", 2, "🅿️1 UKBI第1套 · Day2 听力独白20题"),
    "2026-11-28": ("ukbi_pack1", 3, "🅿️1 UKBI第1套 · Day3 语法25题"),
    "2026-11-29": ("ukbi_pack1", 4, "🅿️1 UKBI第1套 · Day4 阅读24题"),
    "2026-11-30": ("ukbi_pack1", 5, "🅿️1 UKBI第1套 · Day5 写作口语+复盘"),
}
ca_cal = {
    "2026-11-26": ("ukbi_pack1", 1, "🅿️1 CA·UKBI第1套 Day1 听力对话"),
    "2026-11-27": ("ukbi_pack1", 2, "🅿️1 CA·UKBI第1套 Day2 听力独白"),
    "2026-11-28": ("ukbi_pack1", 3, "🅿️1 CA·UKBI第1套 Day3 语法全量"),
    "2026-11-29": ("ukbi_pack1", 4, "🅿️1 CA·UKBI第1套 Day4 阅读W1-3"),
    "2026-11-30": ("ukbi_pack1", 5, "🅿️1 CA·UKBI第1套 Day5 阅读W4-5+写口"),
}
anchor = '"2026-11-22": {"topic": "ukbi_madya_e", "day": 1, "label": "🎓 UKBI E套 · 第1课 · 听力推断：态度与语气"},'
pos = html.index(anchor) + len(anchor)
add_lines = "".join(f'\n  "{d}": {{"topic": "{t}", "day": {dy}, "label": "{lb}"}},' for d, (t, dy, lb) in topic_cal.items())
html = html[:pos] + add_lines + html[pos:]
print("topicCalendar +5天")

anchor2 = '"2026-11-22": {"topic": "shopping", "day": 1, "label": "🛍️ CA进阶 · 话题5 购物消费 Day1 商场选购"},'
pos = html.index(anchor2) + len(anchor2)
add_lines = "".join(f'\n  "{d}": {{"topic": "{t}", "day": {dy}, "label": "{lb}"}},' for d, (t, dy, lb) in ca_cal.items())
html = html[:pos] + add_lines + html[pos:]
print("caCalendar +5天")

open(f"{WS}/index.html", "w", encoding="utf8").write(html)
print(f"\n=== PACK1 注入完成 ===")
print(f"新库大小预期: 3502+{len(new_words)}={3502+len(new_words)}")
