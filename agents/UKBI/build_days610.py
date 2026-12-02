# -*- coding: utf-8 -*-
"""
build_days610.py — UKBI Pack1 Day6-10 (12.01-12.05) 二刷周课程注入
策略: parse → modify → re-serialize (JSON 对象级操作, 非字符串拼接)
注入点: topicData.ukbi_pack1 / caData.ukbi_pack1 / topicCalendar / caCalendar / bitVocabDB
"""
import json, re, sys, shutil

WS = '/root/.openclaw/workspace'
HTML = f'{WS}/index.html'
BAK = f'/tmp/index-pre-day610-{__import__("time").strftime("%Y%m%d%H%M%S")}.html'
shutil.copy(HTML, BAK)
print(f"备份 -> {BAK}")

html = open(HTML, encoding='utf-8').read()

def extract_obj(h, s):
    d = 0; i = s
    while True:
        c = h[i]
        if c == '{': d += 1
        elif c == '}': d -= 1
        if d == 0: break
        i += 1
    return h[s:i+1]

def locate_const_obj(h, name):
    m = re.search(rf'const {name}\s*=\s*(\{{)', h)
    assert m, f"const {name} not found"
    raw = extract_obj(h, m.start(1))
    return m.start(1), raw, json.loads(raw)

def locate_keyed_obj(h, key, title_pat):
    m = re.search(rf'"{key}"\s*:\s*(\{{[^{{]*?"title"\s*:\s*"{title_pat})', h)
    assert m, f'keyed obj {key}/{title_pat} not found'
    raw = extract_obj(h, m.start(1))
    return m.start(1), raw, json.loads(raw)

# ============================================================
# 0. 载入官方题库(用于 quiz 抽取: 剥字母前缀 + 字母→0基索引)
# ============================================================
SRC = json.load(open(f'{WS}/agents/UKBI/ukbi_pack1.json', encoding='utf-8'))
L2I = {'A':0,'B':1,'C':2,'D':3}
def strip_opts(opts):
    return [re.sub(r'^[A-D]\.\s*', '', o) for o in opts]
def mkq(sec, no, exp=None):
    """从源 JSON 抽题: {no,q,opts(无字母),a(0基),explain}"""
    q = next(x for x in SRC[sec]['questions'] if x['no'] == no)
    e = exp if exp else q.get('exp','')
    return {"no": q['no'], "q": q['q'], "opts": strip_opts(q['opts']),
            "a": L2I[q['answer']], "explain": e}
def mk_readq(gno, exp=None):
    """阅读题全局编号(1-40, 跨篇连续) → 抽取; 源 JSON 为篇内局部编号, 需换算"""
    base = 0
    for p in SRC['reading']['passages']:
        for q in p['questions']:
            if base + q['no'] == gno:
                e = exp if exp else q.get('exp','')
                return {"no": gno, "q": q['q'], "opts": strip_opts(q['opts']),
                        "a": L2I[q['answer']], "explain": e}
        base += len(p['questions'])
    raise ValueError(f'reading q{gno} not found')

W = SRC['writing']; SPK = SRC['speaking']

# ============================================================
# 1. C5 topicData.ukbi_pack1 内容
# ============================================================
C5V = [  # dayData vocab: ["word","cn","/ipa/"]
 # Day6 对话二刷
 ["berlatar","以…为背景；取景于","/bər.ˈla.tar/"],
 ["terlebih dahulu","首先；预先","/tər.lə.ˈbɛh da.ˈhu.lu/"],
 ["ekosistem","生态系统","/ə.ko.ˈsis.təm/"],
 ["laporan","报告；汇报","/la.ˈpo.ran/"],
 ["ringkasan","摘要；概要","/riŋ.ˈka.san/"],
 ["materi","材料；课程内容","/ma.ˈtə.ri/"],
 ["kejadiannya","事件经过；发生的事","/kə.ˈdʒa.di.an.ˈja/"],
 ["fotokopi","复印件","/fo.to.ˈko.pi/"],
 ["menganalisis","分析","/məŋ.ˈa.na.li.sis/"],
 ["kesiapan","准备状态；就绪","/kə.ˈsi.a.pan/"],
 # Day7 独白二刷
 ["pemeliharaan","维护；保养","/pə.mə.li.ha.ˈra.an/"],
 ["strategis","战略性的","/stra.ˈtə.dʒis/"],
 ["cadangan","储备；存量","/tʃa.ˈdaŋ.an/"],
 ["kesucian","神圣；纯洁","/kə.su.ˈtʃi.an/"],
 ["kelestarian","永续保护","/kə.ləs.ta.ˈri.an/"],
 ["berkelimpahan","丰富拥有","/bər.kə.lim.ˈpa.han/"],
 ["turun-temurun","代代相传","/ˈtu.run tə.ˈmu.run/"],
 ["sasaran","目标；对象","/sa.ˈsa.ran/"],
 ["interaktif","互动式的","/in.tər.ˈak.tif/"],
 ["pelapukan","风化","/pə.la.ˈpu.kan/"],
 # Day8 语法二刷
 ["terletak","位于；坐落于","/tər.lə.ˈtak/"],
 ["berteduh","躲雨；遮阳休息","/bər.tə.ˈduh/"],
 ["sekaligus","同时；一并","/sə.ˈka.li.ɡus/"],
 ["penerbit","出版方；出版社","/pə.nər.ˈbit/"],
 ["pembahasan","论述内容；探讨","/pəm.ba.ˈha.san/"],
 ["infrastruktur","基础设施","/in.fras.ˈtruk.tur/"],
 ["transparan","透明","/trans.ˈpa.ran/"],
 ["jurnal","期刊；杂志","/ˈdʒur.nal/"],
 ["keputusan","决定","/kə.pu.ˈtu.san/"],
 ["kompetisi","竞赛","/kom.pə.ˈti.si/"],
 # Day9 阅读二刷
 ["genre","类型；体裁","/ˈʒan.rə/"],
 ["menantang","有挑战性的","/mə.ˈnan.taŋ/"],
 ["memukau","迷人的","/mə.ˈmu.kau/"],
 ["nutrisi","营养","/ˈnu.tri.si/"],
 ["serat","纤维","/sə.ˈrat/"],
 ["antioksidan","抗氧化剂","/an.ti.ok.ˈsi.dan/"],
 ["fotosintesis","光合作用","/fo.to.ˈsin.tə.sis/"],
 ["klorofil","叶绿素","/klo.ro.ˈfil/"],
 ["pigmen","色素","/ˈpiɡ.mən/"],
 ["konstelasi","星座","/kon.stə.ˈla.si/"],
 # Day10 写作口语二刷
 ["presipitasi","降水","/pre.si.pi.ˈta.si/"],
 ["awan","云","/ˈa.wan/"],
 ["zat kimia","化学物质","/ˈzat ki.ˈmi.a/"],
 ["musim kemarau","旱季","/ˈmu.sim kə.ˈma.rau/"],
 ["kebakaran hutan","森林火灾","/kə.ba.ˈka.ran ˈhu.tan/"],
 ["bahan bakar","燃料","/ˈba.han ˈba.kar/"],
 ["emisi","排放","/ˈe.mi.si/"],
 ["ramah lingkungan","环保的","/ˈra.mah liŋ.ˈkuŋ.an/"],
 ["konversi","转换","/kon.ˈvər.si/"],
 ["implementasi","实施","/im.plə.mən.ˈta.si/"],
]

def SC(title, icon, rows):
    return {"title": title, "icon": icon,
            "dialogue": [{"speaker": s, "text": t, "trans": c} for s, t, c in rows]}

