#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# V4.55.3 1120笔记词条生成器：BIT V1.0 九字段 → JSON（先 dict 后 dump，禁止手写大 JSON）
# 挂接: ukbi_madya_d Day2 陷阱题与干扰项攻坚 + CA restaurant Day2 口味与结账
# RCO 归一: gerd×2去重 · diacak acak→diacak-acak · 词17(新10+覆盖7)+词组3+句型5=25条
import json, io

WS = '/root/.openclaw/workspace/'
OUT = WS + 'agents/BIT/notes/2026-11-20_entries.json'

def E(word, ipa, cn, en, root, forms, formsNote, note, synonyms, antonyms, examples):
    return {
        "word": word, "ipa": ipa, "cn": cn, "en": en, "root": root,
        "forms": forms, "formsNote": formsNote, "note": note,
        "synonyms": synonyms, "antonyms": antonyms, "examples": examples
    }

def F(form, pos, mean):
    return {"form": form, "pos": pos, "mean": mean}

def X(scene, id_, cn):
    return {"scene": scene, "id": id_, "cn": cn}

entries = []

# ==================== 单词 17 ====================

# ---- 新词 10 ----

entries.append(E(
 "gerd", "/ɡɛrd/", "胃食管反流病（GERD）", "GERD (gastroesophageal reflux disease)",
 "英语借词缩写 GERD = gastroesophageal reflux disease；印尼口语常泛称 maag",
 [],
 "—（医学缩略借词，无派生形态；关联词：asam lambung 胃酸 / refluks 反流 / maag 胃病口语）",
 "印尼口语把烧心反酸统称 maag 或 GERD；医嘱高频 hindari makanan pedas dan asam（忌辛辣酸性食物）——与 restaurant 话题禁忌点餐直接联动",
 ["maag（口语泛称胃病）", "refluks asam lambung（全称描述）"],
 [],
 [X("健康诊断","Dokter memvonis saya gerd karena sering makan larut malam.","（医生诊断我得了胃食管反流病，因为总吃夜宵。）"),
  X("饮食禁忌","Penderita gerd sebaiknya menghindari kopi dan makanan pedas.","（胃食管反流患者最好避免咖啡和辣食。）"),
  X("工作场景","Jadwal shift malam membuat keluhan gerd-nya kambuh.","（夜班日程让他的反流症状复发了。）")]))

entries.append(E(
 "menandatangani", "/mə.nan.da.ta.ˈŋa.ni/", "签署；签字", "to sign (a document)",
 "tanda（记号）+ tangan（手）→ tanda tangan（签名）→ me-...-i 及物化",
 [F("tanda tangan","名","签名"), F("menandatangani","动","签署"), F("ditandatangani","被动","被签署"), F("penandatangan","名","签字人（正式）")],
 "me-...-i 及物化：tanda tangan（签名）→ menandatangani（签署）；pe-...-an 施事名词 → penandatangan",
 "商务高频：menandatangani kontrak/MoU/surat perjanjian；UKBI 应用文常考 surat kuasa（授权书）中的 penandatangan 一词",
 ["menyetujui（签字即同意）", "mengesahkan（批准·更正式）"],
 ["menolak menandatangani（拒签）"],
 [X("商务谈判","Direktur menandatangani kontrak kerja sama besok pagi.","（明早总经理将签署合作协议。）"),
  X("UKBI应用文","Surat kuasa ini harus ditandatangani di atas materai.","（本授权书必须签字并贴印花税票。）"),
  X("考试材料","Formulir pendaftaran belum ditandatangani sehingga dinyatakan tidak sah.","（报名表未签字因此被认定无效。）")]))

