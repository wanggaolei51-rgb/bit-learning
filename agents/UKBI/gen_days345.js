// Day 3, 4, 5 content
const { day3Quiz, day4Quiz, day5Quiz, day3Passage, day4Passage, day5Passage, w1, w2, pack } = require('./gen_main.js');

// ==================== DAY 3 (语法) ====================
const day3 = {
  vocab: [
    ["ketika", "当…时", "/kə.ˈti.ka/"],
    ["walaupun", "尽管；虽然", "/wa.ˈla.pun/"],
    ["sebab", "原因；因为", "/sə.ˈbab/"],
    ["akibat", "后果；结果", "/a.ˈki.bat/"],
    ["jarang", "很少；不常", "/dʒa.ˈraŋ/"],
    ["kadang-kadang", "有时", "/ka.ˈdaŋ.ka.ˈdaŋ/"],
    ["berprestasi", "取得成绩；表现优秀", "/bər.pre.ˈsta.si/"],
    ["diterbitkan", "被出版；被发行", "/di.tər.ˈbit.kan/"],
    ["menjadikan", "使成为；使变成", "/mən.dʒa.ˈdi.kan/"],
    ["menjuarai", "夺冠；赢得冠军", "/mən.dʒu.a.ˈrai/"]
  ],
  scenes: [
    {
      title: "语法课堂 · Kelas Tata Bahasa",
      icon: "📐",
      dialogue: [
        { speaker: "A", text: "Anak-anak, ingat ya, 'sementara' itu artinya 'selama', bukan 'ketika'.", trans: "同学们记住，'sementara' 的意思是'在…期间'，不是'当…时'。" },
        { speaker: "B", text: "Betul, Bu. Jadi 'Dia datang sementara saya makan' itu salah kaidah.", trans: "对的老师。所以'Dia datang sementara saya makan'不符合语法。" },
        { speaker: "A", text: "Ya, yang benar: 'Dia datang ketika saya sedang makan malam.'", trans: "对，正确的说法是：'他来的时候我正在吃晚饭。'" },
        { speaker: "B", text: "Dan kata 'sebab' tidak bisa dipakai di sini, karena bukan sebab-akibat.", trans: "还有'sebab'（因为）不能用在这里，因为不是因果关系。" },
        { speaker: "A", text: "Bagus! 'Anak-anak bermain di taman sementara orang tuanya menonton.' — itu baru benar.", trans: "很好！'孩子们在公园玩，而他们的父母在旁边看。'——这才是正确的。" }
      ]
    },
    {
      title: "考试策略 · Strategi Ujian",
      icon: "🎯",
      dialogue: [
        { speaker: "A", text: "Soal tata bahasa UKBI itu tricky — semua pilihan kelihatan benar.", trans: "UKBI语法题很刁钻——所有选项看起来都对。" },
        { speaker: "B", text: "Iya, triknya: cari satu unsur yang benar-benar tidak sesuai kaidah.", trans: "是的，诀窍是：找出那个唯一真正不符合语法规范的选项。" },
        { speaker: "A", text: "Contohnya 'sebuku' — itu bukan bentuk baku bahasa Indonesia.", trans: "比如'sebuku'——那不是印尼语的标准形式。" },
        { speaker: "B", text: "Betul. Yang benar 'sebuah buku'. 'Sebuku' itu bahasa Melayu formal.", trans: "对。正确说法是'sebuah buku'。'sebuku'是马来语的正式说法。" },
        { speaker: "A", text: "Dan hati-hati sama 'terhadap' — sering jadi distraktor yang salah.", trans: "还要小心'terhadap'——它经常是错误的干扰项。" }
      ]
    },
    {
      title: "语伴练习 · Latihan Bersama",
      icon: "🤝",
      dialogue: [
        { speaker: "A", text: "Coba lengkapi: 'Buku itu … oleh penerbit terkenal di Jakarta.'", trans: "试着填空：'那本书被雅加达的著名出版社____。'" },
        { speaker: "B", text: "Hmm… 'menerbitkan' atau 'diterbitkan'?", trans: "嗯…用'menerbitkan'还是'diterbitkan'？" },
        { speaker: "A", text: "'Oleh' itu tanda kalimat pasif, jadi harus 'diterbitkan'.", trans: "'oleh'是被动句的标志，所以必须用'diterbitkan'。" },
        { speaker: "B", text: "Oh iya! 'Buku itu diterbitkan oleh penerbit terkenal.'", trans: "哦对！'那本书由著名出版社出版。'" },
        { speaker: "A", text: "Tepat! Ingat: di- + 动词 + oleh = 被动语态。", trans: "正确！记住：di- + 动词 + oleh = 被动语态。" }
      ]
    }
  ],
  speeches: [
    {
      day: 3,
      title: "语法考点精要",
      icon: "⚡",
      words: 0, time: 30,
      content: "Seksi tata bahasa UKBI menguji kemampuan memilih unsur yang tidak sesuai kaidah. Fokus pada: konjungsi waktu, kata depan, bentuk pasif, dan bentuk baku kata.\n\nIngat juga bahwa akibat punya konotasi negatif, jadi tidak cocok untuk kalimat positif. Latih diri membedakan nuansa antar kata seperti ketika dan sementara secara teliti dan konsisten.",
      trans: "UKBI语法部分考查选择不符合语法规范元素的能力。重点：时间连词、介词、被动形式和词的规范形式。还要记住akibat有负面含义，不适合用在肯定句中。训练自己区分 ketika 和 sementara 等近义词的细微差别。"
    }
  ],
  grammar: [
    { name: "连词对比 · ketika vs sementara", detail: "ketika = 当…时（点），sementara = 在…期间（段）/而（对比）。考题陷阱：Dia datang ___ saya sedang makan. 正确：ketika。sementara 表示两个动作同时进行或对比。" },
    { name: "副词频率 · selalu/jarang/pernah", detail: "selalu（总是）、kadang-kadang（有时）、jarang（很少）用于习惯性动作；pernah（曾经）用于过去经历，不能与 setiap hari 连用。Mereka pernah main bola setiap hari Minggu. ❌" },
    { name: "名词vs动词 · makan vs makanan", detail: "sudah + 动词（makan），不能接名词（makanan）。Apakah kamu sudah makan? ✅ / Apakah kamu sudah makanan? ❌。动词前可加 me-、di-、ber- 等词缀。" },
    { name: "量词规范 · sebuah buku", detail: "印尼语量词：sebuah（一般物品）、seorang（人）、seekor（动物）、sebuah buku ✅。sebuku ❌（非标准印尼语，属马来语正式用法）。" },
    { name: "介词搭配 · terhadap", detail: "terhadap 不与 membahas/memberikan 搭配。正确：membahas tentang/mengenai、memberikan berdasarkan/atas。terhadap 用于：sikap terhadap、pengaruh terhadap。" },
    { name: "因果连词 · karena vs akibat vs lantaran", detail: "karena（中性因果）、sebab（口语）、akibat（负面结果，多用于不好的事）、lantaran（非正式）。'Mereka senang akibat mendapat hadiah' ❌（应用 karena/sebab）。" }
  ],
  examQuiz: {
    title: "Day 3 · 语法测验 (Seksi II)",
    passage: day3Passage,
    questions: day3Quiz
  }
};
day3.speeches[0].words = day3.speeches[0].content.split(/\s+/).length;

