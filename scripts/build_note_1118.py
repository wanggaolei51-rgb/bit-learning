#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# V4.54.3 1118笔记词条生成器：BIT V1.0 九字段 → JSON（先 dict 后 dump，禁止手写大 JSON）
# 挂接: ukbi_madya_c Day3 报名放榜与证书规划 + CA directions Day3 看地图认地标
import json, io

WS = '/root/.openclaw/workspace/'
OUT = WS + 'agents/BIT/notes/2026-11-18_entries.json'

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

# ==================== 单词 16 ====================

entries.append(E(
 "menangkap", "/məˈnaŋkap/", "抓住；捕捉；理解（含义）", "to catch; to capture; to grasp (meaning)",
 "tangkap（抓）→ meN- 主动缀",
 [F("menangkap","动","抓住；捕捉；理解"), F("ditangkap","被动动词","被抓住；被捕"), F("penangkap","名","捕捉者；捕捉器"), F("tangkapan","名","捕获物；缴获品"), F("tertangkap","被动动词","被逮个正着")],
 "meN- 主动 / di- 被动 / peN--an 施事名词 / ter- 被动完成",
 "UKBI 阅读高频：menangkap makna（理解含义）/ menangkap maksud penulis（抓住作者意图）；本义指实物抓捕",
 ["memahami maksud（理解意图）", "mengerti（领会）"],
 ["melepaskan（释放）", "salah tangkap（抓错）"],
 [X("UKBI阅读","Dengan membaca judul, kamu bisa menangkap gagasan utama teks.","（通过读标题，你能抓住文本主旨。）"),
  X("园区安全","Petugas menangkap tiga orang yang masuk tanpa izin.","（安保抓获三名未经许可闯入者。）"),
  X("日常对话","Saya tidak menangkap maksud kalimat terakhir.","（我没理解最后一句的意思。）")]))

entries.append(E(
 "mencapai", "/mənˈtʃapai̯/", "达到；达成；实现", "to reach; to achieve; to attain",
 "capai（够到；达成）→ meN- 主动缀",
 [F("mencapai","动","达到；达成"), F("dicapai","被动动词","被达到"), F("pencapaian","名","成就；业绩"), F("capaian","名","成果；指标完成量"), F("tercapai","被动动词","得以实现")],
 "meN- 主动 / di- 被动 / peN--an 与 -an 名词化 / ter- 被动完成",
 "目标语境高频：mencapai target（达标）/ mencapai kesepakatan（达成协议）；商务周报常用 capaian mingguan",
 ["merealisasikan（实现）", "mendapatkan（获得）"],
 ["gagal mencapai（未达成）", "meleset（偏离目标）"],
 [X("商务周报","Pabrik mencapai target produksi 92 persen minggu ini.","（本周工厂达成92%产量目标。）"),
  X("UKBI备考","Target nilai Madya tercapai setelah tiga bulan latihan.","（三个月练习后达到了Madya级目标分数。）"),
  X("谈判场景","Kedua pihak akhirnya mencapai kesepakatan tentang jadwal.","（双方最终就时间表达成协议。）")]))

entries.append(E(
 "bedah", "/bəˈdah/", "剖析；详解；手术", "to dissect; to analyze in detail; surgery",
 "bedah（本词，阿拉伯语来源经荷兰语）",
 [F("bedah","名","手术；剖析"), F("membedah","动","解剖；剖析；分析"), F("dibedah","被动动词","被剖析"), F("ruang bedah","名短","手术室"), F("bedah buku","名短","读书会（逐章剖析书籍）")],
 "meN- 主动；双义并行——医学手术与文本分析",
 "双义：①医学 ruang bedah 手术室、operasi bedah 外科手术 ②分析 membedah teks 剖析文本，UKBI 备考与读书会常用",
 ["menganalisis（分析·站内已收）", "menelaah（研习）"],
 ["—"],
 [X("UKBI备考","Soal meminta peserta membedah struktur teks fungsional.","（题目要求考生剖析功能文本的结构。）"),
  X("医疗语境","Dokter bedah menjadwalkan operasi besok pagi.","（外科医生把手术安排在明早。）"),
  X("读书会","Klub buku membedah novel itu bab demi bab.","（读书会逐章剖析那本小说。）")]))

