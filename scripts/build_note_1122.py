#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# BIT V1.0 1122笔记生成器：词18(新8+覆盖10) + 词组11 + 句型10(沿用6+新4) = 39条
# 自主复习日：11-22无日历课程；D套陷阱题回顾 + restaurant商务宴请进阶
import io, json, os

WS = '/root/.openclaw/workspace/'
DATE = '2026-11-22'
entries = []

def F(form, pos, cn): return {"form": form, "pos": pos, "cn": cn}
def X(scene, id_, cn): return {"scene": scene, "id": id_, "cn": cn}
def E(word, ipa, cn, en, root, forms, formsNote, note, synonyms, antonyms, examples):
    return {"word": word, "ipa": ipa, "cn": cn, "en": en, "root": root,
            "forms": forms, "formsNote": formsNote, "note": note,
            "synonyms": synonyms, "antonyms": antonyms, "examples": examples}

# ==================== 单词 18（新8 + 覆盖10） ====================

# ---- 新8 ----

entries.append(E(
 "kurusan", "/ku.ˈru.san/", "比之前更瘦了的（口语形容词）", "thinner than before (colloquial)",
 "kurus（瘦）→ -an 形容词化",
 [F("kurus","形","瘦"), F("mengurus","动","变瘦/消瘦"), F("kurusan","形","更瘦了·口语"), F("kekurusan","名","过瘦")],
 "-an 形容词化（口语）：kurus（瘦）→ kurusan（比之前瘦）；⚠️ 形近词 jurusan（大学专业）是另一个词",
 "KBBI 收录（标 cak 口语）：agak lebih kurus daripada sebelumnya；勿与 jurusan（专业）混淆",
 ["mengurus（变瘦·动词）", "ceking（清瘦·口语）"],
 [],
 [X("备考状态","Menjelang tes ia kurusan karena sering lupa makan.","（临考前他常常忘了吃饭，瘦了一圈。）"),
  X("外派生活","Badannya kurusan sejak pindah ke lokasi proyek tambang.","（自从调到矿区项目现场，他瘦了不少。）"),
  X("健康提醒","Jangan sampai kurusan menjelang ujian, jaga asam lambung.","（别临考瘦脱了，注意胃酸。——联动1120 gerd）")]))

entries.append(E(
 "sederhananya", "/sə.dər.ˈha.na.nja/", "简单地说；简而言之（副词）", "simply put; in short",
 "sederhana（简单）→ -nya 副词化",
 [F("sederhana","形","简单/朴素"), F("kesederhanaan","名","简朴"), F("menyederhanakan","动","简化"), F("sederhananya","副","简而言之")],
 "-nya 副词化：sederhana（简单）→ sederhananya（简单地说）；ke-...-an → kesederhanaan",
 "口头/书面过渡词：sederhananya = singkatnya（简而言之）；正式语体可用 dengan kata lain",
 ["singkatnya（简而言之）", "intinya（归根结底）"],
 [],
 [X("答题策略","Sederhananya, kerjakan dulu soal yang paling mudah.","（简单地说，先做最简单的题。）"),
  X("方法总结","Penjelasan gurunya sederhananya begini: baca, pahami, jawab.","（老师的讲解简而言之就是：读、懂、答。）"),
  X("结账说明","Sederhananya, tagihan ini sudah termasuk pajak dan layanan.","（简单说，这张账单已含税和服务费。）")]))

entries.append(E(
 "corak", "/ˈtʃo.rak/", "花纹；图案；风格特色", "pattern; motif; character",
 "corak（词根）",
 [F("corak","名","花纹/风格"), F("bercorak","形","带花纹的"), F("corak khas","短语","特色图案"), F("bercorak modern","短语","现代风格")],
 "ber- 形容词化：corak → bercorak（带花纹的）",
 "跨域词：布料花纹（batik corak）、题型风格（corak soal）、建筑风格",
 ["motif（图案·近义）", "ragam（样式）"],
 [],
 [X("印尼文化","Kain batik itu coraknya khas Pekalongan.","（那块巴迪布是北加浪岸特色花纹。）"),
  X("场地布置","Ruang perayaan bercorak tradisional Jawa.","（庆典厅是爪哇传统风格。）"),
  X("题型趋势","Corak soal tahun ini lebih menekankan pemahaman bacaan.","（今年题型风格更侧重阅读理解。）")]))