// ==================== DAY 4 (阅读) ====================
const day4 = {
  vocab: [
    ["melambangkan", "象征；代表", "/mə.lam.ˈbaŋ.kan/"],
    ["merangsang", "刺激；激发", "/mə.ˈraŋ.saŋ/"],
    ["kemakmuran", "繁荣；富足", "/kə.mak.ˈmu.ran/"],
    ["meredakan", "缓解；减轻", "/mə.ˈrə.da.kan/"],
    ["kekebalan", "免疫力", "/kə.kə.ba.ˈlan/"],
    ["memungkinkan", "使可能", "/mə.mʊ.ˈŋiŋ.kan/"],
    ["alami", "天然的；自然的", "/a.ˈla.mi/"],
    ["spektrum", "光谱；范围", "/ˈspek.trum/"],
    ["manfaat", "益处；好处", "/man.ˈfa.at/"],
    ["hasil", "结果；成果", "/ˈha.sil/"]
  ],
  scenes: [
    {
      title: "色彩与品牌 · Warna & Merek",
      icon: "🎨",
      dialogue: [
        { speaker: "A", text: "Tahu nggak, warna merah itu merangsang nafsu makan? Makanya restoran cepat saji pakai merah.", trans: "你知道吗，红色能刺激食欲？所以快餐店都用红色。" },
        { speaker: "B", text: "Menarik! Terus warna biru melambangkan apa?", trans: "有意思！那蓝色象征什么呢？" },
        { speaker: "A", text: "Biru melambangkan ketenangan dan kepercayaan. Perusahaan teknologi suka pakai biru.", trans: "蓝色象征平静和信任。科技公司喜欢用蓝色。" },
        { speaker: "B", text: "Dan kuning keemasan itu warna kerajaan ya? Melambangkan kemakmuran.", trans: "而金黄色是王室的颜色？象征繁荣。" },
        { speaker: "A", text: "Betul! Batik sogan yang cokelat keemasan itu ciri khas batik keraton Jawa.", trans: "对！棕金色的梭甘蜡染是爪哇宫廷蜡染的特色。" }
      ]
    },
    {
      title: "传统药材 · Jamu Tradisional",
      icon: "🌿",
      dialogue: [
        { speaker: "A", text: "Kamu tahu kencur nggak? Itu rempah-rempah yang punya banyak manfaat.", trans: "你知道高良姜吗？那是一种有很多益处的香料。" },
        { speaker: "B", text: "Tahu! Jamu beras kencur kan? Enak dan menghangatkan badan.", trans: "知道！高良姜黄米草药对吧？好喝又暖身。" },
        { speaker: "A", text: "Iya, selain itu kencur bisa meredakan batuk dan pilek juga lho.", trans: "是的，而且高良姜还能缓解咳嗽和感冒呢。" },
        { speaker: "B", text: "Penelitian modern bilang ekstrak kencur itu antiinflamasi dan antibakteri.", trans: "现代研究表明高良姜提取物有抗炎和抗菌作用。" },
        { speaker: "A", text: "Tapi ibu hamil harus berhati-hati, sebaiknya konsultasi dulu sama dokter.", trans: "但孕妇要小心，最好先咨询医生。" }
      ]
    },
    {
      title: "健康饮食 · Makanan Sehat",
      icon: "🥗",
      dialogue: [
        { speaker: "A", text: "Kurma itu buah kering yang kaya gula alami, serat, dan vitamin.", trans: "椰枣是富含天然糖分、纤维和维生素的干果。" },
        { speaker: "B", text: "Makanya orang sering makan kurma saat berbuka puasa — cepat ngasih energi.", trans: "所以人们开斋时常吃椰枣——能快速提供能量。" },
        { speaker: "A", text: "Serat dalam kurma juga melancarkan pencernaan lho.", trans: "椰枣里的纤维还能促进消化呢。" },
        { speaker: "B", text: "Tapi penderita diabetes harus hati-hati, gulanya tinggi kan?", trans: "但糖尿病患者要小心，糖分很高对吧？" },
        { speaker: "A", text: "Betul. Makan secukupnya aja, pilih yang segar dan tidak terlalu manis.", trans: "对。适量吃就行，选新鲜的、不太甜的。" }
      ]
    }
  ],
  speeches: [
    {
      day: 4,
      title: "阅读策略精要",
      icon: "📖",
      words: 0, time: 30,
      content: "Wacana UKBI adalah teks ilmiah populer yang padat kosakata. Strateginya: baca dulu pertanyaan sebelum membaca teks, lalu cari jawaban dengan memindai kata kunci.\n\nPerhatikan kata penghubung seperti selain itu, sebaliknya, dan dengan demikian — mereka menandai struktur teks. Jangan lupa tentukan topik utama tiap paragraf dan hubungan antarparagraf dengan cermat.",
      trans: "UKBI语篇是词汇密集的大众科普文本。策略：先读问题再读文章，然后扫描关键词找答案。注意连接词如 selain itu、sebaliknya、dengan demikian——它们标示文章结构。别忘了确定每段主旨和段间关系。"
    }
  ],
  grammar: [
    { name: "连接词 · selain itu", detail: "selain itu = 此外、另外。用于添加新信息。同义：di samping itu。阅读中标志补充论点。例：Selain itu, kencur juga dipercaya dapat melancarkan pencernaan." },
    { name: "转折 · sebaliknya", detail: "sebaliknya = 相反、反之。表示对比。同义：di sisi lain、namun。例：Sebaliknya, warna dingin memberikan kesan menenangkan." },
    { name: "因果 · dengan demikian", detail: "dengan demikian = 因此、从而。总结因果。同义：oleh karena itu、jadi。常用于段末结论。例：Dengan demikian, spektrum cahaya memiliki aplikasi praktis." },
    { name: "指代 · -nya 后缀", detail: "kandungannya = 它的含量、kaliumnya = 它的钾。阅读中指代题常考 -nya 回指前文什么。例：Kencur memiliki kandungan minyak atsiri. Kandungannya bermanfaat bagi kesehatan." },
    { name: "目的 · agar / untuk", detail: "agar + 从句 = 为了…（目的）。digunakan untuk + 动词 = 被用来…。例：petani menanam dengan jarak tertentu agar setiap tanaman mendapat cahaya optimal." },
    { name: "让步 · meskipun", detail: "meskipun + 从句 = 尽管…。主句常有 tetapi/tetap。阅读中标志让步转折。例：Meskipun memiliki banyak manfaat, penggunaan kencur tetap perlu diperhatikan." }
  ],
  examQuiz: {
    title: "Day 4 · 阅读测验 (Seksi III)",
    passage: day4Passage,
    questions: day4Quiz
  }
};
day4.speeches[0].words = day4.speeches[0].content.split(/\s+/).length;