entries.append(E(
 "keterangan", "/kətəˈraŋan/", "说明；注释；信息；证言", "explanation; information; note; testimony",
 "terang（明亮；清楚）+ ke-…-an 名词化",
 [F("keterangan","名","说明；备注；信息"), F("menerangkan","动","说明；解释"), F("diterangkan","被动动词","被说明"), F("memberi keterangan","动短","提供说明"), F("keterangan saksi","名短","证人证言")],
 "ke-…-an 名词化；表格栏位义为固定用法",
 "表格最后一栏「Keterangan」=备注栏；报警/新闻语境 keterangan saksi 证人证言；KTP 上也有 keterangan 栏目",
 ["penjelasan（说明）", "informasi（信息）"],
 ["—"],
 [X("表格填写","Di kolom keterangan, tuliskan alamat tempat tinggal.","（在备注栏填写居住地址。）"),
  X("新闻语境","Polisi mencatat keterangan lima saksi kejadian.","（警方记录了五名事件证人的证言。）"),
  X("商务沟通","Tanpa keterangan lebih lanjut, surat itu ditolak.","（没有进一步说明，该函件被拒收。）")]))

entries.append(E(
 "panik", "/ˈpanik/", "惊慌的；恐慌", "panic; panicked",
 "panik（本词，源自希腊语 panikos，经荷兰语借入）",
 [F("panik","形/名","惊慌；恐慌"), F("kepanikan","名","恐慌状态"), F("memanikkan","动","使恐慌"), F("jangan panik","短语","别慌")],
 "ke-…-an 名词化；meN-kan 使动；口语直接喊 Jangan panik!",
 "kepanikan massal 群体恐慌；UKBI 放榜/口语考试前自我调适用语 jangan panik, tetap tenang",
 ["kalut（慌乱）", "cemas berlebihan（过度焦虑）"],
 ["tenang（镇定）", "tetap tenang（保持镇定）"],
 [X("UKBI出分前","Jangan panik, hasil ujian keluar empat belas hari kerja lagi.","（别慌，成绩还有十四个工作日出炉。）"),
  X("应急处置","Alarm berbunyi dan sebagian pekerja mulai panik.","（警报响起，部分工人开始惊慌。）"),
  X("口语考试","Waktu terbatas, tapi jangan panik saat menjawab.","（时间有限，但回答时别慌。）")]))

entries.append(E(
 "penuh", "/pəˈnuh/", "满的；充满的", "full; filled",
 "penuh（本词）",
 [F("penuh","形","满的；充满的"), F("memenuhi","动","充满；满足"), F("dipenuhi","被动动词","被充满"), F("kepenuhan","名","满溢状态"), F("pemenuhan","名","满足；达成")],
 "meN- 主动；ke-…-an 状态名词化；pem-…-an 动作名词化",
 "报名高频 memenuhi syarat（满足条件）/ memenuhi kriteria（符合标准）；penuh sesak 挤满；dengan penuh semangat 满怀热情",
 ["terisi（被填满）", "memenuhi（满足）"],
 ["kosong（空的）", "separuh（半满的）"],
 [X("报名材料","Pastikan berkas memenuhi semua persyaratan.","（确保文件满足所有报名条件。）"),
  X("园区场景","Ruang tunggu sudah penuh dengan peserta ujian.","（等候室已坐满考生。）"),
  X("日常工作","Ia bekerja dengan penuh semangat setiap pagi.","（他每天一早都满怀热情地工作。）")]))

entries.append(E(
 "pisah", "/ˈpisah/", "分开；分离；各自的", "separate; apart",
 "pisah（本词）",
 [F("pisah","形","分开的"), F("memisahkan","动","使分开；区分"), F("dipisahkan","被动动词","被分开"), F("terpisah","形","被隔开；各自的"), F("pemisahan","名","分离；划分")],
 "meN-kan 使动 / di- 被动 / ter- 被动完成 / peN-…-an 名词化",
 "pisah≈berpisah（人分别）与 terpisah（物被隔开）分工；pisah jalur 分头走；pisah antara A dan B 区分A与B",
 ["berpisah（分别）", "terpisah（隔开）"],
 ["bergabung（合并·站内已收）", "bersama（一起）"],
 [X("UKBI阅读","Pisahkan fakta dari opini saat membaca wacana.","（阅读文章时把事实与观点分开。）"),
  X("园区指示","Kendaraan keluar dan masuk dipisahkan jalurnya.","（进出车辆的车道是分开的。）"),
  X("日程安排","Rapat pertama dan kedua pisah dua jam.","（第一场和第二场会议间隔两小时。）")]))