entries.append(E(
 "asam lambung", "/ˈa.sam ˈlam.buŋ/", "胃酸；（口语也指）胃酸反流不适", "stomach acid; gastric acid",
 "asam（酸）+ lambung（胃）",
 [F("asam","名","酸"), F("lambung","名","胃"), F("asam lambung","名短","胃酸"), F("naik asam lambung","动短","反酸·烧心")],
 "复合名词：asam + lambung；动词搭配用 naik（上升）→ asam lambung naik = 反酸烧心",
 "症状语：asam lambung naik（反酸）/ perih（灼痛）；医嘱 makan tepat waktu（按时吃饭）——GERD 词条的生理基础",
 ["asam perut（同义）"],
 [],
 [X("症状描述","Asam lambungnya naik setiap kali makan terlalu pedas.","（每次吃太辣他的胃酸就往上返。）"),
  X("医嘱","Makan tepat waktu agar asam lambung tidak kambuh.","（按时吃饭以免胃酸闹事。）"),
  X("点餐","Hindari gorengan kalau asam lambung sedang naik.","（反酸发作时要避开油炸食品。）")]))

entries.append(E(
 "bubur", "/ˈbu.bur/", "粥；糊状食物", "porridge; congee",
 "bubur（本词）",
 [F("bubur","名","粥"), F("berbubur","动","吃粥；成糊状"), F("buburan","名","粥摊（雅加达口语）")],
 "ber- 进餐动词：berbubur = 吃粥；-an 场所名词：buburan = 卖粥摊子",
 "养胃标配：bubur ayam（鸡粥）/ bubur kacang hijau（绿豆粥）；反流发作期医生推荐饮食；浇头 sate usus（鸡杂串）是当地经典搭配",
 ["nasi tim（蒸饭粥·近义）"],
 [],
 [X("养胃餐","Pas gerd kambuh, saya sarapan bubur ayam tanpa sate usus.","（反流发作那阵，我早餐吃鸡肉粥不加鸡杂串。）"),
  X("街头小吃","Bubur kacang hijau dianggap obat tradisional maag.","（绿豆粥被当作胃病传统食疗。）"),
  X("点餐","Buburnya lembut dan gurih, cocok untuk perut yang sensitif.","（粥又软又鲜，适合敏感肠胃。）")]))

entries.append(E(
 "sengaja", "/səˈŋa.dʒa/", "故意地；有意的", "deliberate; intentional; on purpose",
 "sengaja（本词）→ disengaja（形容词化）",
 [F("sengaja","副","故意"), F("disengaja","形","故意的"), F("dengan sengaja","介短","蓄意地"), F("tanpa sengaja","介短","无意地")],
 "di- 形容词化：sengaja → disengaja；固定搭配 dengan/tanpa sengaja（蓄意/无心）",
 "反义对：dengan sengaja（蓄意）vs tanpa sengaja（无心）；1117 已收 disengaja，本词补副词与介词短语用法",
 ["dengan sengaja（蓄意·同根短语）"],
 ["tanpa sengaja（无意）", "tidak disengaja（非故意）"],
 [X("辨析","Dia sengaja datang terlambat untuk menghindari rapat.","（他故意迟到以躲开会议。）"),
  X("考场意外","Dia tanpa sengaja melewati dua soal saat shading.","（涂卡时他不小心跳过了两道题。）"),
  X("日常","Tanpa sengaja saya menumpahkan kuah ke kemeja.","（我不小心把汤汁洒在了衬衫上。）")]))

entries.append(E(
 "rencanakan", "/rən.tʃaˈna.kan/", "计划；安排（口语及物/祈使）", "to plan (transitive, colloquial/imperative)",
 "rencana（计划·名）→ merencanakan（正式及物）→ rencanakan（口语缩略/命令式）",
 [F("rencana","名","计划"), F("merencanakan","动","规划（正式）"), F("rencanakan","动","安排（口语/命令式）"), F("direncanakan","被动","被计划"), F("perencanaan","名","规划")],
 "me-...-kan 使动：rencana → merencanakan；口语常省 me- 成 rencanakan；pe-r...-an 名词化 → perencanaan",
 "祈使句高频：Rencanakan waktumu dengan baik!（D套时间管理口号）——比 merencanakan 更常见于指南/标语",
 ["merencanakan（同义·正式）", "mengatur（安排）"],
 ["mengimprovisasi（即兴）"],
 [X("时间管理","Rencanakan lima menit terakhir untuk mengecek lembar jawaban.","（留最后五分钟检查答题卡。）"),
  X("商务","Kunjungan pabrik direncanakan ulang karena cuaca buruk.","（因天气恶劣工厂参观被重新安排。）"),
  X("备考","Kami merencanakan tryout dua kali sebelum hari-H.","（我们计划大考前进行两次全真模考。）")]))