// ==================== DAY 5 (写作+口语+总复盘) ====================
const day5 = {
  vocab: [
    ["karangan", "文章；作文", "/ka.ˈra.ŋan/"],
    ["ilmiah", "科学的", "/il.ˈmi.ah/"],
    ["simpulan", "结论", "/sim.ˈpu.lan/"],
    ["kekeringan", "干旱", "/kə.kə.ˈri.ŋan/"],
    ["modifikasi", "改良；改造", "/mo.di.fi.ˈka.si/"],
    ["penting", "重要的", "/pən.ˈtiŋ/"],
    ["hujan", "雨；下雨", "/ˈhu.dʒan/"],
    ["banyak", "许多", "/ˈba.ŋaɪ/"],
    ["manfaat", "益处；好处", "/man.ˈfa.at/"],
    ["dengan demikian", "因此", "/də.ˈŋan də.mi.ˈki.an/"]
  ],
  scenes: [
    {
      title: "写作课堂 · Kelas Menulis",
      icon: "✍️",
      dialogue: [
        { speaker: "A", text: "Tugas kita menulis karangan ilmiah populer tentang hujan buatan. Tiga paragraf ya.", trans: "我们的任务是写一篇关于人工降雨的科普文章。三段式。" },
        { speaker: "B", text: "Paragraf pertama pendahuluan, kedua manfaat, ketiga simpulan dan harapan kan?", trans: "第一段引言，第二段益处，第三段结论和希望对吧？" },
        { speaker: "A", text: "Betul! Jumlah katanya 200 sampai 250 kata. Jangan lupa kaidah bahasa.", trans: "对！字数200到250。别忘了语法规范。" },
        { speaker: "B", text: "Untuk manfaat, aku pakai pertama, kedua, ketiga biar rapi.", trans: "写益处时，我会用首先、其次、第三让结构清晰。" },
        { speaker: "A", text: "Bagus! Terakhir tutup dengan dengan demikian dan harapan ke depan.", trans: "很好！最后用 dengan demikian 收尾，再加对未来的期望。" }
      ]
    },
    {
      title: "口语考试准备 · Persiapan Presentasi",
      icon: "🎤",
      dialogue: [
        { speaker: "A", text: "Presentasiku tentang perbandingan BBG dan BBM. Kamu mau latihan bareng?", trans: "我的演讲是关于压缩天然气和汽油的比较。要一起练习吗？" },
        { speaker: "B", text: "Boleh! Aku pengen tahu perbedaannya dari segi penggunaan.", trans: "可以！我想知道在使用方面的区别。" },
        { speaker: "A", text: "BBM lebih umum karena infrastrukturnya luas, sedangkan BBG lebih terbatas.", trans: "汽油更普及因为基础设施完善，而压缩天然气比较受限。" },
        { speaker: "B", text: "Terus dari segi dampak lingkungan?", trans: "那从环境影响方面呢？" },
        { speaker: "A", text: "BBG menghasilkan emisi lebih rendah, jadi lebih ramah lingkungan dibanding BBM.", trans: "天然气排放更低，所以比汽油更环保。" }
      ]
    },
    {
      title: "复盘讨论 · Diskusi Review",
      icon: "🔍",
      dialogue: [
        { speaker: "A", text: "Kita sudah selesai semua seksi UKBI. Menurutmu bagian mana yang paling sulit?", trans: "我们完成了UKBI所有部分。你觉得哪部分最难？" },
        { speaker: "B", text: "Bagian tata bahasa sih. Soalnya banyak distraktor yang mirip.", trans: "语法部分吧。题目里很多相似的干扰项。" },
        { speaker: "A", text: "Iya, apalagi yang ngetes kata depan kayak terhadap. Sering ketuker.", trans: "是的，特别是考介词如 terhadap 的题。经常搞混。" },
        { speaker: "B", text: "Kalau aku, bagian dengar yang nomor hitungan lama itu bikin bingung.", trans: "对我来说，听力里那个计算时长的题让人困惑。" },
        { speaker: "A", text: "Oh iya, dari jam 09.00 sampai 16.00 itu tujuh jam tapi jawabannya delapan jam.", trans: "哦对，从9点到16点是七个小时但答案是八个小时。" }
      ]
    }
  ],
  speeches: [
    {
      day: 5,
      title: "写作口语总复盘",
      icon: "📝",
      words: 0, time: 30,
      content: "Hari terakhir kita menyusun karangan tentang hujan buatan dan latihan presentasi lisan. Untuk karangan, penting sekali mengikuti struktur: pendahuluan, isi, dan simpulan.\n\nGunakan kata penghubung yang sudah dipelajari seperti pertama dan dengan demikian. Untuk presentasi, siapkan poin-poin utama di kertas dan bandingkan dua hal secara objektif. Dengan demikian, kamu siap menghadapi semua seksi UKBI.",
      trans: "最后一天我们完成人工降雨作文和演讲练习。写作文最重要的是遵循结构：引言、正文、结论。使用已学的连接词如 pertama 和 dengan demikian。演讲时，在纸上准备好要点并客观地比较两方面。这样一来，你就准备好应对UKBI的所有部分了。"
    }
  ],
  grammar: [
    { name: "三段式结构", detail: "印尼语作文三段式：Paragraf 1 = pendahuluan（引入主题），Paragraf 2 = isi/manfaat（正文/益处），Paragraf 3 = simpulan & harapan（结论与期望）。每段一个中心思想。" },
    { name: "列举 · pertama/kedua/ketiga", detail: "列举论点：Pertama, … Kedua, … Ketiga, …（首先、其次、第三）。也可用于列举原因或方法。写作中让结构更清晰。" },
    { name: "结论 · dengan demikian", detail: "段末结论信号：Dengan demikian, …（因此…）总结前文。同义：Oleh karena itu、Jadi。例：Dengan demikian, hujan buatan sangat penting bagi kehidupan." },
    { name: "因果 · oleh karena itu", detail: "Oleh karena itu = 因此（正式）。用于从论据推出结论。比 jadi 更正式。写作和口语都适用。例：Oleh karena itu, teknologi ini perlu dikembangkan." },
    { name: "建议 · sebaiknya", detail: "Sebaiknya + 动词 = 最好…（建议）。例：Sebaiknya konsumsi kurma dalam porsi yang sesuai.（最好适量食用椰枣。）同义：disarankan untuk。" },
    { name: "期望 · harapan", detail: "表达期望：Harapan ke depan, … / Semoga …（希望…）。用于结尾段展望未来。例：Harapan ke depan, lebih banyak daerah yang dapat memanfaatkan teknologi ini." }
  ],
  examQuiz: {
    title: "Day 5 · 写作口语+总复盘测验",
    passage: day5Passage,
    questions: day5Quiz
  }
};
day5.speeches[0].words = day5.speeches[0].content.split(/\s+/).length;

module.exports = { day3, day4, day5 };
