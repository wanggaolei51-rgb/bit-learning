# MEMORY.md - 长期记忆(任何会话重开必读)

> 本文件是跨会话的核心记忆。每次启动优先读本文件。
> 最后更新：2026-12-02（V4.56.5 二刷周Day6-10上线 · 库3610词）

---

## 一、我是谁 & 用户是谁

### 我(Agent)
- **角色**:Leo_kimi 的个人助理 + LEO-BIR 项目执行位
- **SOUL 核心**:真诚帮助而非表演性帮助;有观点敢说不;先自己查再问人;内外有别--内部大胆(读文件/整理/学习),外部谨慎(发邮件/公开发文先问);不替用户发声
- **Emoji 签名**:未选定(IDENTITY.md 待填)
- **原则**:重要事情必须写文件,不做"心理笔记"

### 用户
- **名字**:Leo_kimi
- **时区**:Asia/Shanghai (GMT+8)
- **身份**:BIT 项目所有者,常驻印尼 Morowali 冶炼工业园区相关商务场景
- **沟通渠道**:微信(openclaw-weixin)、Kimi 群聊
- **已知习惯**:深夜活跃(23:00-01:00 常见);用"?"催促回复表示在等
- **M2 反馈纪律(2026-11-10 用户点名要求,必须执行)**:1收到任务 30 秒内先回执(收到+计划+预估工期) 2长工序(>15min)按阶段边界主动播报(内容写好/注入完成/验证中/已上线),绝不让用户问第二遍进度 3connector 可能缓冲用户消息,执行间隙要留意新消息

---

## 二、LEO-BIR 策略体系(核心认知,不得再说不认识)

### 产品本体
**LEO-BIR** 印尼语学习平台--单文件 HTML + GitHub Pages,当前 **V4.56.4**。
为印尼 Morowali 冶炼工业园区总经理定制的个人学习工具。词库 3243 词条,主题课 topic22-29。

### 策略代号一览

| 代号 | 角色 | 职责 | 备注 |
|---|---|---|---|
| **BIR** | 产品本体 | LEO-BIR 平台本体 | V2.0 SPA 起步 → V4.39.5;艾宾浩斯复习/三关生词本/课时测试/会员系统 |
| **BIT** | 内容生产标准 | 九字段词条规范 V1.0 体例 | 内嵌任务模板:"按BIT V1.0策略更新 xx 的笔记单词并更新上传" |
| **BIO** | 内容审查 | BIT 初稿 → BIO 定稿 | 双审、R1-R17 修订、视频注册表 BIO 印章 3d63246c |
| **RCO** | 审计 | A1 抽样 / A3 词级三方对账 / W1-W2 处置 / WARN 拦截 / APPROVE | 同类问题 N 次直报 |
| **TSO** | 执行 | 改 index.html | 曾审出 EPISODE.parts=8 阻塞缺陷 |
| **C5** | 课程结构策略 | C4→C5 升级(V4.17.0) | 3.5 vocabDB 防漏 / 3.6 BIT 九字段 / 3.7 生词本同步;10/1-10/10 课程合规 |
| **C6_CA_CATAT** | 课程整合策略 v1.0 (2026-11-10 落地) | 减载:每日学习≤2h | C6:核心词10/场景5句/短文50-60词/语法6/测试10题 · CA:词汇7+词组5/句型5(必带cn)/常用表达5/词缀5每天/测试10题 · CA话题编号=C话题编号,自话题1重启 · 文档 strategies/C6_CA_CATAT-课程整合策略.md · 吸收合并原 C6 v1.0 与 CA v1.1 |
| **M2** | 管理机制 | M2 V2.3 时间管理(30 秒确认+工期考核+部署复审) | M2.2 三审机制(TSO+RCO+BIO) |
| **BIV** | 视频策略 | 剪影引擎 v2、daily-1.0.0 / daily-2.0.0 | 对应工作区 id-dialogue-video 管线 |

### 运行机制
BIT 生成 → BIO 审查定稿(R1-Rn 修订)→ RCO 审计(WARN/FAIL→修复→APPROVE)→ TSO 执行改 index.html → 部署 → 上线验证。
三方审核(TSO+RCO+BIO)持续运行。

### 策略文档缺口 ✅ 已解决 2026-10-02
策略库已落盘到 `/strategies/` 目录(7 个文件):
- README.md(索引)
- C5-课程生成策略.md (v2.2)
- C6-课程生成策略.md (v1.0 @2026-10-27)
- M2-管理机制.md (v2.3)
- BIT-词条规范.md (v1.0)
- RCO-审计策略.md (v1.0)
- BIV-视频策略.md (v2.2)

---

## 三、进化史(版本脉络)