entries.append(E(
 "bulu", "/ˈbu.lu/", "毛；羽毛；绒毛", "hair (fine); feather; fur",
 "bulu（词根）",
 [F("bulu","名","毛/羽毛"), F("berbulu","形","带毛的"), F("bulu tangkis","短语","羽毛球"), F("bulu mata","短语","睫毛")],
 "合成词多产：bulu tangkis（羽毛球）、bulu mata（睫毛）、bulu angsa（鹅绒）",
 "日常+餐饮场景：羽绒寝具（hotel）、羽毛球运动；印尼国球 bulu tangkis",
 ["rambut（头发/粗毛）", "angsa（鹅·合成bulu angsa）"],
 [],
 [X("室内装饰","Hiasan dinding itu terbuat dari bulu merak asli.","（那个墙饰由真孔雀羽毛制成。）"),
  X("酒店配置","Bantal bulu angsa di hotel sangat empuk dan hangat.","（酒店的鹅绒枕非常松软保暖。）"),
  X("轻量运动","Ia main bulu tangkis tiap Sabtu untuk otak segar.","（他每周六打羽毛球保持头脑清醒。）")]))

entries.append(E(
 "memalukan", "/mə.ˈpa.lu.kan/", "可耻的；丢脸的；令人难堪的", "embarrassing; shameful",
 "malu（害羞/羞愧）→ meN-...-kan 使动",
 [F("malu","形","害羞/羞愧"), F("memalukan","形","丢脸的"), F("kemaluan","名","私处/羞耻"), F("mempermalukan","动","使丢脸")],
 "meN-...-kan 使动：malu（羞）→ memalukan（令人羞愧）；pe(r)-...-kan → mempermalukan（使丢脸）",
 "礼仪警示词：商务宴请失态场景高频；口语可用 nggak banget（很不体面）",
 ["menyebalkan（气人的）", "mencemaskan（令人担忧）"],
 ["membanggakan（令人骄傲）"],
 [X("宴请失态","Salah menyebut nama tamu itu sangat memalukan.","（叫错客人名字非常失礼。）"),
  X("准备不足","Tidak menyiapkan peralatan makan yang cukup itu memalukan.","（餐具备不齐是很丢脸的。）"),
  X("考试糗事","Dia merasa malu karena terkecoh soal yang mudah.","（他被一道简单题骗了，觉得丢人。）")]))

entries.append(E(
 "istilah", "/ˈis.ti.lah/", "术语；专门用语", "term; terminology",
 "istilah（阿拉伯语借词）",
 [F("istilah","名","术语"), F("beristilah","形","用术语的"), F("mengistilahkan","动","命名·书"), F("istilah teknis","短语","技术术语")],
 "借词无派生：ber- 形容词化 beristilah（用术语的）",
 "UKBI 阅读障碍源：istilah asing（外来术语）；商务与技术语域分界词",
 ["terminologi（术语体系）", "kata istimewa（专门词）"],
 [],
 [X("考前准备","Istilah tes adaptif perlu dipahami sebelum mendaftar.","（报名前需理解自适应测验的术语。）"),
  X("工作汇报","Dia beristilah teknis saat presentasi performa tambang.","（他汇报矿区表现时满口技术术语。）"),
  X("宴请礼仪","Hindari istilah asing dalam jamuan makan malam.","（正式晚宴上避免使用外来术语。）")]))

entries.append(E(
 "traktir", "/ˈtrak.tir/", "请客；做东（动词/名词）", "to treat (someone to a meal)",
 "借词（荷兰语 trakteer）",
 [F("traktir","动","请客"), F("traktiran","名","请客宴"), F("mentraktir","动","请客·更正式"), F("ditraktir","被动","被请客")],
 "借词无派生：名词化 traktir → traktiran（请客这顿饭）",
 "社交核心词：与同事轮流请客；固定搭配 kali ini saya traktir（这次我请）",
 ["membayari（代付·口语）", "reoni? — 无"],
 [],
 [X("主动请客","Kali ini saya traktir makan malam.","（这次晚饭我请客。）"),
  X("轮流文化","Kita traktir bergiliran, lain kali giliran Anda.","（我们轮流请客，下次轮到您。）"),
  X("公司聚餐","Traktiran kantor digelar di ruang terpisah restoran.","（公司请客宴设在餐厅的独立厅。）")]))

entries.append(E(
 "perayaan", "/pə.ˈra.jaan/", "庆祝活动；庆典", "celebration",
 "raya（盛大·词根）→ pe-...-an 名词化",
 [F("raya","形/词根","盛大"), F("perayaan","名","庆典"), F("merayakan","动","庆祝"), F("dirayakan","被动","被庆祝"), F("Hari Raya","短语","重大节日")],
 "pe-...-an 名词化：raya（盛大）→ perayaan（庆典）；me-...-kan → merayakan（庆祝）",
 "印尼文化高频：hari raya（重大节日，如 Idul Fitri）；商务：perayaan hari jadi perusahaan",
 ["pesta（派对·近义）", "hari jadi（周年纪念日）"],
 [],
 [X("公司周年","Perayaan ulang tahun perusahaan digelar di aula utama.","（公司周年庆典在主厅举办。）"),
  X("庆典形式","Perayaan itu dimeriahkan gamelan dan tarian daerah.","（庆典以佳美兰乐队和民族舞助兴。）"),
  X("商务联动","Kami merayakan kesepakatan dengan jamuan makan malam.","（我们以晚宴庆祝共识达成。）")]))