entries.append(E(
 "diacak-acak", "/diˈa.tʃak ˈa.tʃak/", "被随机打乱；被弄乱", "scrambled; randomized (passive)",
 "acak（杂乱·随机）→ acak-acak（乱翻）→ mengacak(-acak)（主动打乱）→ diacak-acak（被动）",
 [F("acak","形","杂乱·随机"), F("secara acak","副短","随机地"), F("mengacak-acak","动","打乱"), F("diacak-acak","被动","被随机打乱")],
 "叠词强化：acak → acak-acak；me- 主动 → mengacak(-acak)；di- 被动 → diacak-acak；统计学抽样 = sampel acak",
 "UKBI 机考特点：soal listening diacak-acak oleh sistem（题目随机）；备考注意别把既定复习计划 diacak-acak",
 ["dibolak-balik（被倒腾乱）"],
 ["terurut（有序）", "berurutan（按顺序）"],
 [X("UKBI机考","Urutan soal listening diacak-acak oleh sistem.","（听力题顺序被系统随机打乱。）"),
  X("备考建议","Jangan diacak-acak jadwal belajar di minggu terakhir.","（最后一周别把学习安排打乱。）"),
  X("抽样调查","Responden dipilih secara acak dari lima divisi.","（受访者从五个部门随机抽取。）")]))

entries.append(E(
 "maju", "/ˈma.dʒu/", "前进；进步；先进", "to advance; progressive; advanced",
 "maju（本词）",
 [F("maju","动","前进"), F("maju","形","先进"), F("kemajuan","名","进步"), F("memajukan","动","推进"), F("maju-mundur","名短","进退")],
 "ke-...-an 名词化：maju → kemajuan；me-...-kan 使动 → memajukan",
 "辨析：maju 指发展水平/队列前进（negara maju 发达国家、maju ke depan 往前走）；canggih 专指技术尖端（1117已收）——negara maju vs negara berkembang 是阅读高频分类",
 ["berkembang（发展·站内已收）", "mendahului（领先）"],
 ["mundur（倒退）", "terbelakang（落后）"],
 [X("国别经济","Indonesia adalah negara berkembang yang terus maju.","（印尼是不断向前的发展中国家。）"),
  X("项目推进","Pembangunan smelter maju sesuai jadwal.","（冶炼厂建设按计划推进。）"),
  X("考试指令","Silakan maju ke soal berikutnya tanpa ragu.","（请放心进入下一题。）")]))

entries.append(E(
 "lezat", "/ˈlə.zat/", "美味的；可口的", "delicious; tasty",
 "lezat（本词）",
 [F("lezat","形","美味"), F("lezatnya","名化","美味之处"), F("paling lezat","形短","最美味"), F("tidak lezat","否定","难吃")],
 "形容词无派生；-nya 名词化：lezatnya rasa（味道之美）",
 "餐厅评价核心词：lezat 通用语体；enak 更口语；gurih 指鲜美（CA话题4已收）——评论菜品的第一形容词",
 ["enak（口语·好吃）", "nikmat（享受级）", "gurih（鲜美·站内已收）"],
 ["tawar（淡而无味）", "tidak enak"],
 [X("餐厅评价","Rendang di warung itu lezat dan tidak terlalu pedas.","（那家小店的仁当美味且不太辣。）"),
  X("宴请","Semua hidangan lezat disajikan tepat waktu.","（所有菜肴美味且上菜准时。）"),
  X("主观表达","Menurut saya, yang paling lezat adalah gulai kambing.","（我觉得最美味的是咖喱羊肉。）")]))