entries.append(E(
 "bersentuhan", "/bərˈsəntuhan/", "相互接触；涉及", "to touch each other; to come into contact",
 "sentuh（触碰）+ ber-…-an 相互体",
 [F("bersentuhan","动","互相接触"), F("menyentuh","动","触碰；感动"), F("disentuh","被动动词","被触碰"), F("sentuhan","名","触摸；润色笔触"), F("tersentuh","被动动词","被感动")],
 "ber-an 相互体；meN- 主动；ter- 被动完成",
 "安全标识 Jangan bersentuhan!（请勿触摸/接触）；抽象义 isu ini bersentuhan dengan keselamatan 此事涉及安全",
 ["berhubungan（相关联）", "berkenaan（关于）"],
 ["terpisah（互不接触）", "jauh（远离）"],
 [X("安全警示","Kabel listrik itu jangan sampai bersentuhan dengan air.","（那电缆切勿接触水。）"),
  X("商务讨论","Topik ini bersentuhan dengan kontrak utama.","（这个话题涉及主合同。）"),
  X("日常对话","Punggungnya bersentuhan dinding karena ruangan sesak.","（房间太挤，他的背贴着墙。）")]))

entries.append(E(
 "bergabung", "/bərˈgabun/", "加入；合并", "to join; to merge",
 "gabung（合并；加入）→ ber- 动词化",
 [F("bergabung","动","加入；合并"), F("gabung","动/形","合并；一起"), F("menggabungkan","动","使合并"), F("penggabungan","名","合并；整合"), F("gabungan","形/名","联合的；组合")],
 "ber- 动词化；meN-kan 使动；peN-…-an 名词化",
 "bergabung dengan tim 加入团队；UKBI 写作句型 menggabungkan kedua kalimat menjadi satu 把两句合并成一句；gabungan 联合的",
 ["ikut serta（参与）", "menyatu（合一）"],
 ["berpisah（分开）", "keluar（退出）"],
 [X("团队场景","Tiga perusahaan lokal bergabung dalam konsorsium itu.","（三家本地公司加入了那个联合体。）"),
  X("UKBI写作","Gabungkan dua kalimat ini dengan kata hubung yang tepat.","（用正确的连词把这两个句子合并。）"),
  X("会议邀请","Silakan bergabung dengan rapat melalui tautan ini.","（请通过此链接加入会议。）")]))

entries.append(E(
 "rumpang", "/ˈrumpaŋ/", "有缺口的；残缺的（teks rumpang 填空文本）", "gapped; incomplete (teks rumpang = cloze text)",
 "rumpang（本词，KBBI：豁牙的→有间隙的）",
 [F("rumpang","形","有缺口的；有间隙的"), F("teks rumpang","名短","填空式残缺文本"), F("kerumpangan","名","空缺；残缺性"), F("melengkapi teks rumpang","动短","补全填空文本")],
 "考试术语 teks rumpang 为固定搭配；kerumpangan 名词化",
 "本义「豁牙的」罕用；考试语境 teks rumpang=故意挖空的文本（UKBI/UTBK 常见题型），与站内已收 melengkapi 同主题",
 ["rongak（豁口的）", "kurang lengkap（不完整）"],
 ["lengkap（完整的·站内已收）", "utuh（完好的）"],
 [X("UKBI题型","Teks rumpang menguji kemampuan memahami konteks kalimat.","（填空文本考查理解句境的能力。）"),
  X("备考指令","Lengkapi bagian yang rumpang dengan kata bentukan yang tepat.","（用正确的构形词补全空缺处。）"),
  X("材料评审","Laporan itu rumpang karena beberapa data belum diisi.","（那份报告有缺项，因为部分数据未填。）")]))

