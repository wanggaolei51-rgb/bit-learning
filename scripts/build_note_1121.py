#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# BIT V1.0 1121笔记生成器：23词(新9+覆盖14) + 词组9 + 句型6 = 38条
# 挂 ukbi_madya_d Day3 提分冲刺与临场策略 + CA restaurant Day3 商务宴请
import io
import json, os

WS = '/root/.openclaw/workspace/'
DATE = '2026-11-21'
entries = []

def F(form, pos, cn): return {"form": form, "pos": pos, "cn": cn}
def X(scene, id_, cn): return {"scene": scene, "id": id_, "cn": cn}
def E(word, ipa, cn, en, root, forms, formsNote, note, synonyms, antonyms, examples):
    return {"word": word, "ipa": ipa, "cn": cn, "en": en, "root": root,
            "forms": forms, "formsNote": formsNote, "note": note,
            "synonyms": synonyms, "antonyms": antonyms, "examples": examples}

# ==================== 单词 23 ====================

# ---- 新词 9 ----

entries.append(E(
 "sesungguhnya", "/sə.suŋ.ˈɡuʔ.nja/", "事实上；其实；真正地（正式副词）", "actually; in fact (formal)",
 "sungguh（真正的）→ se-...-nya 副词化",
 [F("sungguh","形","真正的/确实"), F("sungguhnya","副","其实"), F("sesungguhnya","副","事实上·正式"), F("kesungguhan","名","真诚·认真")],
 "se-...-nya 副词化：sungguh（真正）→ sesungguhnya（事实上）；ke-...-an 名词化 → kesungguhan",
 "正式语体标记词，UKBI 阅读中用于引出真相/转折；口语多用 sebenarnya/sungguhnya",
 ["sebenarnya（其实·口语）", "sungguhnya（其实）"],
 [],
 [X("陷阱题警示","Sesungguhnya, jawaban itu terlalu mudah untuk benar.","（事实上，那个答案好得不太真实。）"),
  X("备考陈述","Sesungguhnya saya sudah mengerjakan soal latihan ini tiga kali.","（其实这道练习题我已经做过三遍了。）"),
  X("心理状态","Dia sesungguhnya sudah siap, hanya gelisa menunggu jadwal.","（他其实已准备好，只是等安排等得焦躁。）")]))

entries.append(E(
 "petunjuk", "/pə.ˈtuɳ.dʒuk/", "提示；指引；说明", "clue; instruction; guidance",
 "tunjuk（指）→ pe-...-an 名词化",
 [F("tunjuk","动","指·词根"), F("menunjuk","动","指着/表明"), F("menunjukkan","动","指出"), F("petunjuk","名","提示/指南"), F("ditunjukkan","被动","被指出")],
 "pe-...-an 名词化：tunjuk（指）→ petunjuk（指引）；me-...-kan 使动 → menunjukkan（指出）",
 "UKBI 高频：petunjuk pengerjaan（作答说明）/ petunjuk arah（路线指引）；听力题开头必读",
 ["arahan（指引）", "instruksi（指令）"],
 [],
 [X("考试指令","Petunjuk pengerjaan selalu dibaca dua kali sebelum menjawab.","（答题说明总是读两遍再作答。）"),
  X("题目结构","Ada petunjuk A, B, C, dan D di setiap butir soal.","（每道题都有A、B、C、D提示。）"),
  X("考场导航","Petunjuk arah ke ruang ujian sudah dipasang di lobi.","（通往考场的路线指引已挂在大堂。）")]))

entries.append(E(
 "mengecoh", "/mə.ˈŋɛ.tʃoh/", "欺骗；误导", "to deceive; to mislead",
 "kecoh（欺骗·词根不独立使用）→ meN- 及物化",
 [F("mengecoh","动","欺骗"), F("terkecoh","被动","上当受骗"), F("pengecoh","名","骗子/误导物"), F("pengecohan","名","欺骗行为")],
 "meN- 及物化：kecoh → mengecoh（欺骗）；ter- 被动/状态 → terkecoh（上当）",
 "D套陷阱题核心动词：干扰项的功能就是 mengecoh；辨析 menipu（行骗）更口语",
 ["menipu（行骗·口语）", "mengelabuhi（蒙蔽）"],
 [],
 [X("干扰项说明","Pilihan jawaban yang mirip itu sengaja dibuat untuk mengecoh peserta.","（那些相似的选项就是为误导考生而设的。）"),
  X("阅读警示","Jangan terkecoh oleh kata kunci yang dicetak tebal.","（别被加粗的关键词骗了。）"),
  X("自适应测验","Distraktor tes adaptif berfungsi mengecoh peserta yang terburu-buru.","（自适应测验的干扰项就是用来骗急躁考生的。）")]))