entries.append(E(
 "terpisah", "/tərˈpi.sah/", "分开的；分离地", "separate; separated",
 "pisah（分开）→ ter- 状态被动：terpisah",
 [F("pisah","动","分开"), F("memisahkan","动","使分开"), F("dipisahkan","被动","被分开"), F("terpisah","形","分开的"), F("perpisahan","名","离别"), F("pemisahan","名","分离")],
 "ter- 状态被动：pisah → terpisah（处于分开状态）；me-...-kan 使动 → memisahkan；-an 名词化 → pemisahan/perpisahan",
 "结账高频：bayar terpisah（分开付/AA拆账）；D套阅读：kalimat terpisah（被拆散的句子）干扰理解",
 ["tersendiri（各自的）", "berpisah（相互分开·动词）"],
 ["bersama（一起）", "tergabung（合并）"],
 [X("结账","Kami bayar terpisah, tolong pisahkan tagihannya.","（我们分开付，请把账单拆开来。）"),
  X("座位","Meja untuk delapan orang atau dua meja terpisah?","（要一张八人桌还是两张分开的桌子？）"),
  X("阅读理解","Gagasan utama dan kalimat pendukung tidak boleh terpisah jauh.","（主旨句和支持句不能离得太远。）")]))

# ---- 复习覆盖 7（全量 BIT 升级，修库内格式缺陷） ----

entries.append(E(
 "tandai", "/tan.ˈdai/", "标记；做记号", "to mark; to mark out",
 "tanda（记号）→ tandai（动词化）",
 [F("tanda","名","记号"), F("tandai","动","标记"), F("menandai","动","标记（动态）"), F("tanda-tanda","名","迹象（复数）"), F("ditandai","被动","被标记")],
 "动词化：tanda → tandai/menandai；叠词表泛指：tanda-tanda；di- 被动",
 "D套陷阱题攻坚：先 tandai 题干里的绝对词（selalu/tidak pernah）再排错；抽象义 ditandai oleh（标志着）正式语体常见",
 ["menandai（同义）", "memberi tanda（做记号）"],
 ["menghapus tanda（擦掉记号）"],
 [X("陷阱题攻坚","Tandai pilihan yang mengandung kata mutlak seperti selalu dan tidak pernah.","（标记出含绝对词如『总是』『从不』的选项。）"),
  X("阅读习惯","Tandai kata kunci sebelum membaca pilihan jawaban.","（读选项前先标记关键词。）"),
  X("项目管理","Titik kritis proyek ditandai dengan warna merah.","（项目关键节点用红色标出。）")]))

entries.append(E(
 "tanpa", "/ˈtam.pa/", "没有；不带", "without",
 "基础否定介词（与 dengan 构成反义对）",
 [],
 "—（无派生形态；功能介词：tanpa + 名词）",
 "饮食禁忌与应试双重高频：tanpa gula/pedas/santan（无糖/不辣/无椰浆）；D套时间管理——tanpa membuang waktu di soal berat",
 ["bebas dari（免于）", "tiada（无·书面）"],
 ["dengan（带有）"],
 [X("点餐禁忌","Bisa dibuat rendang tanpa santan?","（能做不加椰浆的仁当吗？）"),
  X("健康饮食","Kopi tanpa gula lebih baik untuk penderita gerd.","（无糖咖啡对反流患者更好。）"),
  X("应试策略","Kerjakan dulu soal mudah tanpa terpaku pada soal berat.","（先做简单题，不要卡在难题上。）")]))