entries.append(E(
 "eksplisit", "/əksˈplisit/", "明确的；显性的", "explicit; clearly stated",
 "eksplisit（本词，拉丁语 explicitus 经荷兰语）",
 [F("eksplisit","形","明确的；直白的"), F("secara eksplisit","副","明确地"), F("tidak eksplisit","形短","不明说的")],
 "语域正式；加 secara 变副词；否定式常用",
 "法律合同与考试常用：tidak ada ketentuan eksplisit 无明文规定；UKBI 阅读区分 eksplisit（明说）与 tersirat（暗示）",
 ["tegas（明确的·站内已收）", "jelas（清楚的）"],
 ["tersirat（含蓄暗示的）", "implisit（隐含的）"],
 [X("法律合同","Kontrak tidak memuat ketentuan eksplisit tentang penalti.","（合同没有关于罚则的明文条款。）"),
  X("UKBI阅读","Jawaban eksplisit tertulis langsung dalam teks.","（明说的答案直接写在文本里。）"),
  X("商务沟通","Ia secara eksplisit menyatakan menolak penawaran itu.","（他明确表示拒绝该报价。）")]))

entries.append(E(
 "saksama", "/sakˈsama/", "周密的；细致的；一丝不苟的", "thorough; meticulous; careful",
 "saksama（本词，词源待考，保守不拆）",
 [F("saksama","形","周密的；细致的"), F("dengan saksama","副短","仔细地"), F("menyaksamai","动","仔细查看（罕用）")],
 "正式书面语；副词用 dengan saksama",
 "UKBI 指令语 baca ulang dengan saksama 仔细重读；近 teliti/cermat（均已收）；商务审阅合同 baca kontrak dengan saksama",
 ["cermat（细心的·站内已收）", "teliti（严谨的·站内已收）"],
 ["ceroboh（粗心的·站内已收）", "sembarangan（马虎的）"],
 [X("UKBI指令","Baca ulang dengan saksama sebelum memilih jawaban.","（选择答案前请仔细重读。）"),
  X("合同审阅","Tim legal menelaah klausul itu dengan saksama.","（法务团队逐条仔细审阅该条款。）"),
  X("质量检查","Inspektor memeriksa las dengan saksama.","（检查员一丝不苟地检查焊缝。）")]))

entries.append(E(
 "menyisihkan", "/məˈnisihan/", "留出；拨出（时间/资金）", "to set aside; to allocate",
 "sisih（旁；侧）→ meN-…-kan 使动",
 [F("menyisihkan","动","留出；拨出"), F("disisihkan","被动动词","被拨出"), F("sisih","名","旁边；一侧"), F("penyisihan","名","留出；淘汰赛轮次"), F("tersisih","被动动词","被挤出局")],
 "meN-kan 使动 / di- 被动 / peN-…-an 名词化 / ter- 被动完成",
 "双域：①menyisihkan waktu 留出时间、menyisihkan dana 拨付款项 ②体育 penyisihan 淘汰赛；tersisih 指被淘汰或边缘化",
 ["mengalokasikan（划拨）", "mencadangkan（预留）"],
 ["memakai habis（用尽）", "menghabiskan（耗光）"],
 [X("备考规划","Sisihkan satu jam setiap malam untuk latihan soal.","（每晚留出一个小时刷题。）"),
  X("项目预算","Perusahaan menyisihkan dana khusus untuk pelatihan UKBI.","（公司拨出专款用于UKBI培训。）"),
  X("体育报道","Tim itu tersisih di babak penyisihan.","（那支球队在淘汰赛阶段出局。）")]))

entries.append(E(
 "kerangka", "/kəˈraŋka/", "框架；提纲；骨架", "framework; outline; skeleton",
 "rangka（骨架）+ ke-…-an 名词化",
 [F("kerangka","名","框架；提纲"), F("rangka","名","骨架；支架"), F("kerangka karangan","名短","写作提纲"), F("merangkai","动","组装；串联"), F("rangkaian","名","系列；串联")],
 "ke-…-an 名词化；merangkai 为 meN- 主动式",
 "UKBI 写作先 susun kerangka 列提纲；商务 kerangka acuan kerja（TOR 职权范围文件）为项目管理高频词",
 ["rangka（骨架）", "garis besar（大纲）"],
 ["—"],
 [X("UKBI写作","Susun kerangka dulu sebelum menulis esai.","（写短文前先列提纲。）"),
  X("项目管理","Kerangka acuan kerja disepakati sebelum kontrak ditandatangani.","（职权范围文件在合同签署前达成一致。）"),
  X("工程场景","Kerangka baja atap sedang dirangkai.","（屋顶钢骨架正在组装。）")]))