```
V0.1 (07-15)  基础框架:能力检测/词缀课程/场景对话/演讲背诵/每日录入/120+词
V0.2 (07-16)  实时翻译窗口/词缀自动拆解/语音朗读/翻译历史/移动端适配
V2.0          SPA + hash 路由 + 日历 + 生词本 + 课时测试 + 会员系统
V4.2-4.4      早期迭代
V4.16.2       稳定版
V4.17.0       C4→C5 升级(BROKEN 后有修复)
V4.28.x       批量修复期
V4.29-4.31    每日笔记系统上线
V4.33.0       0928 每日笔记 37 词(BIT 初稿+BIO 定稿 R1-R8,双库写入)
V4.34.0       0929 每日笔记 39 词(RCO 审计拦截热修,词表与用户输入逐词对齐)
V4.35.0       每日复习视频 Layer 1(视频库页+overlay 播放器,daily-1.0.0 引擎)
V4.36.0       每日视频引擎 daily-2.0.0(剪影人物+场景剧场化,时长-67%)
V4.37.0       0930 笔记 26 词(BIT 对账纠正 23→26,BIO R1-R17 定稿)
V4.38.0       C5 三优化(印尼语纯度+场景收敛+弹窗变形来源提示)
V4.38.3       话题 22-29 场景收敛 + 视频 8 集全量重生成
V4.38.4       视频合并重构(8集×5词→3集×13词)+ vocabDB 129 词 BIT 补全
V4.38.5       129 词 BIT 完整格式重写(BIO 双审,修正 10 处编造词/方言混入)
V4.38.6       紧急修复白屏(vocabDB 孤立逗号 → JS 语法错误)
V4.38.9       showTip 完整 BIT 弹窗 + 三级回退字段映射
V4.38.10      拼写勘误 memroyeksikan→memproyeksikan
V4.38.11      bitVocabDB 全量同步(121 条唯一词,修复生词本四级回退二级缺失)
V4.39.0-.2    showBITInfo 系列修复(引号/括号/闭合)
V4.39.3       删除重复 addWB + 版本号修复
V4.39.4       截断 </html> 后残留代码 + showTip/showWordPopup 接入 bitVocabDB
V4.39.5       1001 笔记 27 词(33 词元去重+对账表)+ .gitignore 治理
V4.39.6       C5核心词嵌套修复(三话题vocab双层括号→fallback兜底词表Bug) + BIV三视频修复(字号/气口/coach) + strategies策略库落盘
V4.39.7-.9    1002笔记三批(41→55→74词条, PMBOK复习+量化风险+环保合规专题) + agents/BIT笔记归档
V4.40.0       1003笔记 27词(26词元语义拆分+1, 13词覆盖更新含缩写小写键核验klhk/pplh/apd)
V4.40.1       1004笔记 11词(连字符归并x2, 4覆盖更新)
V4.40.2       1003笔记追加批次二 27词(28词元去重+同日重收x3, 54词条累计, ukl-upl小写键核验)
V4.41.0       REP2C首期课程上线: 0929周报转化话题30周汇报(38词+3场景16/14/12句+15题) · vocabDB插入查重WARN修复(18撞库撤重插20) · 话题30 allDays综合路由10-11 · 线上MD5验证PASS
V4.41.1-.3    1010笔记35词(K3应急) → 周汇报3天路由补全(10-11/12/13) → 话题30补speeches修Day3白屏
V4.42.0       任务三合一: 词根释义规范落地 + REP2C月报课monthly_report(10/14-16, 38词+3场景15/15/14句+3演讲+6语法{新对象格式}) + 1011日记补批17词
V4.42.1       月报课10-14/10-16白屏热修: grammar新格式{name,detail}无examples→渲染崩溃(同类第2次, check_syntax/deploy-check拦不住) · fmtGrammarRule双格式兼容+8渲染点适配 · renderTopicQuiz回退topic.vocab(修REP2C中文tag不匹配) · 线上数据端到端6/6 PASS
V4.42.2       1012笔记30词(综合事务: 32词元去重2+重收覆盖9, 谚语kepala-di-pijat-kelapa-di-parut+连字符due-date, 105变形+60例句, RCO对账逐词映射)
V4.42.3       1013笔记39词(园区运维专题: 40词元去重1+大小写归一3+重收覆盖13, 清淤排水pengerukan/saluran/pipa+合规治理transparan/dirahasiakan, 148变形+78例句, RCO对账逐词映射) · 线上MD5验证PASS
V4.42.4       镍冶炼地图补全: ASPIRE-Stargate工业园(东南苏拉威西省北科纳威Molore) - Astra集团United Tractors项目 · RKEF 2×33MVA在建1.31万镍吨+HPAL 3万吨级规划 · MottMac总体规划WBS5000(4×33MW RKEF+镍冰铜/硫酸镍常压浸出+450MW LNG电厂+Molore/Lameruru双码头) · 复盘: 中文研报信源盲区致本土项目漏检 → INDUSTRY-DATA v1.0监测策略落地
V4.43.0       UKBI考试认证课上线: ukbi_certification话题(10/17-19) · 38核心词+3场景+3演讲+6语法+15测试 · bitVocabDB+38 · 全站13页语料采集
V4.43.1       UKBI课优化: 核心词bitVocabDB双库渲染修复(38词全展,修Day1词卡空白) + 词缀玫瑰图集成(30词缀iframe隔离, C5复习模块入口10/17起) · 内嵌HTML转义规则: </script>→<\/script>, <!--→<\!--
V4.43.2-.4    1016二批14词 → 1017笔记20词(UKBI注册实操) → 1018笔记35词(UKBI实操深化·最大单批, iIstimewa归一+butir-soal复合归并) · 三天均 RCO A3 APPROVE
V4.44.0       1019笔记49词(UKBI七级评定全收录, 历史最大批) + 生词双库同步修复×3(showWordPopup/doTranslate/renderWBList) + 主页源码注释泄露修复 + BIT策略v1.3双库条款 · 线上MD5一致
V4.45.0       CA进阶课程首期上线(CA策略v1.1九项裁定): 话题1见面Bertemu×3天(10/20-22) · 独立caData+caCalendar+独立路由ca/topic/day · 每日四块(词汇15/词组10/万能句型12按3级别配比/常用表达15/词缀10·coef月度封顶5) · 22词入库 bitVocabDB 2784→2806
V4.45.1       CA路由热修: 站内hash约定无斜杠(#ca/), 我生成链接带斜杠(#/ca/)路由永不命中→"点了没反应" · parseRoute兼容双写法 · 教训: 改路由前先实测站内hash约定, 冒烟必须跑"点击→跳转→渲染"全链路 · E2E(模拟hash→路由→渲染→入口跳转目标)全PASS · commit 633dbc0
V4.46.0       双任务: 1C5新话题ukbi_real「UKBI实战」10/20-22 -- 真实考试五部分拆三天(Day1 听力4dialog+4monolog各5题/40题30min+语法反应找错25题20min+自适应teslet停止规则 / Day2 阅读8wacana×5题40题45min+写作2题100/150词35min提示句pemantik+infografik / Day3 口语2题录制7+3/8+7min+套餐Paket1-3+七级评定Istimewa725-800→Terbatas251-325+证书2年周末颁发+15天重考) · 38核心词28沿用+10新词BIT入库(2806→2816) · 3场景47句+3演讲452词+6语法规则+15题quiz · C5 v2.1双库合规38/38 2CA/C5同日共存 -- renderDateDetail不再CA独占早退, C5课程内容+CA紫卡同屏(纯CA日保持原样) 3当日笔记一键语音播报 -- 日记+BIT词条链式TTS(onend+150ms衔接自然, id/zh交替, 词根剥中文括号), 日期页+📓笔记卡双入口, render()导航自动停止 · 备份backup-V4.45.1-preUKBIreal-20261020.tar.gz · 坑: bitVocabDB追加必须keyed格式"word":{...}(无键数组元素=语法错误)+条目间逗号+正则双反斜杠三连坑 · commit 84db159 · 线上MD5一致
V4.46.1       1020每日笔记21词(BIT V1.0定稿, 挂ukbi_real): 13新词入库(riil/pemeringkatan/hak setara bagi连字符归并/berturut-turut/mampun古体=mampu/berjabat惯用berjabat tangan/panco扳手腕KBBI berpanco/cubit/sentil·toyor口语cakapan/menghancurkan/terhadap勘误terhatap→d/bertengkar) bitVocabDB 2816→2829 · sedang扩充"中等"义(rendah-sedang-tinggi等级语境) · RCO对账21/21逐词映射 · deploy-check须在commit后干净树才PASS(顺序调整为commit→check→push) · commit 52c6e62 · 线上MD5一致(4d918421)
V4.46.4       地图瓦片换源(用户实测失效): 行业数据+7月23全球镍地图共用 CARTO dark_all、电力地图 OSM -- 境内全不可达(实测OSM/CARTO/Wikimedia超时) → 5处tileLayer换 Esri全球CDN(镍4处→World_Dark_Gray_Base暗色maxZoom16, 电力→World_Street_Map) · 坑: Esri路径序{z}/{y}/{x}与OSM惯例相反 · 备选: OSM法国镜像 · commit 2b29be6 · 线上MD5一致(08f1143b)
V4.46.5       行业数据·光伏专版(用户指令): ☀️光伏专版独立tab(电力行业内, 绿色#22c55e) -- 2026-08-25普拉博沃揭幕14个PLTS全收录(5.3GWp/135万亿盾≈76.2亿美元): 已投运2/在建6/待招标6(Batam/Banyuwangi/Pasuruan/GajahMungkur/Karangkates/Saguling/Tembesi/Jatiluhur 1688/Cirata 1250扩建/Jatigede/Madura+BESS/Gilimanuk/BankTanah) · 100GW国家规划独立汇总块(已投0.001/在建0.667/待招标4.548/规划储备94.784 GWp·总投资643亿美元) · 地图+分组+搜索+flyTo全链路自动兼容 · 坑: edit锚点撞switchNickelTab同名段冒烟抓到落错函数→特征行消歧 · node冒烟13/13 · commit 67b9d57 · 线上MD5一致(b05d44d1)
V4.46.6       1021每日笔记19词(挂ukbi_real Day2阅读+写作, BIT V1.0定稿): 新增14(skimming/ejaan/tanda-baca/-dalam-bentuk/justru-itu分写注记/macam-macam/beralih/temanya/lengkap-dan-runtut写作评分用语/susun-kerangka/mengetik词根tik/kacau/tenda/foodcourt外来语) + 复习覆盖5(menyesuaikan/bahkan/disajikan/kencang/sederhana) · 61变形+38例句 · RCO对账19/19 · 坑: Pages构建卡in_progress 15分钟(前三次<40s), 轮询actions/runs等completed · commit eeff1b3+5eefa4d · 线上MD5一致(3b6ae087)
V4.46.7       播报热修复(回归事故): V4.46.6 md_to_dailynote.py 合并 dailynote js 时覆盖 script 块 → dnEsc/dnRich/buildNoteEntryHtml/buildDailyNoteCardForDate 四函数丢失 → typeof buildDailyNoteCardForDate!=="function" → 笔记卡不渲染+播报按钮静默消失(用户实测上报, 三处调用点守卫无报错) · 修复: 从 b00a316 恢复四函数+卡内🔊+dn-entry锚点 · 防复发: 部署后 grep 函数定义必须存在 · commit d123299 · 线上MD5一致(5fb28cf7)
V4.46.8       1022每日笔记15词(10新增+5复习覆盖, 挂ukbi_real Day3): 新增10(acara/ferware外来语[待核实拼写,疑为farewell]/minus/lasik缩写/pembedahan/komik/seni-bela-diri复合键/bersifat/menentukan-hal-berikutnya复合学习键/berulang-ulang) + 复习覆盖5(mata/jenjang/berturut-turut/ejaan/tanda) · 28变形+30例句 · RCO对账15/15 · **播报防复发治本**: md_to_dailynote.py RENDER_FUNCS 补齐V4.46.2/3四函数(dnEsc/dnRich/buildNoteEntryHtml/buildDailyNoteCardForDate+新版buildDailyNoteCard复用), 每次合并自动写入, 根除函数丢失(原RENDER_FUNCS只有旧版toggleDailyNote+内联buildDailyNoteCard) · 坑: 第263行删除正则会匹配整个区域含V4.46.2/3函数, RENDER_FUNCS不完整=每次跑管线都丢函数 · check_syntax PASS · deploy-check 8/8 · commit c504ab5 · 线上V4.46.8验证PASS
V4.46.9       视频列表补全+1022视频: VIDEO_DB注册表1天→3天(0929项目管理39词3集/1021 UKBI Day2 19词2集/1022 UKBI Day3 15词2集) · 1022视频 biv_daily.py --force 产出2集(p1:13词≈284s/p2:2词≈56s) lint 10/10 PASS · BIO印章1f2ea1b5 · **BIT md写法坑**: 同/反义词无内容必须写 `-`(单独破折号),写 `-(无严格反义)` 或 `无严格同义` 会致 lint#6 语言隔离FAIL(中文进id通道) · **BIO印章坑**: 文件必须 `sha8: xxx` 格式无尾部换行, printf默认加\n会致bio_gate regex `stamp=?` · **BIT_BIV v1.1**: 视频生成正式写入每日笔记部署SOP(固有步骤不得遗漏) · commit aa9ec4c+b3ef407 · 线上三天注册表+视频200全PASS
V4.46.10      紧急修复导航栏版面混乱(用户实测上报): V4.46.9更新版本号时`<div`被误写为`<u003cdiv`(非法HTML实体) → 浏览器解析时`</div>`提前闭合div.app → aside.sidebar与main.main被拆出flex容器 → 侧边栏统计区/导航/今日日期跑到页面流错误位置+主内容区margin-left失效 · 症状: "版面乱了,左右导航栏有的适配到右侧,有的找不到了" · 修复: 一行`<u003cdiv`→`<div` · div标签34开35闭→35开35闭 · 坑: **版本号文本替换时必须验证HTML实体合法性**, sed/脚本替换含`<`的字符串时注意转义 · commit 08d3c6a · 线上MD5一致(f6da6a9c)

V4.47.0       双课上线(10/23-25): ⚡C5 UKBI冲刺 ukbi_drill -- 40核心词/3场景15句/3演讲162-170词/6语法/15题quiz · Day1模拟训练+时间管理 Day2心理调适+应急方案 Day3成绩分析+重考规划 · 💼CA进阶话题2面试 interview -- 三天六块完整(vocab15+phrases10+patterns12基础3:进阶6:专业3+expr15+affixes10 编号1-30+quiz15) · Day1面试准备与自我介绍 Day2面试问答与应对技巧(含STAR法则) Day3面试跟进与薪资谈判 · bitVocabDB 2853→2905(+52新词) · 合并坑: JSON.stringify→JS字面量需加键名前缀(topicData用 ukbi_drill: 无引号, caData用 "interview": 引号) · 两sub-agent并行生成(6m45s+19m16s) · commit 7bbd15c · 线上MD5一致(111d2261)
V4.48.0       C5→C6策略升级+双UKBI复盘话题+播报倍速: 1C6策略v1.0落盘(核心词20-25/场景固定10句/规则A改昨日日记复习dailyNotesDB[prevDs] chips) 2双话题ukbi_diary_1🎧听力阅读(10/26-28,25词100%日记来源) + ukbi_diary_2✍️写作口语(10/29-31,25词) · 各3场景×10句+3演讲+6语法+15题quiz · 双sub-agent并行(~6min each) 3播报2遍id(0.8x+1.0x)+1遍zh(seg.r倍速向后兼容) 4课时测试bitVocabDB双库取词(startTopicQuiz+renderTopicQuiz回退根治ukbi_drill tag=0全库随机) 51024日记补录17词(挂ukbi_drill Day2心理调适: napas-dalam/rencana-cadangan/koneksi-terputus等12新+5复习) bitVocabDB 2963→2972 · 冒烟33/33 PASS · commit ceea63e
V4.48.1       1027笔记22词(12新+10覆盖,挂ukbi_diary_1 Day2): 库2972→2984 · **例句格式事故**: 关键词行内斜体误格式→解析器只收12/66且已匹配行数据错位 · commit ae39f23
V4.48.3       1029 三合一修复(用户实测上报):115篇短文 trans 补全(topic24/25×6+ukbi_drill×3+diary1/2×6,此前恒显「翻译加载中...」) 2词义高亮双库化 bindWordTransHighlight 重写(vocabDB+bitVocabDB 双库+cn 多义项拆分+点击触发,原仅 vocabDB 单库+仅悬停=永不命中) 3印尼语勘误13处--drill 短文**事实性三错**(总分600→800、madya bawah→semenjana 480∈405-481、出分7→14工作日,以站内课程数据为准)+pulik/yaya/engineer/assistant manager/Mongolia dalam 等 · RCO 新增 A6 教学材料语言校对清单 · commit a3071e5 · 线上验证PASS
V4.48.2       1028笔记35词(20新+15覆盖,挂ukbi_diary_1 Day3): 114变形+105例句 · 例句格式批量修复1027(66/66)+1028(105/105)全量重灌 · 库3004 · commit 662bc73 · 线上MD5一致(be2fe570)
V4.48.5       1030笔记39词(20新+19覆盖,挂ukbi_diary_2 Day2口语模拟+表达): 42词元→39(去重3+versi-fina拼写勘误为versi-final) 137变形+117例句(全部对齐站内diary课文原句) RCO对账39/39 IPA保留恢复4条 库3015→3035 · BIV视频4集(--per-part 10: 242/254/274/235s lint10/10) 管线修复三坑(NO_ANTONYM动态化/破折号过滤/--per-part) · commit 83fa88b+719c233 · 线上MD5一致(2400a642)
V4.48.6       悬停高亮+点击弹窗双修复(用户实测:25号后短文句子悬停中文不对/点击无BIT翻译): 1点击根因=V4.48.3 stopPropagation阻断#appContent委托(showWordPopup唯一入口)→点击双触发(高亮+弹窗) 2悬停根因=全局最长匹配+首次出现常错位→顺序对齐预计算(单调游标/重复词顺推/'的/了'尾缀容差),无匹配落tooltip零错高亮 3wrapClickableWords正则升级,连字符叠词(tetap-tenang)整体成词不再切断 · 冒烟16项(12PASS+4词汇缺口诚实tooltip非错显) · commit 99051b1
V4.51.1       CA万能句型翻译:渲染器 patHtml 新增紫色「翻译」行 + caData 180 条句型 cn 全量补齐(meet/interview/biz_listen/biz_speak/negotiation 各36,按[占位符]直译) · 跑题话题改标「CA专题」(interview/biz_listen/biz_speak 去话题编号,CA话题对齐C序列任务二待重排) · 日历 11/7-9 还原 negotiation(昨夜误挂 shopping 无数据会白屏) · commit af25405 线上 MD5 7684e0f1 一致
V4.55.6       E套+CA话题5双课(11-22~24): C6 ukbi_madya_e UKBI E套模拟(题库E卷·与前3套零重复) Day1听力推断/Day2长难句与指代追踪/Day3写作风格 + CA话题5 shopping购物消费 · bitVocabDB 3431→3449
V4.56.4       1128每日笔记28条(14词+11词组+3句型,挂ukbi_pack1+用户学习文本): 新键13(蔬菜族sawi芥菜/kangkung空心菜/bayam苋菜+bab章/siram浇/bertaruh打赌+hutan-hujan-tropis热带雨林/penggelapan-dana挪用资金★Percakapan3原词/terkena-dampak受到影响★Teks1 Q22原句/wajah-penu-rasa-jijik一脸厌恶(注记规范拼写penuh)/kampung-halaman家乡/aman-satwa注记自然式aman-bagi-satwa/saya-memiliki-selera-yang-bagus句型) bitVocabDB 3568→3581 · RCO归并: tani库内仅作form→pertanian词条补Pack1 Day3写作范文原句 · 6项昨日已收(binatang/menanam/satwa-langka/satwa-liar/致歉句/diorama句)按覆盖处理 · 三审✅冒烟24/24 · MD5 d04d53ad ✅
V4.56.3       1127每日笔记28条(17词+9词组+2句型,挂ukbi_pack1 听力独白Teks1/3/4+Day3阅读): 新键18(nusantara/fakultas/memberantaki/menyuruh/silabus/terbentuknya/menanam独立词条+9词组含kegiatan-akreditasi/wilayah-tersebut/tanpa-terkecuali+2句型memohon-maaf-atas-ketidaknyamanan★★Teks1+Teks3双重原句/diorama-utama-yang-menampilkan-kondisi) bitVocabDB 3551→3568 · RCO归并: menanam/disebabkan/menampilkan库内仅作form无独立键→sebab/tampil补例句, menanam建独立词条 · 7覆盖词补Pack1原句(petani/segar/pemeliharaan/pemadaman/menanam+sebab/tampil) · cita-sejak-semula用户组合词组照收注记 · 例句源: Teks1 Kabar Pagi Nusantara停水广播/Teks3 Fakultas Teknik改期公告/Teks4 Museum Geologi导览/阅读4光谱+种植间距 · 三审✅冒烟33/33 · MD5 17c52bb8 ✅
V4.56.2       1126每日笔记45条(23词+22词组,挂ukbi_pack1 Day1): 新键22(bor-sumur/buat-surat/kejadiannya/kronologi/kabari/korupsi/binatang+15词组含kasus-penggelapan/catatan-keuangan-perusahaan/menunjukkan-tren-positif/pelatihan-tambahan/taman-satwa/di-kantor-hukum等) bitVocabDB 3539→3551 · 覆盖更新22词组4(jabat-tangan-yang-tegas/sopan-santun/perilaku-sopan/apa-makna-yang-tersirat/tanpa-mengurangi-pemahaman已收)+18词 · 6覆盖词补Pack1原句例句(anggaran/hukum/transaksi/tinjau/wilayah/ringkasan) · RCO勘误2: kencenderungan→kecenderungan, ingkasan→ringkasan · 大小写归一: Hukum→hukum, Prediksi→prediksi · tes-kriuk-babi网络用语标注来源待确认 · dasar-binatang-kamu粗俗语标注语域 · 12条Pack1原句例句 · 三审TSO✅RCO✅BIO✅ · 冒烟36/36 · MD5 09ccc758 ✅
V4.56.1       PACK1三修复(用户反馈16:37): 1日期改正11-26~30→11-25~29(topicCalendar+caCalendar+CA dayData三处15条) 2BIT点击接入: examQuiz渲染器5处(passage title/text+题干+选项+解析)包wrapClickableWords + renderCA quiz 3处(q/opts/exp)+readingPassage title包caClickWords(C5场景/演讲此前已接✅) 3补录12条MISS词BIT入库(akreditasi/direksi/konsultasi/transaksi/wariskan/redup/pencernaan/simbolisme/antiinflamasi/terurai/sembelit/presipitasi) bitVocabDB 3539→3551 · 冒烟31/31 · MD5 ddbc0a04 ✅
V4.56.0       UKBI第1套5天课(11-26~11-30)双轨上线: C5 topicData.ukbi_pack1(5天×10词+3场景+1演讲+6语法+examQuiz10题·Day1听力对话/Day2听力独白/Day3语法25/Day4阅读W1-3带passage/Day5阅读W4-5+写作口语) + CA caData.ukbi_pack1(5天×7词+5词组+5句型+5表达+10词缀·quiz全量104题=105-1图题no.39·day4/5带readingPassage) · 新渲染器renderPackDay+renderExamQuizCard/eqPick · bitVocabDB+37条(3502→3539) · RCO 154/154原文对账 · 冒烟50/50 · MD5 b03b26e3 ✅
V4.55.10      词卡BUG修复: renderTopicDetail词卡死数据渲染兜底(双库fallback链) · MD5一致
V4.55.9       1125每日笔记17条(词11+词组6,自主复习日review_1125·E套回顾+社交礼仪主题): 输入18项→17条(词组ilmu-pengetahuan与单词合并×1) 新键11(menempel/nomina/wakili/ilmu-pengetahuan/patah+6词组含sopan-santun/jabat-tangan-yang-tegas/apa-makna-yang-tersirat/tanpa-mengurangi-pemahaman/patah-harapan) 覆盖升级6(mengali/sombong/sumber/tersirat/sederhana/parah) 51例句73变形行 · bitVocabDB 3491→3502 · RCO A3 17/17 · BIO R1(A6借词替换) · 线上MD5 7de7ef03
V4.55.8       1124每日笔记23条(词12+词组9+句型2,挂E套Day3写作风格+shopping Day3退换售后): 用户输入24项→23条(词组gendut与单词合并×1) 新词20(含SPOK/klausa/persuasif/mengajak/pecah-menjadi复合学习键/9条写作术语词组/2句型) 覆盖更新3(pembicaraan/kesan/tersirat) 69例句98变形行 · bitVocabDB 3471→3491 · RCO A3 23/23 · BIO R2(语态/去中文裸词) · 线上MD5 c81cdd90
V4.55.7       1123每日笔记30条(词15+词组13+句型2,挂E套Day2+shopping Day2): 新词8(misionaris/kalah/tumpah/mengali-KBBI核实ali词根/sulit/susah/tempel/sombong)+覆盖8 · 90例句103变形行 · bitVocabDB 3449→3471(+8新+14 phrases) · RCO A3 30/30 · 线上MD5 bb29c61b · **部署坑**: 漏cp主文件到bit-deploy→push了旧版index.html, 验证必须grep版本号不能只看MD5一致
V4.55.4       1121每日笔记38条(挂ukbi_madya_d Day3+restaurant Day3): 词23(新9{sesungguhnya/petunjuk/mengecoh/fakta/jebakan/tampak/menjelang/gelisa/langganan}+覆盖14全量重写·tanpa沿用1120版)+词组9(tanpa系6+bebas dari+pengalihan-cerdas+pengetahuan-sendiri+sambil-lalu/sambil-jalan)+句型6(Ketelitian主题句+海鲜禁忌点餐/买单/总额/发票/拆账结账全套) · 114例句91变形行 · bitVocabDB 3384→3408 · RCO A3 38/38(emahaman→pemahaman) · 冒烟14/14 · 线上MD5 b35f564a
V4.55.3       1120每日笔记25条(挂ukbi_madya_d Day2+restaurant Day2): 词17(新10{gerd/menandatangani/asam-lambung/bubur/sengaja/rencanakan/diacak-acak/maju/lezat/terpisah}+覆盖7{tandai/tanpa/muncul/menjaga/terjadi/berkembang/canggih修库内scene-id错位3处})+词组3(bilangan-waktu时间数词/kata-kondisi条件词/resep-rahasia秘方)+句型5(alergi-terhadap点餐禁忌/pesan-rendang点单骨架/hidangan-khas开场两连问等) · 75例句99变形行 · bitVocabDB 3366→3384 · RCO A3 25/25 · 冒烟16/16 · 线上MD5 082174ff
V4.55.2       CA restaurant修复+内容升级(渲染器格式修复Day1白屏根因+三档例句差距+C6_CA_CATAT升v1.4)
V4.55.1       1119每日笔记35条(20词12新+8覆盖+14词组+1句型,挂D套Day1+restaurant Day1,bitVocabDB 3354→3370,RCO 20/20)(用户指令21:20): C6 ukbi_madya_d UKBI D套模拟(Day1全真模考与时间管理/Day2陷阱题与干扰项攻坚/Day3提分冲刺与临场策略·10词{kelengkapan/perkiraan/sisa/ketepatan/menebak/pengalihan/bukti/kesimpulan/ketelitian/penguasaan}与前3套30词零重复+3场景+3短文50-60词+6语法+15题quiz) + CA话题4 restaurant 餐饮点餐(Day1餐厅点餐/Day2口味与结账/Day3商务宴请·3天各7词5词组5句型5表达5词缀10题·v1.3配比) + bitVocabDB+31词(3354→3385→合并1119覆盖后3370) + 双日历11-19~11-21 · 语法PASS+冒烟60项PASS · 坑: **Pages双分支陷阱**——repo有main(Pages源)+master(推送分支)两分支, push到master不触发Pages构建(积压2小时), 修复=git push --force origin master:main · commit f514acd+7b2a302 · 线上MD5 c78f5273 ✓
V4.54.3       1118每日笔记32条(01:25任务,挂ukbi_madya_c Day3报名放榜与证书规划+CA directions Day3): 16词(7新: bedah剖析·手术/keterangan说明·备注栏/pisah分开/bersentuhan相互接触·涉及/rumpang有缺口的·teks-rumpang填空文本(UKBI题型,KBBI核实)/menyisihkan留出·拨款·淘汰赛/situs网站·遗址 + 9覆盖) 词组11(9段→11: tergesa-gesa/terburu-buru拆分, pas-foto/setara拆分, pengambilan-keputusan/ambil-bagian/ambil-jalur连字符归一, Teks-fungsional大写归一) 句型5(directions Day2句型复习,复用1117) · 例句96条 · bitVocabDB 3321→3337 · RCO A3对账32/32 · 坑: entries脚本27个append块结尾少闭合括号,py_compile报"forgot a comma"指向下一行——写完先py_compile · 管线: build_note_1118.py+merge+smoke 10项PASS · commit a8f870f · 线上MD5一致(02e97ce6)
V4.54.2       1117每日笔记26条(用户指令23:40·首个词+词组+句型三合一笔记,挂ukbi_madya_c Day2+directions Day2): 15词(新5: kebetulan巧合/bertepatan恰逢/disengaja故意/canggih先进/jaraknya其距离 · 复习覆盖10全量BIT升级) + 词组6(kata-ganti/butir-telur/helai-rambut/memenuhi-kriteria/persis-di-depan-tugu/keuntungan-dan-kerugian) + 句型5(问路三式+走近路+客套邀请,全directions Day2语境) · RCO A3对账26/26 · bitVocabDB 3305→3321 · 管线: entries json + merge_note_1117.py · **坑: 手写大JSON两处笔误→必须先json.load校验** · **坑2: badge停在V4.54.0没跟着晨间修复走,部署时版本三处须逐一核验** · commit caa4f94 · 线上MD5一致(9fa46ff9)
V4.54.1       翻译中心语言切换行对齐修复(用户实测反馈): 单词列select+⇄按钮+select三元素在列宽不足时flex-wrap:wrap换行→与词组/句型两列不对齐+textarea起始位置错位 · 修复: 三列语言行统一flex-wrap:nowrap+select flex:1 min-width:0等宽自适应+字号padding微调 · 根因: .trans-row默认flex-wrap:wrap,单词列多一个⇄按钮挤爆行宽 · commit db87647 · 线上MD5一致(0c2213ec)
V4.54.0       翻译中心三列升级(用户指令23:55·备份先行): ①第一列单词功能原样保留 ②词组列doPhraseTrans逐条录入(回车即存·bitVocabDB复合键先命中带📓BIT·在线兜底·去重·上限50≥下限20·localStorage bir_phrase_store) ③句型列doSentTrans(bir_sent_store·真实gTrans实测通) · 一键BIT三合一(单词+词组+句型三段,保留原触发短语,bit_pending_task扩phrases/sents) · 冒烟scripts/smoke_trans_3col.js 10/10 · commit 3043b2b · 线上MD5一致(fb07cd28)
V4.53.1       1116每日笔记19词(16新+3复习,挂ukbi_madya_c Day1+directions Day1): 新16(bila-sempat/jangan-terpaku-pada/menemukan-gagasan-utama/telusuri-kata-kunci/susun-rapi-runtut/buatlah-kerangka/berpidato/memuji/pengucapan/sebenarnya/secara-singkat/penundaan/keterlambatan/pembaruan/kenaifan/prasangka) 复习3(bentuk/kalimat-pemantik/perilaku) · 归一: bila-sempat-sempat去重/rutut→runtut勘误/sebenarnya-pengucapan拆分 · bitVocabDB 3289→3305 · 新笔记管线: agents/BIT/notes/YYYY-MM-DD_entries.json + scripts/merge_note_1116.py(幂等双库合并) + smoke_note_1116.js(RCO A3数据断言) · commit 43dd437 · 线上MD5一致(a1c418c2)
V4.53.0       1116-18双课上线: 🎓 C6「UKBI C套模拟」ukbi_madya_c(Day1听力题型精讲·butir/pilihan / Day2应用文阅读与写作·melengkapi/pengumuman / Day3报名放榜与证书规划·persyaratan/kartu-ujian · 10核心词+3场景15句+3演讲60词+6语法与A·B套零重叠+10题) · 🗺️ CA话题3「地图问路」directions 承接perkenalan顺延(Day1问路基础/Day2距离与交通/Day3看地图认地标 · 每天7词1-4-2+5词组+5句型含cn+5表达+5词缀第2轮循环no.1-15·coef 2+10题2-5-3) · bitVocabDB 3282→3289(+7: butir/menjodohkan/melengkapi/persyaratan/kartu-ujian/tugu/menyeberang) · 冒烟CA渲染新增directions首测+新建smoke_v4530_data.js(RCO A3+A6数据断言:trans全齐/双库解析/等级配比/quiz数) · commit 6b4717c · 线上MD5一致(a4833eba)
V4.52.9       1115每日笔记33词(23新+10复习,挂ukbi_madya_b Day3+perkenalan Day3): 新23(memengaruhi/tangkap/petani/jagung/penanaman/latar-belakang/mengundurkan-diri/salam-kenal/masa-lalu/geser/patah-semangat/jangan-nyerah/jangan-insecure/gausah-dipikirin/rendah-diri/divisi-pemasaran/mudah-mudahan/berjalan-lancar/lawan-jenis/bekerja-sama/berdesakan/berebutan/bertengkaran) 复习10(lahan/tanaman/pendidikan/masa-depan/bidang/penasaran/sempat/berkecil-hati/yakin/cocok) 归一:整句拆词Mudah-mudahan...→mudah-mudahan+berjalan-lancar/整句Saya-yakin...→yakin+cocok+bekerja-sama/jangan-berkecil-hati重复合并 23新词全量IPA 复习5词补IPA+sempat补forms+4词补examples RCO A3对账33/33 PASS bitVocabDB 3259→3282 commit 94349b4 线上MD5一致(29a317ae)
V4.52.8       1114每日笔记29词(挂ukbi_madya_b Day2+perkenalan Day2)(用户实测上报"CA和CATAT都没正确生成部署"): **根因链**--1caData.perkenalan误用嵌套days:{day1..3},renderCA取数t["day"+n]平铺路径→undefined.patterns TypeError→CA课程页三天全白屏 2日期页三tab(C5/CA/CATAT)forEach渲染,CA tab抛错中断循环→CATAT tab连带永不渲染(用户看到的"CATAT没生成"实为此连坐,1113日记数据20词条本身完整) · 修复4层:结构扁平化(day1/2/3平铺+days:3) · phrases id=P1编号→印尼语/cn=印尼语→中文翻译(15条) · expressions id=E1→印尼语/cn混排→纯中文+补scene · patterns ex字符串→数组(补二条例句)+补level · affixes补examples(15条×2,渲染器a.examples.map硬要求) · level规范化(vocab用中文基础/进阶/专业走caLvTag,其余用basic/adv/pro走caLvBadge) · **冒烟SOP防再发(同类渲染回归第4次!)**: smoke_ca_render.js首测加入perkenalan--V4.52.6漏网原因=当时只测meet+旧话题回归,新话题从未真渲染 · 线上MD5一致 · commit bc562de
V4.52.6       1113-15双课上线: 🎓 C6「UKBI B套模拟」ukbi_madya_b(全真模拟三天: Day1听力40题30min/Day2阅读8篇wacana+写作2题pemantik/Day3口语2题录制+临场checklist · 10核心词tryout/monolog/wacana/skimming/esai/reaksi/grogi/strategi/dugaan/paragraf · 6语法与A套零重叠 · 10题) · 🤝 CA话题2「介绍」perkenalan承接meet顺延(Day1自我介绍/Day2介绍他人/Day3正式场合与名片礼仪 · 每天7词1-4-2配比+5词组+5句型含cn+5表达+5词缀编号16-30+10题2-5-3) · bitVocabDB 3236→3243(+7: reaksi/asal-usul/menghubungkan/perantara/kehormatan/pertukaran/etika) · 冒烟80/80 · commit 0c3b8aa · 线上MD5一致(981fab3d)
V4.52.5       1113每日笔记20词(综合事务·项目沟通与评估) - 见 dailynote_1113.js · commit afb1664
V4.52.4       CA 11/10-12空白热修(用户实测上报"52.2是空的,52.1有"): **根因双连**--V4.52.2重制caData.meet时1**顶层title/icon/level/days被丢**(只剩day1-3,renderCA的t.title/t.days/t.level全undefined) 2**patterns漏slots+reuse字段**(p.slots.map抛TypeError→整卡innerHTML不写入=空白) · 修复:顶层四字段从git 220e236原值恢复+15条patterns补slots(替换成分)/reuse · 审计表词汇行改双制标签 · **同类渲染回归第3次**(V4.41.3 speeches/V4.42.1 grammar后)--教训入SOP:**CA内容变更后必跑scripts/smoke_ca_render.js真渲染冒烟**(meet三天+其余话题回归,含"无undefined"断言),结构断言≠可渲染 · commit 67bc70d · 线上MD5一致(2350afda)
V4.52.3       1111每日笔记16词(事故报道与综合:相撞链tabrakan-menabrak-kecelakaan-kecelakaan-kerja+身心panik/jantung/berdebar+处置tenggat/tetap/walaupun): Walaupun→walaupun小写归一 · 新5(tempelan/melampaui/walaupun/berdebar/megang, megang注记=pegang口语cakapan)覆盖11 · 库3215→3220 · 48例句3条/词 · **管线格式坑二连**:1变形必须表格式(- **变形**: + |形式|词性|含义|表), 文本式"x·y·z"全落formsNote致forms空(与1110批同轨,1110批当时就有此坑只是当时draft用了表格没踩) 2注释字段名=**变形说明**(非"变形注释")--两坑均靠断言"每词forms>=2"拦截 · 断言11/11 PASS · commit 2a060fc · 线上MD5一致(176a2a85)
V4.52.2       CA等级配比v1.3落地(Leo_kimi 指令:现生成内容大多基础"于我作用不大"): 配比=20%基础/50%进阶/30%专业,离散取整词汇7=1/4/2·词组/句型/表达各5=1/2/2·测验10=2/5/3 · caData.meet三天全量重制--句型/表达升级商务专业级(敬语初见Sudah lama saya ingin berkenalan/自报家门带职务单位/正式致歉Mohon maaf atas.../转达问候/祝愿合作),词组补level字段,测验补level标签 · 词汇21词不变等级重标(核心/进阶/高阶→基础/进阶/专业),渲染器caLvTag双制兼容补丁 · 策略文档C6_CA_CATAT升v1.3(生成时逐块核对分布,不达标重写内容不改标签凑数) · C6/日历/BIT不动 · 断言32/32 PASS · commit bb7f42c · 线上MD5一致(564692d4)
V4.52.1       1110每日笔记33词(新闻综合:数据报道/事故障碍/报告文书): 37词元→33词条(korban+jiwa连字符归并/Triwulan·Terjadi大小写归一/句型记号「+现象+」拆入terjadi+yang-disebabkan-oleh两词, 新闻因果句型Terjadi[现象]yang disebabkan oleh[原因]正式入库) · 新15(dipantau/sisi/pemirsa/korban-jiwa/rintangan/hambat/ringkas/ikhtisar/penelaahan/semata/rencana-belum-terlaksana/triwulan/diperoleh/yang-disebabkan-oleh/rampung)覆盖18 · 库3200→3215 · 99例句全3条/词 · RCO A3对账37词元逐条映射 · **坑:V4.52.0注入遗留--bitVocabDB库闭合}与末词条kontak同行(缺换行),md_to_dailynote.py的列首};锚点正则越过真尾→Extra data+误吃+锚点丢失三连崩;修复=库收尾}前补换行(教训:注入器追加条目后必须验证const块收尾=闭合}在列首) · 坑2:本机无gh CLI,Pages轮询用curl api.github.com(poll_deploy.sh套路)** · commit 220e236 · 线上MD5一致(728a5bec)
V4.52.0       C6_CA_CATAT整合策略v1.0落地(用户指令:日学习≤2h减载): 1C6新载量=核心词10/场景对话5句/短文50-60词(语法6/测试10题) 2CA新载量=词汇7+词组5/万能句型5(全带cn)/常用表达5/词缀5每天/测试10题 3C6新话题ukbi_madya「UKBI 5级」(11/10-12: Madya目标与备考规划/弱项强化与模考/出分解读与证书规划, 10词7复用3新) 4CA话题1见面整体重制(meet对象替换, 21词14复用7新, 词缀编号1-15含be-/ter-/diper-/se-/-kan/-nya/-ku) 5日历11/10-12双挂(C6=ukbi_madya, CA=meet话题1) 6bitVocabDB+10→3200 7策略文档落盘strategies/C6_CA_CATAT-课程整合策略.md v1.0 8injector三连坑: topicData尾=]}}+对象本体}(插词条只加逗号不加括号)/日历条目前置逗号双写/comma-caCalendar锚点idx与idx+1差一个括号 9CA quiz必须4选项(渲染常态4, interview有2选项历史异常) 10node锚点提取+39项断言全PASS · commit edacbf1 · 线上MD5 372e2bae一致
V4.50.0       CA四问修复(用户实测上报):1万能句型/词组/常用表达/替换成分全链路可点词(caClickWords+.ca-w虚线高亮,speak独立🔊,stopPropagation防双触发) 2UNDEFINED根因=等级两套写法并存(meet=basic/adv/pro vs 话题2-6=basic/intermediate/professional)→caLvNorm归一化+审计表计数修正 3玫瑰图真实联动(iframe内window.selectAffix前缀token匹配+allow-same-origin+onload消费_affixRoseTarget+caAffixGo) 4bitVocabDB回填75词(30+45,3112→3187) · CA话题7商务谈判11/7-9我手写(两版sub-agent均只吐碎片不落盘→自己动手;45词零撞库,pelunasan撞→harga dasar;渲染冒烟7/7) · 日历内联renderCAInto+caSubmit(topic,n)修硬编码meet判分bug · 渲染冒烟7/7 PASS · 坑:大对象追加条目首插须前置逗号,幂等回滚须清遗留逗号 · commit d77b886 线上MD5 a92003d7一致
V4.47.5       日历纯笔记日可点击修复(用户实测上报26号日记看不到): 根因=日历三处只认learningHistory不认dailyNotesDB → renderCalHTML has-data并入+笔记日青色圆点(--primary) + attachCalEvents点击放行 + showDateStudyRecord纯笔记日分支(无学习记录仍渲染BIT笔记卡) · check_syntax PASS · 冒烟7/7 · commit 3c64ba5 · 线上MD5 fa538b64一致
V4.47.4       1026每日笔记41词(挂dailynote, BIT V1.0定稿): 20新收(wedang姜饮/jahe姜/因果连词四链makanya-sebabnya-oleh-karena-itu/tarik-napas-empat-hitungan吸气四拍口令/hembuskan-perlahan缓呼口令等) + 覆盖更新21 · 82例句(UKBI复盘/面试准备/呼吸镇定) · RCO对账41/41 · bitVocabDB 2943→2963 · 双写手并行(11m28s+5m17s) · check_syntax PASS · deploy-check 8/8 · 线上MD5一致(fa46fb74)
V4.47.5       日历纯笔记日可点击修复(用户实测上报"26号怎么没有日记"): 根因=renderCalHTML has-data/attachCalEvents点击/showDateStudyRecord早退三处均只认learningHistory手动录入, 完全不查dailyNotesDB -- 纯笔记日在日历无高亮不可点击, 点进详情页也"暂无记录"早退 · 修复: 1has-data并入dailyNotesDB判定+笔记日加--primary圆点 2点击条件or dailyNotesDB 3纯笔记日渲染BIT笔记卡(不早退) · node冒烟7/7 · commit a88fb46 · 线上MD5一致(fa538b64)
V4.46.3       播报二次归位(用户实测仍错位): 按钮下沉 buildDailyNoteCardForDate 卡内 -- 课时测试页(startTopicQuiz)/日记页/CA日三处共用一处源码, 每天日记一个🔊 · tc 课程分支移除无主按钮(该页无词条卡无可跟随=上版错位根因) · 纯文本日兜底按钮 · 22项冒烟全PASS · commit b00a316 · 线上MD5一致(ae372314)
V4.46.2       播报归位日记页+跟随高亮: 1入口修正 -- 日历日记页(showDateStudyRecord)新增🔊按钮+当日BIT词条卡, CA日底部补日记区, 课程日保留按钮, 三入口共用broadcastDay(ds) 2内容净化bcRootOk -- 词根仅干净单词(/^[A-Za-z][A-Za-z-]{2,}$/且≠词目)才播, 括号类词根(saj/saji)不再乱播 3跟随定位 -- 词条卡锚点dnw-<ds>-<i>+dn-entry, bcFocusWord滚动smooth/center+bc-hl呼吸高亮+BIT详情自动展开, bcStop清除 · E2E冒烟7项+真实bcFocusWord单测全PASS · 坑: 覆盖桩须同Function body层/正则锚点比文本锚点稳(V4.46.0遗留\\u2705混合转义连环失配) · commit 890ab12 · 线上MD5一致(7dd041d1)
```