entries.append(E(
 "muncul", "/ˈmun.tʃul/", "出现；浮现", "to appear; to emerge; to arise",
 "muncul（本词）",
 [F("muncul","动","出现"), F("kemunculan","名","出现"), F("memunculkan","动","使出现·提出")],
 "ke-...-an 名词化：muncul → kemunculan；me-...-kan 使动：memunculkan（提出观点）",
 "D套陷阱题：opsi pengecoh sering muncul dengan kata mirip（干扰项常冒近形词）；症状语境 gejala muncul（症状出现）",
 ["timbul（浮现）", "tampak（显现）"],
 ["hilang（消失）", "lenyap（消散）"],
 [X("陷阱题识别","Opsi pengecoh sering muncul dengan kata yang mirip.","（干扰项常出现近形词。）"),
  X("症状描述","Gejala gerd biasanya muncul setelah makan besar.","（反流症状常在大餐后出现。）"),
  X("会议场景","Masalah logistik muncul tiba-tiba di hari kedua rapat.","（物流问题在会议第二天突然出现。）")]))

entries.append(E(
 "menjaga", "/mənˈdʒa.ɡa/", "保持；守护；维护", "to maintain; to guard; to keep",
 "jaga（醒着·看守）→ menjaga（守护·保持）",
 [F("jaga","动/名","看守；值班"), F("menjaga","动","守护；保持"), F("penjaga","名","看守者"), F("penjagaan","名","看守·维护"), F("jaga-jaga","动","警惕·提防")],
 "meN- 使动：jaga → menjaga；peN- 施事 / peN--an 名词化；叠词 jaga-jaga = 提防",
 "三义并行：①守护安全 menjaga keamanan ②保持状态 menjaga kesehatan/jarak ③维护关系 menjaga hubungan——GERD 语境 menjaga pola makan（保持规律饮食）",
 ["memelihara（养护）", "merawat（照料）", "melindungi（保护）"],
 ["mengabaikan（疏于）", "merusak（破坏）"],
 [X("饮食管理","Menjaga pola makan itu bagian dari terapi gerd.","（保持规律饮食是反流治疗的一部分。）"),
  X("考试策略","Menjaga ritme kerja soal lebih penting daripada menebak.","（保持答题节奏比猜题更重要。）"),
  X("园区安全","Petugas menjaga jarak aman saat bongkar muat.","（装卸时安保人员保持安全距离。）")]))

entries.append(E(
 "terjadi", "/tərˈdʒa.di/", "发生；出现", "to occur; to happen",
 "jadi（成为）→ ter- 非自主被动：terjadi（发生）",
 [F("jadi","动","成为"), F("terjadi","动","发生"), F("kejadian","名","事件"), F("terjadilah","叹","就这样吧（口语）")],
 "ter- 非自主化：jadi → terjadi（非人为地发生）；kejadian = 事件（名词）",
 "新闻因果句型：Terjadi + [现象] + yang disebabkan oleh + [原因]；GERD 语境 refluks terjadi ketika katup lambung tidak rapat",
 ["berlangsung（进行）", "timbul（发生·文语）"],
 ["—"],
 [X("因果描述","Refluks terjadi ketika katup lambung tidak menutup rapat.","（贲门闭合不严时就会发生反流。）"),
  X("考场观察","Kesalahan shading sering terjadi saat waktu menipis.","（时间不够时涂卡错误经常发生。）"),
  X("新闻体","Terjadi peningkatan jumlah peserta UKBI tahun ini.","（今年UKBI考生人数出现增长。）")]))

entries.append(E(
 "berkembang", "/bərˈkɛm.baŋ/", "发展；成长", "to develop; to grow; to flourish",
 "kembang（花·展开）→ ber- 自主动：berkembang",
 [F("kembang","名","花；展开"), F("berkembang","动","发展（不及物）"), F("perkembangan","名","发展·进展"), F("mengembangkan","动","发展（使动）"), F("dikembangkan","被动","被开发")],
 "ber- 不及物「自行发展」；pe-r...-an 名词化 → perkembangan；me-...-kan 使动 → mengembangkan",
 "berkembang pesat = 高速发展；perkembangan terakhir = 最新进展；与 maju 近义——berkembang 强调过程展开，maju 强调向前",
 ["tumbuh（生长）", "maju（前进·站内今日新收）"],
 ["mundur（倒退）", "stagnan（停滞）"],
 [X("产业描述","Industri nikel berkembang pesat di Morowali.","（镍产业在莫罗瓦利高速发展。）"),
  X("个人成长","Kemampuan bahasa Indonesianya berkembang pesat setelah dua bulan.","（两个月后他的印尼语能力突飞猛进。）"),
  X("使动用法","Perusahaan mengembangkan program magang lokal.","（公司开发了本地实习项目。）")]))

