# CA_UKBI 备考进阶策略 / CA_UKBI Strategy

> **版本**: 1.0 | 创建: 2026-11-25 | 状态: ✅ 待 Leo_kimi 审定后生效
> **性质**: CA 序列的 UKBI 备考特化话题组 —— **暂停 CA 顺延话题**（暂停点 = 话题5 shopping 之后，2026-11-25 自主复习日起算）
> **前置**: CA v1.4（[CA-进阶课程策略](CA-进阶课程策略.md)）/ C6_CA_CATAT v1.1（[整合策略](C6_CA_CATAT-课程整合策略.md)）
> **配套**: UKBI 项目 Agent 包（[UKBI-PROJECT-AGENT-PACK](UKBI-PROJECT-AGENT-PACK.md)）负责原料生产，本策略负责课件落地

---

## 〇、建立背景（Leo_kimi 2026-11-25 指令）

> "我最近要专注于参加 UKBI 的考试，CA 按之前话题顺延生成的课题的部分要暂停，但需要基于这个 CA 的策略生成一个 CA_UKBI 这个话题要与每天的 C5 话题要对应。CA_UKBI 最下面有一个测试题这个要是每个包里的原题。"

- 用户购入 **UKBI 官方试题库 4 套**（已转 PDF：考试规则 + 第 1 套），由 UKBI 项目转结构化原料
- C5 新话题 = 官方套题拆解课（`ukbi_pack1`~`ukbi_pack4`），CA_UKBI 与其逐日对应
- 下月考试，30 天计划见 [UKBI-30天备考计划](UKBI-30天备考计划.md)

---

## 一、定位与冻结条款

### 1.1 CA_UKBI 是什么
- **不是新策略体系**：CA v1.4 的全部结构条款（四块 / 七字段句型 / 等级配比 / 词缀循环 / 渲染器字段规范）原样沿用
- **是 CA 的"换队列"**：话题队列从「顺延序列（话题6 待定）」切换到「UKBI 套题对应序列」
- **与 C5 的对应关系（铁律 R1）**：
  ```
  C5 当天话题 = ukbi_packN DayM  →  CA_UKBI 当天 = caData.ukbi_packN DayM
  同一天、同一套题、同一部分，C5 讲基础，CA_UKBI 讲进阶
  ```
- 恢复条件：考试结束后，Leo_kimi 指令恢复顺延（从话题6 续跑，词缀 coef 随轮次延续）

### 1.2 冻结点记录（防止恢复时断档）
- CA 已上线：话题1 见面 / 2 介绍 / 3 地图问路(meeting) / 4 参观(tour) / 5 购物消费(shopping)——**shopping 为顺延暂停前最后话题**
- 词缀循环进度：30 词缀多轮已过，coef 当前值以 git 历史 caData 为准，恢复时沿用
- CA_UKBI 期间词缀块**继续轮转不暂停**（coef 照常每轮 +1，月封顶 5）

---

## 二、课时量与结构（沿用 CA v1.4，仅测试题源变更）

| 块 | 内容 | 来源规则（CA_UKBI 特化） |
|---|---|---|
| 1 词汇 | 7 词 + 5 词组 | **从当天 C5 套题部分语料中提取 B1-B2 升阶词**：题目原文里出现、C5 未收的考点词优先；等级配比 1/4/2 |
| 2 万能句型 | 5 条（必带 cn） | **从当天题型反推**：听力日 = 推断/转折/建议句型；阅读日 = 定语从句/指代/长难句拆解；写作日 = 框架/连接/观点句型 |
| 3 常用表达 | 5 条 | 当天考试部分的功能表达（如听力日 = 请求重复、澄清、确认；口语日 = 开场/展开/收尾） |
| 4 词缀 | 5/天（30 词缀轮转） | 与玫瑰图联动不变；**优先选当天套题语料中出现的派生词做例词** |
| **测试** | **10 题** | **★ 铁律 R2：官方原题，一字不改 ★** 见下 |

### 测试题源分配（铁律 R2 实施细则）
- 每天 10 题 = 当天对应套题对应部分的**原题原文**（含选项、题号），答案与解析放题后折叠区
- 题目分配表（每套题固定，保证 4 套全覆盖且 Week4 有模考余量）：

| 日次 | C5 部分 | CA_UKBI 10 题取自 | C5 quiz 15 题取自 |
|---|---|---|---|
| Day1 | 听力+语用 | 听力原题 10（2 篇对话/独白） | 听力原题 15（3 篇） |
| Day2 | 阅读+写作 | 阅读原题 10（2 篇 wacana） | 阅读原题 15（3 篇） |
| Day3 | 口语+全卷复盘 | 语用/语法找错原题 10 + 口语题面 | 语用/语法原题 15 |