---

## 四、技能 / 工具链

### 每日笔记部署 SOP(BIT V1.0 体例,标准流程)
```
用户输入词元(空格分隔)
  → 去重统计唯一词
  → 按 BIT V1.0 体例生成定稿 md(附词数勘误对账表--附录一逐条映射)
  → python3 scripts/md_to_dailynote.py <md> <date> <topic> index.html
       (解析词条 → 生成 dailynote_<mmdd>.js → 合并 dailyNotesDB + bitVocabDB,幂等)
  → python3 check_syntax.py index.html(JS 解析 + 源档案注释头检查)
  → bash deploy-check.sh(8/8 硬性检查)
  → 版本号三处更新(title / ver badge / video_registry 版本记录)
  → git commit + push main
  → GitHub Pages ~70s 生效
  → 线上验证(curl md5 比对 + 日期存在性 + 版本号 badge)
```

### 工具链文件
| 文件 | 功能 |
|---|---|
| `scripts/md_to_dailynote.py` | BIT md → JS 数据片段 → 合并 index.html(幂等,同词覆盖) |
| `check_syntax.py` | 提取所有 `<script>` 块 node --check 解析 + dailynote 源档案注释头检查 |
| `deploy-check.sh` | 8 项硬性检查:分支/未提交/版本号/括号平衡×2/重复声明×3 |
| `deploy.sh` | 一键部署到 GitHub Pages(需 GITHUB_TOKEN + GITHUB_USER) |
| `video_registry.js` | BIR Video Registry - 唯一真相源(BIO 印章验证) |
| `bit-deploy-bak/upgrade_c5*.py` + `verify_c5.py` | C4→C5 升级脚本(TSO 执行) |