C5SC = [
 # Day6 对话延伸
 SC("课堂纪录片追问 · Film Dokumenter","🎬",[
  ("A","Bu, film dokumenternya berlatar di mana?","老师，这部纪录片以哪里为背景？"),
  ("B","Film itu berlatar di hutan Kalimantan. Kalian harus menontonnya terlebih dahulu.","影片以加里曼丹雨林为背景。你们必须先看完。"),
  ("A","Kapan kita mulai menonton, Bu?","我们什么时候开始看？"),
  ("B","Besok lusa, setelah pelajaran biologi.","后天，生物课之后。"),
  ("A","Apakah kita harus membuat ringkasan setelah menonton?","看完后我们要写摘要吗？")]),
 SC("律所咨询续谈 · Tindak Lanjut Konsultasi","⚖️",[
  ("A","Apakah kejadiannya sudah tercatat lengkap di buku transaksi?","事情经过在交易台账里记录完整了吗？"),
  ("B","Sudah. Saya juga sudah menganalisis bukti transfernya.","记全了。转账凭证我也已经分析过了。"),
  ("A","Kapan langkah hukumnya bisa dimulai?","法律程序什么时候可以启动？"),
  ("B","Besok pagi. Saya akan memeriksa fotokopi catatan keuangannya terlebih dahulu.","明天上午。我会先核对财务记录的复印件。"),
  ("A","Terima kasih. Saya tunggu kabar besok lusa.","谢谢。我后天等您的消息。")]),
 SC("扩张会议跟进 · Rapat Ekspansi","📊",[
  ("A","Apakah tim penjualan sudah siap untuk ekspansi ke wilayah timur?","销售团队准备好向东部市场扩张了吗？"),
  ("B","Sudah. Kesiapan tim kami mencapai delapan puluh persen.","准备好了。团队的就绪度达到 80%。"),
  ("A","Bagaimana dengan budaya lokal di wilayah target?","目标地区的本地文化怎么办？"),
  ("B","Kami akan mengadakan pelatihan budaya bulan depan.","我们下个月会安排文化培训。"),
  ("A","Bagus. Kirim ringkasan rencananya ke saya besok pagi.","好。明天早上把计划摘要发给我。")]),
 # Day7 独白延伸
 SC("电台听众来电 · Telepon Pendengar","📻",[
  ("A","Selamat pagi. Saya mau bertanya tentang pemadaman air bersih.","早上好。我想咨询净水停供的事。"),
  ("B","Silakan, Bu. Ada yang bisa kami bantu?","请讲，女士。有什么可以帮您？"),
  ("A","Berapa lama pemeliharaan pipa utama akan berlangsung?","主管道维护要进行多久？"),
  ("B","Mulai tanggal lima belas sampai dua puluh Juni, Bu.","从 6 月 15 日到 20 日，女士。"),
  ("A","Baik, kami akan menyiapkan cadangan air sejak sekarang.","好的，我们会从现在起储备用水。")]),
 SC("Baduy 村采访 · Wawancara Desa Baduy","🌿",[
  ("A","Pak, mengapa masyarakat Baduy melarang kendaraan bermotor masuk desa?","大叔，为什么 Baduy 社区禁止机动车进村？"),
  ("B","Itu bagian dari kelestarian adat dan kesucian tanah kami.","那是我们保护传统和土地神圣性的一部分。"),
  ("A","Apakah hasil pertanian di sini melimpah?","这里的农产品丰富吗？"),
  ("B","Alhamdulillah, berkat pupuk alami, hasil kami berkelimpahan.","托真主的福，靠天然肥料，我们的收成很丰富。"),
  ("A","Terima kasih, Pak. Tradisi turun-temurun ini luar biasa.","谢谢您。这种世代相传的传统真了不起。")]),
 SC("博物馆咨询台 · Meja Informasi Museum","🦕",[
  ("A","Permisi, boleh memotret koleksi fosil di ruang utama?","请问，可以拍摄主展厅的化石藏品吗？"),
  ("B","Boleh, asal tidak menggunakan flash.","可以，只要不用闪光灯。"),
  ("A","Kapan pameran geologi interaktif dibuka untuk umum?","互动地质展什么时候对公众开放？"),
  ("B","Pukul sembilan pagi, sesuai pengumuman resmi di depan.","上午九点，按门口正式公告。"),
  ("A","Terima kasih. Saya akan mulai dari ruang fosil.","谢谢。我先从化石厅开始参观。")]),
 # Day8 语法应用
 SC("雨天窗边 · Hujan di Rumah","🌧️",[
  ("A","Bu, hujan deras sekali. Kita berteduh dulu di warung ini.","妈，雨好大。我们先在这个小摊躲雨吧。"),
  ("B","Ya, kita berada di sini sampai hujan reda.","好，我们在这儿等到雨停。"),
  ("A","Warung ini terletak dekat pasar, ya?","这个小摊离市场很近吧？"),
  ("B","Betul. Pemiliknya tinggal di belakang warung.","对。摊主就住在摊子后面。"),
  ("A","Kalau hujan tidak berhenti, kita pulang naik apa?","如果雨不停，我们坐什么回家？")]),
 SC("出版社交谈 · Di Kantor Penerbit","📚",[
  ("A","Apakah artikel saya akan diterbitkan bulan depan?","我的文章下个月会出版吗？"),
  ("B","Ya. Pembahasannya menarik dan data risetnya lengkap.","会的。论述很精彩，研究数据也齐全。"),
  ("A","Terima kasih. Berapa eksemplar cetak pertama?","谢谢。首印多少册？"),
  ("B","Seribu eksemplar, untuk toko buku di seluruh Jawa.","一千册，投放到全爪哇的书店。"),
  ("A","Saya harap jurnal ini diterima di kalangan akademisi.","希望这本期刊能得到学术界的认可。")]),
 SC("学校表彰 · Penghargaan di Sekolah","🏆",[
  ("A","Selamat! Kamu juara satu kompetisi sains se-kota.","恭喜你！你获得了全市科学竞赛第一名。"),
  ("B","Terima kasih, Pak. Saya berprestasi karena bimbingan guru-guru.","谢谢老师。我的成绩离不开老师们的指导。"),
  ("A","Kamu harus tetap rajin dan rendah hati.","你要继续勤奋，保持谦逊。"),
  ("B","Siap, Pak. Prestasi ini milik sekolah juga.","好的，老师。这份荣誉也属于学校。"),
  ("A","Sekolah bangga padamu. Teruslah menjadi teladan.","学校为你骄傲。继续做个好榜样。")]),
 # Day9 阅读语篇
 SC("摄影课堂 · Kelas Fotografi Malam","📷",[
  ("A","Pak, mengapa fotografi langit malam disebut genre yang menantang?","老师，为什么夜景摄影被称为有挑战性的类型？"),
  ("B","Karena fotografer harus menangkap cahaya redup dengan pengaturan yang tepat.","因为摄影师必须用精确的设置捕捉微弱光线。"),
  ("A","Apa saja persiapannya?","要做哪些准备？"),
  ("B","Pilih lokasi jauh dari polusi cahaya, gunakan bukaan lebar seperti f dua koma delapan.","选远离光污染的地方，用大光圈比如 f/2.8。"),
  ("A","Shutter speed-nya bagaimana?","快门速度呢？"),
  ("B","Cukup cepat agar bintang tidak tampak bergerak membentuk garis.","要足够快，星星才不会拖成线条。")]),
 SC("椰枣营养 · Kurma dan Kesehatan","🌴",[
  ("A","Nuri, kurma kaya nutrisi, ya?","Nuri，椰枣营养丰富吧？"),
  ("B","Ya, terutama gula alami dan serat. Karena itu memberi energi cepat saat berbuka puasa.","对，尤其富含天然糖和纤维。所以开斋时能快速补充能量。"),
  ("A","Semua orang boleh makan banyak?","人人都可多吃吗？"),
  ("B","Tidak. Penderita diabetes harus berhati-hati karena gulanya tinggi.","不行。糖尿病患者要小心，因为糖分高。"),
  ("A","Jadi sebaiknya pilih yang segar dan tidak terlalu manis?","所以最好选新鲜、不太甜的？"),
  ("B","Tepat! Itu langkah bijak untuk memaksimalkan manfaatnya.","没错！这是最大化其益处的明智做法。")]),
 SC("光谱实验 · Praktikum Spektrum Cahaya","🔬",[
  ("A","Pak, cahaya putih lewat prisma kenapa jadi pelangi?","老师，白光穿过三棱镜为什么会变成彩虹色？"),
  ("B","Karena cahaya terurai menjadi spektrum: merah, jingga, kuning, hijau, biru, nila, ungu.","因为光被分解成光谱：红橙黄绿蓝靛紫。"),
  ("A","Mengapa daun tampak hijau?","为什么叶子看起来是绿色的？"),
  ("B","Klorofil menyerap cahaya biru dan merah, tetapi memantulkan hijau ke mata kita.","叶绿素吸收蓝光和红光，把绿光反射到我们眼里。"),
  ("A","Itu sebabnya indoor farming pakai lampu LED merah-biru?","所以室内种植用红蓝 LED 灯？"),
  ("B","Tepat. Dengan demikian laju fotosintesis optimal dan tanaman lebih subur.","没错。这样光合作用速率最佳，作物更茁壮。")]),
 # Day10 写口语
 SC("人工增雨科普 · Tanya Jawab Hujan Buatan","☁️",[
  ("A","Bu, bagaimana cara kerja hujan buatan?","老师，人工降雨是怎么工作的？"),
  ("B","Zat kimia disebarkan ke awan untuk merangsang presipitasi.","把化学物质播撒到云层中，促使降水。"),
  ("A","Kapan teknologi ini paling dibutuhkan?","这项技术什么时候最需要？"),
  ("B","Saat musim kemarau panjang atau kebakaran hutan meluas.","在长期干旱或森林火灾蔓延时。"),
  ("A","Apakah ada risikonya?","有没有风险？"),
  ("B","Ada. Karena itu implementasinya harus hati-hati dan ramah lingkungan.","有。所以实施必须谨慎且环保。")]),
 SC("BBG vs BBM 辩论 · Debat Bahan Bakar","🔥",[
  ("A","Tim kami yakin BBG lebih bersih daripada BBM.","我方坚信燃气比燃油更清洁。"),
  ("B","Tetapi infrastruktur BBG belum seluas BBM.","但燃气的基础设施不如燃油普及。"),
  ("A","Konversi kendaraan juga butuh biaya besar, bukan?","车辆改装也需要大笔费用，不是吗？"),
  ("B","Benar. Namun jangka panjang, BBG lebih ramah lingkungan dan emisinya rendah.","没错。但从长远看，燃气更环保、排放更低。"),
  ("A","Baik, kedua tim telah menyampaikan argumen dengan sangat baik.","好，双方 team 都已充分陈述了论点。")]),
 SC("考前总复盘 · Review Terakhir","📝",[
  ("A","Besok ujian UKBI. Bagaimana persiapanmu?","明天考 UKBI。你准备得怎么样？"),
  ("B","Aku sudah mengulang semua kunci jawaban hari ini.","我今天已经重刷了一遍所有答案。"),
  ("A","Berapa waktu ideal per bagian?","每个部分理想用时多少？"),
  ("B","Tiga puluh menit mendengarkan, dua puluh menit tata bahasa, empat puluh lima menit membaca.","听力 30 分钟，语法 20 分钟，阅读 45 分钟。"),
  ("A","Semangat! Jangan lupa bawa kartu ujian dan datang tepat waktu.","加油！别忘了带准考证，准时到场。")]),
]

C5SP = [
 {"day":6,"title":"对话二刷精要","icon":"🎧","words":52,"time":35,
  "content":"Percakapan hari ini berfokus pada detail dan inferensi: di kelas, siswa bertanya tentang film dokumenter yang berlatar di hutan Kalimantan dan kewajiban membuat ringkasan; di kantor hukum, pengacara menganalisis bukti transfer dan janji kabar besok lusa; di rapat, manajer menanyakan kesiapan ekspansi dan pelatihan budaya lokal. Perhatikan kata berlatar, terlebih dahulu, dan ringkasan.",
  "trans":"今天的对话聚焦细节与推断：课堂上学生询问以加里曼丹雨林为背景的纪录片及写摘要的要求；律所里律师分析转账凭证并承诺后天回复；会议上经理询问扩张准备和本地文化培训。注意 berlatar（以…为背景）、terlebih dahulu（首先）、ringkasan（摘要）。"},
 {"day":7,"title":"独白二刷精要","icon":"🎧","words":55,"time":38,
  "content":"Empat teks hari ini: siaran radio tentang pemeliharaan pipa air dan cadangan warga; kehidupan masyarakat Baduy dengan kelestarian adat, kesucian tanah, dan hasil yang berkelimpahan; pengumuman ujian tentang sasaran nilai dan jurnal terbit; pameran museum dengan fosil, pelapukan, dan koleksi interaktif. Latihlah menangkap kata kunci dan mengubahnya dengan bahasa sendiri.",
  "trans":"今天四篇独白：广播播报管道维护和居民储水；Baduy 社区的生活——传统保护、土地神圣、物产丰饶；考试公告讲分数目标和期刊出版；博物馆展览有化石、风化和互动藏品。练习抓关键词并用自己的话改写。"},
 {"day":8,"title":"语法易错点速览","icon":"📝","words":50,"time":35,
  "content":"Tiga kategori kesalahan umum: pertama, verba tak transitif seperti berprestasi dan berteduh tidak boleh diberi objek langsung; kedua, bentuk pasiva seperti diterbitkan dan diperbaiki harus konsisten dengan pelaku; ketiga, kata seperti sekaligus dan transparan sering salah di posisi. Perhatikan juga bentuk baku: jurnal, bukan majalah, dalam konteks akademik.",
  "trans":"三类常见错误：一，berprestasi、berteduh 等不及物动词不可直接带宾语；二，diterbitkan、diperbaiki 等被动式须与施动者保持一致；三，sekaligus、transparan 等词位置常出错。另注意规范形式：学术语境用 jurnal 而非 majalah。"},
 {"day":9,"title":"科技说明文阅读策略","icon":"📖","words":54,"time":38,
  "content":"Teks ilmiah populer punya pola tetap: paragraf pertama memperkenalkan topik, paragraf tengah menjelaskan proses atau manfaat, paragraf terakhir memberi simpulan. Dalam teks fotografi langit malam, perhatikan uraian aperture dan shutter speed; dalam teks kurma, fokus pada nutrisi, serat, dan peringatan bagi penderita diabetes. Jawaban soal hampir selalu kata dari teks itu sendiri.",
  "trans":"科普说明文有固定套路：首段引入主题，中段讲过程或益处，末段给结论。夜景摄影文注意光圈与快门的表述；椰枣文聚焦营养、纤维和对糖尿病患者的提醒。题目答案几乎总能从原文找到原词。"},
 {"day":10,"title":"全真复盘与考前清单","icon":"✍️","words":56,"time":40,
  "content":"Sebelum ujian, pastikan tiga hal: pahami struktur karangan hujan buatan dari pendahuluan, manfaat, hingga penutup; siapkan kerangka BBG dan BBM untuk bagian lisan; dan kelola waktu per seksi dengan disiplin. Ulangi loss trap: jawaban mendengarkan paling sering salah di detail waktu dan tempat, bukan di kata kunci utama. Tetap tenang, baca petunjuk, dan periksa ejaan.",
  "trans":"考前确保三件事：吃透人工降雨作文的引言—益处—结尾结构；准备好燃气与燃油的比较口语框架；严格管理每部分时间。重看丢分陷阱：听力错在时间地点细节而非关键词。保持镇定、读题、检查拼写。"},
]