entries.append(E(
 "kendaraan", "/kənˈdaraan/", "车辆；交通工具", "vehicle",
 "kendar（骑乘；驾驭）+ -an 名词化",
 [F("kendaraan","名","车辆；交通工具"), F("mengendarai","动","驾驶"), F("pengendara","名","驾驶者；骑手"), F("berkendara","动","驾乘出行"), F("kendaraan umum","名短","公共交通工具")],
 "-an 名词化；ber- 动词化；meN- 主动 / peN- 施事",
 "jenis kendaraan 车型；kendaraan umum 公交；园区安全：pengendara wajib helm 骑行必须戴头盔；kendaraan operasional 作业车辆",
 ["alat angkutan（交通工具）", "kendaraan bermotor（机动车）"],
 ["—"],
 [X("园区安全","Semua pengendara sepeda motor wajib memakai helm.","（所有摩托车骑手必须戴头盔。）"),
  X("问路语境","Kendaraan apa yang paling cepat ke klinik?","（去诊所坐什么车最快？）"),
  X("日常对话","Kendaraan umum di kawasan itu jarang lewat malam hari.","（那个区域的公交夜间很少通行。）")]))

entries.append(E(
 "situs", "/ˈsitus/", "网站；遗址", "website; (historic) site",
 "situs（本词，拉丁语经荷兰语）",
 [F("situs","名","网站；遗址"), F("situs web","名短","网站"), F("situs resmi","名短","官方网站"), F("situs sejarah","名短","历史遗址")],
 "双义并行——网络与古迹；固定搭配 situs resmi",
 "双义：①网站 situs resmi UKBI 官网报名入口 ②遗址 situs cagar budaya 文化遗产地；浏览官网常用 buka situs resmi",
 ["laman web（网页）", "situs daring（线上站点）"],
 ["—"],
 [X("UKBI报名","Pendaftaran dibuka melalui situs resmi lembaga ujian.","（报名通过考试机构官网进行。）"),
  X("信息核实","Cek pengumuman kelulusan di situs resmi jangan di media sosial.","（在官网查录取公告，别在社交媒体查。）"),
  X("文化旅游","Situs megalitik itu menjadi daya tarik wisata.","（那处巨石遗址成了旅游亮点。）")]))

# ==================== 词组 11 ====================

entries.append(E(
 "menuntut-ketelitian", "—", "要求精确；讲究细心", "to demand precision/careful attention",
 "menuntut（要求·tuntut→meN-）+ ketelitian（精确·teliti→ke-…-an）",
 [F("menuntut","动","要求；索求"), F("ketelitian","名","精确；细心"), F("dengan teliti","副短","细心地")],
 "tuntut→meN- 主动；teliti→ke-…-an 名词化",
 "评价题目/任务常用：soal ini menuntut ketelitian 这题需要细心；与站内已收 teliti 同源",
 ["memerlukan ketelitian（需要细心）", "menuntut kecermatan（要求严谨）"],
 ["—"],
 [X("UKBI备考","Soal melengkapi teks menuntut ketelitian tinggi.","（补全文本题要求高度细心。）"),
  X("工作场景","Pemeriksaan APD menuntut ketelitian pada setiap detail.","（劳保用品检查要求每个细节都一丝不苟。）"),
  X("写作指导","Menulis pengumuman resmi menuntut ketelitian format.","（写正式公告讲究格式精确。）")]))

entries.append(E(
 "tergesa-gesa", "/tərˈgəsa gəsa/", "急急忙忙的；仓促的", "hurried; hasty",
 "gesa（驱赶；急忙）→ ter- 重叠构词",
 [F("tergesa-gesa","形","急忙的；仓促的"), F("dengan tergesa-gesa","副短","匆匆地"), F("jangan tergesa-gesa","短语","别赶；别急")],
 "ter- 前缀加重叠词根；副词用 dengan tergesa-gesa",
 "与 terburu-buru 近义常互换；警示用语 jangan tergesa-gesa 别匆忙——园区安全提示常见",
 ["terburu-buru（匆忙的·站内已收）", "tergesa（急忙）"],
 ["dengan tenang（从容地）", "perlahan-lahan（慢慢地）"],
 [X("安全提示","Jangan tergesa-gesa saat menuruni tangga darurat.","（下应急楼梯时别匆忙。）"),
  X("日常对话","Ia berbicara tergesa-gesa karena rapat sudah dimulai.","（他急匆匆地说话，因为会议已经开始了。）"),
  X("考试提醒","Baca soal pelan-pelan, jangan tergesa-gesa.","（慢慢读题，别赶。）")]))