entries.append(E(
 "canggih", "/tʃaŋˈɡih/", "先进的；尖端的", "sophisticated; advanced; cutting-edge",
 "canggih（保守不拆）",
 [F("canggih","形","先进"), F("lebih canggih","形短","更先进"), F("paling canggih","形短","最先进"), F("secanggih","——","（无此派生，见注）")],
 "形容词无派生变形；比较用 lebih/paling canggih",
 "专指技术/设备尖端（teknologi/sistem/peralatan canggih）；与今日新词 maju 辨析：canggih 形容技术含量高，maju 形容整体发展水平",
 ["mutakhir（最新式）", "modern（现代）"],
 ["kuno（陈旧）", "usang（过时）", "ketinggalan zaman（落伍）"],
 [X("技术描述","Sistem tes UKBI versi komputer makin canggih.","（UKBI机考系统越来越先进。）"),
  X("设备管理","Peralatan canggih tetap memerlukan operator terlatih.","（先进设备仍需要受过培训的操作员。）"),
  X("园区场景","Kendaraan listrik di area tambang memakai teknologi canggih.","（矿区电动车采用尖端技术。）")]))

# ==================== 词组 3 ====================

entries.append(E(
 "bilangan waktu", "/biˈlaŋ.an ˈwak.tu/", "时间数词；时间表达（语法术语）", "time expressions; temporal numerals",
 "bilangan（数词）+ waktu（时间）",
 [F("bilangan","名","数词·数字"), F("waktu","名","时间"), F("kata bilangan","名短","数词（词类名）"), F("bilangan waktu","名短","时间表达")],
 "语法术语：kata bilangan = 数词类；bilangan waktu 指 pukul/tanggal/hari 等时间数量表达",
 "UKBI语法经典陷阱：pukul setengah delapan 字面是『八点半的一半』，实际指七点半（半指向下一个整点）",
 ["ungkapan waktu（时间表达）"],
 [],
 [X("语法术语","Bilangan waktu seperti pukul dan tanggal sering jadi jebakan soal.","（pukul、tanggal 这类时间表达常成为出题陷阱。）"),
  X("经典陷阱","Setengah delapan berarti pukul tujuh lewat tiga puluh.","（『半八』实际指七点半，不是八点半。）"),
  X("听力训练","Catat bilangan waktu yang disebutkan narator.","（记下叙述者念出的时间数词。）")]))

entries.append(E(
 "kata kondisi", "/ˈka.ta konˈdi.si/", "状态词；条件词（语法术语）", "condition words; conditional expressions",
 "kata（词）+ kondisi（条件·状态）",
 [F("kondisi","名","条件·状态"), F("kata kondisi","名短","状态条件词"), F("berkondisi","动","处于…状态")],
 "语法术语：指 jika/kalau/bila/asal/kecuali 等引出条件的词；kondisi 名词 = 状态",
 "D套陷阱题常考 kata kondisi 语气强弱：jika（假设）vs asal（只要·宽松）vs kecuali（除非·排除）",
 ["kata syarat（条件词）"],
 [],
 [X("语法识别","Kata kondisi jika menandai kalimat pengandaian.","（条件词 jika 标示假设句。）"),
  X("语气辨析","Asal kamu sudah makan, boleh keluar.","（只要你吃过饭，就可以出去。——asal=只要，语气比 jika 宽松。）"),
  X("完形填空","Teks rumpang sering menguji pemilihan kata kondisi.","（填空文本常考条件词的选择。）")]))

