// C5 Pack1 Content Generator - Main
const fs = require('fs');
const pack = JSON.parse(fs.readFileSync('/root/.openclaw/workspace/agents/UKBI/ukbi_pack1.json', 'utf8'));

const stripPrefix = (opt) => opt.replace(/^[A-D]\.\s*/, '');
const a2i = (letter) => ({A:0,B:1,C:2,D:3})[letter];
function buildQ(q) {
  return { no: q.no, q: q.q, opts: q.opts.map(stripPrefix), a: a2i(q.answer), explain: q.exp };
}

// ==================== EXAM QUIZ ====================
const day1Nos = [1,2,3,6,8,11,13,16,18,20];
const day1Quiz = pack.listening.questions.filter(q=>day1Nos.includes(q.no)).map(buildQ);
const day2Nos = [21,23,24,26,28,30,32,33,36,40];
const day2Quiz = pack.listening.questions.filter(q=>day2Nos.includes(q.no)).map(buildQ);
const day3Nos = [2,4,8,9,10,12,19,20,23,24];
const day3Quiz = pack.grammar.questions.filter(q=>day3Nos.includes(q.no)).map(buildQ);
const w1 = pack.reading.passages[0];
const w2 = pack.reading.passages[1];
const day4Picks = [
  {passage:w1, localNo:1, globalNo:1}, {passage:w1, localNo:3, globalNo:3},
  {passage:w1, localNo:5, globalNo:5}, {passage:w1, localNo:7, globalNo:7},
  {passage:w1, localNo:8, globalNo:8}, {passage:w2, localNo:2, globalNo:10},
  {passage:w2, localNo:3, globalNo:11}, {passage:w2, localNo:5, globalNo:13},
  {passage:w2, localNo:6, globalNo:14}, {passage:w2, localNo:8, globalNo:16},
];
const day4Quiz = day4Picks.map(({passage, localNo, globalNo}) => {
  const q = passage.questions.find(x=>x.no===localNo);
  const bq = buildQ(q); bq.no = globalNo; return bq;
});
const day5Quiz = [
  buildQ(pack.listening.questions.find(x=>x.no===5)),
  buildQ(pack.listening.questions.find(x=>x.no===15)),
  buildQ(pack.grammar.questions.find(x=>x.no===3)),
  buildQ(pack.grammar.questions.find(x=>x.no===14)),
  buildQ(pack.grammar.questions.find(x=>x.no===18)),
  (()=>{const q=pack.reading.passages[2].questions.find(x=>x.no===3);const b=buildQ(q);b.no=19;return b;})(),
  (()=>{const q=pack.reading.passages[3].questions.find(x=>x.no===4);const b=buildQ(q);b.no=28;return b;})(),
  (()=>{const q=pack.reading.passages[4].questions.find(x=>x.no===3);const b=buildQ(q);b.no=35;return b;})(),
  (()=>{const q=pack.reading.passages[4].questions.find(x=>x.no===6);const b=buildQ(q);b.no=38;return b;})(),
  buildQ(pack.grammar.questions.find(x=>x.no===25)),
];

// ==================== PASSAGES ====================
const tr = pack.listening.transcripts;
const day1Passage = {
  title: 'Percakapan 1-4 · Kantin, Kelas, Kantor Hukum & Ruang Rapat',
  text: tr.filter(t=>t.id.includes('dialog')).map(t=>t.text).join('\n\n---\n\n')
};
const day2Passage = {
  title: 'Teks 1-4 · Kabar Pagi, Masyarakat Baduy, Pengumuman Ujian & Museum Geologi',
  text: tr.filter(t=>t.id.includes('monolog')).map(t=>t.text).join('\n\n---\n\n')
};
const day3Passage = {
  title: 'Seksi II · Memahami Tata Bahasa dan Kosakata',
  text: pack.grammar.instructions
};
const day4Passage = {
  title: w1.title + ' & ' + w2.title,
  text: w1.text + '\n\n---\n\n' + w2.text
};
const day5Passage = {
  title: 'Seksi IV & V · Menyunting Teks Karangan & Teks Lisan',
  text: pack.writing.instructions + '\n\n---\n\n' + pack.speaking.instructions
};