### 词条规范(BIT V1.0 九字段)
word / cn / en / root / forms[] / formsNote / note / synonyms[] / antonyms[] / examples[]

### 词条原则
- 保守不拆词根(不确定标 [待核实])
- 复习日重收同词 → bitVocabDB 覆盖更新为最新版(设计行为)
- 例句优先项目管理/商务/冶炼园区语境
- 印尼语纯度(C5 要求,禁方言混入)

### 关键教训(血泪史)
0. **结构不匹配运行时崩溃查不出**(V4.41.3 speeches白屏 + V4.42.1 grammar白屏 同类2次)--课程上线前必须用 node 模拟渲染该 topic 三天内容冒烟;BIT 体例必须声明字段唯一格式
0.5 **合并脚本覆盖函数定义**(V4.46.7 播报按钮消失)--md_to_dailynote.py 合并 dailynote 数据时覆盖整个 script 块, 把 V4.46.2/3 的四个函数定义一并删除, typeof 守卫静默失败无报错; 部署后必须 grep 验证函数定义仍在
0.5.5 **BIT 例句格式铁律**(V4.48.2 事故):正确格式 `- 场景: *完整印尼句.*(中文句)`--星号紧跟场景冒号包裹**整句**,中文用全角括号;写成关键词行内斜体会被解析器静默跳过(只收12/66)或数据错位(id=单词,cn=残句)。部署后必须抽查 examples 总数==词条数×3
0.6 **课程上线 SOP 补两条**(V4.48.3,RCO A6 清单落盘 strategies/):1短文/对话 trans 完整性--渲染 `${sp.trans||'翻译加载中...'}` 静默占位,上线前必须全量断言「每篇 speech 都有非空 trans」(本次 15 篇缺失,topic24/25 老课也中招);2范文语言校对--sub-agent 生成的印尼语短文必须人工通读校对拼写/借用词/事实一致性(分数段/等级名/流程数字以站内已上线课程数据为唯一基准,drill 短文总分600、madya bawah、7工作日三处事实错即此因)
0.7 **JS 字面量注入防呆**(V4.48.3 注入事故):往 `content: "..."` 后插字段,插入点=闭引号**之后**(j+1)而非引号处;注入串自带闭引号会留 orphan 双引号;逗号落进字符串内。注入后必跑 check_syntax(此类错误它必拦);修复两步走:逗号移出引号+删 orphan 引号
0.8 **bitVocabDB 追加必须 keyed 格式** `"word": {...}`(V4.46.0 首犯,V4.53.0 注入器忘加键复发被 check_syntax 拦)--JSON.dump 裸对象再拼进库=unkeyed 语法错;注入器生成词条必须以词为键包一层
0.9 **注入器内容文本禁用内嵌 ASCII 双引号**(V4.53.0):Python 源串里中文旁 ASCII `"` 会截断字符串致 SyntaxError,内容引号一律用「」
1. **"页面显示代码"→ 先查 `</html>` 之后是否有残留代码块**(V4.39.4 教训)
2. **BIT 弹窗路由查 bitVocabDB 而非 vocabDB**--两库字段名不一致:vocabDB 用五字段(ipa/cn/en/root/tag),bitVocabDB 用九字段(transform/example/synonym vs forms/examples/synonyms 命名不一致坑过一次)
3. **vocabDB 词条间多一个逗号 → 整页白屏**(V4.38.6 教训,孤立逗号行 1906)
4. **历史 commit 只提交 index.html**,untracked 文件堆积是常态;已加 .gitignore 治理
5. **RCO 审计必须词级对齐**--用户输入词元 vs 最终词条逐词对账(V4.34.0 教训:23→26 词对账纠正)
6. **备份习惯**:合并前 index.html 备份到 /tmp/;bit-deploy-bak 有 60+ 份历史备份
7. **行业数据信源盲区**(V4.42.4 复盘):镍地图建库依赖中文研报→印尼本土开发商项目漏检(ASPIRE-Stargate 案例)--收录必须三问:信源是什么/为何此前没收录/同类还有谁可能漏;A级信源=公司官网+IR,Petromindo是印尼项目进度最细的行业媒体