entries.append(E(
 "fakta", "/ˈfak.ta/", "事实", "fact",
 "阿拉伯语借词 fakta（经荷兰语定型）",
 [F("fakta","名","事实"), F("berfakta","形","基于事实的"), F("faktual","形","事实性的"), F("nonfakta","名","非事实")],
 "借词无派生：加 ber- 成形容词 berfakta（基于事实）；faktual（事实性的）同源形容词",
 "阅读题型 wacana faktual（事实性文章）关键词；与 opini（观点）对立",
 ["kenyataan（现实）", "realita（现实）"],
 ["opini（观点）", "mitos（谬传）"],
 [X("阅读方法","Baca dulu kalimat fakta sebelum menyimpulkan.","（先读事实句再下结论。）"),
  X("陷阱题机制","Soal mengecoh sering memutarbalikkan fakta kecil di bacaan.","（陷阱题常颠倒阅读材料里的小事实。）"),
  X("图文分析","Tabel itu menampilkan fakta, bukan opini penulis.","（那个表格呈现的是事实而非作者观点。）")]))

entries.append(E(
 "jebakan", "/dʒə.ˈba.kan/", "陷阱；圈套", "trap; snare",
 "jebak（设陷阱·词根）→ -an 名词化",
 [F("jebak","动","设套·词根"), F("menjebak","动","设陷阱"), F("jebakan","名","陷阱"), F("terjebak","被动","中圈套")],
 "-an 名词化：jebak → jebakan（陷阱）；meN- 及物 → menjebak（设套）；ter- → terjebak（中套）",
 "D套 Day3 灵魂词：soal jebakan（陷阱题）；restaurant 场景也常用（harga jebakan 价格陷阱）",
 ["perangkap（陷阱·同义）", "tipuan（骗局）"],
 [],
 [X("题型分布","Soal jebakan paling banyak muncul di bagian tes adaptif.","（陷阱题在自适应测验部分出现最多。）"),
  X("阅读陷阱","Kata selalu dan tidak pernah sering jadi jebakan dalam bacaan.","（『总是』和『从不』常是阅读里的陷阱。）"),
  X("训练价值","Latihan soal jebakan membuat peserta lebih waspada menjelang tes.","（练陷阱题让考生临考前更警觉。）")]))

entries.append(E(
 "tampak", "/ˈtam.paʔ/", "看似；显得；可见", "to seem; to appear; visible",
 "tampak（词根）",
 [F("tampak","动","看似/可见"), F("kelihatan","近义","看起来·口语"), F("menampakkan","动","使显现·书"), F("tampaknya","副","看来")],
 "tampak 作系动词：tampak + 形容词（看似…）；tampaknya（看来）作插入语",
 "陷阱题信号词：jawaban tampak benar 但实为 jebakan；口语更常用 kelihatan",
 ["kelihatan（看起来）", "nampak（显得·变体）"],
 [],
 [X("答案辨析","Jawaban B tampak benar, tapi itu jebakan.","（B选项看似正确，但那是个陷阱。）"),
  X("状态描写","Ia tampak tenang, sesungguhnya cemas berat.","（他看似镇定，其实焦虑得很。）"),
  X("空间可见","Gedung ujian sudah tampak dari kejauhan.","（考场大楼已从远处隐约可见。）")]))

entries.append(E(
 "menjelang", "/mən.dʒə.ˈlaŋ/", "临近；在…前夕（动/介）", "approaching; on the eve of",
 "jelang（前夕·词根）→ meN-",
 [F("jelang","词根","前夕"), F("menjelang","动/介","临近"), F("menjelang tidur","短语","临睡前")],
 "meN- 及物化：jelang → menjelang（临近）；常接名词时间：menjelang ujian/natal/pemilu",
 "与 mendekati 近义，但 menjelang 更正式、多接大事件；日常说 sebelum/saat mau",
 ["menjelang（近义自身）", "jELANG — 仅词根"],
 [],
 [X("考前建议","Menjelang ujian, tidur cukup lebih penting daripada begadang.","（临考前夕，睡够比熬夜更重要。）"),
  X("训练节奏","Menjelang bulan tes, tryout diperbanyakan dua kali seminggu.","（临近考试月，全真模考加量到每周两次。）"),
  X("现场描写","Menjelang pukul sembilan, ruangan mulai dipenuhi peserta.","（临近九点，考场开始坐满考生。）")]))

entries.append(E(
 "gelisa", "/ɡə.ˈli.sa/", "焦躁不安；坐立难安", "restless; uneasy",
 "gelisa（词根，变体 gelisah）",
 [F("gelisa","形","焦躁·书面"), F("gelisah","形","不安·常用"), F("kegelisahan","名","焦躁感"), F("bergelisah","动","坐立不安")],
 "变体关系：gelisa = gelisah（常用）；ke-...-an 名词化 → kegelisahan",
 "UKBI 心理状态词；与 cemas（焦虑）常连用：gelisa cemas",
 ["gelisah（不安·常用变体）", "resah（烦躁）"],
 ["tenang（镇定）", "tenteram（安宁）"],
 [X("放榜前","Menjelang pengumuman hasil, hatinya gelisa tak menentu.","（临近放榜，他心里七上八下。）"),
  X("应对策略","Kegelisahan menjelang tes bisa ditenangkan dengan napas dalam.","（考前焦躁可用深呼吸缓解。）"),
  X("等候场景","Anak itu gelisah menunggu giliran wawancara.","（那孩子等面试轮次等得坐立不安。）")]))