# ---- 覆盖 10（全量重写） ----

entries.append(E(
 "pola", "/ˈpo.la/", "模式；图案；规律", "pattern; model",
 "pola（借词，经荷兰语）",
 [F("pola","名","模式"), F("berpola","形","有规律的"), F("pola pengerjaan","短语","作答模式"), F("pola hidup","短语","生活方式")],
 "借词无派生：ber- 形容词化 berpola",
 "双域通用：题型模式（pola soal）+ 生活规律（pola hidup）",
 ["corak（花纹·近义）", "model（款式/模型）"],
 [],
 [X("题型规律","Pola soal jebakan selalu mengikuti struktur yang sama.","（陷阱题模式总遵循同一结构。）"),
  X("生活作息","Pola tidur cukup meningkatkan performa ujian.","（充足睡眠规律提升考试表现。）"),
  X("印刷图案","Pola dasar batik itu diulang di setiap lembar kertas.","（那个巴迪基础图案在每张纸上重复出现。）")]))

entries.append(E(
 "kering", "/ˈkə.riŋ/", "干的；干燥的；干旱的", "dry; dried",
 "kering（词根）",
 [F("kering","形","干的"), F("mengering","动","变干"), F("kekeringan","名","干旱"), F("keringat","名","汗·同源形近")],
 "ke-...-an 名词化：kering → kekeringan（干旱）；⚠️ keringat（汗）形近但不同源",
 "双域：身体不适（tenggorokan kering 嗓子干）+ 气候（kekeringan 干旱）+ 餐饮（makanan kering 干粮）",
 ["gersang（干涸·书面）", "kematian? — 无"],
 ["basah（湿的）", "lembab（潮湿的）"],
 [X("考前紧张","Menjelang tes, tenggorokannya kering karena cemas.","（临考前他因焦虑嗓子发干。）"),
  X("出行准备","Makanan kering disiapkan untuk perjalanan jauh ke lokasi.","（干粮为去现场的远行备好。）"),
  X("气候灾害","Musim kemarau panjang memicu kekeringan di kawasan tambang.","（长旱季引发矿区干旱。）")]))

entries.append(E(
 "model", "/ˈmo.dəl/", "模型；款式；题型", "model; style; pattern",
 "借词（经荷兰语/英语 model）",
 [F("model","名","模型/款式"), F("model soal","短语","题型"), F("model pakaian","短语","服装款式"), F("memodelkan","动","建模·专业")],
 "借词无派生：作定语高频 model soal（题型）",
 "考试域：model soal = 题型；时尚域：model pakaian = 款式",
 ["tipe（类型）", "corak（风格图案）"],
 [],
 [X("题型参照","Model soal tahun ini mengacu UKBI terbaru.","（今年题型参照最新版UKBI。）"),
  X("场地格局","Ruang terpisah itu modelnya lebih modern dan sunyi.","（独立厅那间的格局更现代安静。）"),
  X("宴会着装","Model pakaian batik untuk perayaan dipilih semalam.","（庆典用的巴迪款式昨晚定好了。）")]))

entries.append(E(
 "kesepakatan", "/kə.sə.ˈpa.ka.tan/", "共识；协议；约定", "agreement; consensus",
 "sepakat（意见一致）→ ke-...-an 名词化",
 [F("sepakat","形","意见一致"), F("kesepakatan","名","共识/协议"), F("menyepakati","动","商定"), F("disepakati","被动","被商定")],
 "ke-...-an 名词化：sepakat（一致）→ kesepakatan（共识）；me-...-i → menyepakati（商定）",
 "商务核心词：mencapai kesepakatan（达成共识）；membuat persetujuan（与其近义）",
 ["persetujuan（同意/协议）", "kontrak（合同）"],
 ["perselisihan（分歧）", "ketidaksepakatan（不一致）"],
 [X("商务合作","Kedua perusahaan mencapai kesepakatan kerja sama.","（两家公司达成了合作共识。）"),
  X("文件存档","Rincian kesepakatan ditulis dalam berkas resmi.","（共识细则写进了正式文件。）"),
  X("宴请由来","Kesepakatan jamuan malam dibuat dua hari lalu.","（晚宴的约定是两天前定下的。）")]))