// ==================== DAY 1 ====================
const day1 = {
  vocab: [
    ["pesan", "点餐；订购", "/pə.ˈsan/"],
    ["dokumenter", "纪录片", "/do.ku.men.ˈtɛr/"],
    ["mempresentasikan", "展示；演示", "/məm.pre.sen.ˈta.si.kan/"],
    ["berkonsultasi", "咨询；商量", "/bər.kon.sul.ˈta.si/"],
    ["kasus", "案例；案件", "/ˈka.sus/"],
    ["penggelapan", "挪用；侵吞", "/pəŋ.ɡə.ˈla.pan/"],
    ["transfer", "转账", "/ˈtrans.fɛr/"],
    ["pelatihan", "培训", "/pə.la.ti.ˈhan/"],
    ["penjualan", "销售；销量", "/pən.dʒu.a.ˈlan/"],
    ["uang", "钱", "/u.ˈaŋ/"]
  ],
  scenes: [
    {
      title: "食堂点餐 · Pesan Makanan di Kantin",
      icon: "🍽️",
      dialogue: [
        { speaker: "A", text: "Selamat siang, Pak. Saya mau pesan ayam goreng dan segelas es teh manis.", trans: "中午好，先生。我要点炸鸡和一杯甜冰茶。" },
        { speaker: "B", text: "Silakan duduk dulu, Bu. Ini nomor pesanannya.", trans: "请先坐，女士。这是您的取餐号。" },
        { speaker: "A", text: "Terima kasih, Pak. Berapa totalnya?", trans: "谢谢，先生。一共多少钱？" },
        { speaker: "B", text: "Total dua puluh lima ribu rupiah.", trans: "总共两万五千印尼盾。" },
        { speaker: "A", text: "Baik, ini uangnya. Samaan saja, ya, Pak.", trans: "好的，给您钱。不用找了，先生。" }
      ]
    },
    {
      title: "法律咨询 · Konsultasi Hukum",
      icon: "⚖️",
      dialogue: [
        { speaker: "A", text: "Pak, saya ingin berkonsultasi tentang kasus penggelapan dana perusahaan.", trans: "先生，我想咨询关于公司资金挪用的案件。" },
        { speaker: "B", text: "Baik, silakan dijelaskan detail kejadiannya.", trans: "好的，请详细说明事情经过。" },
        { speaker: "A", text: "Kejadiannya sekitar tiga bulan lalu. Dananya mencapai lima ratus juta rupiah.", trans: "事情大约发生在三个月前。涉案金额达五亿印尼盾。" },
        { speaker: "B", text: "Apakah ada bukti transaksi yang bisa kami tinjau?", trans: "有没有可以查看的交易证据？" },
        { speaker: "A", text: "Ada, saya membawa fotokopi bukti transfer dan catatan keuangan perusahaan.", trans: "有的，我带了转账凭证复印件和公司财务记录。" }
      ]
    },
    {
      title: "商务会议 · Rapat Kantor",
      icon: "📊",
      dialogue: [
        { speaker: "A", text: "Kita perlu membahas rencana ekspansi pasar ke wilayah timur Indonesia tahun depan.", trans: "我们需要讨论明年向印尼东部市场扩张的计划。" },
        { speaker: "B", text: "Setuju, Pak. Data penjualan kita di wilayah barat sudah menunjukkan tren positif.", trans: "同意，先生。我们在西部地区的销售数据已显示积极趋势。" },
        { speaker: "A", text: "Bagaimana dengan kesiapan tim pemasaran kita?", trans: "我们的营销团队准备得怎么样了？" },
        { speaker: "B", text: "Tim sudah siap, tapi kita perlu pelatihan tambahan tentang budaya lokal.", trans: "团队已准备好，但我们需要关于当地文化的额外培训。" },
        { speaker: "A", text: "Baik, saya akan mengatur jadwal pelatihan minggu depan. Pastikan anggaran disiapkan.", trans: "好的，我下周会安排培训时间表。请确保预算已准备好。" }
      ]
    }
  ],
  speeches: [
    {
      day: 1,
      title: "听力对话精要",
      icon: "🎧",
      words: 0, time: 30,
      content: "Percakapan hari ini mencakup empat situasi: pesan makanan di kantin, diskusi kelas tentang film dokumenter, konsultasi hukum tentang kasus penggelapan dana, dan rapat kantor tentang ekspansi pasar.\n\nPerhatikan kata kunci seperti total, transfer, dan pelatihan. Setiap percakapan punya detail penting yang sering jadi soal: harga, waktu, bukti, dan langkah selanjutnya.",
      trans: "今天的对话涵盖四个场景：在食堂点餐、课堂讨论纪录片、法律咨询资金挪用案件、以及办公室市场扩张会议。注意关键词如总额、转账、培训。每段对话都有常考的重要细节：价格、时间、证据和后续步骤。"
    }
  ],
  grammar: [
    { name: "数字表达 · Bilangan", detail: "印尼语数字：ribu（千）、juta（百万）、ratus（百）。例：dua puluh lima ribu（25,000）、lima ratus juta（500,000,000）。听力中数字是高频考点，注意区分 puluh（十）和 ribu（千）。" },
    { name: "点餐句型 · Saya mau pesan…", detail: "在餐厅/食堂点餐：Saya mau pesan + 食物（我要点…）。更礼貌：Saya ingin memesan…。回答价格用 Total + 金额。" },
    { name: "敬语 Pak/Bu", detail: "对男性长辈/尊称用 Pak（先生），女性用 Bu（女士/太太）。在服务业、商务场合必用。例：Selamat siang, Pak. / Silakan duduk dulu, Bu." },
    { name: "被动语态 · di- 前缀", detail: "akan diantar = 将被送来；dijadwalkan = 被安排。印尼语被动用 di- + 动词词根。例：Pesanan akan diantar ke meja.（餐点会被送到桌上。）" },
    { name: "时间表达 · pukul vs jam", detail: "正式时间用 pukul + 数字（pukul 09.00），口语可用 jam。区间：mulai pukul… hingga…（从…点到…）。minggu depan = 下周，tahun depan = 明年。" },
    { name: "建议与请求 · Silakan / Pastikan", detail: "Silakan + 动词 = 请…（礼貌邀请）。Pastikan + 从句 = 确保…。例：Silakan duduk dulu.（请先坐。）Pastikan anggaran disiapkan.（确保预算准备好。）" }
  ],
  examQuiz: {
    title: "Day 1 · 听力对话测验 (Percakapan 1-4)",
    passage: day1Passage,
    questions: day1Quiz
  }
};
// Fix speech word count
day1.speeches[0].words = day1.speeches[0].content.split(/\s+/).length;