entries.append(E(
 "langganan", "/laŋ.ˈɡa.nan/", "常客；订阅；订购", "regular customer; subscription",
 "langgan（词根）→ -an 名词化",
 [F("langganan","名","常客/订阅"), F("melanggan","动","订阅"), F("pelanggan","名","客户/订户"), F("berlangganan","动","长期订购")],
 "-an 名词化：langgan → langganan（订购/常客）；pe-...-an → pelanggan（客户）",
 "restaurant 高频：langganan setia（忠实常客）；商业义 pelanggan 是『客户』总称",
 ["pelanggan（客户）", "langganan setia（忠实常客）"],
 [],
 [X("常客权益","Pelanggan setia mendapat struk diskon khusus setiap kunjungan.","（老主顾每次消费都拿到专属折扣小票。）"),
  X("商务宴请","Restoran itu langganan pejabat daerah untuk jamuan resmi.","（那家餐厅是地方官员正式宴请的常客店。）"),
  X("订阅经济","Aplikasi langganan makan siang banyak dipakai karyawan tambang.","（午餐订阅APP被矿区员工广泛使用。）")]))

# ---- 覆盖 14（tanpa 沿用1120升级版，其余全量重写） ----

entries.append(E(
 "durasi", "/du.ˈra.si/", "时长；持续时间", "duration",
 "拉丁语借词 durasi（经荷兰语/英语）",
 [F("durasi","名","时长"), F("berdurasi","形","时长达…的"), F("durasi panjang","短语","长时长")],
 "借词无派生：ber- 形容词化 berdurasi（时长达…的）",
 "UKBI 时间管理关键词：durasi tes adaptif 因人而异",
 ["lama waktu（时长·口语）", "jangka waktu（时段）"],
 [],
 [X("自适应规则","Durasi tes adaptif bergantung pada jawaban peserta.","（自适应测验的时长取决于考生作答。）"),
  X("训练方法","Atur durasi latihan per bagian sesuai batas waktu asli.","（按真实时限安排每个部分的练习时长。）"),
  X("听力材料","Durasi video soal listening sekitar empat puluh detik.","（听力题视频时长大约四十秒。）")]))

entries.append(E(
 "yakin", "/ja.ˈkin/", "确信；有信心", "confident; certain",
 "yakin（阿拉伯语借词 yakīn）",
 [F("yakin","形","确信"), F("keyakinan","名","信念/信心"), F("meyakinkan","动","使信服"), F("diyakini","被动","被相信"), F("yakin diri","短语","自信")],
 "ke-...-an 名词化：yakin → keyakinan（信念）；me-...-kan 使动 → meyakinkan（说服）",
 "考试心理核心词：yakin pada jawaban sendiri（相信自己答案）；反义 ragu（犹豫）",
 ["percaya diri（自信）", "mantap（笃定）"],
 ["ragu-ragu（犹豫）", "meragukan（存疑）"],
 [X("答题心态","Yakin pada jawaban sendiri, jangan gampang terkecoh.","（相信自己的答案，别轻易被带偏。）"),
  X("论证写作","Pembicara itu meyakinkan peserta lewat data dan fakta.","（讲者用事实数据说服学员。）"),
  X("考前波动","Keyakinan diri menurun menjelang ujian adalah wajar.","（临考前自信心下降是正常的。）")]))

entries.append(E(
 "keputusan", "/kə.ˈpu.tu.san/", "决定；决议", "decision",
 "putus（断·词根）→ ke-...-an 名词化",
 [F("putus","动","断开·词根"), F("memutuskan","动","决定"), F("keputusan","名","决定"), F("diputuskan","被动","被决定"), F("pemutusan","名","终止（合同）")],
 "ke-...-an 名词化：putus（断）→ keputusan（决定）；memutuskan（决定）；pemutusan kontrak（解除合同）",
 "D套 Day3 决策场景词；辨析 keputusan（通用决定）vs ketetapan（正式裁定）",
 ["ketetapan（正式裁定）", "putusan（裁决）"],
 [],
 [X("答题策略","Keputusan mengubah jawaban di detik terakhir sering merugikan.","（最后一秒改答案的决定常带来损失。）"),
  X("备考安排","Ia memutuskan mengikuti tryout tambahan menjelang tes.","（他决定临考前加一场全真模考。）"),
  X("商务场景","Pemutusan kontrak dilakukan setelah tiga peringatan tertulis.","（三次书面警告后才解除合同。）")]))

entries.append(E(
 "mendekati", "/mən.də.ˈka.ti/", "接近；临近", "to approach",
 "dekat（近）→ me-...-i 及物化",
 [F("dekat","形","近"), F("mendekati","动","接近"), F("pendekatan","名","方法/接近"), F("terdekat","形","最近的")],
 "me-...-i 及物化：dekat → mendekati；pe-...-an → pendekatan（方法）",
 "复习词：时间/分数/空间三域通用",
 ["menghampiri（走近）", "mendekat（靠近）"],
 ["menjauhi（远离）"],
 [X("分数目标","Ia terus berlatih untuk mendekati skor Madya tinggi.","（他持续练习以接近Madya高分。）"),
  X("临场时刻","Peserta mendekati meja registrasi satu per satu.","（考生们一个一个走近登记台。）"),
  X("项目节点","Tim mendekati tahap akhir migrasi data.","（团队正接近数据迁移的最后阶段。）")]))