entries.append(E(
 "mempengaruhi", "/məm.pəŋ.ˈɡa.ru.i/", "影响", "to influence; to affect",
 "pengaruh（影响·名）→ meN-...-i 及物化",
 [F("pengaruh","名","影响"), F("mempengaruhi","动","影响"), F("dipengaruhi","被动","被影响"), F("berpengaruh","动","有影响力")],
 "meN-...-i 及物化：pengaruh（影响）→ mempengaruhi（影响某人/事）",
 "因果论证动词：阅读与写作高频；辨析 memengaruhi（人做主语）vs berdampak（事件做主语）",
 ["memengaruhi（自身）", "berdampak（产生影响）"],
 ["tidak berpengaruh（无影响）"],
 [X("睡眠与表现","Jam tidur memengaruhi performa ujian secara langsung.","（睡眠直接影响考试表现。）"),
  X("活动照常","Hujan deras tidak mempengaruhi jadwal perayaan.","（大雨不影响庆典安排。）"),
  X("独立判断","Jangan biarkan dugaan orang lain mempengaruhi keputusanmu.","（别让他人的猜测影响你的决定。）")]))

entries.append(E(
 "dugaan", "/ˈdu.ɡaan/", "推测；猜测；怀疑", "guess; suspicion",
 "duga（词根）→ -an 名词化",
 [F("duga","词根","推测"), F("menduga","动","推测"), F("dugaan","名","推测"), F("diduga","被动","疑似"), F("terduga","形","可预料的")],
 "-an 名词化：duga → dugaan（推测）；meN- → menduga（推测）",
 "新闻与调查高频：diduga（疑似）= lapor 标题常客；考试警示：勿凭 dugaan 答题",
 ["sangkaan（猜想）", "praduga（预设）"],
 ["fakta（事实）", "bukti（证据）"],
 [X("答题纪律","Jangan menjawab berdasarkan dugaan semata.","（别仅凭推测答题。）"),
  X("调查语境","Dugaan awal penyidik: berkas itu hilang di perjalanan.","（调查员初步推测：文件在途中丢失。）"),
  X("舆情影响","Berita itu diduga mempengaruhi kesepakatan baru.","（那条消息疑似影响了新共识。）")]))

entries.append(E(
 "berkas", "/ˈbər.kas/", "文件；档案；卷宗", "file; dossier; documents",
 "berkas（词根）",
 [F("berkas","名","文件"), F("berkas kerja","短语","工作文件"), F("berkas elektronik","短语","电子档案"), F("berkas rahasia","短语","机密文件")],
 "合成词组合：berkas + kerja/elektronik/rahasia",
 "行政与考试双域：berkas registrasi（报名材料）、berkas lamaran（求职材料）",
 ["dokumen（文件·借词）", "arsip（档案）"],
 [],
 [X("考试报名","Berkas registrasi UKBI diunggah sebelum tenggat waktu.","（UKBI报名文件在截止前上传。）"),
  X("保密存放","Seluruh berkas persetujuan disimpan di ruang terpisah.","（全部协议文件存放在独立房间。）"),
  X("现场核验","Petugas memeriksa berkas peserta satu per satu di pintu.","（工作人员在门口逐一核对考生档案。）")]))

entries.append(E(
 "performa", "/pər.ˈfor.ma/", "表现；性能；水准", "performance",
 "借词（英语 performance 截短）",
 [F("performa","名","表现"), F("performa puncak","短语","巅峰状态"), F("performa terbaik","短语","最佳表现"), F("performa hidangan","短语","菜品水准")],
 "借词无派生：组合短语表状态（puncak/terbaik）",
 "人（表现）+ 物（性能）+ 菜品（水准）三域通用",
 ["kinerja（业绩·正式）", "penampilan（表现）"],
 [],
 [X("状态管理","Performa terbaik muncul saat otak segar.","（最佳表现出现在头脑清醒时。）"),
  X("训练效果","Performa pengerjaan soal naik setelah tryout ketiga.","（第三次模考后答题表现上升。）"),
  X("餐饮评价","Ia menilai performa hidangan dari tampilan dan suhu.","（他从摆盘和温度评估菜品水准。）")]))

entries.append(E(
 "parah", "/ˈpa.rah/", "严重的；糟糕的；厉害的", "severe; serious",
 "parah（词根）",
 [F("parah","形","严重的"), F("parah sekali","短语","非常严重"), F("memburuk","近义","恶化"), F("tidak parah","短语","不严重")],
 "程度副词搭配：parah sekali / semakin parah（越来越严重）",
 "健康（sakit parah）+ 事态（kerusakan parah）+ 程度缓和（tidak parah）",
 ["gawat（危急）", "hebat（厉害·口语）"],
 ["ringan（轻微）", "baik-baik saja（无恙）"],
 [X("健康联动","Nyeri lambungnya parah menjelang tes.","（临考前胃疼得厉害。——联动1120 gerd/asam lambung）"),
  X("服务补救","Keterlambatan pesanan itu tidak parah, kok.","（那次上菜延迟不算严重啦。）"),
  X("设施状况","Kerusakan jalan menjadi parah setelah musim hujan.","（雨季过后路况恶化严重。）")]))