// ==================== DAY 2 ====================
const day2 = {
  vocab: [
    ["pemadaman", "断供；中断", "/pə.ma.da.ˈman/"],
    ["pengumuman", "公告；通知", "/pə.ŋu.ˈmu.man/"],
    ["tradisi", "传统", "/tra.ˈdi.si/"],
    ["adat", "习俗；惯例", "/ˈa.dat/"],
    ["larangan", "禁令；禁止", "/la.ˈra.ŋan/"],
    ["polusi", "污染", "/po.ˈlu.si/"],
    ["pertanian", "农业", "/pər.ta.ni.ˈan/"],
    ["pupuk", "肥料", "/ˈpu.puk/"],
    ["mahasiswa", "大学生", "/ma.has.ˈsi.wa/"],
    ["fosil", "化石", "/ˈfo.sil/"]
  ],
  scenes: [
    {
      title: "广播通知 · Pengumuman Radio",
      icon: "📻",
      dialogue: [
        { speaker: "A", text: "Selamat pagi pendengar. Kembali lagi dalam program Kabar Pagi Nusantara.", trans: "听众朋友们早上好。欢迎回到《群岛早间新闻》节目。" },
        { speaker: "B", text: "Kami akan memberikan informasi tentang jadwal pemeliharaan sistem pasokan air bersih.", trans: "我们将提供关于清洁供水系统维护时间表的信息。" },
        { speaker: "A", text: "Mulai tanggal 15 hingga 20 Juni, akan dilakukan pemadaman pipa utama di beberapa titik.", trans: "从6月15日至20日，将在多个点位进行主管道停水。" },
        { speaker: "B", text: "Kepada warga di wilayah tersebut, kami menyarankan untuk mengisi cadangan air bersih.", trans: "建议该区域的居民储备清洁用水。" },
        { speaker: "A", text: "Kami memohon maaf atas ketidaknyamanan ini dan terima kasih atas pengertiannya.", trans: "对由此带来的不便我们深表歉意，感谢您的理解。" }
      ]
    },
    {
      title: "校园公告 · Pengumuman Kampus",
      icon: "📋",
      dialogue: [
        { speaker: "A", text: "Kepada seluruh mahasiswa Fakultas Teknik, kami sampaikan pengumuman tentang perubahan jadwal ujian.", trans: "致全体工程学院学生，我们发布关于考试时间表变更的通知。" },
        { speaker: "B", text: "Ujian yang semula dijadwalkan tanggal 25 Juni ditunda menjadi 2 Juli.", trans: "原定于6月25日的考试推迟至7月2日。" },
        { speaker: "A", text: "Penundaan ini disebabkan oleh kegiatan akreditasi program studi yang harus diikuti seluruh dosen.", trans: "此次推迟是由于全体教师必须参加的专业认证活动。" },
        { speaker: "B", text: "Mahasiswa diminta tetap mempersiapkan diri dengan baik sesuai silabus mata kuliah.", trans: "要求学生按照课程大纲继续认真备考。" },
        { speaker: "A", text: "Perubahan ini berlaku untuk semua program studi tanpa terkecuali. Terima kasih atas kerja samanya.", trans: "此变更适用于所有专业，无一例外。感谢您的配合。" }
      ]
    },
    {
      title: "博物馆导览 · Tur Museum",
      icon: "🏛️",
      dialogue: [
        { speaker: "A", text: "Selamat datang di Museum Geologi Bandung. Silakan ikuti saya ke bagian depan museum.", trans: "欢迎来到万隆地质博物馆。请随我来到博物馆前厅。" },
        { speaker: "B", text: "Anda akan melihat dua diorama utama yang menampilkan kondisi geologi Indonesia.", trans: "您将看到展示印尼地质状况的两个主要透视模型。" },
        { speaker: "A", text: "Diorama pertama menjelaskan proses terbentuknya gunung api.", trans: "第一个透视模型解释火山的形成过程。" },
        { speaker: "B", text: "Di ruang utama, Anda akan menemukan koleksi fosil hewan purba seperti fosil gajah dan badak.", trans: "在主展厅，您将发现远古动物化石藏品，如大象和犀牛化石。" },
        { speaker: "A", text: "Museum buka setiap hari Selasa sampai Minggu, mulai pukul 09.00 hingga 15.30 WIB.", trans: "博物馆每周二至周日开放，时间从上午9点到下午3点30分。" }
      ]
    }
  ],
  speeches: [
    {
      day: 2,
      title: "听力独白精要",
      icon: "📢",
      words: 0, time: 30,
      content: "Teks hari ini terdiri atas empat monolog: pengumuman pemadaman air, tradisi masyarakat Baduy, pengumuman penundaan ujian, dan deskripsi Museum Geologi Bandung.\n\nPerhatikan struktur setiap teks: pembuka, isi utama, dan penutup. Kata kunci seperti tradisi, larangan, fosil, dan pengumuman sering muncul dalam soal. Latih telinga Anda untuk menangkap tanggal, nama tempat, dan urutan peristiwa dengan baik.",
      trans: "今天的文本由四篇独白组成：停水通知、巴杜依族传统、考试延期公告和万隆地质博物馆介绍。注意每篇文本的结构：开头、主体和结尾。tradisi、larangan、fosil、pengumuman 等关键词常在考题中出现。训练耳朵捕捉日期、地点名称和事件顺序。"
    }
  ],
  grammar: [
    { name: "日期表达 · Tanggal & Waktu", detail: "日期：tanggal 15 (Juni) = 6月15日。区间：mulai tanggal… hingga…（从…日至…日）。时刻：pukul 09.00 hingga 16.00 WIB。注意 dari… sampai… 和 mulai… hingga… 都可以表示范围。" },
    { name: "正式被动 · di- + 动词", detail: "公告中大量使用被动语态：akan dilakukan（将进行）、ditunda（被推迟）、disebabkan（由…引起）、diperbolehkan（被允许）。这是正式印尼语的标志。" },
    { name: "建议句型 · menyarankan untuk", detail: "kami menyarankan untuk + 动词 = 我们建议…。更正式：disarankan agar + 从句。例：Kami menyarankan untuk mengisi cadangan air.（我们建议储备水。）" },
    { name: "道歉表达 · memohon maaf", detail: "Kami memohon maaf atas + 名词 = 我们为…深表歉意。常见搭配：memohon maaf atas ketidaknyamanan / kesalahan。回答：Tidak apa-apa. / Terima kasih。" },
    { name: "方位表达 · bagian depan / belakang", detail: "di bagian depan = 在前部，di ruang utama = 在主厅，di bagian belakang = 在后部，ke dalam = 进入。方位词是博物馆/导览类听力常考点。" },
    { name: "因果连词 · disebabkan oleh", detail: "Penundaan disebabkan oleh + 名词 = 推迟是由…引起的。同义：karena + 从句。例：Penundaan ini disebabkan oleh kegiatan akreditasi.（推迟是由认证活动引起的。）" }
  ],
  examQuiz: {
    title: "Day 2 · 听力独白测验 (Teks 1-4)",
    passage: day2Passage,
    questions: day2Quiz
  }
};
day2.speeches[0].words = day2.speeches[0].content.split(/\s+/).length;

module.exports = { day1, day2, day1Passage, day2Passage, day3Passage, day4Passage, day5Passage, day3Quiz, day4Quiz, day5Quiz, w1, w2, pack };