- 每套消耗 75 题入测试，**剩余约 30 题 + 写作 2 题 + 口语 2 题进入 Week4 模考池**（4 套共余 ~120 题 + 8 写作 + 8 口语）
- ⚠️ **听力音频边界**：PDF 无音频。CA_UKBI 听力题以「阅读版」呈现（题面+选项原文），训练重点是预读选项、关键词定位；听力真练由 C5 场景对话 + 播报承担。若试题库书带音频二维码，用户补传后 UKBI 项目补转录音文本

---

## 三、数据结构（caData 注入规范，延续 V4.51.1 渲染器）

```js
caData = {
  "ukbi_pack1": {
    "title": "UKBI 官方套题1 / Paket Soal UKBI 1",
    "days": 3,
    "day1": {
      "vocab":   [ /* BIT 九字段词条 ×7 */ ],
      "phrases": [ { id, idText, cn, usage } ×5 ],
      "patterns":[ { cat, formula, structure, grammar, scene, ex[], cn, slots[], reuse, level } ×5 ],
      "expressions": [ { level(basic/intermediate/professional), scene, id, cn, note } ×5 ],
      "affixes": [ { no, affix, type, func, rule, derivations[], examples[], coef } ×5 ],
      "quiz":    [ /* 官方原题 10 题，特殊格式见下 */ ]
    }, "day2": {}, "day3": {}
  }, "ukbi_pack2": {}, "ukbi_pack3": {}, "ukbi_pack4": {}
}
```

### quiz 官方原题格式（CA_UKBI 专用）
```js
{
  "qType": "listening",              // listening / reading / grammar / speaking
  "source": "Paket 1 · Dialog 2 · No.6-10",  // 原题定位标注（铁律：必须可回溯）
  "passage": "…",                    // 听力/阅读材料原文（PDF 转录稿）
  "question": "…",                   // 题面原文
  "options": ["a. …","b. …","c. …","d. …"],  // 选项原文（UKBI 多为 4 选 1）
  "answer": "c",
  "explain": "…",                    // 解析：考点 + 干扰项分析
  "level": "intermediate"
}
```
- speaking 题无选项：`options` 空数组，`question` 为题面+提示（pemantik），`answer` 给评分要点示范
- **禁改题面**：转录稿必须一字不差；模糊处标 `[?]` 由用户核对原书（UKBI 项目 S1 规范）

### 注入与渲染红线（沿用 v1.4 + C5 教训）
- patterns.ex = **字符串数组**（"印尼句（中文）"），禁对象数组；顶层必含 level/cn/slots/reuse
- affixes 必含 no 数字编号；level 统一 basic/intermediate/professional
- 注入后冒烟：node 提取 caData eval + 逐字段断言 + 三天全渲染模拟（V4.42.1 白屏教训）
- quiz 渲染器：CA_UKBI 话题走独立 quiz 模板（passage 区块 + 原题排版），不复用普通 CA 单题模板——**需要 TSO 小改渲染器**，列入实施任务

---

## 四、生产流水线

```
官方 PDF ──(UKBI 项目 Agent 包)──→ pack JSON 原料（题目/语料/考点词）
    ↓
Leo_kimi(我)：pack JSON ──→ C5 ukbi_packN 课件 + caData.ukbi_packN 四块内容
    ↓
BIO 审查 → RCO 审计（A3 词级对账 + A6 语言校对 + 原题保真抽检）
    ↓
TSO 注入 → 冒烟 → check_syntax → deploy-check → commit → 线上验证
```

- **原题保真抽检（RCO 新增 A7 检查）**：抽 20% 官方原题与用户原书逐字核对；发现改写 → FAIL
- C5 与 CA_UKBI **同日同包上线**（用户每天 C5+CA 双修，缺一白屏）
- 每日笔记照常（CATAT 不停），日记词条与当天套题语料重合时优先入课件

---

## 五、与现有 UKBI 课程的关系

| 课程 | 来源 | 定位 | 状态 |
|---|---|---|---|
| ukbi_madya ~ E 套 | 自研模拟 | 考试规则/题型启蒙 | 已上线 5 套，保留 |
| ukbi_real / drill / diary_1/2 | 自研模拟 | 实战演练 | 已上线，保留 |
| **ukbi_pack1~4** | **官方试题库** | **考前精研主线（本策略主线）** | pack1 待原料 |
| CA_UKBI | 官方试题库升阶 | 与 pack1~4 逐日对应 | 待原料 |

- 自研模拟课**不撤**，作为先修沉淀；备考期学习优先级：官方套题课 > 日记复习 > 模拟课补漏

---

## 六、变更记录

| 日期 | 版本 | 变更 | 触发 |
|---|---|---|---|
| 2026-11-25 | 1.0 | 初版：暂停顺延 + UKBI 套题对应队列 + 原题测试铁律 R2 + 题目分配表 + RCO A7 原题保真抽检 + quiz 专用格式 | Leo_kimi 指令 |