entries.append(E(
 "acak", "/ˈa.tʃak/", "随机；打乱；乱糟糟", "random; to shuffle; messy",
 "acak（词根）",
 [F("acak","形/动","随机/打乱"), F("mengacak","动","搅乱"), F("diacak","被动","被打乱"), F("acak-acakan","形","乱糟糟"), F("soal acak","短语","乱序出题")],
 "重叠变义：acak（随机）→ acak-acakan（乱糟糟·贬义）",
 "考试机制：soal acak 防作弊；生活：meja acak-acakan",
 ["rawak（随机·统计术语）", "kacau（混乱）"],
 ["teratur（有条理）", "rapi（整齐）"],
 [X("考试机制","Nomor soal diacak antar peserta untuk mencegah contek.","（题目编号在考生间打乱以防抄袭。）"),
  X("菜单设计","Susunan menu sengaja diacak agar tamu tidak bosan.","（菜单顺序故意打乱以免客人单调。）"),
  X("桌面状态","Meja kerjanya penuh berkas acak-acakan.","（他桌上堆满乱糟糟的文件。）")]))

# ==================== 词组 11 ====================

entries.append(E(
 "lembar jawaban", "/lə.ˈbar dʒa.ˈwa.ban/", "答题卡", "answer sheet",
 "lembar（张）+ jawaban（答案）",
 [],
 "量词结构：lembar（张·扁平物量词）+ jawaban（回答·ber-...-an）",
 "UKBI 必备词组：填涂规范 pensil 2B、不留空、铃前交",
 ["lembar isian（填写页）", "kartu jawaban（答题卡·变体）"],
 [],
 [X("填涂规范","Isi lembar jawaban dengan pensil 2B sampai penuh.","（用2B铅笔填满涂答题卡。）"),
  X("答题纪律","Jangan sampai ada kolom kosong di lembar jawaban.","（答题卡上别留空格。）"),
  X("收卷流程","Lembar jawaban dikumpulkan sebelum bel berbunyi.","（铃响前答题卡必须交齐。）")]))

entries.append(E(
 "lembar kertas", "/lə.ˈbar ˈkər.tas/", "一张纸；（纸的）页", "sheet of paper",
 "lembar（张）+ kertas（纸）",
 [],
 "量词结构：lembar 作量词必须前置",
 "考试草稿 + 日常用纸；与 lembar jawaban 构成词汇簇",
 ["sehelai kertas（一张纸·helai 用于薄软物）", "halaman（页码）"],
 [],
 [X("草稿准备","Bawa dua lembar kertas kosong untuk coretan.","（带两张白纸打草稿。）"),
  X("材料印刷","Soal dicetak di setiap lembar kertas terpisah.","（每道题印在单独的纸上。）"),
  X("随手记录","Ia menulis dugaan jawaban di lembar kertas bekas.","（他在废纸片上写下答案推测。）")]))

entries.append(E(
 "memperkuat fondasi", "/məm.pər.ˈku.at fon.ˈda.si/", "巩固基础", "strengthen the foundation",
 "kuat（强）→ per-...-kan 使动 + fondasi（借词）",
 [],
 "使动结构：memperkuat（加强）+ 宾语 fondasi（基础·荷兰语借词）",
 "备考策略高频：与 mengulang pelajaran（复习）搭配",
 ["membangun dasar（打基础）", "menguatkan dasar（强化底子）"],
 [],
 [X("考前策略","Memperkuat fondasi grammar sebelum tes adaptif.","（自适应测验前巩固语法基础。）"),
  X("日常训练","Latihan harian memperkuat fondasi kosakata.","（每日练习巩固词汇基础。）"),
  X("课程价值","Kursus singkat itu memperkuat fondasi sebelum UKBI.","（那个短训班在UKBI前巩固了基础。）")]))

entries.append(E(
 "otak segar", "/ˈo.tak sə.ˈɡar/", "清醒的头脑；思维敏捷", "fresh mind",
 "otak（脑）+ segar（清新）",
 [],
 "偏正结构：形容词 segar 后置修饰 otak",
 "时间管理原则：难题放头脑清醒时段；与 begadang（熬夜）对立",
 ["pikiran jernih（思路清晰）", "badan segar（精神焕发）"],
 [],
 [X("时段分配","Kerjakan soal berat saat otak segar di pagi hari.","（早上头脑清醒时做难题。）"),
  X("记忆规律","Otak lebih segar untuk menghafal setelah tidur cukup.","（睡够后头脑更清醒适合背诵。）"),
  X("饮品对比","Kopi membantu, tapi otak segar lebih penting.","（咖啡有帮助，但清醒的头脑更重要。）")]))