entries.append(E(
 "terburu-buru", "/tərˈburu buru/", "匆忙的；慌忙的", "in a hurry; rushed",
 "buru（追赶）→ ter- 重叠构词",
 [F("terburu-buru","形","匆忙的"), F("dengan terburu-buru","副短","匆匆忙忙地"), F("jangan terburu-buru","短语","别慌；别急")],
 "ter- 前缀加重叠词根；站内指令「jangan terburu-buru」",
 "口语高频，语气比 tergesa-gesa 更带「慌乱」；考试指令常用——UKBI 时间分配策略：jangan terburu-buru di bagian pertama",
 ["tergesa-gesa（匆忙的）", "kalang-kabut（手忙脚乱）"],
 ["dengan tenang（镇定地）", "santai（从容的）"],
 [X("UKBI策略","Kerjakan bagian pertama tanpa terburu-buru.","（做第一部分时别慌乱。）"),
  X("日常对话","Dia datang terburu-buru dan lupa membawa kartu ujian.","（他匆匆忙忙赶来，忘了带准考证。）"),
  X("工作提醒","Keputusan besar tidak boleh dibuat terburu-buru.","（重大决定不能仓促做出。）")]))

entries.append(E(
 "teks-fungsional", "/təks funkˈsional/", "功能文本（应用文）", "functional text (short practical text)",
 "teks（文本）+ fungsional（功能的·fungsi→-al）",
 [F("teks fungsional","名短","功能文本"), F("teks fungsional pendek","名短","短篇应用文"), F("contoh teks fungsional","名短","功能文本示例")],
 "两词分写为正字法；词条键用连字符聚合",
 "UKBI 阅读文体术语：teks fungsional pendek 指公告 pengumuman/邀请 undangan/广告 iklan 等实用短文，与 ukbi_madya_c Day2 同主题",
 ["teks praktis（实用文本）", "wacana fungsional（功能语篇）"],
 ["—"],
 [X("UKBI阅读","Teks fungsional pendek biasanya memuat informasi praktis sehari-hari.","（短篇功能文本通常包含日常实用信息。）"),
  X("备考指令","Identifikasi tujuan teks fungsional sebelum menjawab.","（答题前先确定功能文本的目的。）"),
  X("课程语境","Pengumuman kelulusan adalah contoh teks fungsional.","（录取公告是功能文本的一个例子。）")]))

entries.append(E(
 "pas-foto", "/pas ˈfoto/", "证件照；免冠照", "ID photo; passport-style photo",
 "pas（荷兰语「贴合；证件」）+ foto（照片）",
 [F("pas foto","名短","证件照"), F("pas foto 3x4","名短","3x4尺寸证件照"), F("pas foto terbaru","名短","近期证件照")],
 "两词分写为正字法；借词 pas 源自荷兰语",
 "报名材料高频：syarat pas foto terbaru 需近期证件照；规格常用 2x3/3x4/4x6；背景 warna biru merah 蓝红底",
 ["foto identitas（身份照）", "foto resmi（正式照）"],
 ["—"],
 [X("UKBI报名","Lampirkan pas foto terbaru berwarna latar biru.","（贴上蓝底近期彩色证件照。）"),
  X("求职场景","Formulir lamaran meminta pas foto 3x4.","（求职表要求3x4证件照。）"),
  X("园区行政","Perpanjangan ID membutuhkan dua lembar pas foto.","（更换工牌需要两张证件照。）")]))

entries.append(E(
 "setara", "/səˈtara/", "相等的；相当的；同等的", "equal; equivalent",
 "setara（本词，由 se-「同」+ tara「衡量」构成）",
 [F("setara","形","相等的；同等的"), F("setara dengan","介短","与……相当"), F("kesetaraan","名","平等；等值")],
 "se- 等同前缀；加 dengan 接比较对象；ke-…-an 名词化",
 "教育语境 ijazah setara 同等学历；商务 nilai setara 等值；kualitas setara 品质相当",
 ["sederajat（同级的）", "sebanding（对等的）"],
 ["tidak sebanding（不对等）", "lebih rendah（更低级）"],
 [X("UKBI证书","Sertifikat UKBI setara dengan bukti kemahiran berbahasa.","（UKBI证书等同于语言能力证明。）"),
  X("商务比较","Kualitas lokal sudah setara dengan produk impor.","（本地品质已能与进口产品相当。）"),
  X("教育制度","Ijazah vokasi setara dengan ijazah SMA.","（职校文凭与高中学历同级。）")]))