entries.append(E(
 "resep rahasia", "/ˈrə.sep raˈha.si.a/", "秘方；独家配方", "secret recipe",
 "resep（食谱·药方）+ rahasia（秘密）",
 [F("resep","名","食谱·处方"), F("rahasia","形/名","秘密"), F("resep rahasia","名短","秘方"), F("merahasiakan","动","使…保密")],
 "复合名词：resep + rahasia；me-...-kan 使动：rahasia → merahasiakan（保密）",
 "餐饮话题灵魂词组：resep warisan keluarga（家传秘方）；俏皮同义 rahasia dapur（厨房机密）；resep 也指药方（resep dokter）",
 ["rahasia dapur（厨房机密·同义俏皮说法）"],
 ["resep umum（公开配方）"],
 [X("餐厅招牌","Restoran ini terkenal karena resep rahasia warisan nenek.","（这家餐厅因祖传秘方闻名。）"),
  X("商务宴请","Jangan bertanya resep rahasia kepada chef terlalu langsung.","（别太直接地向主厨打听秘方。）"),
  X("保密场景","Perusahaan merahasiakan formula sausnya.","（公司对酱料配方保密。）")]))

# ==================== 句型 5 ====================

entries.append(E(
 "alergi terhadap + [食物]", "", "对…过敏（点餐禁忌句型）", "to be allergic to + [food]",
 "alergi（过敏·借词）+ terhadap（介词·对）",
 [F("alergi","名","过敏"), F("terhadap","介","对于"), F("alergi terhadap","动短","对…过敏"), F("alergi pangan","名短","食物过敏")],
 "terhadap 引出对象：alergi terhadap kacang/udang；也可省略介词直接 alergi + 名词",
 "点餐保命句型：Saya alergi terhadap kacang——上菜前必说；配套句 hindari + 食物（请回避某食材）",
 ["intoleran terhadap（不耐受·体质不同）"],
 [],
 [X("点餐禁忌","Saya alergi terhadap kacang, tolong tanpa sambal kacang.","（我对花生过敏，请不要放花生辣酱。）"),
  X("替同事转达","Dia alergi terhadap udang, ada alternatif lain?","（他对虾过敏，有别的选择吗？）"),
  X("症状说明","Kalau makan telur, saya langsung alergi terhadapnya.","（一吃鸡蛋我就会对它过敏。）")]))

entries.append(E(
 "Memo-nya sudah sesuai selera tamu.", "", "备忘单已经合客人的口味了。", "The memo has been adjusted to the guests' taste.",
 "sesuai（符合）+ selera（口味·喜好）",
 [F("sesuai","动","符合"), F("selera","名","口味·鉴赏"), F("disesuaikan","被动","被调整适应"), F("penyesuaian","名","调整"), F("sesuai selera","动短","合口味")],
 "di-...-kan 被动使动：menyesuaikan → disesuaikan（被调整适应）；sesuai 可直作动词",
 "商务宴请前确认流程：memo 内注明忌口/偏好；selera 双义 = 口味+品味（selera seni 艺术品味）",
 ["cocok selera（合口味）"],
 [],
 [X("宴请确认","Memo-nya sudah sesuai selera tamu, chef bisa mulai.","（备忘单已合客人口味，主厨可以开始了。）"),
  X("改菜场景","Hidangannya disesuaikan selera tamu dari China.","（菜品按中国客人的口味做了调整。）"),
  X("日常评价","Restoran itu pandai menyesuaikan rasa dengan selera lokal.","（那家餐厅擅长把味道调整成本地口味。）")]))