entries.append(E(
 "ruang terpisah", "/ru.ˈaŋ tər.ˈpi.sah/", "独立厅；隔开的房间", "separate room",
 "ruang（空间/房间）+ terpisah（分开的）",
 [],
 "偏正结构：terpisah（被分开·ter- 状态）作后置定语",
 "宴请订位 + 保密办公双场景；联动1120 terpisah 词条",
 ["ruang khusus（专门房间）", "ruang privat（私密厅·借词）"],
 [],
 [X("宴请订位","Jamuan digelar di ruang terpisah dari restoran utama.","（宴请安排在主餐厅外的独立厅。）"),
  X("保密场景","Ruang terpisah lebih tenang untuk membahas berkas rahasia.","（独立房间讨论机密文件更安静。）"),
  X("活动预订","Pesan ruang terpisah untuk perayaan tim kecil.","（为团队小庆典预订独立厅。）")]))

entries.append(E(
 "jamu tamu", "/ˈdʒa.mu ˈta.mu/", "款待客人；招待宾客", "to entertain/honor guests",
 "jamu（款待·词根）+ tamu（客人）",
 [],
 "动宾结构：jamu 作及物动词（meN- 形式 menjamu 更正式）",
 "印尼待客文化核心：jamu tamu 是主人义务；宴请开场动作",
 ["menjamu tamu（款待客人·meN-正式形）", "sambut tamu（迎接客人）"],
 [],
 [X("主人职责","Tuan rumah jamu tamu dengan hidangan khas daerah.","（主人用地道菜肴款待客人。）"),
  X("全程接待","Sopir dan asisten ikut jamu tamu dari bandara.","（司机和助理一起从机场开始接待客人。）"),
  X("文化映射","Cara jamu tamu mencerminkan budaya perusahaan.","（待客之道反映企业文化。）")]))

entries.append(E(
 "layani tamu", "/la.ˈja.ni ˈta.mu/", "服务客人", "to serve guests",
 "layan（服务·词根）+ -i 及物 + tamu（客人）",
 [],
 "动宾结构：layani = layan + -i（及物化）；名词 pelayanan（服务）",
 "服务行业标准动作：layani tamu dengan senyum（微笑服务）",
 ["melayani tamu（同义·meN- 形式）", "tangani tamu（接待处理）"],
 [],
 [X("服务培训","Pramusaji dilatih layani tamu dengan cepat dan sopan.","（服务员受训快速礼貌地服务客人。）"),
  X("高峰支援","Kasir ikut layani tamu saat jam makan siang sibuk.","（午餐高峰收银员也帮忙接待。）"),
  X("服务准则","Layani tamu dengan senyum, jangan sungkan-sungkan.","（微笑服务客人，别拘谨。）")]))

entries.append(E(
 "membuat persetujuan dengan", "/məm.ˈbu.at pər.sə.ˈtu.juan deŋ.ˈgan/", "与…达成协议/共识", "to reach an agreement with",
 "buat（做）→ mem- + persetujuan（同意·名）+ dengan（与）",
 [],
 "动宾介结构：membuat + 名词 persetujuan + dengan + 对象",
 "与 kesepakatan 近义互换：membuat persetujuan = mencapai kesepakatan",
 ["mencapai kesepakatan dengan（与…达成共识）", "bersepakat dengan（与…商定）"],
 [],
 [X("供应链","Perusahaan membuat persetujuan dengan pemasok baru.","（公司与新供应商达成协议。）"),
  X("谈判周期","Membuat persetujuan dengan mitra butuh negosiasi panjang.","（与伙伴达成共识需要漫长谈判。）"),
  X("宴请约定","Kami membuat persetujuan dengan perwakilan tamu soal jamuan.","（我们与客人代表就晚宴达成了约定。）")]))

entries.append(E(
 "jamuan makan malam", "/dʒa.ˈmu.an ˈma.kan ˈma.lam/", "晚宴；晚餐招待会", "dinner banquet",
 "jamuan（款待·jamu-an）+ makan malam（晚餐）",
 [],
 "名词复合：jamu → jamuan（款待活动）+ makan malam（晚饭）",
 "正式宴请最高频词组：jamuan resmi（正式宴请）、jamuan kenegaraan（国宴）",
 ["jamuan resmi（正式宴请）", "jamuan santap malam（晚宴·变体）"],
 [],
 [X("场地规格","Jamuan makan malam diadakan di hotel berbintang lima.","（晚宴在五星级酒店举办。）"),
  X("邀请句式","Kami ingin mengundang Bapak ke jamuan makan malam.","（我们想邀请您出席晚宴。）"),
  X("流程收尾","Jamuan makan malam ditutup dengan sambutan direktur utama.","（晚宴以总裁致辞结束。）")]))