entries.append(E(
 "melamar-kerja", "/məˈlamar ˈkardʒa/", "求职；应聘", "to apply for a job",
 "melamar（申请·lamar→meN-）+ kerja（工作）",
 [F("melamar kerja","动短","求职；应聘"), F("pelamar kerja","名短","求职者"), F("lamaran kerja","名短","求职申请")],
 "lamar→meN- 主动；pelamar 施事名词；lamaran 动作名词",
 "melamar kerja di perusahaan 向公司求职；求职三件套：formulir+pas foto+ijasah 表格+证件照+学历",
 ["mendaftar pekerjaan（报名职位）", "mengajukan lamaran（提交申请）"],
 ["mengundurkan diri（辞职）", "berhenti kerja（离职）"],
 [X("求职场景","Saudara melamar kerja di pabrik itu bulan lalu.","（你上个月在那家工厂应聘了。）"),
  X("招聘广告","Perusahaan membuka lowongan, silakan melamar kerja online.","（公司开放职位，请在线应聘。）"),
  X("商务对话","Prosedurnya sederhana: cukup melamar kerja lewat situs resmi.","（流程很简单：在官网应聘即可。）")]))

entries.append(E(
 "cukup-isi-formulir", "/tʃuˈkup ˈisi formuˈlir/", "只需填写表格", "just fill out the form",
 "cukup（只需）+ isi（填写）+ formulir（表格·荷兰语）",
 [F("cukup","副","只需；足够"), F("isi","动","填写"), F("formulir","名","表格"), F("mengisi formulir","动短","填表")],
 "formulir 为荷兰语借词；mengisi 为 meN- 主动式",
 "报名/办事高频回复：Cukup isi formulir online. 只需在线填表；isi 也指「内容」：isi pengumuman 公告内容",
 ["hanya perlu mengisi（只需填写）", "cukup mengisi（只需填）"],
 ["—"],
 [X("报名指引","Tidak perlu antre, cukup isi formulir di situs resmi.","（无需排队，在官网填表即可。）"),
  X("行政窗口","Untuk perpanjangan ID, cukup isi formulir ini dan tempel pas foto.","（更换工牌，填这张表贴证件照即可。）"),
  X("日常对话","Pendaftarannya mudah sekali—cukup isi formulir tiga kolom.","（注册很简单——只需填三栏表格。）")]))

entries.append(E(
 "pengambilan-keputusan", "/pəŋˈambilan kəputuˈsan/", "决策；做决定", "decision-making",
 "pengambilan（拿取·ambil→peng-…-an）+ keputusan（决定·putus→ke-…-an）",
 [F("pengambilan keputusan","名短","决策过程"), F("mengambil keputusan","动短","做决定"), F("pengambil keputusan","名短","决策者")],
 "ambil→peng-…-an 名词化；putus→ke-…-an 名词化；口语亦说 pembuatan keputusan",
 "商务管理高频：proses pengambilan keputusan 决策流程；pengambilan keputusan cepat 快速决策；词元归一自用户输入「pengambilan keputusan」",
 ["pembuatan keputusan（做决定）", "penetapan keputusan（裁定）"],
 ["penundaan keputusan（搁置决定）", "keragu-raguan（犹豫不决）"],
 [X("管理语境","Pengambilan keputusan investasi butuh analisis risiko.","（投资决策需要风险分析。）"),
  X("商务会议","Semua pihak dilibatkan dalam pengambilan keputusan.","（各方都参与了决策。）"),
  X("园区应急","Dalam keadaan darurat, pengambilan keputusan dilakukan komandan lapangan.","（紧急状态下，由现场指挥官决策。）")]))