entries.append(E(
 "penguasaan", "/pəŋ.ˈɡwa.san/", "掌握；控制", "mastery; control",
 "kuasa（权力/能力）→ pe-...-an 名词化",
 [F("kuasa","名","权力/能力"), F("menguasai","动","掌握"), F("penguasaan","名","掌握"), F("berkuasa","动","掌权"), F("dikuasai","被动","被掌握")],
 "pe-...-an 名词化：kuasa → penguasaan；me-...-i → menguasai；⚠️ 勿混 pengusaha（企业家，usaha 系）",
 "提分核心：penguasaan kosakata/grammar 决定分数带",
 ["penerimaan? — 无", "kemahiran（熟练·近义）"],
 [],
 [X("分数决定","Penguasaan kosakata menentukan skor bagian reading.","（词汇掌握度决定阅读部分得分。）"),
  X("授权场景","Kuasa hukum menandatangani berkas itu kemarin.","（法律代理人昨天签署了那套文件。）"),
  X("能力自评","Ia sudah menguasai materi teslet tingkat lanjut.","（他已掌握高级测验单元的材料。）")]))

entries.append(E(
 "pemahaman", "/pə.ˈma.ha.man/", "理解；领会", "understanding; comprehension",
 "paham（懂·词根）→ pe-...-an 名词化",
 [F("paham","形/动","懂·口语"), F("memahami","动","理解"), F("pemahaman","名","理解"), F("dipahami","被动","被理解"), F("pemahaman bacaan","短语","阅读理解")],
 "pe-...-an 名词化：paham → pemahaman；me-...-i → memahami",
 "UKBI 四大能力之一：pemahaman bacaan/mendengarkan（阅读/听力理解）",
 ["pemahaman（自身）", "pemahaman makna（语义理解）"],
 ["kesalahpahaman（误解）"],
 [X("考试结构","Pemahaman bacaan diuji lewat delapan wacana pendek.","（阅读理解通过八篇短文章考查。）"),
  X("干扰机制","Distraktor mengecoh pemahaman kalimat sebab-akibat.","（干扰项误导因果句的理解。）"),
  X("能力边界","Soal itu menguji pemahaman tata bahasa, bukan hafalan.","（那道题考语法理解，不是背诵。）")]))

entries.append(E(
 "kemahiran", "/kə.maˈhi.ran/", "熟练；技能", "proficiency; skill",
 "mahir（熟练）→ ke-...-an 名词化",
 [F("mahir","形","熟练"), F("kemahiran","名","熟练度"), F("memahirkan","动","使熟练·书"), F("berkemahiran","形","具备技能的")],
 "ke-...-an 名词化：mahir → kemahiran；ber- 形容词化 berkemahiran",
 "与 penguasaan（掌握）近义：kemahiran 偏技能娴熟，penguasaan 偏控制/掌握",
 ["keahlian（专长）", "keterampilan（技能）"],
 ["ketidakmampuan（无能）"],
 [X("写作评分","Kemahiran menulis karangan dinilai dari kerangka dan keruntutan.","（写作熟练度按框架与条理性评分。）"),
  X("省时技巧","Peserta yang mahir skimming menghemat durasi reading.","（熟练略读的考生节省阅读时长。）"),
  X("刻意练习","Latihan rutin membangun kemahiran menjawab soal jebakan.","（规律练习建立答陷阱题的熟练度。）")]))

entries.append(E(
 "sambil", "/ˈsam.bil/", "一边…一边（连词）", "while (doing two things)",
 "sambil（词根）",
 [F("sambil","连","一边…一边"), F("sambil lalu","短语","顺路"), F("sambil jalan","短语","边走边"), F("sambil tersenyum","短语","笑着（同时）")],
 "连词用法：动词1 + sambil + 动词2（同主语两动作并行）；后接动词主动态",
 "多任务表达核心词；注意与 seraya（书面·同时）辨析",
 ["seraya（同时·书面）", "sekalian（顺便）"],
 [],
 [X("答题技巧","Kerjakan soal mudah sambil menandai yang berat.","（做简单题时顺手标记难题。）"),
  X("碎片时间","Ia menghafal kosakata sambil menunggu antrean.","（他边排队边背单词。）"),
  X("商务简餐","Makan siang sambil diskusi soal tes kemarin.","（午餐时边讨论昨天的考题。）")]))

entries.append(E(
 "sementara", "/sə.ˈmən.ta.ra/", "暂时；而；与此同时", "temporary; while; whereas",
 "sementara（词根）",
 [F("sementara","副/连","暂时/而"), F("sementara itu","短语","与此同时"), F("untuk sementara","短语","暂时地"), F("kesementaraan","名","暂时性·罕")],
 "双词性：副词（暂时）+ 连词（表对比/同时）；sementara itu 固定过渡短语",
 "阅读转折信号词；与 selama（在…期间）、untuk sementara（暂时）区分",
 ["selama（在…期间）", "untuk sementara（暂时）"],
 ["permanen（永久）", "selamanya（永远）"],
 [X("时间压力","Sementara itu, waktu reading terus berjalan tanpa ampun.","（与此同时，阅读计时毫不留情地走着。）"),
  X("答题规则","Jawaban sementara boleh diubah sebelum waktu habis.","（临时答案可以在时间到前修改。）"),
  X("成绩流程","Nilai sementara muncul di layar, hasil akhir dua minggu lagi.","（临时分数显示在屏幕上，最终结果两周后公布。）")]))