entries.append(E(
 "Saya pesan rendang satu, sama nasi putih.", "", "我点一份仁当，配白米饭。", "I'll have one rendang, with white rice.",
 "pesan（点单）→ memesan（正式及物）；sama（和·跟·口语=with）",
 [F("pesan","动","订购·点餐"), F("memesan","动","点餐（正式）"), F("pesanan","名","所点之物"), F("sama","介","和·跟（口语）")],
 "口语点餐用 pesan 原形（Saya pesan...）；正式语体 memesan；sama = 口语 with（书面用 dengan/pakai）",
 "句型骨架：Saya pesan + [菜] + [量词 satu/porsi] , sama + [配餐]；rendang satu = 一份仁当——sama nasi putih 是爪哇点单标配",
 ["Saya mau pesan...（我要点…）"],
 ["Batalkan pesanan saya.（取消我点的单。）"],
 [X("点餐","Saya pesan gulai satu, sama es teh manis.","（我点一份咖喱，配甜冰茶。）"),
  X("替人点单","Dia pesan ayam goreng dua, sama nasi putih dua juga.","（他点两份炸鸡，也配两份白米饭。）"),
  X("正式变体","Saya ingin memesan hidangan khas hari ini.","（我想点今天的特色菜。——正式说法）")]))

entries.append(E(
 "[菜名] itu diolah dengan cara apa?", "", "那道菜是怎么烹制的？", "How is that dish prepared?",
 "olah（加工·处理）→ diolah（被加工）+ dengan cara（以…方式）",
 [F("mengolah","动","加工·烹制"), F("diolah","被动","被烹制"), F("olahan","名","加工品"), F("pengolahan","名","加工"), F("dengan cara","介短","以…方式")],
 "me- 主动：mengolah；di- 被动：diolah；-an 名词：olahan/pengolahan；问方式用 dengan cara apa / bagaimana",
 "探询菜品的礼貌问法，比 masaknya gimana? 正式一档；回答模板：diolah dengan cara digoreng/direbus/dibakar/dikukus（炸/煮/烤/蒸）",
 ["[菜] itu dimasak bagaimana?（同义·更口语）"],
 [],
 [X("询问做法","Ikan bakar itu diolah dengan cara apa?","（那条烤鱼是用什么方式烹制的？）"),
  X("回答模板","Diolah dengan cara direbus lama dalam santan rempah.","（用椰浆香料长时间炖煮而成。）"),
  X("加工食品","Makanan olahan sebaiknya dibatasi penderita gerd.","（加工食品反流患者应少吃。）")]))

entries.append(E(
 "Apa hidangan khas di sini? Yang paling terkenal apa?", "", "这里的招牌菜是什么？最有名的是哪道？", "What is the signature dish here? Which is the most famous?",
 "hidangan（菜肴）+ khas（特有）+ terkenal（著名）",
 [F("hidangan","名","菜肴"), F("khas","形","特有的"), F("terkenal","形","著名的"), F("hidangan khas","名短","招牌菜"), F("makanan khas","名短","特色菜")],
 "khas 形容词后置：hidangan khas；ter- 完成被动：kenal → terkenal（被知晓=著名）",
 "餐厅开场两连问；hidangan 比 makanan 正式（菜单/宴请语体）；答语模板：Yang terkenal... / Paling terkenal...",
 ["Apa makanan khas di sini?（同义·更随意）"],
 [],
 [X("开场问","Permisi, apa hidangan khas di sini?","（请问，这里的招牌菜是什么？）"),
  X("追问","Yang paling terkenal apa? Yang sering dipesan tamu?","（最有名的是哪道？客人最常点哪道？）"),
  X("回答","Hidangan khas kami adalah bebek betutu dari Bali.","（我们的招牌菜是巴厘岛的香料鸭。）")]))

# ==================== 保存 ====================
data = {
    "date": "2026-11-20",
    "topic": "ukbi_madya_d",
    "day": 2,
    "label": "🎓 UKBI D套 · 第2课 · 陷阱题与干扰项攻坚",
    "entries": entries
}
io.open(OUT, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, indent=2))
words = [e for e in entries if e['word'] in ("gerd","tandai","menandatangani","tanpa","asam lambung","bubur","muncul","menjaga","terjadi","sengaja","rencanakan","diacak-acak","maju","berkembang","canggih","lezat","terpisah")]
print('OK 25 entries ->', OUT)
print('words:', len(words), '| phrases: 3 | patterns: 5')
ex = sum(len(e['examples']) for e in entries)
fm = sum(len(e['forms']) for e in entries)
print('examples:', ex, '| form rows:', fm)