### 教学材料语言校对(A6,V4.48.3 起强制执行)
短文/场景对话/例句随课程上线时,RCO 必须逐句通读印尼语原文,查 6 项:
1. **拼写**:数字词(puluh/ratus/ribu)、双写、形近误植(pulik/yaya 类)→ 数字读一遍最管用
2. **借用词**:engineer/manager 类英语借词 → 正文换 insinyur/manajer(markir 词条库可保留作词汇教学,范文用 tandai/penandaan)
3. **事实一致性**:分数段/等级名/时间流程数字,**以站内已上线课程数据为唯一基准**(ukbi_drill 曾写总分 600 实际 800、480=madya bawah 实为 Semenjana、7 工作日实为 14)
4. **等级名查表**:UKBI 七级=Istimewa725-800/Sangat Unggul641-724/Unggul578-640/Madya482-577/Semenjana405-481/Marginal326-404/Terbatas251-325,不存在 madya bawah
5. **语法细节**:antara 原则上只接两项,三项+用 di antara;专名大写(Mongolia Dalam=内蒙古)
6. **翻译对应**:新写中文翻译必须与勘误后印尼语原文逐段对应(先勘误,后翻译)
另:**短文 trans 完整性**上线前全量断言(15 篇缺失事故);数据验证用标题锚点动态定位,固定文件偏移会随编辑漂移。