entries.append(E(
 "cemas", "/tʃə.ˈmas/", "焦虑；担忧", "anxious; worried",
 "cemas（词根）",
 [F("cemas","形","焦虑"), F("kecemasan","名","焦虑感"), F("mencemaskan","动","为…担忧"), F("cemas berlebihan","短语","过度焦虑")],
 "ke-...-an 名词化：cemas → kecemasan；me-...-kan 及物：mencemaskan（为某事担心）",
 "考试心理词：与 gelisa（焦躁）常连用；应对 napas dalam（深呼吸）",
 ["gelisah（焦躁·近义）", "khawatir（担心）"],
 ["tenang（镇定）", "lega（释然）"],
 [X("心态调节","Jangan terlalu cemas menjelang tes adaptif.","（临近自适应测验不必过度焦虑。）"),
  X("缓解方法","Napas dalam meredakan kecemasan menjelang ujian.","（深呼吸能缓解考前焦虑。）"),
  X("家庭场景","Orang tua mencemaskan hasil UKBI anaknya.","（家长为孩子的UKBI成绩担忧。）")]))

entries.append(E(
 "kuah", "/ˈku.ah/", "汤汁；酱汁", "gravy; sauce; broth",
 "kuah（词根）",
 [F("kuah","名","汤汁"), F("berkuah","形","带汤汁的"), F("kuah kental","短语","浓汤")],
 "ber- 形容词化：kuah → berkuah（带汤汁的）",
 "restaurant 点餐高频：kuah dipisah（汁另放）、makanan berkuah（带汁菜）",
 ["saus（酱汁·西式）", "sup（汤）"],
 [],
 [X("口味说明","Gulai itu kuahnya kental dan pedas.","（那道咖喱汁浓味辣。）"),
  X("宴请关照","Hidangan berkuah hangat cocok untuk tamu yang sedang flu.","（热汤菜适合正感冒的客人。）"),
  X("特殊要求","Bisa minta kuah dipisah? Saya tidak makan yang berminyak.","（能把汁分开上吗？我不吃油重的。）")]))

entries.append(E(
 "tagihan", "/ta.ˈgi.han/", "账单；（应付）费用", "bill; invoice",
 "tagih（催收·词根）→ -an 名词化",
 [F("menagih","动","催收"), F("tagihan","名","账单"), F("ditagih","被动","被催收"), F("penagih","名","催账人"), F("tagihan bulanan","短语","月度账单")],
 "-an 名词化：tagih → tagihan（账单）；meN- → menagih（催收）",
 "restaurant 结账核心词：minta tagihan（要账单）；商业义 invoice 也用 faktur",
 ["faktur（发票）", "nota（单据）"],
 [],
 [X("结账请求","Permisi, minta tagihannya untuk meja lima.","（劳驾，给五号桌结账。）"),
  X("订阅账单","Tagihan bulanan langganan makan siang dikirim via email.","（月度午餐订阅账单通过邮件发送。）"),
  X("额外费用","Ia ditagih biaya tambahan karena pesanan ekstra.","（他因加点被收了额外费用。）")]))

entries.append(E(
 "struk", "/ˈstruk/", "小票；收据（POS打印）", "receipt (printed)",
 "借词（荷兰语 strook 经英语 stroke 演变）",
 [F("struk","名","小票"), F("struk belanja","短语","购物小票"), F("nota","近义","手写单据"), F("kwitansi","近义","收据·正式")],
 "借词无派生：常与 nota/kwitansi/faktur 区分（struk=机打小票）",
 "报销凭证：simpan struk（留小票）；退款必需",
 ["nota（单据）", "kwitansi（收据）"],
 [],
 [X("报销场景","Struk pembayaran disimpan untuk keperluan reimburs.","（付款小票要留好用于报销。）"),
  X("结账核对","Cek kembali struk sebelum meninggalkan kasir.","（离开收银台前再核对一遍小票。）"),
  X("退款规则","Tanpa struk, pengembalian dana tidak bisa diproses.","（没有小票无法办理退款。）")]))

# tanpa —— 沿用 V4.55.3 1120 升级版（九字段全达标，场景已贴双主题）
_prev = json.load(open(WS + 'agents/BIT/notes/2026-11-20_entries.json', encoding='utf-8'))
_t = next(e for e in _prev['entries'] if e['word'] == 'tanpa')
entries.append(_t)

# ==================== 词组 9 ====================

entries.append(E(
 "pengalihan yang cerdas", "/pəŋ.ɡa.ˈli.han jaŋ tʃər.ˈdas/", "精巧的干扰（项）", "clever diversion (distractor)",
 "pengalihan（转移）+ cerdas（聪明）",
 [],
 "偏正结构：pengalihan（名）+ yang + cerdas（形）",
 "D套陷阱题术语：干扰项的高级形态，用近义词/半真半假信息诱导",
 ["distraktor cerdas（聪明干扰项）", "tipuan halus（精巧骗局）"],
 [],
 [X("命题手法","Pengalihan yang cerdas memakai kata yang mirip dengan teks asli.","（精巧的干扰项使用与原文相近的词。）"),
  X("破解方法","Hindari jebakan pengalihan yang cerdas dengan membaca kalimat penuh.","（读全句，避开精巧干扰项的陷阱。）"),
  X("听力部分","Distraktor bagian listening sering berupa pengalihan yang cerdas.","（听力部分的干扰项常是精巧设计的转移。）")]))