entries.append(E(
 "lain kali giliran Anda", "/ˈla.in ˈka.li ɡi.ˈli.ran ˈan.da/", "下次轮到您（请客/做东）", "next time it's your turn",
 "lain kali（下次）+ giliran（轮次）+ Anda（您）",
 [],
 "主谓结构：giliran 名词谓语 + Anda；常用于请客轮流",
 "traktir 文化配套句：这次我请，下次轮到您",
 ["besok giliran kamu（明天轮到你·口语）", "putaran berikutnya（下一轮）"],
 [],
 [X("轮流请客","Kali ini saya traktir, lain kali giliran Anda.","（这次我请，下次轮到您。）"),
  X("选店轮换","Kita bergantian pilih restoran, lain kali giliran Anda.","（我们轮流选餐厅，下次轮到您。）"),
  X("半开玩笑","Traktir hari ini saya yang bayar, lain kali giliran Anda.","（今天我做东我买单，下次该您了。）")]))

entries.append(E(
 "peralatan makan", "/pə.ˈra.la.tan ˈma.kan/", "餐具", "tableware; eating utensils",
 "peralatan（器具·per-an）+ makan（吃）",
 [],
 "偏正结构：peralatan（工具总称）+ makan（动名词修饰）",
 "宴请检查清单词：peralatan makan 含 sendok（勺）/garpu（叉）/pisau（刀）",
 ["perkakas makan（餐具·变体）", "sendok garpu（勺叉·代称）"],
 [],
 [X("摆台规范","Peralatan makan disusun rapi sesuai standar jamuan.","（餐具按宴请标准整齐摆放。）"),
  X("环保倡议","Hindari peralatan makan sekali pakai di acara besar.","（大型活动避免使用一次性餐具。）"),
  X("正式规格","Peralatan makan perak dipakai untuk jamuan kenegaraan.","（银质餐具用于国宴级宴请。）")]))

# ==================== 句型 10（沿用1121六条 + 新4） ====================

_prev = json.load(open(WS + 'agents/BIT/notes/2026-11-21_entries.json', encoding='utf-8'))
for w in ["Ketelitian membedakan skor Madya tinggi dan rendah.",
          "Saya tidak bisa makan [食材]. Bisa dibuat tanpa [食材]?",
          "Permisi, minta tagihannya.",
          "Berapa totalnya?",
          "Bisa bayar dengan kartu/QRIS? Tolong buatkan faktur/nota.",
          "Bisa bayar masing-masing (pisah)? Dua kartu terpisah."]:
    entries.append(next(e for e in _prev['entries'] if e['word'] == w))

entries.append(E(
 "Kami ingin mengundang Bapak untuk jamuan makan malam.", "/kə.ˈmiŋ ɪŋ.ˈɡin məŋ.ˈʊn.daŋ ˈba.pak ʊn.ˈtuk dʒa.ˈmu.an ˈma.kan ˈma.lam/", "我们想邀请您共进晚宴。", "We would like to invite you to a dinner banquet.",
 "kami（我们）+ ingin（想）+ mengundang（邀请）+ Bapak（您·敬称）+ untuk（为了）+ jamuan makan malam（晚宴）",
 [],
 "主谓宾结构：mengundang + 人 + untuk + 活动；Bapak/Ibu 为印尼敬称",
 "正式邀请句式：商务宴请开场；升级版 atas nama direksi（谨代表董事会）",
 ["Kami bermaksud mengundang Bapak…（我们有意邀请您…）", "Dengan hormat, kami mengundang Bapak…（谨此邀请）"],
 [],
 [X("标准邀请","Kami ingin mengundang Bapak untuk jamuan makan malam Sabtu ini.","（我们想邀请您参加本周六的晚宴。）"),
  X("代表邀请","Atas nama direksi, kami ingin mengundang Bapak untuk jamuan makan malam.","（谨代表董事会，诚邀您出席晚宴。）"),
  X("庆典邀请","Kami ingin mengundang Bapak untuk jamuan makan malam perayaan kesepakatan.","（我们诚邀您出席庆祝合作共识的晚宴。）")]))