entries.append(E(
 "ambil-bagian", "/ˈambil ˈbaɡian/", "参与；分担角色", "to take part; to play a role",
 "ambil（拿）+ bagian（部分；角色）",
 [F("ambil bagian","动短","参与"), F("ambil bagian dalam","介短","参与……"), F("bagian","名","部分；角色")],
 "固定动宾搭配；dalam 引出参与对象",
 "ambil bagian dalam proyek 参与项目；礼貌倡导：semua karyawan diminta ambil bagian 人人参与",
 ["berpartisipasi（参与）", "ikut serta（加入）"],
 ["menonton saja（袖手旁观）", "tidak terlibat（未参与）"],
 [X("团队场景","Semua anggota tim ambil bagian dalam persiapan audit.","（全员参与了审计准备。）"),
  X("培训活动","Peserta diminta ambil bagian dalam diskusi kelompok.","（学员被要求参与小组讨论。）"),
  X("商务对话","Kontraktor lokal juga ambil bagian dalam proyek itu.","（本地承包商也参与了那个项目。）")]))

entries.append(E(
 "ambil-jalur", "/ˈambil ˈdʒalur/", "走（某条）路线", "to take a route",
 "ambil（走；取）+ jalur（路线）",
 [F("ambil jalur","动短","走路线"), F("jalur kanan","名短","右线"), F("jalur alternatif","名短","备选路线"), F("jalur evakuasi","名短","疏散通道")],
 "ambil 此处为「选取路径」；jalur 为路线通称",
 "directions 话题核心搭配：ambil jalur kiri/ kanan 走左/右线；园区 jalur evakuasi 疏散通道；jalur alternatif 绕行路线",
 ["lewat rute（经由路线）", "menempuh jalur（经由路径）"],
 ["—"],
 [X("问路指引","Dari gerbang, ambil jalur kanan sampai menara air.","（从大门走右线直到水塔。）"),
  X("园区交通","Kendaraan berat diminta ambil jalur belakang.","（重型车辆请走后线。）"),
  X("应急演练","Semua pekerja mengenal jalur evakuasi gedung.","（所有员工都熟悉楼宇疏散通道。）")]))

# ==================== 句型 5（复用 1117 directions Day2，一致性保障） ====================
sents = json.load(open('/tmp/1117_sents.json', encoding='utf-8'))
entries.extend(sents)

# ---------- 校验 ----------
assert len(entries) == 32, "词条数应为32，实际 %d" % len(entries)
seen = set()
for e in entries:
    assert e["word"] not in seen, "dup: " + e["word"]
    seen.add(e["word"])
    for k in ["word","ipa","cn","en","root","forms","formsNote","note","synonyms","antonyms","examples"]:
        assert k in e, "缺字段 %s in %s" % (k, e["word"])
    assert len(e["examples"]) >= 2, "例句不足: " + e["word"]
    for ex in e["examples"]:
        assert set(ex.keys()) == {"scene","id","cn"}, "例句结构错: " + e["word"]
    # 引号规范：内容禁 ASCII 双引号
    for k in ["cn","en","root","formsNote","note"]:
        assert '"' not in e[k], "ASCII双引号: %s.%s" % (e["word"], k)

doc = {
    "date": "2026-11-18",
    "version": "V4.54.3",
    "topic": "ukbi_madya_c Day3 报名放榜与证书规划 + CA directions Day3 看地图认地标",
    "stats": {
        "words_total": 16, "words_new": 7, "words_cover": 9,
        "phrases_total": 11, "phrases_new": 10, "phrases_cover": 1,
        "sents_total": 5, "sents_new": 0, "sents_review": 5,
        "note": "词组拆分: tergesa-gesa/terburu-buru与pas-foto/setara由成对输入拆分; pengambilan keputusan/ambil bagian/ambil jalur连字符归一; Teks-fungsional大写归一teks-fungsional. setara为词组内顺带覆盖,terburu-buru词组内覆盖."
    },
    "entries": entries
}
io.open(OUT, 'w', encoding='utf-8').write(json.dumps(doc, ensure_ascii=False, indent=1))
# 回读验证
back = json.load(open(OUT, encoding='utf-8'))
print('OK entries=%d words=%d phrases=%d sents=%d' % (
    len(back['entries']),
    sum(1 for e in back['entries'] if '-' not in e['word']),
    sum(1 for e in back['entries'] if '-' in e['word'] and not e['word'].startswith(('bagaimana','jalan-ini','nanti-belok','lebih-cepat','bila-sempat'))),
    sum(1 for e in back['entries'] if e['word'].startswith(('bagaimana','jalan-ini','nanti-belok','lebih-cepat','bila-sempat')))))