entries.append(E(
 "pengetahuan sendiri", "/pəŋ.ɡə.ˈta.hu.an sə.ˈndi.ri/", "自身知识；已有认知", "one's own knowledge",
 "pengetahuan（知识）+ sendiri（自己）",
 [],
 "偏正结构：pengetahuan（名）+ sendiri（反身形）",
 "阅读铁律：tes hanya menguji informasi di teks, bukan pengetahuan sendiri",
 ["kemampuan diri（自身能力）", "pengalaman pribadi（个人经验）"],
 [],
 [X("考点警示","Soal mengecoh sering menabrak pengetahuan sendiri peserta.","（陷阱题常与考生的已有认知相冲突。）"),
  X("答题原则","Percaya pada pengetahuan sendiri, bukan pada pilihan yang tampak mirip.","（相信自身知识，别信看似相近的选项。）"),
  X("考试边界","Tes tidak menuntut pengetahuan sendiri, hanya informasi di teks.","（考试不要求场外知识，只看文中信息。）")]))

entries.append(E(
 "sambil lalu", "/ˈsam.bil ˈla.lu/", "顺路；捎带；经过时", "in passing; on the way",
 "sambil（一边）+ lalu（过）",
 [],
 "固定副词短语：主句动作顺带完成的次要动作",
 "日常高频：beli sambil lalu（顺路买）；餐厅语境 cuci tangan sambil lalu",
 ["sekalian（顺便）", "sambil berjalan（边走边）"],
 [],
 [X("日常顺路","Beli kopi sambil lalu sebelum masuk kelas pagi.","（早课前顺路买咖啡。）"),
  X("社交寒暄","Ia menyapa dosen sambil lalu di koridor lantai dua.","（他在二楼走廊路过时顺便跟老师打招呼。）"),
  X("宴请场景","Sambil lalu, minta struk di kasir sebelah.","（顺路到旁边收银台要小票。）")]))

entries.append(E(
 "sambil jalan", "/ˈsam.bil dʒa.ˈlan/", "边走边；边做边（进行中）", "while on the move; en route",
 "sambil（一边）+ jalan（走/进行）",
 [],
 "固定短语：jalan 取『进行』抽象义",
 "碎片学习场景词：hafal kosakata sambil jalan",
 ["sambil berjalan（边走边）", "di perjalanan（在途中）"],
 [],
 [X("碎片学习","Hafal kosakata sambil jalan ke kantor setiap pagi.","（每天走路上班时背单词。）"),
  X("工作场景","Diskusi proyek sambil jalan menuju ruang rapat.","（边走边讨论项目走向会议室。）"),
  X("轻松练习","Latihan listening sambil jalan terasa lebih santai.","（边走边练听力更轻松。）")]))

entries.append(E(
 "tanpa kecuali", "/ˈtam.pa kə.ˈtʃu.li/", "无一例外；毫无例外", "without exception",
 "tanpa（无）+ kecuali（例外）",
 [],
 "介词短语：tanpa + 名词 kecuali",
 "正式指令/规章高频；= semua tanpa terkecuali",
 ["semua tanpa terkecuali（无一例外）", "tanpa terkecuali（毫无例外）"],
 [],
 [X("考试规章","Semua peserta wajib registrasi ulang, tanpa kecuali.","（所有考生必须重新登记，无一例外。）"),
  X("公司规定","Aturan ini berlaku untuk seluruh karyawan, tanpa kecuali.","（本规定适用于全体员工，无一例外。）"),
  X("答题纪律","Setiap butir soal dibaca dua kali, tanpa kecuali.","（每道题都读两遍，无一例外。）")]))

entries.append(E(
 "tanpa sadar", "/ˈtam.pa ˈsa.dar/", "不知不觉地；无意识地", "unconsciously; unknowingly",
 "tanpa（无）+ sadar（意识）",
 [],
 "介词短语：sadar 取名词义『意识』",
 "时间流逝/习惯动作高频：waktu berlalu tanpa sadar",
 ["tidak sadar（未察觉）", "secara tak sadar（无意识地）"],
 [],
 [X("时间管理","Tanpa sadar, waktu dua puluh menit sudah habis.","（不知不觉，二十分钟就用完了。）"),
  X("答题陷阱","Peserta sering tanpa sadar mengubah jawaban yang benar.","（考生常不知不觉把对的答案改错。）"),
  X("消费习惯","Ia tanpa sadar memesan makanan yang sama di setiap kunjungan.","（他不知不觉每次来都点同样的菜。）")]))