entries.append(E(
 "Untuk kerjasama yang erat dan langgeng!", "/ʊn.ˈtuk ˈkər.dʒa ˈsa.ma jaŋ ˈɛ.rat dan laŋ.ˈɡəŋ/", "祝（我们的）合作紧密长久！", "To close and lasting cooperation! (toast)",
 "untuk（为了）+ kerja sama（合作·分写规范）+ yang（关系词）+ erat（紧密）+ langgeng（持久）",
 [],
 "祝酒词省略结构：Untuk + 名词短语；⚠️ kerja sama 规范分写（勿写 kerjasama）",
 "商务宴请举杯标准语；langgeng（持久）比 lama 更文雅",
 ["Untuk kemitraan yang kokoh!（祝伙伴关系稳固！）", "Semoga kerja sama semakin erat!（愿合作更紧密！）"],
 [],
 [X("举杯时刻","Mereka mengangkat gelas serempak: Untuk kerja sama yang erat dan langgeng!","（他们齐声举杯：祝合作紧密长久！）"),
  X("致辞收尾","Pidato ditutup dengan Untuk kerja sama yang erat dan langgeng!","（致辞以这句祝酒词收尾。）"),
  X("宾客回应","Tamu merespons hangat: Untuk kerja sama yang erat dan langgeng!","（宾客热情回应：祝合作紧密长久！）")]))

entries.append(E(
 "Menu ini favorit saya. Rasanya tidak terlalu pedas.", "/ˈmɛ.nu ˈi.ni fa.ˈvo.rit ˈsa.ja ra.ˈsan.ja ˈti.dak tər.ˈla.lu ˈpə.das/", "这道菜是我的最爱。味道不太辣。", "This dish is my favorite. It's not too spicy.",
 "menu（菜单/菜品·借词）+ favorit（最爱·借词）+ rasa（味道）+ tidak terlalu（不太）+ pedas（辣）",
 [],
 "双句式：推荐（favorit saya）+ 口味描述（rasa-nya）；rasanya = rasa + -nya",
 "宴请推荐菜句式：照顾怕辣客人；pedas（辣）/asin（咸）/manis（甜）可替换",
 ["Ini andalan saya.（这是我的拿手推荐）", "Rasanya pas, tidak pedas.（味道刚好，不辣）"],
 [],
 [X("主人推荐","Menu ini favorit saya. Rasanya tidak terlalu pedas.","（这道菜我最爱，不太辣。）"),
  X("照顾客人","Untuk tamu yang tak makan pedas: menu ini favorit saya, rasanya tidak terlalu pedas.","（给不吃辣的客人：这道菜我最爱，不太辣。）"),
  X("向服务员说","Ia berkata pada pelayan, menu ini favorit saya, rasanya tidak terlalu pedas.","（他对服务员说：这道菜我最爱，不太辣。）")]))

entries.append(E(
 "Coba ini, khas daerah. Jangan sungkan.", "/ˈtʃo.ba ˈi.ni ˈkahs da.ˈerah ˈdʒaŋ.ɡan ˈsuŋ.kan/", "尝尝这个，地方特色。别客气。", "Try this, it's a local specialty. Don't be shy.",
 "coba（试）+ ini（这个）+ khas daerah（地方特色）+ jangan（别）+ sungkan（拘谨）",
 [],
 "祈使句组合：劝尝（coba）+ 打消顾虑（jangan sungkan）；sungkan = 碍于情面",
 "主人劝菜高频句：khas daerah（地道特产）是关键词；sungkan 是印尼人情文化核心词",
 ["Silakan dicoba, ini spesialitas lokal.（请尝，本地特色）", "Jangan malu-malu, cobain!（别害羞，尝尝！）"],
 [],
 [X("主人劝菜","Coba ini, khas daerah. Jangan sungkan.","（尝尝这个，地方特色，别客气。）"),
  X("递菜场景","Tuan rumah menyodorkan hidangan: Coba ini, khas daerah. Jangan sungkan.","（主人递上菜：尝尝这个，地方特色，别客气。）"),
  X("微笑相劝","Kata dia sambil tersenyum, Coba ini, khas daerah. Jangan sungkan.","（他笑着说：尝尝这个，地方特色，别客气。）")]))

# ==================== 保存 ====================

data = {"date": DATE,
        "source": "BIT V1.0 + BIO 审查（V4.55.5 1122笔记 · 自主复习日无日历课程 · D套陷阱题回顾 + restaurant 商务宴请进阶）",
        "entries": entries}
os.makedirs(WS + 'agents/BIT/notes/', exist_ok=True)
with io.open(WS + 'agents/BIT/notes/2026-11-22_entries.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
n = len(entries)
print('OK %d entries -> %s' % (n, WS + 'agents/BIT/notes/2026-11-22_entries.json'))
print('words+phrases+patterns: %d | examples: %d | form rows: %d' % (n, sum(len(e['examples']) for e in entries), sum(len(e['forms']) for e in entries)))