C5GR = [
 # Day6
 {"name":"将来时间表达 · besok / lusa","detail":"besok=明天，lusa=后天。对话中 「Saya tunggu kabar besok lusa」（我后天等消息）。注意印尼语没有「大后天」，用 tiga hari lagi。听力时间题高频。"},
 {"name":"序次副词 · terlebih dahulu","detail":"terlebih dahulu=首先、预先。由 lebih dahulu（更早）加 ter- 构成。例：「menontonnya terlebih dahulu」（先看它）。同义：pertama-tama。"},
 {"name":"疑问确认 · Apakah…?","detail":"Apakah + 从句构成 yes/no 疑问句，比直接用语调疑问更正式。对话：「Apakah kejadiannya sudah tercatat lengkap?」（经过都记全了吗？）。"},
 {"name":"程度百分数 · persen","detail":"印尼语百分数：delapan puluh persen（80%）。读法：数词 + persen。注意 puluh 与 persen 连读。商务会议高频。"},
 {"name":"请求指令 · Kirim…ke…","detail":"祈使句省略主语：Kirim ringkasan rencananya ke saya（把计划摘要发给我）。kirim→mengirim（主动）/ dikirim（被动）。职场高频句型。"},
 {"name":"电影用语 · berlatar di","detail":"berlatar=以…为背景，固定搭配 berlatar di + 地点。Film itu berlatar di hutan Kalimantan。名词 latar=背景（舞台/影视）。"},
 # Day7
 {"name":"时段表达 · mulai…sampai…","detail":"广播标准句式：mulai tanggal lima belas sampai dua puluh Juni（从6月15日至20日）。sampai 可换 hingga（更正式）。听力日期题必考。"},
 {"name":"公告被动式 · akan dilakukan","detail":"公告体：akan dilakukan（将进行）、direncanakan（已计划）、dimulai（开始）。施动者常省略。例：pemadaman akan dilakukan di beberapa titik。"},
 {"name":"目的状语 · untuk + 动词 / agar + 从句","detail":"untuk menyiapkan cadangan（为了储备）；agar setiap tanaman mendapat cahaya（让每株植物得到光照）。untuk+动原，agar+完整句。"},
 {"name":"建议句型 · menyarankan untuk…","detail":"Penyiar menyarankan warga untuk menyiapkan cadangan air。menyarankan + 人 + untuk + 动原。同义：menganjurkan。"},
 {"name":"空间方位 · di bagian / ruang utama","detail":"博物馆场景：ruang utama（主展厅）、di bagian depan（前部）、di sebelah kiri（左边）。方位介词 di + 名词。"},
 {"name":"排比列举 · meliputi A, B, dan C","detail":"官方文本列举：Wilayah yang terkena dampak meliputi Kecamatan Cakung, Cilincing, dan Marunda。注意最后一项前必须有 dan。"},
 # Day8
 {"name":"定语从句 · yang + 动词","detail":"toko buku yang terletak dekat pasar（位于市场旁的书店）。yang 引导定语从句，指代前面名词。语法题必考：位置不可省略。"},
 {"name":"存在动词辨析 · berteduh / berada / tinggal","detail":"berteduh=躲雨/遮阳（暂避）；berada=位于/处于（状态）；tinggal=居住/停留。三词均为不及物动词，不可带宾语。"},
 {"name":"不及物动词 · berprestasi","detail":"berprestasi dalam + 名词（在某方面表现优异），不可接宾语。名词 prestasi（成就）；动词 memperoleh prestasi。juara=冠军（名词）。"},
 {"name":"副词位置 · sekaligus","detail":"sekaligus=同时、一并。Fotografi langit malam menantang sekaligus memukau。位置：动词之后或句末。"},
 {"name":"规范借词 · mengkloning","detail":"BI 规定：mengkloning（非 mengklonakan）。类似：mengonline、men-scan。科技文本注意规范形式。"},
 {"name":"介词省略 · menunggu + 宾语","detail":"menunggu bus（等公交），不加 untuk。印尼语许多动词直接接宾语：menunggu、memerlukan、menginginkan。"},
 # Day9
 {"name":"定义句 · adalah","detail":"Fotografi langit malam adalah salah satu genre fotografi… adalah=是，定义句标志。主语与表语保持数的一致。"},
 {"name":"因果链 · sehingga / karena","detail":"Gula alami tinggi sehingga memberi energi cepat（糖高所以供能快）；karena kandungan gulanya tinggi（因为糖高）。sehingga 表结果，karena 表原因。"},
 {"name":"比较结构 · lebih…daripada / dibandingkan dengan","detail":"lebih banyak cahaya masuk（更多光进入）；tumbuh lebih subur dibandingkan dengan yang kurang cahaya。比较级：lebih + 形容词 + daripada。"},
 {"name":"被动与发现 · ditemukan / dikenal / dikaitkan","detail":"Kurma dikenal memiliki kandungan gula tinggi（椰枣以高糖闻名）；dikaitkan dengan kesehatan jantung（与心脏健康相关）。科研文本高频被动。"},
 {"name":"举例 · seperti / misalnya","detail":"bukaan yang lebar, seperti f/2.8 atau f/1.8（大光圈，如 f/2.8 或 f/1.8）；misalnya=例如，可放句首。"},
 {"name":"数量约数 · sekitar / hampir / beberapa","detail":"beberapa lokasi populer（若干热门地点）；hampir selalu（几乎总是）；sekitar 30%（约30%）。约数词不精确，选项中精确数字常为干扰项。"},
 # Day10
 {"name":"范文结构 · pendahuluan–manfaat–penutup","detail":"写作三段式：第一段 pendahuluan（引言：定义+原理）；第二段 manfaat（益处：列举）；第三段 penutup（结尾：simpulan 结论 + harapan 期望）。每段 3–4 句。"},
 {"name":"列举序词 · pertama, kedua, ketiga","detail":"Paragraf manfaat 的列举骨架：Pertama, … Kedua, … Ketiga, …（第一/第二/第三）。也可用 selain itu（此外）、di samping itu（除此之外）连接。"},
 {"name":"结论信号 · jadi / dengan demikian","detail":"收尾句：Dengan demikian, hujan buatan menjadi solusi penting…（因此，人工降雨成为重要方案…）。jadi 较口语，dengan demikian 较正式。"},
 {"name":"期望表达 · semoga / diharapkan","detail":"Semoga teknologi ini bermanfaat bagi masyarakat（愿此技术造福民众）；Diharapkan pemerintah meningkatkan implementasinya（望政府加强实施）。正式写作常用被动期望式。"},
 {"name":"科技被动 · dikembangkan / diterapkan","detail":"Teknologi hujan buatan dikembangkan untuk mengatasi kekeringan（被开发）；diterapkan secara hati-hati（被谨慎实施）。科技文被动高频，施动者省略。"},
 {"name":"比较框架 · dari segi…","detail":"口语比较框架：dari segi lingkungan（从环境角度）、dari segi biaya（从成本角度）。BBG vs BBM 比较：Dari segi emisi, BBG lebih bersih; dari segi infrastruktur, BBM lebih unggul。"},
]

# examQuiz 6-10 (官方原题抽取)
C5Q = {
 "6": {"title":"Day 6 · 听力对话二刷测验","questions":[
    mkq('listening',4), mkq('listening',7), mkq('listening',9), mkq('listening',10),
    mkq('listening',12), mkq('listening',14), mkq('listening',17), mkq('listening',19)]},
 "7": {"title":"Day 7 · 听力独白二刷测验","questions":[
    mkq('listening',22), mkq('listening',25), mkq('listening',27), mkq('listening',29),
    mkq('listening',31), mkq('listening',34), mkq('listening',35), mkq('listening',37),
    mkq('listening',38)]},
 "8": {"title":"Day 8 · 语法二刷测验","questions":[
    mkq('grammar',1,"Kunci resmi: C（mengapa–karena）。Namun terdapat anomali: pilihan C memakai mengapa, bukan sebabnya; jawaban D secara makna lebih tepat. [? 原书此题存疑，按官方答案录入]"),
    mkq('grammar',21), mkq('grammar',5,"Kunci resmi: C。Perhatikan: D (memerlukan objek) secara tata bahasa juga benar; ikuti kunci resmi. [? 原书答案存疑待核]"),
    mkq('grammar',6), mkq('grammar',7,"Kunci resmi: B (berteduh) sesuai konteks hujan di rumah. [? verifikasi dengan 原书]"),
    mkq('grammar',11), mkq('grammar',13), mkq('grammar',15), mkq('grammar',16),
    mkq('grammar',17,"Kunci resmi: A (berprestasi dalam) — verba ber- tak transitif, wajib ber- + dalam + nomina. [? verifikasi]")]},
 "9": {"title":"Day 9 · 阅读二刷测验(摄影+椰枣)","passage":
    SRC['reading']['passages'][2]['text'] + "\n\n———\n\n" + SRC['reading']['passages'][3]['text'],
    "questions":[
    mk_readq(17), mk_readq(18), mk_readq(20), mk_readq(21), mk_readq(22),
    mk_readq(23), mk_readq(24), mk_readq(29), mk_readq(26), mk_readq(27)]},
 "10": {"title":"Day 10 · 全真复盘测验","passage":
    W['modelAnswer']['paragraphs'][0] + "\n\n" + W['modelAnswer']['paragraphs'][1] + "\n\n" + W['modelAnswer']['paragraphs'][2] + "\n\n——— 口语框架 · Kerangka Bicara ———\n" + "\n".join(SPK['modelAnswer']['outline']),
    "questions":[
    mk_readq(33), mk_readq(34), mk_readq(35), mk_readq(36), mk_readq(37), mk_readq(38),
    mkq('grammar',22), mkq('grammar',23)]},
}

# dayData 6-10
C5DD = {}
for d in range(6, 11):
    i = d - 6
    C5DD[str(d)] = {
        "grammar": {"title": f"Day {d} · 本课语法考点 / Tata Bahasa", "rules": C5GR[i*6:(i+1)*6]},
        "vocab": C5V[i*10:(i+1)*10],
        "scenes": C5SC[i*3:(i+1)*3],
        "speeches": [C5SP[i]],
    }