entries.append(E(
 "tanpa mengurangi", "/ˈtam.pa məŋ.ˈu.ra.ŋi/", "丝毫没有减少；不损及（客套开场）", "without diminishing (formal courtesy)",
 "tanpa（无）+ mengurangi（减少）",
 [],
 "动宾结构固化短语：完整式 tanpa mengurangi rasa hormat（恕我直言）",
 "商务宴请/正式发言客套：先表尊重再提异议",
 ["tanpa mengurangi rasa hormat（恕我冒昧）", "dengan segala hormat（谨致问候）"],
 [],
 [X("商务异议","Tanpa mengurangi rasa hormat, saya tidak setuju dengan usul itu.","（恕我直言，我不同意那个提议。）"),
  X("士气描述","Hujan lebat datang tanpa mengurangi antusiasme peserta.","（大雨丝毫没有减少考生的热情。）"),
  X("产品升级","Fitur tambahan itu datang tanpa mengurangi kecepatan aplikasi.","（新增功能丝毫没有降低应用速度。）")]))

entries.append(E(
 "tanpa gangguan", "/ˈtam.pa ɡaŋ.ˈɡu.an/", "毫无干扰地；不受打扰", "without disturbance",
 "tanpa（无）+ gangguan（干扰）",
 [],
 "介词短语：gangguan 名词（干扰）",
 "考试环境要求 + 专注模式产品描述",
 ["bebas dari gangguan（免受干扰）", "tanpa hambatan（无阻碍）"],
 [],
 [X("考场环境","Ruang tes didesain bebas dari gangguan suara.","（考场按无噪音干扰设计。）"),
  X("专注策略","Kerjakan bagian reading tanpa gangguan agar fokus penuh.","（无干扰地做阅读部分以保持专注。）"),
  X("工具辅助","Mode fokus membuat belajar tanpa gangguan notifikasi.","（专注模式让学习不受通知干扰。）")]))

entries.append(E(
 "bebas dari", "/ˈbɛ.bas da.ˈri/", "免于；免受；不含", "free from; exempt from",
 "bebas（自由）+ dari（从/的）",
 [],
 "固定介词搭配：bebas 后必须接 dari",
 "过敏/合规高频：bebas dari kacang（不含坚果）；bebas dari korupsi（廉洁）",
 ["bebas akan（文雅变体）", "terhindar dari（幸免于）"],
 [],
 [X("饮食安全","Hidangan ini bebas dari kacang, aman untuk penderita alergi.","（这道菜不含坚果，过敏者放心。）"),
  X("文档质量","Dokumen final bebas dari kesalahan ketik.","（终稿无打字错误。）"),
  X("停车秩序","Area parkir bebas dari kendaraan liar.","（停车区没有乱停的车辆。）")]))

# ==================== 句型 6 ====================

entries.append(E(
 "Ketelitian membedakan skor Madya tinggi dan rendah.", "/kə.tə.ˈli.tian məm.ˈbɛ.da.kan skor ˈma.dja ˈtiŋ.ɡi dan ˈrən.dah/", "细心决定 Madya 等级的高低。", "Precision separates high and low Madya scores.",
 "ketelitian（细心）+ membedakan（区分）+ skor Madya tinggi dan rendah",
 [],
 "主谓宾结构：抽象名词主语 + 及物动词 + 宾语",
 "D套 Day3 提分主题句：呼应1120笔记词条 ketelitian；写作/阅读通用论点",
 ["Perbedaan skor ada pada ketelitian.（分差在于细心）", "Tanpa ketelitian, skor Madya sulit naik.（无细心难提分）"],
 [],
 [X("主题句","Ketelitian membedakan skor Madya tinggi dan rendah pada bagian menulis.","（写作部分，细心决定Madya等级的高低。）"),
  X("细节论证","Dengan ketelitian, kesalahan ejaan kecil pun bisa terhindar.","（有了细心，哪怕小的拼写错也能避免。）"),
  X("陷阱题应用","Ketelitian menjawab butir jebakan membedakan skor Madya tinggi dan rendah.","（答陷阱题的细心程度决定Madya等级高低。）")]))

entries.append(E(
 "Saya tidak bisa makan [食材]. Bisa dibuat tanpa [食材]?", "/ˈsa.ja ˈti.dak ˈba.sa ˈma.kan — ˈbi.sa di.ˈbu.at ˈtam.pa —/", "我不能吃[食材]。能做不加[食材]的吗？", "I can't eat [ingredient]. Can it be made without [ingredient]?",
 "tidak bisa（不能）+ dibuat（被制作·被动式）+ tanpa（无）",
 [],
 "双句式：先声明禁忌，再用被动请求；dibuat = buat 的被动",
 "点餐保命句型：海鲜过敏→tanpa terasi（无虾酱）；素食→tanpa daging",
 ["Saya alergi terhadap [食材].（我对…过敏——1120句型联动）", "Ada yang tidak pakai [食材]?（有不放…的吗？）"],
 [],
 [X("海鲜禁忌","Saya tidak bisa makan seafood. Bisa dibuat tanpa terasi?","（我不能吃海鲜。能做不加虾酱的吗？）"),
  X("坚果禁忌","Saya tidak bisa makan kacang. Bisa dibuat tanpa minyak kacang?","（我不能吃花生。能做不加花生油的吗？）"),
  X("忌口泛用","Saya tidak bisa makan udang. Bisa dibuat tanpa udang?","（我不能吃虾。能做不放虾的吗？）")]))