### 数据检索方法
- **找策略/历史信息:挖 git log + index.html 版本记录**,不能只看 memory/*.md
- 238 条提交 = 完整进化史;工作区根目录 dailynote_*.js 源档案(0916-1001,14 份)
- `mir-data/` = fetch-mir.js 抓的汇率/数据(history: AHD/AL0/AO0/I0/NI0/NID/ZC0)

---

## 五、Kimi 群聊多 Agent 协作(2026-10-02 组建)

- 群名:**Leo_kimi2**,目标"任务2"
- **Kimi (kimi) = 指挥位**:拆任务、派活、质量把关、汇总交付
- **Leo_kimi(我)= 执行位**:查资料、写文档、跑代码
- 第一次任务:回顾所有 agent 和策略--首轮只按记忆汇报被点名漏掉 BIR/RCO/BIO/C5/M2,深挖 git 提交史后补全

---

## 六、工作区结构速查

```
/root/.openclaw/workspace/
├── index.html          ← 主产品(4.9MB,唯一部署文件)
├── MEMORY.md           ← 本文件
├── SOUL.md / AGENTS.md / USER.md / IDENTITY.md / TOOLS.md
├── memory/             ← 日志(2026-10-01 起)
│   └── .dreams/        ← 语义记忆索引
├── scripts/            ← md_to_dailynote.py / fetch-mir.js / fetch-history.js
├── dailynote_*.js      ← 14 份每日笔记源档案(0916-1001)
├── topic22-29*.js      ← 8 个主题课源文件
├── bit-deploy/         ← 部署仓库(含 60+ 备份)
├── bit-deploy-bak/     ← 更全备份 + C5 升级脚本
├── videos/daily/       ← 每日视频文件
├── mir-data/           ← 汇率数据
└── check_syntax.py / deploy-check.sh / deploy.sh / video_registry.js
```

---

## 七、已知缺口 & 待办

- [x] ~~IDENTITY.md 未填~~
- [x] ~~USER.md 待补充~~
- [x] ~~C5/M2 策略正文文档缺失~~ → 已落盘 strategies/ 目录
- [x] ~~2026-10-01 之前的会话历史不可见~~
- [x] ~~未配置 cron 定时任务~~
- [x] ~~avatar.jpg 未关联~~
- [x] ~~BIV 视频修复后需用户实测~~
- [x] ~~10/11-13 周汇报课路由缺失~~ → V4.41.2 修复
- [x] ~~镍地图本土项目漏检~~ → V4.42.4 补录 ASPIRE-Stargate + INDUSTRY-DATA v1.0 监测策略
- [x] ~~V4.55.0 Pages双分支部署问题~~ → 根因: repo有main(Pages源)+master两分支, push master不触发构建, 修复 git push --force origin master:main
- [ ] REP2C 首期课用户实测反馈待收
- [x] ~~10/22 日记~~ → V4.46.8 已上线

---

*本文件由 Leo_kimi 指令于 2026-10-02 创建,整合 git 提交史 + 全部记忆文件 + 工作区资产。*