# ============================================================
# 2. 注入 C5 topicData.ukbi_pack1
# ============================================================
pos, raw, t = locate_keyed_obj(html, 'ukbi_pack1', 'UKBI真题')
t['days'] = 10
t['vocab'] += C5V
t['scenes'] += C5SC
t['speeches'] += C5SP
t['grammar']['rules'] += C5GR
for k, v in C5Q.items(): t['examQuiz'][k] = v
for k, v in C5DD.items(): t['dayData'][k] = v
new_raw = json.dumps(t, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
html = html[:pos] + new_raw + html[pos+len(raw):]
print(f"C5 topicData injected: vocab={len(t['vocab'])} scenes={len(t['scenes'])} speeches={len(t['speeches'])} rules={len(t['grammar']['rules'])} examQuiz={sorted(t['examQuiz'].keys())} dayData={sorted(t['dayData'].keys())} days={t['days']}")

# ============================================================
# 3. caData.ukbi_pack1 day6-10
# ============================================================
def cav(w, ipa, cn, lv, note): return {"w":w,"ipa":ipa,"cn":cn,"level":lv,"note":note}
def cap(id_, cn, usage, note, lv="basic"): return {"id":id_,"cn":cn,"usage":usage,"note":note,"level":lv}
def cax(lv, scene, id_, cn, note): return {"level":lv,"scene":scene,"id":id_,"cn":cn,"note":note}
def caf(no, affix, ty, func, rule, derivs, examples, link=None):
    def _norm(seq):
        out = []
        for e in seq:
            if isinstance(e,(list,tuple)) and len(e)==2 and isinstance(e[0],str):
                out.append({"id":e[0],"cn":e[1]})
            elif isinstance(e,(list,tuple)):
                for x in e:
                    if isinstance(x,(list,tuple)) and len(x)==2 and isinstance(x[0],str):
                        out.append({"id":x[0],"cn":x[1]})
        return out
    return {"no":no,"affix":affix,"type":ty,"func":func,"rule":rule,
            "derivs":[{"root":r,"der":d,"zh":z} for r,d,z in derivs],
            "examples":_norm(examples),
            "link": link or affix}
def ca_q(items):
    return [{"no":x["no"],"q":x["q"],"opts":x["opts"],"a":x["a"],"exp":x["explain"]} for x in items]
def cpat(lv, cat, formula, cn, structure, grammar, scene, ex):
    return {"level":lv,"cat":cat,"formula":formula,"cn":cn,"structure":structure,
            "grammar":grammar,"scene":scene,"ex":ex,
            "slots": re.findall(r'\[([^\]]+)\]', formula),
            "reuse": "替换括号内要素即可迁移到同类场景"}

CA_DAYS = {
"day6": {"date":"12-01","theme":"听力对话二刷·场景还原与推断",
 "vocab":[
  cav("berlatar","/bər.ˈla.tar/","以…为背景；取景于","进阶","Percakapan 2 原词 film berlatar di hutan Kalimantan；ber- + latar"),
  cav("terlebih dahulu","/tər.lə.ˈbɛh da.ˈhu.lu/","首先；预先","进阶","对话高频过渡语；terlebih + dahulu，听后判断步骤顺序"),
  cav("ringkasan","/riŋ.ˈka.san/","摘要；概要","进阶","-ringkasan 由 ringkas(简要)+-an；课堂作业要求 membuat ringkasan"),
  cav("menganalisis","/məŋ.ˈa.na.li.sis/","分析","进阶","meN- + analisis；律所场景律师动作 menganalisis bukti transfer"),
  cav("kejadiannya","/kə.ˈdʒa.di.an.ˈja/","事件经过","进阶","kejadian(事件)+-nya 特指；klien 陈述案情首词"),
  cav("fotokopi","/fo.to.ˈko.pi/","复印件","基础","fo-to-ko-pi 外来语；catatan keuangan 的 fotokopi 是证据链一环"),
  cav("kesiapan","/kə.ˈsi.a.pan/","准备状态","进阶","siap(准备)+ke-an；rapat ekspansi 答句 kesiapan tim kami…")],
 "phrases":[
  cap("berlatar di + 地点","以…为背景","影片/故事描述","Percakapan 2: film dokumenternya berlatar di hutan Kalimantan"),
  cap("terlebih dahulu","首先；预先","步骤排序","Penjual/konsultan 常用：periksa terlebih dahulu"),
  cap("besok lusa","后天","时间承诺","Pengacara: saya tunggu kabar besok lusa"),
  cap("langkah hukum","法律步骤","法务流程","dari menganalisis bukti ke langkah hukum"),
  cap("wilayah target","目标区域","商务会议","ekspansi ke wilayah target dengan pelatihan budaya")],
 "patterns":[
  cpat("basic","疑问确认","Apakah + 主语 + 已经动词?","…了吗？","Apakah + S + sudah + V","Apakah 引导是非问句，比语调疑问正式","律所/课堂确认信息",["Apakah kejadiannya sudah tercatat lengkap?（事情经过都记全了吗？）","Apakah tim sudah siap untuk presentasi?（团队准备好演示了吗？）"]),
  cpat("intermediate","将来承诺","Saya akan + 动词 + 时间状语","我将（在某时）做…","S + akan + V + (besok/pagi ini)","akan=将；时间状语可后置","答复客户/安排工作",["Saya akan memeriksa fotokopinya besok pagi.（我明早核对复印件。）","Saya akan menghubungi Anda lusa.（我后天联系您。）"]),
  cpat("intermediate","请求指令","Kirim + 名词 + ke + 人","把…发给某人","Kirim + N + ke + S","祈使句省主语；kirim 为 kirim 动原","会议布置任务",["Kirim ringkasan rencananya ke saya besok pagi.（明早把计划摘要发给我。）","Kirim laporannya ke kantor pusat.（把报告发到总部。）"]),
  cpat("advanced","言外之意推断","Dengan + 名词 + 主语 +  bisa 推断","从…语气可推断…","Dengan + nada/kalimat + itu, + S + impV","推断题句式：dengan 引导依据","听力推断题作答",["Dengan jawabannya itu, penjual minta Putri menunggu.（从回答看，卖家让 Putri 等餐送到。）","Dengan nada bicaranya, dia tidak setuju.（从语气听，他不同意。）"]),
  cpat("advanced","就绪度表达","Kesiapan + 主语 + mencapai + 百分数","…的就绪度达到…","Kesiapan + S + mencapai + X persen","mencapai=达到；商务汇报高频","汇报项目状态",["Kesiapan tim kami mencapai delapan puluh persen.（我们团队就绪度达 80%。）","Kesiapan acara ini sudah mencapai sembilan puluh persen.（活动就绪度已达 90%。）"])],
 "expressions":[
  cax("basic","追问细节","Berlatar di mana filmnya?","影片背景在哪？","berlatar 的疑问式"),
  cax("basic","询问步骤","Apa yang harus kami lakukan terlebih dahulu?","我们必须先做什么？","terlebih dahulu 放句尾"),
  cax("intermediate","确认时间","Kapan langkah hukumnya bisa dimulai?","法律程序何时能启动？","kapan 问时间+bisa 表可能"),
  cax("intermediate","请求通知","Saya tunggu kabarnya besok lusa.","我后天等您的消息。","tunggu 口语省略 akan"),
  cax("advanced","汇报进展","Kesiapan kami mencapai delapan puluh persen.","我们就绪度达 80%。","数据汇报句")],
 "affixes":[
  caf(21,"per-an / peN-an","环绕词缀","构成抽象名词：过程/结果","per-+词根+-an / peN-+词根+-an",[("beda","perbedaan","不同→差异"),("ubah","perubahan","变→变化"),("temu","pertemuan","见→会议")],[("Perubahan jadwal itu penting bagi kami.","那次日程变化对我们很重要。"),("Pertemuan besok lusa dibatalkan.","后天的会议取消了。")]),
  caf(22,"ber-an","环绕词缀","表动作反复/相互","ber-+词根+-an",[("muncul","bermunculan","出现→不断涌现"),("jalan","berjalan-jalan","走→散步"),("sebelah","bersebelahan","旁边→相邻")],[("Kendaraan bermotor bermunculan di desa itu.","机动车在那个村子不断出现。"),("Warung ini bersebelahan dengan pasar.","这个小摊与市场相邻。")]),
  caf(23,"ber-kan","环绕词缀","以…为基础/主题/成员","ber-+词根+-kan",[("dasar","berdasarkan","基础→基于"),("tema","bertemakan","主题→以…为主题"),("anggota","beranggotakan","成员→拥有…成员")],[("Berdasarkan transaksi itu, kasus bisa dibuktikan.","基于那笔交易，案件可以证实。"),("Film itu bertemakan kehidupan satwa.","那部影片以野生动物生活为主题。")]),
  caf(24,"berke-an","环绕词缀","状态（书面语，低频）","ber-+ke-+词根+-an",[("adil","berkeadilan","公正→秉持公正"),("tulus","berketulusan","真诚→以真诚状态")],[("Mereka hidup berkeadilan di desa itu.","他们在那个村子公正地生活。"),("Kami berketulusan membantu korban.","我们真诚地帮助受灾者。")]),
  caf(25,"-er-/-el-/-em-","中缀","插入词根构成新词","插于词根第一音节后",[("gigi","gerigi","牙→锯齿"),("tunjuk","telunjuk","指→食指"),("getar","gemétar","颤→颤抖")],[("Gerigi pisau itu tajam sekali.","那刀刃的锯齿非常锋利。"),("Jari telunjuknya menunjuk bukti transfer.","他的食指指着转账凭证。")]),
  caf(26,"-wan/-wati","外来后缀","职业/身份（-wati 阴性）","直接加于词基后",[("karya","karyawan/karyawati","工作→职员/女职员"),("ilmu","ilmuwan","知识→科学家"),("wisata","wisatawan","旅游→游客")],[("Wisatawan datang ke museum sejak pagi.","游客从早上就来博物馆了。"),("Ilmuwan itu meneliti fosil di ruang utama.","那位科学家在主展厅研究化石。")]),
  caf(27,"-man","外来后缀","具某品质/职业的人","直接加于词基后",[("seni","seniman","艺术→艺术家"),("budi","budiman","理智→智者")],[("Seniman itu memotret langit malam di Bromo.","那位艺术家在 Bromo 拍摄夜空。"),("Dia budiman dalam mengelola dana.","他理智地管理资金。")]),
  caf(28,"-is/-isme/-isasi/-logi","外来后缀","…者/主义/化/学","直接加于词基后",[("sosial","sosialis","社会→社会主义者"),("modern","modernisasi","现代→现代化"),("teknologi","teknologi","技术→科技")],[("Modernisasi pertanian memakai lampu LED.","农业现代化使用 LED 灯。"),("Sosialis memperjuangkan keadilan.","社会主义者争取公正。")]),
  caf(29,"ku-/kau-","前缀","口语被动（我/你作施动者）","ku-/kau-+词根（与主语连写）",[("baca","kubaca/kaubaca","读→我读/你读"),("ambil","kuambil/kauambil","拿→我拿/你拿")],[("Bukti itu sudah kuperiksa tadi malam.","那证据我昨晚已核查。"),("Fotokopinya kauserahkan besok.","复印件你明天交来。")]),
  caf(30,"-in","后缀","口语代替 -kan/-i（命令句）","加于词根后",[("beli","beliin","买→买给"),("buka","bukain","打开→打开"),("kasih","kasihin","给→给")],[("Beliin saya kurma segar, ya.","给我买点新鲜椰枣啊。"),("Kasihin fotokopinya ke pengacara.","把复印件给律师。")])],
 "quiz": ca_q([mkq('listening',n) for n in [1,2,3,5,6,8,11,13,15,16]])},
"day7": {"date":"12-02","theme":"听力独白二刷·要点速记与同义改写",
 "vocab":[
  cav("pemeliharaan","/pə.mə.li.ha.ˈra.an/","维护；保养","进阶","peN-+elihara+-an；Teks1 pipa 维护公告核心词"),
  cav("cadangan","/tʃa.ˈdaŋ.an/","储备","基础","siapkan cadangan air 储水；防灾高频"),
  cav("kesucian","/kə.su.ˈtʃi.an/","神圣","进阶","ke-an 抽象名词；Baduy 语境 kesucian tanah"),
  cav("kelestarian","/kə.ləs.ta.ˈri.an/","永续保护","进阶","lestari(永续)+ke-an；环保+文化双主题"),
  cav("berkelimpahan","/bər.kə.lim.ˈpa.han/","丰富拥有","进阶","kelimpahan(丰富)+ber-；hasil berkelimpahan"),
  cav("turun-temurun","/ˈtu.run tə.ˈmu.run/","代代相传","进阶","重叠词；adat turun-temurun 世代传统"),
  cav("sasaran","/sa.ˈsa.ran/","目标","进阶","ujian sasaran nilai；也指射击/政策目标")],
 "phrases":[
  cap("pemadaman pipa utama","主管道停水","公共公告","Teks1 核心事件"),
  cap("tangki cadangan","储水罐","应急准备","warga 应备 tangki cadangan"),
  cap("melarang kendaraan bermotor","禁止机动车","社区规则","Baduy 村落铁律"),
  cap("hasil yang berkelimpahan","丰饶收成","农业描述","berkat pupuk alami"),
  cap("jurnal terbit","出版期刊","学术通知","Teks3 jurnal terbit semester ini")],
 "patterns":[
  cpat("basic","公告开头","Selamat pagi + pendengar/warga.","听众朋友们早上好。","问候 + 称呼","广播/公告标准开场","电台播报",["Selamat pagi pendengar. Kembali lagi dalam Kabar Pagi Nusantara.（早上好听众朋友，欢迎回到 Nusantara 早报。）","Selamat pagi warga. Hari ini ada pengumuman penting.（早上好居民们，今天有重要通知。）"]),
  cpat("intermediate","时段公告","Mulai + tanggal + sampai + tanggal","从某日持续到某日","Mulai + tgl + sampai/hingga + tgl","公告标准时段句式","停水/施工公告",["Mulai tanggal lima belas sampai dua puluh Juni.（从6月15日到20日。）","Mulai Senin sampai Rabu, pasar tutup lebih awal.（周一到周三，市场提前关门。）"]),
  cpat("intermediate","原因列举","Ini karena + 名词短语","这是因为…","Ini karena + NP","karena 引导名词性原因（非从句）","解释传统/规则",["Ini karena kepercayaan masyarakat Baduy terhadap kesucian tanah.（这是因为 Baduy 民众对土地神圣的信仰。）","Ini karena pemeliharaan rutin pipa utama.（这是因为主管道例行维护。）"]),
  cpat("advanced","同义改写","Yang dimaksud + 词 + adalah + 释义","所谓…指的是…","Yang dimaksud + X + adalah + Y","定义/释义句式，听力同义改写信号","笔记与速记",["Yang dimaksud pemadaman adalah penghentian sementara pasokan air.（所谓停水指供水中断。）","Yang dimaksud kelestarian adalah usaha menjaga agar tetap lestari.（所谓永续是努力保持不衰。）"]),
  cpat("advanced","要点速记","Kata kunci: A, B, C.","关键词：A、B、C。","Kata kunci + 列举","笔记法：抓名词不抓全句","听力笔记训练",["Kata kunci: pemeliharaan, lima belas Juni, Cakung.（关键词：维护、6月15日、Cakung。）","Kata kunci: larangan motor, pupuk alami, turun-temurun.（关键词：禁机动车、天然肥、世代相传。）"])],
 "expressions":[
  cax("basic","开场问候","Selamat pagi pendengar.","早上好，听众朋友。","电台开场固定语"),
  cax("basic","信息引入","Kembali lagi dalam + 节目名.","欢迎回到某节目。","广播串场"),
  cax("intermediate","原因说明","Ini karena kepercayaan kami.","这是因为我们的信仰。","Baduy 解释禁车"),
  cax("intermediate","建议准备","Sebaiknya warga menyiapkan cadangan air.","居民最好储备用水。","sebaiknya+动词原形"),
  cax("advanced","定义释义","Yang dimaksud larangan itu adalah aturan adat.","那个禁令指的是传统规定。","听力同义改写")],
 "affixes":[
  caf(1,"ber-","前缀","拥有/进行/处于某状态","直接加词根；r 音前用 be-",[("temu","bertemu","见面"),("kerja","bekerja","工作"),("latar","berlatar","背景→以…为背景")],[("Mereka bertemu di kantin kampus.","他们在校园食堂见面。"),("Film itu berlatar di hutan Kalimantan.","那部影片以加里曼丹雨林为背景。")]),
  caf(2,"be-","前缀","ber- 的 r 音前变体","同 ber-",[("renang","berenang","游泳"),("kerja","bekerja","工作")],[("Warga bekerja di ladang sejak pagi.","村民一早就在田里劳作。"),("Dia berenang di sungai dekat desa.","他在村边的河里游泳。")]),
  caf(3,"meN-","前缀","构成主动及物动词","mem-/men-/meny-/meng-/menge-/me-",[("baca","membaca","读"),("tulis","menulis","写"),("sewa","menyewa","租")],[("Pengacara membaca bukti transfer itu.","律师读了转账凭证。"),("Petugas menyewa ruang pameran.","工作人员租了展厅。")]),
  caf(4,"di-","前缀","构成被动语态","直接加词根；施动者前加 oleh（可省）",[("baca","dibaca","被读"),("tulis","ditulis","被写"),("antar","diantar","被送")],[("Pesanan akan diantar ke meja.","餐点会被送到桌前。"),("Laporan itu ditulis kemarin.","那份报告是昨天写的。")]),
  caf(5,"ter-","前缀","无意/最/完成态","无变形",[("makan","termakan","误食"),("kaya","terkaya","最富有"),("tulis","tertulis","已写上")],[("Nomor pesanan tertulis di struk.","订单号写在收据上。"),("Dia termakan bujuk rayu penjual.","他误信了卖家的甜言蜜语。")]),
  caf(6,"peN-/pe-","前缀","施动者/工具/职业","变形同 meN-",[("beli","pembeli","买家"),("jual","penjual","卖家"),("pukul","pemukul","击打工具")],[("Pembeli menunggu pesanannya.","买家等他的餐点。"),("Penjual menjawab dengan sopan.","卖家礼貌地回答。")]),
  caf(7,"per-","前缀","使…、使成为","加于形容词/名词前",[("besar","perbesar","扩大"),("jelas","perjelas","澄清"),("budak","perbudak","奴役")],[("Mereka memperbesar kantor cabang.","他们扩大了分公司。"),("Tolong perjelas langkah hukumnya.","请澄清法律步骤。")]),
  caf(8,"memper-/diper-","前缀","加强使役（主动/被动）","memper-/diper-+词根",[("kenal","memperkenalkan/diperkenalkan","介绍/被介绍"),("besar","memperbesar/diperbesar","扩大/被扩大")],[("Saya memperkenalkan tim kami.","我介绍我们的团队。"),("Rencana itu diperbesar skalanya.","那个计划被扩大了规模。")]),
  caf(9,"se-","前缀","一/整/相同","无变形",[("ratus","seratus","一百"),("hari","sehari","一整天"),("besar","sebesar","一样大")],[("Seribu eksemplar dicetak pertama kali.","首印一千册。"),("Kami bekerja sehari penuh.","我们工作了一整天。")]),
  caf(10,"ke-","前缀","序数词 第…","ke-+数词",[("dua","kedua","第二"),("tiga","ketiga","第三"),("empat","keempat","第四")],[("Percakapan kedua lebih sulit.","第二段对话更难。"),("Teks keempat tentang museum.","第四篇短文关于博物馆。")])],
 "quiz": ca_q([mkq('listening',n) for n in [21,23,24,26,28,30,32,33,36,40]])},
"day8": {"date":"12-03","theme":"语法二刷·找错与辨析攻坚",
 "vocab":[
  cav("terletak","/tər.lə.ˈtak/","位于","基础","meletakkan→terletak；语法题 Q11 选项词"),
  cav("berteduh","/bər.tə.ˈduh/","躲雨","基础","ber-+teduh(阴凉)；语法题 Q7 正确答案"),
  cav("berprestasi","/bər.prəs.ˈta.si/","表现优异","进阶","prestasi(成就)+ber-；语法题 Q21-22 核心词"),
  cav("sekaligus","/sə.ˈka.li.ɡus/","同时","进阶","副词；fotografi menantang sekaligus memukau"),
  cav("penerbit","/pə.nər.ˈbit/","出版方","进阶","peN-+terbit；语法题 Q23 语境词"),
  cav("pembahasan","/pəm.ba.ˈha.san/","论述内容","进阶","peN-+bahas+-an；语法题 Q24 核心词"),
  cav("transparan","/trans.ˈpa.ran/","透明","进阶","外来语 transparan；语法题 Q15 正确答案")],
 "phrases":[
  cap("berprestasi dalam","在…方面表现优异","学习/表彰","berprestasi dalam kompetisi"),
  cap("terletak di","坐落于","位置描述","toko buku yang terletak di…"),
  cap("berteduh di bawah pohon","在树下躲雨","天气应对","hujan deras→berteduh"),
  cap("diterbitkan oleh","由…出版","出版语境","jurnal diterbitkan oleh penerbit"),
  cap("disebabkan oleh","由…导致","因果表达","akibat→disebabkan oleh")],
 "patterns":[
  cpat("basic","定语从句","名词 + yang + 动词短语","…的（名词）","S + yang + VP","yang 引导定语从句，不可省略","语法题核心考点",["toko buku yang terletak dekat pasar（位于市场旁的书店）","siswa yang berprestasi dalam kompetisi（竞赛中表现出色的学生）"]),
  cpat("intermediate","找错定位","Kesalahan terletak pada kata…","错误在…一词","Kesalahan + terletak pada + kata","terletak 也表「位于」抽象位置","答题语言",["Kesalahan terletak pada kata mengapa.（错误在 mengapa 一词。）","Kesalahan terletak pada struktur kalimat.（错误在句子结构。）"]),
  cpat("intermediate","因果改写","A disebabkan oleh B / A mengakibatkan B","A 由 B 导致 / A 导致 B","disebabkan oleh / mengakibatkan","akibat 的动词化表达","语法正式语体",["Kerugian disebabkan oleh penggelapan dana.（损失由挪用资金导致。）","Hujan deras mengakibatkan banjir.（暴雨导致洪水。）"]),
  cpat("advanced","被动一致","主语 + di-动词 + oleh + 施动者","…被…","S + di-V + (oleh + agent)","被动式必须与主语数一致","语法找错题",["Artikel itu diterbitkan oleh penerbit terkemuka.（文章由知名出版社出版。）","Jurnal itu diterbitkan setiap semester.（期刊每学期出版。）"]),
  cpat("advanced","不及物禁令","ber-动词 + dalam + 名词（不带宾语）","在某方面…（不带宾语）","ber-V + dalam + N","ber- 动词为不及物，不可直接接宾语","语法必考陷阱",["Siswa itu berprestasi dalam kompetisi sains.（那学生在科学竞赛中表现优异。）","Dia berbakti dalam masyarakat.（他效力于社会。）"])],
 "expressions":[
  cax("basic","位置说明","Toko bukunya terletak dekat pasar.","那家书店位于市场旁。","terletak di/dekat"),
  cax("basic","躲雨请求","Ayo berteduh di warung ini.","来这个小摊躲雨吧。","ayo+动词原形"),
  cax("intermediate","表彰祝贺","Selamat berprestasi!","恭喜取得佳绩！","berprestasi 祝贺语"),
  cax("intermediate","正式因果","Kerugian itu disebabkan oleh kelalaian.","损失源于疏忽。","disebabkan oleh"),
  cax("advanced","答题用语","Kesalahan terletak pada pemilihan kata.","错误在于选词。","语法答题模板")],
 "affixes":[
  caf(11,"-an","后缀","名词化：结果/事物/场所","动词/形容词根 + -an",[("makan","makanan","食物"),("tulis","tulisan","文章"),("kandung","kandungan","含量")],[("Kandungan gula kurma cukup tinggi.","椰枣含糖量相当高。"),("Tulisan itu diterbitkan bulan depan.","那篇文章下月出版。")]),
  caf(12,"-kan","后缀","命令句使役/方向","命令句中接动词根后",[("buka","bukakan","打开"),("beli","belikan","买给"),("kirim","kirimkan","寄给")],[("Kirimkan laporannya ke kantor pusat.","把报告发到总部。"),("Bukakan pintu untuk tamu itu.","给那位客人开门。")]),
  caf(13,"-i","后缀","命令句方向/反复","命令句中使用",[("nama","namai","命名"),("hadir","menghadiri","出席→menghadiri")],[("Namai berkas itu dengan jelas.","给那个文件清楚命名。"),("Hadirilah rapat besok pagi.","请出席明早会议。")]),
  caf(14,"-nya","后缀","第三人称所有格/特指","附于名词/动词/形容词后",[("rumah","rumahnya","他的房子"),("motor","motornya","他的摩托车"),("pilih","pilihannya","他的选择")],[("Rumahnya terletak di pinggir desa.","他的房子位于村边。"),("Pilihannya transparan dan adil.","他的选择透明公正。")]),
  caf(15,"-ku","后缀","第一人称所有格","附于词后",[("mobil","mobilku","我的车"),("anak","anakku","我的孩子"),("laporan","laporanku","我的报告")],[("Laporanku sudah dikirim ke penerbit.","我的报告已寄给出版社。"),("Mobilku terteduh di bawah pohon.","我的车停在树荫下。")]),
  caf(16,"-mu","后缀","第二人称所有格","附于词后",[("sepeda","sepedamu","你的自行车"),("artikel","artikelmu","你的文章"),("kejadian","kejadianmu","你经历的事")],[["Artikelmu layak diterbitkan.","你的文章值得出版。"],["Kejadianmu serupa dengan kasus kami.","你的遭遇与我们案件类似。"]]),
  caf(17,"-lah/-kah/-pun/-tah","语助词","语气/疑问/强调","附于句首词或谓语后",[("sudah","sudahkah","已经→已经了吗"),("dia","dialah","正是他"),("buka","bukalah","请打开")],[("Sudahkah Anda menyiapkan cadangan air?","您备好储水了吗？"),("Bukalah halaman pertama jurnal itu.","请翻开那本期刊第一页。")]),
  caf(18,"meN-kan","环绕词缀","使役/处置/为动","meN-变形 + -kan",[("senang","menyenangkan","使开心"),("bersih","membersihkan","打扫"),("baca","membacakan","读给…听")],[["Teknologi itu menyenangkan petani.","那技术让农民开心。"],["Dia membacakan pengumuman dengan lantang.","他朗声宣读公告。"]]),
  caf(19,"meN-i","环绕词缀","反复/持续/代替介词","meN-变形 + -i",[("nama","menamai","命名"),("hadir","menghadiri","参加"),("warna","mewarnai","着色")],[("Mahasiswa menghadiri pameran museum.","大学生参观博物馆展览。"),("Lampu LED mewarnai ruang budidaya.","LED 灯照亮种植空间。")]),
  caf(20,"ke-an","环绕词缀","抽象名词/极端/遭受","ke-+词根+-an",[("cantik","kecantikan","美丽"),("sehat","kesehatan","健康"),("hujan","kehujanan","淋雨")],[("Kesehatan jantung terkait dengan kalium kurma.","心脏健康与椰枣含钾相关。"),("Warga kehujanan saat pemadaman listrik.","停电时居民淋了雨。")])],
 "quiz": ca_q([mkq('grammar',n) for n in [2,4,8,9,10,12,14,18,19,20]])},
"day9": {"date":"12-04","theme":"阅读二刷·跨篇精选测验(颜色/香料/摄影篇)",
 "vocab":[
  cav("rempah-rempah","/rəm.ˈpah rəm.ˈpah/","香料","基础","P2 首词；泛指各类香料，P2 讲 kencur 这一种"),
  cav("simbolisme","/sim.bo.ˈlis.me/","象征意义","进阶","库已收｜P1 原词 makna dan simbolisme"),
  cav("melambangkan","/mə.lam.ˈbaŋ.kan/","象征；代表","进阶","lambang(象征)+meN--kan；P1: biru melambangkan ketenangan"),
  cav("merek","/mə.ˈrɛk/","品牌","进阶","P1: identitas merek 品牌标识；规范拼写 merek（非 merk）"),
  cav("senyawa","/sə.ˈna.wa/","化合物","进阶","P2: senyawa minyak atsiri 精油成分"),
  cav("rimpang","/rim.ˈpaŋ/","根茎","专业","P2 核心词：kencur 的可食药用部分"),
  cav("minyak atsiri","/min.ˈjak at.ˈsi.ri/","精油","专业","P2: senyawa minyak atsiri, flavonoid, dan alkaloid")],
 "phrases":[
  cap("makna dan simbolisme","意义与象征","主旨讨论","P1 首段核心搭配"),
  cap("melambangkan ketenangan","象征宁静","颜色含义","P1: biru melambangkan ketenangan"),
  cap("identitas merek","品牌标识","营销语境","P1 营销段核心词组"),
  cap("rempah-rempah tradisional","传统香料","植物介绍","P2 首句"),
  cap("senyawa minyak atsiri","精油化合物","成分说明","P2 成分列举")],
 "patterns":[
  cpat("basic","主旨句","Setiap + 名词 + memiliki + 名词 + yang berbeda-beda","每个…都有不同的…","Setiap + N + memiliki + N + yang + adj","科普文首段总起句，主旨题答案出处","阅读首段理解",["Setiap warna memiliki makna dan simbolisme yang berbeda-beda.（每种颜色都有不同的意义与象征。）","Setiap rempah memiliki khasiat yang berbeda-beda.（每种香料都有不同的功效。）"]),
  cpat("intermediate","因果链","Karena + 名词, + 主语 + 动词","因为…所以…","Karena + NP, + S + V","karena 引导名词性原因置句首","阅读中段逻辑",["Karena kaya senyawa aktif, kencur meredakan batuk dan pilek.（因富含活性成分，山柰可缓解咳嗽感冒。）","Karena melambangkan ketenangan, biru dipakai merek teknologi.（因象征宁静，蓝色被科技品牌采用。）"]),
  cpat("intermediate","举例句","Misalnya, + 主语 + 动词…","例如…","Misalnya, + S + V","misalnya 引导例子，定位题信号","阅读定位题",["Misalnya, warna merah sering dikaitkan dengan keberanian.（例如红色常与勇敢联系在一起。）","Misalnya, jamu beras kencur populer di Indonesia.（例如印尼流行的山柰姜黄草本饮。）"]),
  cpat("advanced","对比句","sedangkan","而…（对比）","…, sedangkan + S + V","sedangkan 连接并列对比句","对比细节题",["Merah dikaitkan dengan keberanian, sedangkan biru melambangkan ketenangan.（红象征勇敢，而蓝象征宁静。）","Kencur meredakan batuk, sedangkan jahe menghangatkan badan.（山柰缓解咳嗽，而姜温暖身体。）"]),
  cpat("advanced","建议句","Sebaiknya + 主语 + 动词 + 条件","最好…","Sebaiknya + S + V + (agar/untuk)","阅读末段建议常考","建议态度题",["Sebaiknya konsumsi kencur secukupnya meski bermanfaat.（山柰虽有益，食用仍宜适量。）","Sebaiknya pilih warna merek sesuai target konsumen.（品牌色最好按目标消费者来选。）"])],
 "expressions":[
  cax("basic","主旨题问","Apa topik utama teks tersebut?","该文主旨是什么？","阅读第1题固定问法"),
  cax("basic","细节定位","Menurut teks, apa makna warna biru?","据文本，蓝色有什么含义？","menurut teks 定位信号"),
  cax("intermediate","作者观点","Penulis menyebutkan bahwa warna dipakai untuk…","作者提到颜色被用于…","penulis menyebutkan bahwa"),
  cax("intermediate","举例表达","Misalnya, jamu beras kencur populer.","例如山柰姜黄饮很流行。","misalnya 举例"),
  cax("advanced","限定表达","Itu tergantung pada budaya dan konteks.","这取决于文化与语境。","tergantung pada 高频")],
 "affixes":[
  caf(21,"per-an / peN-an","环绕词缀","抽象名词：过程/结果","per-/-an；peN-/-an",[("ubah","perubahan","变化"),("temu","pertemuan","会议"),("bangun","pembangunan","建设")],[("Perubahan cuaca memengaruhi laju fotosintesis.","气候变化影响光合速率。"),("Pembangunan irigasi membantu petani.","灌溉建设帮助农民。")]),
  caf(22,"ber-an","环绕词缀","反复/相互","ber-+-an",[("muncul","bermunculan","不断涌现"),("jalan","berjalan-jalan","散步"),("sebelah","bersebelahan","相邻")],[("Warung bersebelahan dengan toko buku.","小摊与书店相邻。"),("Bintang-bintang bermunculan di langit malam.","星星在夜空中不断闪现。")]),
  caf(23,"ber-kan","环绕词缀","以…为基/主题","ber-+-kan",[("dasar","berdasarkan","基于"),("tema","bertemakan","以…为主题")],[("Berdasarkan teks, kurma kaya kalium.","根据文本，椰枣富含钾。"),("Artikel itu bertemakan fotografi malam.","那篇文章以夜景摄影为主题。")]),
  caf(24,"berke-an","环绕词缀","状态（书面语）","ber-+ke-+-an",[("adil","berkeadilan","公正"),("tulus","berketulusan","真诚")],[("Hukum yang berkeadilan melindungi warga.","公正的法律保护民众。"),("Kami berketulusan mengabdi pada desa.","我们真诚奉献于乡村。")]),
  caf(25,"-er-/-el-/-em-","中缀","插入词根构成新词","插于首音节后",[("gigi","gerigi","锯齿"),("tunjuk","telunjuk","食指"),("getar","gemétar","颤抖")],[("Gigiran pisau itu mengiris buah kurma.","那刀刃锯齿切着椰枣。"),("Telunjuknya menekan tombol shutter.","他的食指按着快门。")]),
  caf(26,"-wan/-wati","外来后缀","职业/身份","加于词基后",[("karya","karyawan","职员"),("ilmu","ilmuwan","科学家"),("wisata","wisatawan","游客")],[("Wisatawan memotret langit malam di Ijen.","游客在 Ijen 拍夜空。"),("Ilmuwan menjelaskan spektrum cahaya.","科学家讲解光谱。")]),
  caf(27,"-man","外来后缀","品质/职业人","加于词基后",[("seni","seniman","艺术家"),("budi","budiman","智者")],[("Seniman memamerkan foto langit malam.","艺术家展出夜空摄影。"),("Penerbit itu budiman pada penulis baru.","那位出版人对新作者很厚道。")]),
  caf(28,"-is/-isme/-isasi/-logi","外来后缀","…者/主义/化/学","加于词基后",[("modern","modernisasi","现代化"),("sosial","sosialis","社会主义者"),("teknologi","teknologi","科技")],[("Modernisasi pertanian memakai spektrum LED.","农业现代化利用 LED 光谱。"),("Teknologi hujan buatan dikembangkan pesat.","人工降雨技术发展迅速。")]),
  caf(29,"ku-/kau-","前缀","口语被动（我/你）","ku-/kau-+词根",[("baca","kubaca","我读"),("ambil","kuambil","我拿"),("lihat","kaulihat","你看见")],[["Teks fotografi sudah kubaca dua kali.","摄影文本我已读两遍。"],["Manfaat kurma kaulihat di paragraf kedua.","椰枣的益处你在第二段能看到。"]]),
  caf(30,"-in","后缀","口语使役（命令句）","加于词根后",[("beli","beliin","买给"),("buka","bukain","打开"),("kasih","kasihin","给")],[["Beliin aku tripod buat foto malam.","给我买个三脚架拍夜景。"],["Kasihin catatan itu ke temanmu.","把那笔记给你同学。"]])],
 "quiz": ca_q([mk_readq(n) for n in [2,4,6,12,15,30,31,32]])},
"day10": {"date":"12-05","theme":"写作口语二刷·范文精讲与全真复盘",
 "readingPassage": {"title": SRC['reading']['passages'][4]['title'],
    "text": SRC['reading']['passages'][4]['text']},
 "writingPrep": {"topic":"hujan buatan（人工降雨）— 二刷精讲",
  "paragraphs":[
   "Paragraf 1 (Pendahuluan): Hujan buatan adalah teknologi modifikasi cuaca untuk mengatasi kekeringan. Teknologi ini menyebarkan zat kimia ke awan untuk merangsang presipitasi.（引言：定义+原理两句。）",
   "Paragraf 2 (Manfaat): Pertama, mengatasi kekeringan saat musim kemarau. Kedua, membantu memadamkan kebakaran hutan. Ketiga, mendukung persediaan air bersih.（益处段：列举 three 条，每条一句。）",
   "Paragraf 3 (Penutup): Dengan demikian, hujan buatan menjadi solusi penting. Diharapkan implementasinya terus diperbaiki dan ramah lingkungan.（结尾：结论+期望。）"]},
 "speakingPrep": {"topic":"BBG vs BBM 比较 — 二刷框架",
  "outline":[
   "Pendahuluan: BBG (Bahan Bakar Gas) dan BBM (Bahan Bakar Minyak) adalah dua jenis bahan bakar umum.（开场：定义两种燃料。）",
   "Perbandingan 1 — emisi: BBG lebih bersih, emisinya rendah.（比较点1：排放。）",
   "Perbandingan 2 — infrastruktur: BBM lebih luas jaringannya.（比较点2：基础设施。）",
   "Perbandingan 3 — biaya konversi: BBG butuh investasi awal besar.（比较点3：改装成本。）",
   "Kesimpulan: Jangka panjang BBG lebih ramah lingkungan.（结论：长期环保。）",
   "Harapan: Pemerintah diharapkan memperluas infrastruktur BBG.（期望：政府扩大燃气设施。）"]},
 "vocab":[
  cav("presipitasi","/pre.si.pi.ˈta.si/","降水","进阶","写作范文核心术语"),
  cav("awan","/ˈa.wan/","云","基础","zat kimia disebarkan ke awan"),
  cav("zat kimia","/ˈzat ki.ˈmi.a/","化学物质","基础","写作题关键名词"),
  cav("musim kemarau","/ˈmu.sim kə.ˈma.rau/","旱季","基础","kekurangan air saat musim kemarau"),
  cav("kebakaran hutan","/kə.ba.ˈka.ran ˈhu.tan/","森林火灾","基础","manfaat kedua: memadamkan kebakaran hutan"),
  cav("bahan bakar","/ˈba.han ˈba.kar/","燃料","基础","BBG/BBM 的 B 都是 bahan bakar"),
  cav("emisi","/ˈe.mi.si/","排放","进阶","emisi rendah=低排放")],
 "phrases":[
  cap("modifikasi cuaca","天气改良","科技定义","hujan buatan 的归类"),
  cap("zat kimia","化学物质","实施要素","disebarkan ke awan"),
  cap("kekeringan","干旱","问题背景","mengatasi kekeringan"),
  cap("bahan bakar gas","燃气","口语题比较对象","BBG 全称"),
  cap("bahan bakar minyak","燃油","口语题比较对象","BBM 全称")],
 "patterns":[
  cpat("basic","定义开场","X adalah + 定义 + untuk + 目的","X 是用于…的…","S + adalah + N + untuk + V","写作第一段定义句","写作首段",["Hujan buatan adalah teknologi modifikasi cuaca untuk mengatasi kekeringan.（人工降雨是应对干旱的天气改良技术。）","BBG adalah bahan bakar alternatif untuk kendaraan bermotor.（燃气是机动车的替代燃料。）"]),
  cpat("intermediate","原理描述","Teknologi ini + 动词 + 宾语 + untuk + 动原","该技术…以…","Teknologi ini + V + O + untuk + V","写作第二句：原理说明","写作首段",["Teknologi ini menyebarkan zat kimia ke awan untuk merangsang presipitasi.（该技术向云层播撒化学物质以促使降水。）","Metode ini mengubah struktur awan untuk memicu hujan.（该方法改变云层结构以触发降雨。）"]),
  cpat("intermediate","列举益处","Pertama, … Kedua, … Ketiga, …","第一…第二…第三…","序数词引导完整句","写作第二段列举骨架","写作中段",["Pertama, mengatasi kekeringan. Kedua, memadamkan kebakaran hutan.（第一，抗旱。第二，扑灭林火。）","Pertama, emisi rendah. Kedua, biaya operasional murah.（第一，排放低。第二，运营成本低。）"]),
  cpat("advanced","结论期望","Dengan demikian, … Diharapkan …","因此…望…","Dengan demikian + 结论句；Diharapkan + 期望句","写作结尾双句式","写作末段",["Dengan demikian, hujan buatan menjadi solusi penting. Diharapkan implementasinya terus diperbaiki.（因此人工降雨成为重要方案。望其实施不断改进。）","Dengan demikian, BBG layak dikembangkan. Diharapkan infrastrukturnya diperluas.（因此燃气值得发展。望其设施扩大。）"]),
  cpat("advanced","口语比较","Dari segi + 名词, + A + lebih + 形容词 + daripada + B.","从…看，A比B更…","Dari segi + N, + S + lebih + adj + daripada","口语三段式比较框架","口语考试",["Dari segi lingkungan, BBG lebih bersih daripada BBM.（从环境看，燃气比燃油更清洁。）","Dari segi biaya, BBM lebih terjangkau daripada BBG.（从成本看，燃油比燃气更实惠。）"])],
 "expressions":[
  cax("basic","写作开场","Hujan buatan adalah teknologi modifikasi cuaca.","人工降雨是天气改良技术。","定义句背诵"),
  cax("intermediate","原理说明","Zat kimia disebarkan ke awan untuk merangsang presipitasi.","化学物质被播撒到云层以促使降水。","被动原理句"),
  cax("intermediate","列举过渡","Pertama, … Kedua, … Ketiga, …","第一…第二…第三…","列举骨架"),
  cax("advanced","结论收尾","Dengan demikian, teknologi ini sangat bermanfaat.","因此这项技术大有益处。","dengan demikian"),
  cax("advanced","期望表达","Diharapkan pemerintah memperluas infrastruktur BBG.","望政府扩大燃气基础设施。","diharapkan+从句")],
 "affixes":[
  caf(1,"ber-","前缀","拥有/进行/处于","直接加词根；r 音前 be-",[("latar","berlatar","以…为背景"),("kerja","bekerja","工作"),("main","bermain","玩耍")],[("Film dokumenter berlatar di hutan.","纪录片以雨林为背景。"),("Warga bekerja memelihara saluran air.","居民劳作维护水道。")]),
  caf(2,"be-","前缀","ber- 变体（r 前）","同 ber-",[("renang","berenang","游泳"),("kerja","bekerja","工作")],[("Anak-anak berenang di sungai.","孩子们河里游泳。"),("Kami bekerja sama dengan desa.","我们与村庄合作。")]),
  caf(3,"meN-","前缀","主动及物动词","mem-/men-/meny-/meng-/menge-/me-",[("sebar","menyebarkan","播撒"),("rangsang","merangsang","刺激"),("atasi","mengatasi","克服")],[("Zat kimia disebarkan ke awan.","化学物质播撒到云层。"),("Teknologi ini mengatasi kekeringan.","该技术克服干旱。")]),
  caf(4,"di-","前缀","被动语态","加词根；oleh 可省",[("kembangkan","dikembangkan","被开发"),("terapkan","diterapkan","被实施"),("perbaiki","diperbaiki","被改进")],[("Teknologi ini dikembangkan sejak 1946.","该技术自1946年开发。"),("Implementasinya diterapkan hati-hati.","其实施被谨慎开展。")]),
  caf(5,"ter-","前缀","无意/最/完成","无变形",[("tinggi","tertinggi","最高"),("tulis","tertulis","已写上"),("lupakan","terlupakan","被遗忘")],[("Kualitas tertinggi butuh biaya besar.","最高品质需大投入。"),("Aturan itu tertulis di pengumuman.","那规定写在公告里。")]),
  caf(6,"peN-/pe-","前缀","施动者/工具/职业","变形同 meN-",[("kembang","pengembang","开发者"),("teliti","peneliti","研究者"),("terbit","penerbit","出版方")],[("Pengembang teknologi ini berasal dari Amerika.","该技术开发者来自美国。"),("Peneliti itu mempelajari presipitasi.","那位研究者研究降水。")]),
  caf(7,"per-","前缀","使…、使成为","加于形容词/名词前",[("besar","perbesar","扩大"),("luas","perluas","拓宽"),("jelas","perjelas","澄清")],[("Kita harus memperluas infrastruktur BBG.","我们必须扩大燃气基础设施。"),("Tolong perjelas manfaat ketiga.","请阐明第三条益处。")]),
  caf(8,"memper-/diper-","前缀","加强使役","memper-/diper-+词根",[("luas","memperluas/diperluas","扩大/被扩大"),("baik","memperbaiki/diperbaiki","改进/被改进")],[["Pemerintah memperluas jaringan gas.","政府扩大燃气网络。"],["Infrastruktur terus diperbaiki.","基础设施不断改进。"]]),
  caf(9,"se-","前缀","一/整/相同","无变形",[("hati","sehati","同心同德"),("laras","selaras","谐调一致"),("imbang","seimbang","均衡")],[("Kami sehati mendukung konversi BBG.","我们齐心支持油改气。"),("Langkah itu selaras dengan kebijakan energi.","那举措与能源政策一致。"),("Pendapatan dan pengeluaran seimbang.","收支相抵均衡。")]),
  caf(10,"ke-","前缀","序数 第…","ke-+数词",[("tiga","ketiga","第三"),("empat","keempat","第四")],[("Manfaat ketiga adalah air bersih.","第三项益处是净水。"),("Paragraf keempat berisi simpulan.","第四段含结论。")])],
 "quiz": ca_q([mk_readq(n) for n in [39,40]] + [mkq('grammar',n) for n in [3,24,25]])},
}

pos, raw, ct = locate_keyed_obj(html, 'ukbi_pack1', 'CA·UKBI')
ct['days'] = 10
for k, v in CA_DAYS.items(): ct[k] = v
new_raw = json.dumps(ct, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
html = html[:pos] + new_raw + html[pos+len(raw):]
print(f"caData injected: days={ct['days']} keys={[k for k in ct if k.startswith('day')]}")

# ============================================================
# 4. topicCalendar + caCalendar
# ============================================================
C5_CAL = [
 ("2026-12-01", 6, "🅿️1 UKBI第1套 · Day6 听力对话二刷"),
 ("2026-12-02", 7, "🅿️1 UKBI第1套 · Day7 听力独白二刷"),
 ("2026-12-03", 8, "🅿️1 UKBI第1套 · Day8 语法二刷"),
 ("2026-12-04", 9, "🅿️1 UKBI第1套 · Day9 阅读二刷"),
 ("2026-12-05",10, "🅿️1 UKBI第1套 · Day10 写作口语二刷+全真复盘"),
]
CA_CAL = [
 ("2026-12-01", 6, "🅿️1 CA·UKBI第1套 Day6 听力对话二刷"),
 ("2026-12-02", 7, "🅿️1 CA·UKBI第1套 Day7 听力独白二刷"),
 ("2026-12-03", 8, "🅿️1 CA·UKBI第1套 Day8 语法二刷"),
 ("2026-12-04", 9, "🅿️1 CA·UKBI第1套 Day9 阅读二刷"),
 ("2026-12-05",10, "🅿️1 CA·UKBI第1套 Day10 写作口语二刷+复盘"),
]

# topicCalendar / caCalendar: JS 字面量(内层键无引号), 文本插入
def insert_cal_entries(html, const_name, entries):
    m = re.search(rf'const {const_name}\s*=\s*\{{', html)
    assert m, f'{const_name} not found'
    start = m.end() - 1  # '{' 位置
    # 平衡括号扫描(跳过字符串)
    d = 0; k = start; instr = False; q = ''
    while True:
        c = html[k]
        if instr:
            if c == '\\': k += 2; continue
            if c == q: instr = False
        else:
            if c in '"\'`': instr = True; q = c
            elif c == '{': d += 1
            elif c == '}':
                d -= 1
                if d == 0: break
        k += 1
    end = k  # 闭合 '}' 位置
    body = html[start+1:end]
    lines_new = ''
    for ds, day, label in entries:
        lines_new += f'  "{ds}": {{topic: "ukbi_pack1", day: {day}, label: "{label}"}},\n'
    if body.rstrip().endswith('},') or not body.strip():
        insert_at = end
        new_html = html[:insert_at] + lines_new.rstrip(',\n') + '\n' + html[insert_at:]
    else:
        insert_at = end
        new_html = html[:insert_at] + ',\n' + lines_new.rstrip(',\n') + '\n' + html[insert_at:]
    return new_html

html = insert_cal_entries(html, 'topicCalendar', C5_CAL)
print('topicCalendar: +5 entries (12-01~12-05)')
html = insert_cal_entries(html, 'caCalendar', CA_CAL)
print('caCalendar: +5 entries (12-01~12-05)')

# ============================================================
# 5. bitVocabDB +5
# ============================================================
BITNEW = {
 "berlatar": {"ipa":"/bər.ˈla.tar/","pos":"v","root":"latar","cn":"以…为背景；取景于","en":"to be set in","forms":["berlatar","latar","latar belakang"],"formsNote":"ber- + latar；固定搭配 berlatar di + 地点；latar belakang=背景（故事/个人经历）","note":"UKBI Pack1 Percakapan 2 原词：film dokumenternya berlatar di hutan Kalimantan","examples":["影视: *Film dokumenter itu berlatar di hutan Kalimantan.*（那部纪录片以加里曼丹雨林为背景。）","文学: *Cerita novel ini berlatar di Jakarta tahun 90-an.*（这部小说以90年代的雅加达为背景。）","考试: *Film itu berlatar di zaman penjajahan.*（那部影片以殖民时期为背景。）"],"synonyms":["ber-setting"],"antonyms":["-"]},
 "interaktif": {"ipa":"/in.tər.ˈak.tif/","pos":"adj","root":"interaktif","cn":"互动式的","en":"interactive","forms":["interaktif","interaktivitas"],"formsNote":"外来语（英 interactive）","note":"UKBI Pack1 Teks4 原词：pameran geologi interaktif","examples":["展览: *Pameran geologi interaktif cocok untuk pelajar.*（互动地质展适合学生。）","课堂: *Kelas bahasa interaktif membuat siswa aktif.*（互动式语言课让学生更积极。）","科技: *Museum itu memakai peta interaktif.*（那家博物馆使用互动地图。）"],"synonyms":["saling berinteraksi"],"antonyms":["pasif"]},
 "genre": {"ipa":"/ˈʒan.rə/","pos":"n","root":"genre","cn":"类型；体裁","en":"genre","forms":["genre"],"formsNote":"法/英外来语","note":"UKBI Pack1 Wacana3 原词：genre fotografi langit malam","examples":["阅读: *Fotografi langit malam adalah genre yang menantang.*（夜景摄影是颇具挑战的类型。）","文学: *Novel ini termasuk genre detektif.*（这部小说属侦探体裁。）","日常: *Musik genre apa yang kamu suka?*（你喜欢哪类音乐？）"],"synonyms":["jenis","kategori"],"antonyms":["-"]},
 "berteduh": {"ipa":"/bər.tə.ˈduh/","pos":"v","root":"teduh","cn":"躲雨；遮阳休息","en":"to take shelter","forms":["berteduh","teduh","keteduhan"],"formsNote":"ber- + teduh；不及物动词，不可带宾语","note":"UKBI Pack1 语法题 Q7 语境：hujan deras→berteduh di warung","examples":["天气: *Kita berteduh di warung sampai hujan reda.*（我们在小摊躲雨直到雨停。）","劳作: *Pekerja berteduh di bawah pohon saat siang terik.*（正午炎热时工人们在树下乘凉。）","情景: *Anak-anak berteduh di halte saat hujan.*（下雨时孩子们在公交站避雨。）"],"synonyms":["berlindung"],"antonyms":["-"]},
 "konversi": {"ipa":"/kon.ˈvər.si/","pos":"n","root":"konversi","cn":"转换；改装","en":"conversion","forms":["konversi","mengonversi","dikonversi"],"formsNote":"外来语（英 conversion）；口语也说 ubah","note":"UKBI Pack1 口语题 BBG vs BBM：konversi kendaraan ke BBG","examples":["口语题: *Konversi kendaraan ke BBG butuh biaya besar.*（车辆改燃气需要大笔费用。）","政策: *Konversi energi menjadi fokus kebijakan baru.*（能源转换成为新政策焦点。）","技术: *Konversi file foto memakan waktu lama.*（转换照片文件很耗时。）"],"synonyms":["perubahan","transformasi"],"antonyms":["-"]},
}
m = re.search(r'const bitVocabDB\s*=\s*(\{)', html)
raw_b = extract_obj(html, m.start(1))
bv = json.loads(raw_b)
for k, v in BITNEW.items():
    if k not in bv: bv[k] = v
new_b = json.dumps(bv, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
html = html[:m.start(1)] + new_b + html[m.start(1)+len(raw_b):]
print(f"bitVocabDB: total {len(bv)} (+{len(BITNEW)})")

# ============================================================
# 6. 版本号 V4.56.4 -> V4.56.5 并写回 + 语法验证
# ============================================================
n_ver = html.count('V4.56.4')
html = html.replace('V4.56.4', 'V4.56.5')
print(f'version: V4.56.4 -> V4.56.5 ({n_ver}处)')

open(HTML, 'w', encoding='utf-8').write(html)
print(f"写入完成: {len(html)} bytes")

# 快速自检：重新解析注入对象
h2 = open(HTML, encoding='utf-8').read()
_, r2, t2 = locate_keyed_obj(h2, 'ukbi_pack1', 'UKBI真题')
_, r3, c2 = locate_keyed_obj(h2, 'ukbi_pack1', 'CA·UKBI')
assert t2['days'] == 10 and '10' in t2['examQuiz'] and '10' in t2['dayData']
assert c2['days'] == 10 and 'day10' in c2
assert len(t2['vocab']) == 100 and len(t2['scenes']) == 30
q6 = t2['examQuiz']['6']['questions']; q10 = t2['examQuiz']['10']['questions']
assert len(q6) == 8 and len(q10) == 8
assert all(len(x['opts']) == 4 for qk in t2['examQuiz'].values() for x in qk['questions'])
assert all(0 <= x['a'] <= 3 for qk in t2['examQuiz'].values() for x in qk['questions'])
for d in range(6, 11):
    dd = t2['dayData'][str(d)]
    assert len(dd['vocab']) == 10 and len(dd['scenes']) == 3 and len(dd['speeches']) == 1 and len(dd['grammar']['rules']) == 6
    assert all(len(s['dialogue']) >= 5 for s in dd['scenes'])
for dk in ['day6','day7','day8','day9','day10']:
    d = c2[dk]
    assert len(d['vocab']) == 7 and len(d['phrases']) == 5 and len(d['patterns']) == 5
    assert len(d['expressions']) == 5 and len(d['affixes']) == 10
    assert len(d['quiz']) >= (8 if dk != 'day10' else 5)
assert all('exp' in q and 'no' in q for dk in ['day6','day7','day8','day9','day10'] for q in c2[dk]['quiz'])
assert len(c2['day9']['quiz']) == 8 and len(c2['day10']['quiz']) == 5
assert 'Spektrum' in c2['day10']['readingPassage']['title']
assert all(isinstance(e.get('id'), str) and isinstance(e.get('cn'), str) for dk in ['day6','day7','day8','day9','day10'] for a in c2[dk]['affixes'] for e in a['examples'])
print("RCO 结构断言: ALL PASS ✅")
print(f"examQuiz 题量: d6={len(t2['examQuiz']['6']['questions'])} d7={len(t2['examQuiz']['7']['questions'])} d8={len(t2['examQuiz']['8']['questions'])} d9={len(t2['examQuiz']['9']['questions'])} d10={len(t2['examQuiz']['10']['questions'])}")
print(f"CA quiz 题量: " + " ".join(f"{dk}={len(c2[dk]['quiz'])}" for dk in ['day6','day7','day8','day9','day10']))
EOF_MARKER_NOT_USED = None