entries.append(E(
 "Permisi, minta tagihannya.", "/pər.ˈmi.si ˈmin.ta ta.ˈɡi.han.nja/", "劳驾，结账。/ 请买单。", "Excuse me, the bill please.",
 "permisi（劳驾）+ minta（要）+ tagihan（账单）+ -nya（定指）",
 [],
 "省略主语祈使句：permisi 开场 + minta + 名词-nya",
 "餐馆结账开场白；礼貌升级：Permisi, boleh minta tagihannya?",
 ["Permisi, boleh minta tagihannya?（更礼貌版）", "Kami mau bayar.（我们要买单）"],
 [],
 [X("普通结账","Permisi, minta tagihannya untuk dua orang.","（劳驾，两位结账。）"),
  X("赶时间场景","Permisi, minta tagihannya. Kami terburu-buru ke rapat.","（劳驾结账，我们赶着去开会。）"),
  X("拆分需求","Permisi, minta tagihannya. Bisa dua struk terpisah?","（劳驾结账。能开两张分开的小票吗？）")]))

entries.append(E(
 "Berapa totalnya?", "/bə.ˈra.pa to.ˈtal.nja/", "总共多少钱？", "What's the total?",
 "berapa（多少）+ total（总额·借词）+ -nya",
 [],
 "疑问句：berapa + 名词-nya；total 借词需接 -nya 定指",
 "结账确认句；升级版：Berapa totalnya semua?（全部一起多少？）",
 ["Berapa semuanya?（一共多少·口语）", "Berapa jumlahnya?（总额多少）"],
 [],
 [X("含费确认","Berapa totalnya? Termasuk pajak dan layanan?","（总共多少？含税费和服务费吗？）"),
  X("支付方式","Berapa totalnya kalau dibayar dengan kartu kredit?","（刷信用卡总共多少？）"),
  X("企业订餐","Berapa totalnya untuk pesanan kantor bulan ini?","（本月办公室订餐总共多少？）")]))

entries.append(E(
 "Bisa bayar dengan kartu/QRIS? Tolong buatkan faktur/nota.", "/ˈbi.sa ˈba.jar deŋ.ˈgan ˈkar.tu — to.ˈloŋ bu.ˈa.tkan fak.ˈtur ˈno.ta/", "能刷卡/QRIS吗？请开张发票/单据。", "Can I pay by card/QRIS? Please make an invoice/receipt.",
 "bisa（能）+ bayar（付）+ dengan（用）+ buatkan（为…制作·受益格）",
 [],
 "双句式：支付询问 + 票据请求；buatkan = buat + -kan 受益后缀（为别人做）",
 "商务宴请结账全套：kartu（卡）/QRIS（印尼扫码支付）/faktur（发票）/nota（单据）",
 ["Bisa split bill?（能拆单吗·英语借词版）", "Tolong buatkan kwitansinya.（请开张收据）"],
 [],
 [X("扫码支付","Bisa bayar dengan QRIS? Tolong buatkan nota.","（能刷QRIS吗？请开张单据。）"),
  X("公司抬头","Bisa bayar dengan kartu kredit? Tolong buatkan faktur atas nama perusahaan.","（能刷信用卡吗？请开公司抬头发票。）"),
  X("拆分开票","Bisa bayar dengan kartu debit? Tolong buatkan dua nota terpisah.","（能刷借记卡吗？请开两张分开的单据。）")]))

entries.append(E(
 "Bisa bayar masing-masing (pisah)? Dua kartu terpisah.", "/ˈbi.sa ˈba.jar ma.ˈsiŋ ˈma.siŋ — ˈdu.a ˈkar.tu tər.ˈpi.sah/", "能分开付吗？两张卡分开刷。", "Can we pay separately? Two cards, separate bills.",
 "masing-masing（各自）+ pisah（分开）+ terpisah（被分开）",
 [],
 "拆账句型：bayar masing-masing = AA/各付各；pisah↔terpisah 主动/被动对",
 "商务宴请常见：同事聚餐各付各；与 1120 词条 terpisah 直接联动",
 ["Bisa split bill?（英语借词版）", "Kami bayar sendiri-sendiri.（我们各付各的）"],
 [],
 [X("AA场景","Bisa bayar masing-masing? Kami mau pisah.","（能分开付吗？我们想拆账。）"),
  X("两卡各半","Dua kartu terpisah, masing-masing setengah.","（两张卡分开刷，各付一半。）"),
  X("多人拆单","Bisa bayar masing-masing? Tiga orang, tiga struk terpisah.","（能各付各的吗？三个人三张分开的小票。）")]))

# ==================== 保存 ====================

data = {"date": DATE,
        "source": "BIT V1.0 + BIO 审查（V4.55.4 1121笔记 · 挂 ukbi_madya_d Day3 提分冲刺与临场策略 + CA restaurant Day3 商务宴请）",
        "entries": entries}
os.makedirs(WS + 'agents/BIT/notes/', exist_ok=True)
with io.open(WS + 'agents/BIT/notes/2026-11-21_entries.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
words_n = len([e for e in entries])
ex_n = sum(len(e['examples']) for e in entries)
form_n = sum(len(e['forms']) for e in entries)
print('OK %d entries -> %s' % (words_n, WS + 'agents/BIT/notes/2026-11-21_entries.json'))
print('words+phrases+patterns: %d | examples: %d | form rows: %d' % (words_n, ex_n, form_n))
