// writingModel + bitEntries + final assembly
const fs = require('fs');
const { day1, day2 } = require('./gen_main.js');
const { day3, day4, day5 } = require('./gen_days345.js');

// ==================== WRITING MODEL ====================
const wp1 = "Hujan buatan adalah salah satu teknologi yang digunakan untuk membuat turun hujan secara buatan. Caranya, zat tertentu disebar ke awan dengan pesawat khusus agar awan menghasilkan hujan. Teknologi ini mulai banyak digunakan di Indonesia ketika musim kemarau berlangsung lama dan banyak daerah mengalami kekeringan. Air sangat penting bagi kehidupan manusia, baik untuk minum, memasak, maupun menanam tanaman. Oleh karena itu, ketika hujan tidak turun dalam waktu lama, hujan buatan menjadi salah satu solusi yang baik.";
const wp2 = "Hujan buatan mempunyai banyak manfaat penting bagi kehidupan. Pertama, hujan buatan dapat membantu mengatasi kekeringan sehingga petani tetap bisa menanam tanaman dan hasil panen tetap baik. Kedua, hujan buatan dapat membersihkan udara dari debu dan asap sehingga udara terasa lebih bersih dan segar. Ketiga, hujan buatan dapat mencegah kebakaran hutan dan lahan yang sering terjadi saat musim kemarau panjang. Selain itu, hujan buatan juga dapat meningkatkan ketersediaan air bersih untuk kebutuhan masyarakat sehari-hari.";
const wp3 = "Dengan demikian, hujan buatan merupakan teknologi yang sangat penting dan bermanfaat bagi kehidupan. Teknologi ini dapat membantu mengatasi berbagai masalah yang disebabkan oleh kekeringan. Oleh karena itu, hujan buatan perlu terus dikembangkan agar lebih efektif dan ramah lingkungan. Harapan ke depan, lebih banyak daerah di Indonesia yang dapat memanfaatkan hujan buatan untuk mengatasi masalah kekeringan dan meningkatkan kesejahteraan masyarakat.";

const writingModel = {
  paragraphs: [wp1, wp2, wp3],
  wordCount: [wp1, wp2, wp3].map(p => p.split(/\s+/).length).reduce((a,b)=>a+b, 0)
};
console.log('Writing model wordCount:', writingModel.wordCount);

// ==================== BIT ENTRIES ====================
// Only NEW words (not in existing bitVocabDB)
const bitEntries = [
  // Day1 (8 new)
  { word:"dokumenter", ipa:"/do.ku.men.ˈtɛr/", pos:"n", root:"dokumen", cn:"纪录片", en:"documentary",
    forms:[{form:"dokumenter",pos:"n",mean:"纪录片"}], examples:[{scene:"课堂",id:"Kita akan menonton film dokumenter tentang kehidupan satwa.",cn:"（我们将观看关于野生动物生活的纪录片。）"},{scene:"日常",id:"Dokumenter itu sangat menarik dan informatif.",cn:"（那部纪录片非常有趣且信息量大。）"}],
    synonyms:["film nonfiksi"], antonyms:["film fiksi"] },
  { word:"mempresentasikan", ipa:"/məm.pre.sen.ˈta.si.kan/", pos:"v", root:"presentasi", cn:"展示；演示", en:"to present",
    forms:[{form:"presentasi",pos:"n",mean:"展示；演示"},{form:"mempresentasikan",pos:"v",mean:"展示；演示"},{form:"dipresentasikan",pos:"v",mean:"被展示"},{form:"presenter",pos:"n",mean:"主持人；演示者"}],
    examples:[{scene:"课堂",id:"Kalian akan mempresentasikan ringkasan di depan kelas minggu depan.",cn:"（你们下周将在全班面前展示摘要。）"},{scene:"商务",id:"Dia akan mempresentasikan hasil penelitian di konferensi.",cn:"（她将在会议上展示研究成果。）"}],
    synonyms:["menampilkan","memperkenalkan"], antonyms:["menyembunyikan"] },
  { word:"berkonsultasi", ipa:"/bər.kon.sul.ˈta.si/", pos:"v", root:"konsultasi", cn:"咨询；商量", en:"to consult",
    forms:[{form:"konsultasi",pos:"n",mean:"咨询"},{form:"berkonsultasi",pos:"v",mean:"咨询；商量"},{form:"konsultan",pos:"n",mean:"顾问"}],
    examples:[{scene:"律所",id:"Saya ingin berkonsultasi tentang kasus penggelapan dana perusahaan.",cn:"（我想咨询关于公司资金挪用的案件。）"},{scene:"医院",id:"Ibu hamil disarankan berkonsultasi dengan dokter dulu.",cn:"（建议孕妇先咨询医生。）"}],
    synonyms:["berdiskusi","bertanya"], antonyms:[""] },
  { word:"kasus", ipa:"/ˈka.sus/", pos:"n", root:"kasus", cn:"案例；案件", en:"case",
    forms:[{form:"kasus",pos:"n",mean:"案例；案件"}], examples:[{scene:"法律",id:"Kasus penggelapan dana itu masih diselidiki oleh kepolisian.",cn:"（资金挪用案件仍在警方调查中。）"},{scene:"新闻",id:"Kasus kebakaran hutan sering terjadi saat musim kemarau.",cn:"（森林火灾案件经常发生在旱季。）"}],
    synonyms:["perkara","persoalan"], antonyms:[""] },
  { word:"penggelapan", ipa:"/pəŋ.ɡə.ˈla.pan/", pos:"n", root:"gelap", cn:"挪用；侵吞", en:"embezzlement",
    forms:[{form:"gelap",pos:"adj",mean:"黑暗；暗中"},{form:"menggelapkan",pos:"v",mean:"挪用；侵吞"},{form:"penggelapan",pos:"n",mean:"挪用；侵吞"},{form:"digelapkan",pos:"v",mean:"被挪用"}],
    examples:[{scene:"法律",id:"Dana perusahaan digelapkan oleh oknum yang tidak bertanggung jawab.",cn:"（公司资金被不负责任的人挪用了。）"},{scene:"新闻",id:"Kasus penggelapan dana itu melibatkan jumlah yang sangat besar.",cn:"（那起资金挪用案涉及金额巨大。）"}],
    synonyms:["penyalahgunaan","penipuan"], antonyms:["kepedulian"] },
  { word:"transfer", ipa:"/ˈtrans.fɛr/", pos:"v/n", root:"transfer", cn:"转账；转移", en:"transfer",
    forms:[{form:"transfer",pos:"v/n",mean:"转账；转移"},{form:"mentransfer",pos:"v",mean:"转账"},{form:"ditransfer",pos:"v",mean:"被转账"}],
    examples:[{scene:"银行",id:"Saya membawa fotokopi bukti transfer untuk konsultasi hukum.",cn:"（我带了转账凭证复印件来做法律咨询。）"},{scene:"商务",id:"Silakan transfer uangnya ke rekening perusahaan.",cn:"（请将款项转到公司账户。）"}],
    synonyms:["mengirim","pindah"], antonyms:[""] },
  { word:"pelatihan", ipa:"/pə.la.ti.ˈhan/", pos:"n", root:"latih", cn:"培训", en:"training",
    forms:[{form:"latih",pos:"v",mean:"训练"},{form:"melatih",pos:"v",mean:"训练；培训"},{form:"pelatihan",pos:"n",mean:"培训"},{form:"pelatih",pos:"n",mean:"教练"},{form:"terlatih",pos:"adj",mean:"训练有素的"}],
    examples:[{scene:"商务",id:"Kita perlu pelatihan tambahan tentang budaya lokal.",cn:"（我们需要关于当地文化的额外培训。）"},{scene:"公司",id:"Perusahaan mengadakan pelatihan keamanan kerja setiap tahun.",cn:"（公司每年举办工作安全培训。）"}],
    synonyms:["training","latihan"], antonyms:[""] },
  { word:"penjualan", ipa:"/pən.dʒu.a.ˈlan/", pos:"n", root:"jual", cn:"销售；销量", en:"sales",
    forms:[{form:"jual",pos:"v",mean:"卖"},{form:"menjual",pos:"v",mean:"出售"},{form:"penjualan",pos:"n",mean:"销售；销量"},{form:"penjual",pos:"n",mean:"卖家"}],
    examples:[{scene:"商务",id:"Data penjualan kita di wilayah barat menunjukkan tren positif.",cn:"（我们在西部地区的销售数据显示积极趋势。）"},{scene:"日常",id:"Penjualan produk itu meningkat pesat bulan ini.",cn:"（那个产品本月销量大幅增长。）"}],
    synonyms:["penjualan","omzet"], antonyms:["pembelian"] },

  // Day2 (9 new)
  { word:"pemadaman", ipa:"/pə.ma.da.ˈman/", pos:"n", root:"padam", cn:"断供；中断；熄灭", en:"shutdown; blackout",
    forms:[{form:"padam",pos:"v/adj",mean:"熄灭；中断"},{form:"memadamkan",pos:"v",mean:"熄灭"},{form:"pemadaman",pos:"n",mean:"断供；中断"}],
    examples:[{scene:"通知",id:"Akan dilakukan pemadaman pipa utama dari tanggal 15 hingga 20 Juni.",cn:"（将于6月15日至20日进行主管道停水。）"},{scene:"新闻",id:"Pemadaman listrik itu berlangsung selama enam jam.",cn:"（停电持续了六个小时。）"}],
    synonyms:["penghentian","pemutusan"], antonyms:["pengoperasian"] },
  { word:"tradisi", ipa:"/tra.ˈdi.si/", pos:"n", root:"tradisi", cn:"传统", en:"tradition",
    forms:[{form:"tradisi",pos:"n",mean:"传统"},{form:"tradisional",pos:"adj",mean:"传统的"}],
    examples:[{scene:"文化",id:"Masyarakat Baduy memiliki tradisi unik dalam menjaga kelestarian alam.",cn:"（巴杜依族在保护自然方面有着独特的传统。）"},{scene:"日常",id:"Tradisi ini telah diwariskan turun-temurun selama ratusan tahun.",cn:"（这一传统已世代相传数百年。）"}],
    synonyms:["adat","kebiasaan"], antonyms:["inovasi"] },
  { word:"adat", ipa:"/ˈa.dat/", pos:"n", root:"adat", cn:"习俗；惯例", en:"custom; tradition",
    forms:[{form:"adat",pos:"n",mean:"习俗"},{form:"beradat",pos:"v",mean:"遵守习俗"}],
    examples:[{scene:"文化",id:"Mereka memiliki aturan adat yang ketat tentang pengelolaan sumber daya alam.",cn:"（他们关于自然资源管理有着严格的习俗规定。）"},{scene:"对话",id:"Di kampung itu, adat istiadat masih dijaga dengan baik.",cn:"（在那个村庄，风俗习惯仍被完好保留。）"}],
    synonyms:["tradisi","kebiasaan"], antonyms:[""] },
  { word:"larangan", ipa:"/la.ˈra.ŋan/", pos:"n", root:"larang", cn:"禁令；禁止", en:"prohibition; ban",
    forms:[{form:"larang",pos:"v",mean:"禁止"},{form:"melarang",pos:"v",mean:"禁止"},{form:"larangan",pos:"n",mean:"禁令"},{form:"terlarang",pos:"adj",mean:"被禁止的"}],
    examples:[{scene:"文化",id:"Salah satu aturan yang paling dikenal adalah larangan menggunakan kendaraan bermotor.",cn:"（最著名的规定之一是禁止使用机动车辆。）"},{scene:"日常",id:"Ada larangan merokok di area ini.",cn:"（此区域有禁烟令。）"}],
    synonyms:["larangan","pantangan"], antonyms:["izin","kewajiban"] },
  { word:"polusi", ipa:"/po.ˈlu.si/", pos:"n", root:"polusi", cn:"污染", en:"pollution",
    forms:[{form:"polusi",pos:"n",mean:"污染"},{form:"mencemari",pos:"v",mean:"污染"},{form:"tercemar",pos:"adj",mean:"被污染的"}],
    examples:[{scene:"环保",id:"Larangan itu bertujuan mengurangi dampak polusi udara.",cn:"（该禁令旨在减少空气污染的影响。）"},{scene:"新闻",id:"Polusi udara di kota besar semakin parah.",cn:"（大城市的空气污染日益严重。）"}],
    synonyms:["pencemaran","kontaminasi"], antonyms:["kebersihan"] },
  { word:"pertanian", ipa:"/pər.ta.ni.ˈan/", pos:"n", root:"tani", cn:"农业", en:"agriculture; farming",
    forms:[{form:"tani",pos:"n/v",mean:"农夫；务农"},{form:"petani",pos:"n",mean:"农民"},{form:"pertanian",pos:"n",mean:"农业"},{form:"menanam",pos:"v",mean:"种植"}],
    examples:[{scene:"农业",id:"Mereka menerapkan sistem pertanian tradisional yang ramah lingkungan.",cn:"（他们采用环保的传统农业系统。）"},{scene:"商务",id:"Pertanian adalah sektor penting bagi ekonomi Indonesia.",cn:"（农业是印尼经济的重要部门。）"}],
    synonyms:["perkebunan","agrikultur"], antonyms:["industri"] },
  { word:"pupuk", ipa:"/ˈpu.puk/", pos:"n", root:"pupuk", cn:"肥料", en:"fertilizer",
    forms:[{form:"pupuk",pos:"n",mean:"肥料"},{form:"memupuk",pos:"v",mean:"施肥"},{form:"berpupuk",pos:"v",mean:"施了肥"}],
    examples:[{scene:"农业",id:"Mereka menggunakan pupuk alami dari daun kering dan kotoran hewan.",cn:"（他们使用来自枯叶和动物粪便的天然肥料。）"},{scene:"日常",id:"Tanaman itu tumbuh subur karena dipupuk secara rutin.",cn:"（那株植物因定期施肥而长得茂盛。）"}],
    synonyms:["pupuk"], antonyms:[""] },
  { word:"mahasiswa", ipa:"/ma.has.ˈsi.wa/", pos:"n", root:"siswa", cn:"大学生", en:"university student",
    forms:[{form:"siswa",pos:"n",mean:"学生"},{form:"mahasiswa",pos:"n",mean:"大学生"},{form:"mahasiswi",pos:"n",mean:"女大学生"},{form:"belajar",pos:"v",mean:"学习"}],
    examples:[{scene:"校园",id:"Kepada seluruh mahasiswa Fakultas Teknik, kami sampaikan pengumuman.",cn:"（致全体工程学院学生，我们发布通知。）"},{scene:"日常",id:"Mahasiswa itu sedang mempersiapkan ujian akhir semester.",cn:"（那个大学生正在准备期末考试。）"}],
    synonyms:["pelajar","siswa"], antonyms:["dosen","guru"] },
  { word:"fosil", ipa:"/ˈfo.sil/", pos:"n", root:"fosil", cn:"化石", en:"fossil",
    forms:[{form:"fosil",pos:"n",mean:"化石"},{form:"mengfosilkan",pos:"v",mean:"使化石化"}],
    examples:[{scene:"博物馆",id:"Di ruang utama, Anda akan menemukan koleksi fosil hewan purba.",cn:"（在主展厅，您将发现远古动物化石藏品。）"},{scene:"科学",id:"Fosil gajah purba itu menarik perhatian pengunjung museum.",cn:"（远古大象化石吸引了博物馆参观者的注意。）"}],
    synonyms:["sisa purba"], antonyms:[""] },

  // Day3 (6 new)
  { word:"jarang", ipa:"/dʒa.ˈraŋ/", pos:"adv/adj", root:"jarang", cn:"很少；不常；稀疏", en:"rarely; seldom",
    forms:[{form:"jarang",pos:"adv/adj",mean:"很少；稀疏"},{form:"kejarangjangan",pos:"n",mean:"稀有性"}],
    examples:[{scene:"日常",id:"Mereka jarang main bola setiap hari Minggu.",cn:"（他们不常在每个星期天踢球。）"},{scene:"描述",id:"Rambutnya jarang dan tipis.",cn:"（他的头发稀疏而细。）"}],
    synonyms:["kadang","tidak sering"], antonyms:["sering","selalu"] },
  { word:"kadang-kadang", ipa:"/ka.ˈdaŋ.ka.ˈdaŋ/", pos:"adv", root:"kadang", cn:"有时；偶尔", en:"sometimes; occasionally",
    forms:[{form:"kadang",pos:"adv",mean:"有时"},{form:"kadang-kadang",pos:"adv",mean:"有时；偶尔"},{form:"sekali-sekali",pos:"adv",mean:"偶尔"}],
    examples:[{scene:"日常",id:"Mereka kadang-kadang main bola setiap hari Minggu.",cn:"（他们有时在每个星期天踢球。）"},{scene:"对话",id:"Saya kadang-kadang pergi ke kantor dengan berjalan kaki.",cn:"（我有时步行去上班。）"}],
    synonyms:["kadang","sekali-sekali"], antonyms:["selalu","sering"] },
  { word:"berprestasi", ipa:"/bər.pre.ˈsta.si/", pos:"v", root:"prestasi", cn:"取得成绩；表现优秀", en:"to achieve; excel",
    forms:[{form:"prestasi",pos:"n",mean:"成绩；成就"},{form:"berprestasi",pos:"v",mean:"取得成绩"},{form:"berprestasi tinggi",pos:"短语",mean:"取得优异成绩"}],
    examples:[{scene:"教育",id:"Kami berharap dia bisa berprestasi dengan baik dalam ujian ini.",cn:"（我们希望他能在这次考试中取得好成绩。）"},{scene:"工作",id:"Dia adalah karyawan yang berprestasi tinggi.",cn:"（他是一名表现优异的员工。）"}],
    synonyms:["berhasil","sukses"], antonyms:["gagal"] },
  { word:"diterbitkan", ipa:"/di.tər.ˈbit.kan/", pos:"v", root:"terbit", cn:"被出版；被发行", en:"to be published",
    forms:[{form:"terbit",pos:"v",mean:"升起；出版"},{form:"menerbitkan",pos:"v",mean:"出版"},{form:"diterbitkan",pos:"v",mean:"被出版"},{form:"penerbit",pos:"n",mean:"出版商"},{form:"penerbitan",pos:"n",mean:"出版业"}],
    examples:[{scene:"出版",id:"Buku itu diterbitkan oleh penerbit terkenal di Jakarta.",cn:"（那本书由雅加达著名出版社出版。）"},{scene:"新闻",id:"Majalah ini diterbitkan setiap bulan.",cn:"（这本杂志每月出版。）"}],
    synonyms:["dikeluarkan","dicetak"], antonyms:["ditarik"] },
  { word:"menjadikan", ipa:"/mən.dʒa.ˈdi.kan/", pos:"v", root:"jadi", cn:"使成为；使变成", en:"to make; to turn into",
    forms:[{form:"jadi",pos:"v/adj",mean:"变成；成为"},{form:"menjadi",pos:"v",mean:"成为"},{form:"menjadikan",pos:"v",mean:"使成为"},{form:"dijadikan",pos:"v",mean:"被变成"}],
    examples:[{scene:"教育",id:"Latihan yang rutin menjadikan dia mahir berbahasa Indonesia.",cn:"（规律练习使他精通印尼语。）"},{scene:"商务",id:"Kami ingin menjadikan perusahaan ini lebih efisien.",cn:"（我们想让这家公司更高效。）"}],
    synonyms:["membuat","mengubah"], antonyms:["membatalkan"] },
  { word:"menjuarai", ipa:"/mən.dʒu.a.ˈrai/", pos:"v", root:"juara", cn:"夺冠；赢得冠军", en:"to win (championship)",
    forms:[{form:"juara",pos:"n",mean:"冠军"},{form:"menjuarai",pos:"v",mean:"夺冠；赢得"},{form:"dijuarai",pos:"v",mean:"被赢得"},{form:"kejuaraan",pos:"n",mean:"锦标赛"}],
    examples:[{scene:"体育",id:"Tim kita berhasil menjuarai kompetisi itu.",cn:"（我们队成功赢得了那场比赛的冠军。）"},{scene:"学校",id:"Dia menjuarai lomba pidato tingkat nasional.",cn:"（她赢得了全国演讲比赛冠军。）"}],
    synonyms:["memenangkan","menang"], antonyms:["kalah"] },

  // Day4 (8 new)
  { word:"melambangkan", ipa:"/mə.lam.ˈbaŋ.kan/", pos:"v", root:"lambang", cn:"象征；代表", en:"to symbolize; represent",
    forms:[{form:"lambang",pos:"n",mean:"象征；标志"},{form:"melambangkan",pos:"v",mean:"象征"},{form:"dilambangkan",pos:"v",mean:"被象征"},{form:"lambangnya",pos:"n",mean:"它的象征"}],
    examples:[{scene:"文化",id:"Warna biru melambangkan ketenangan dan kepercayaan.",cn:"（蓝色象征平静和信任。）"},{scene:"设计",id:"Batik sogan melambangkan kemakmuran dalam budaya Jawa.",cn:"（梭甘蜡染在爪哇文化中象征繁荣。）"}],
    synonyms:["mewakili","menandakan"], antonyms:[""] },
  { word:"merangsang", ipa:"/mə.ˈraŋ.saŋ/", pos:"v", root:"rangsang", cn:"刺激；激发", en:"to stimulate",
    forms:[{form:"rangsang",pos:"n/v",mean:"刺激"},{form:"merangsang",pos:"v",mean:"刺激；激发"},{form:"dirangsang",pos:"v",mean:"被刺激"},{form:"rangsangan",pos:"n",mean:"刺激物"}],
    examples:[{scene:"营销",id:"Warna merah dan kuning dapat merangsang nafsu makan.",cn:"（红色和黄色能刺激食欲。）"},{scene:"商业",id:"Iklan itu dirancang untuk merangsang minat konsumen.",cn:"（那个广告旨在激发消费者兴趣。）"}],
    synonyms:["memicu","menggerakkan"], antonyms:["menenangkan","mematikan"] },
  { word:"kemakmuran", ipa:"/kə.mak.ˈmu.ran/", pos:"n", root:"makmur", cn:"繁荣；富足", en:"prosperity",
    forms:[{form:"makmur",pos:"adj",mean:"繁荣的"},{form:"kemakmuran",pos:"n",mean:"繁荣"},{form:"memakmurkan",pos:"v",mean:"使繁荣"}],
    examples:[{scene:"文化",id:"Warna kuning keemasan melambangkan kemakmuran.",cn:"（金黄色象征繁荣。）"},{scene:"社会",id:"Kemakmuran negara tergantung pada kesejahteraan rakyatnya.",cn:"（国家的繁荣取决于人民的福祉。）"}],
    synonyms:["kesejahteraan","keberhasilan"], antonyms:["kemiskinan","keterpurukan"] },
  { word:"meredakan", ipa:"/mə.ˈrə.da.kan/", pos:"v", root:"reda", cn:"缓解；减轻；平息", en:"to relieve; alleviate",
    forms:[{form:"reda",pos:"v/adj",mean:"平息；减弱"},{form:"meredakan",pos:"v",mean:"缓解"},{form:"diredakan",pos:"v",mean:"被缓解"},{form:"mereda",pos:"v",mean:"自行平息"}],
    examples:[{scene:"健康",id:"Kencur dapat meredakan batuk dan pilek.",cn:"（高良姜能缓解咳嗽和感冒。）"},{scene:"社会",id:"Pemerintah berusaha meredakan ketegangan di wilayah itu.",cn:"（政府努力缓解该地区的紧张局势。）"}],
    synonyms:["mengurangi","mengobati"], antonyms:["memperparah","memperberat"] },
  { word:"kekebalan", ipa:"/kə.kə.ba.ˈlan/", pos:"n", root:"kebal", cn:"免疫力；防御力", en:"immunity",
    forms:[{form:"kebal",pos:"adj",mean:"免疫的"},{form:"kekebalan",pos:"n",mean:"免疫力"},{form:"dikebalikan",pos:"v",mean:"被免疫"},{form:"mengkebal",pos:"v",mean:"使免疫"}],
    examples:[{scene:"健康",id:"Kencur berpotensi meningkatkan sistem kekebalan tubuh.",cn:"（高良姜有可能增强人体免疫系统。）"},{scene:"日常",id:"Olahraga teratur dapat meningkatkan kekebalan tubuh.",cn:"（规律运动能增强免疫力。）"}],
    synonyms:["imunitas","pertahanan"], antonyms:["kerentanan"] },
  { word:"memungkinkan", ipa:"/mə.mʊ.ˈŋiŋ.kan/", pos:"v", root:"mungkin", cn:"使可能；使能够", en:"to enable; make possible",
    forms:[{form:"mungkin",pos:"adj",mean:"可能"},{form:"memungkinkan",pos:"v",mean:"使可能"},{form:"kemungkinan",pos:"n",mean:"可能性"},{form:"mungkinkah",pos:"adv",mean:"可能吗"}],
    examples:[{scene:"技术",id:"Bukaan lebar memungkinkan lebih banyak cahaya masuk.",cn:"（大光圈使更多光线进入。）"},{scene:"日常",id:"Cuaca cerah memungkinkan kita untuk piknik.",cn:"（晴朗的天气使我们能去野餐。）"}],
    synonyms:["membolehkan","mengizinkan"], antonyms:["melarang","mencegah"] },
  { word:"alami", ipa:"/a.ˈla.mi/", pos:"adj", root:"alam", cn:"天然的；自然的", en:"natural",
    forms:[{form:"alam",pos:"n",mean:"自然"},{form:"alami",pos:"adj",mean:"天然的"},{form:"kealaman",pos:"n",mean:"自然性"}],
    examples:[{scene:"健康",id:"Mereka menggunakan pupuk alami dari daun kering.",cn:"（他们使用来自枯叶的天然肥料。）"},{scene:"食品",id:"Kurma mengandung gula alami yang tinggi.",cn:"（椰枣含有高浓度的天然糖分。）"}],
    synonyms:["asli","naturil"], antonyms:["buatan","artifisial"] },
  { word:"spektrum", ipa:"/ˈspek.trum/", pos:"n", root:"spektrum", cn:"光谱；范围", en:"spectrum",
    forms:[{form:"spektrum",pos:"n",mean:"光谱"},{form:"ber-spektrum",pos:"adj",mean:"有光谱的"}],
    examples:[{scene:"科学",id:"Cahaya putih melewati prisma dan terurai menjadi spektrum warna.",cn:"（白光穿过棱镜并色散成光谱。）"},{scene:"农业",id:"Pemahaman tentang spektrum cahaya dimanfaatkan dalam pertanian modern.",cn:"（对光谱的理解被应用于现代农业。）"}],
    synonyms:["rentang","jangkauan"], antonyms:[""] },

  // Day5 (6 new)
  { word:"karangan", ipa:"/ka.ˈra.ŋan/", pos:"n", root:"karangan", cn:"文章；作文", en:"essay; composition",
    forms:[{form:"karangan",pos:"n",mean:"文章"},{form:"mengarang",pos:"v",mean:"写作"},{form:"pengarang",pos:"n",mean:"作者"},{form:"karangan ilmiah",pos:"短语",mean:"科学文章"}],
    examples:[{scene:"写作",id:"Tugas kita adalah menulis karangan ilmiah tentang hujan buatan.",cn:"（我们的任务是写一篇关于人工降雨的科普文章。）"},{scene:"学校",id:"Karangan itu terdiri atas tiga paragraf.",cn:"（那篇文章由三段组成。）"}],
    synonyms:["tulisan","esai"], antonyms:[""] },
  { word:"ilmiah", ipa:"/il.ˈmi.ah/", pos:"adj", root:"ilmu", cn:"科学的", en:"scientific",
    forms:[{form:"ilmu",pos:"n",mean:"知识；科学"},{form:"ilmiah",pos:"adj",mean:"科学的"},{form:"keilmiahan",pos:"n",mean:"科学性"},{form:"ilmuwan",pos:"n",mean:"科学家"}],
    examples:[{scene:"写作",id:"Karangan ilmiah populer harus mudah dipahami masyarakat.",cn:"（科普文章必须易于大众理解。）"},{scene:"研究",id:"Jurnal ilmiah itu diterbitkan oleh universitas terkemuka.",cn:"（那本学术期刊由著名大学出版。）"}],
    synonyms:["saintifik","akademis"], antonyms:["populer","nonilmiah"] },
  { word:"simpulan", ipa:"/sim.ˈpu.lan/", pos:"n", root:"simpul", cn:"结论", en:"conclusion",
    forms:[{form:"simpul",pos:"n",mean:"结"},{form:"menyimpulkan",pos:"v",mean:"总结"},{form:"simpulan",pos:"n",mean:"结论"},{form:"disimpulkan",pos:"v",mean:"被总结"}],
    examples:[{scene:"写作",id:"Paragraf ketiga berisi simpulan dan harapan.",cn:"（第三段包含结论和期望。）"},{scene:"讨论",id:"Dari hasil rapat, kita dapat membuat simpulan bahwa proyek itu layak.",cn:"（从会议结果，我们可以得出结论：该项目可行。）"}],
    synonyms:["kesimpulan","konklusi"], antonyms:["pendahuluan"] },
  { word:"kekeringan", ipa:"/kə.kə.ˈri.ŋan/", pos:"n", root:"kering", cn:"干旱", en:"drought",
    forms:[{form:"kering",pos:"adj",mean:"干燥"},{form:"kekeringan",pos:"n",mean:"干旱"},{form:"mengeringkan",pos:"v",mean:"使干燥"},{form:"kemarau",pos:"n",mean:"旱季"}],
    examples:[{scene:"环境",id:"Hujan buatan dikembangkan untuk mengatasi masalah kekeringan.",cn:"（人工降雨是为解决干旱问题而开发的。）"},{scene:"新闻",id:"Kekeringan panjang mengakibatkan gagal panen.",cn:"（长期干旱导致歉收。）"}],
    synonyms:["kemarau","kehausan"], antonyms:["kebanjiran","kelancaran"] },
  { word:"modifikasi", ipa:"/mo.di.fi.ˈka.si/", pos:"n", root:"modifikasi", cn:"改良；改造；修改", en:"modification",
    forms:[{form:"modifikasi",pos:"n",mean:"改良"},{form:"memodifikasi",pos:"v",mean:"改良"},{form:"dimodifikasi",pos:"v",mean:"被改良"}],
    examples:[{scene:"技术",id:"Hujan buatan adalah salah satu teknologi modifikasi cuaca.",cn:"（人工降雨是天气改良技术之一。）"},{scene:"工程",id:"Mesin itu telah dimodifikasi untuk meningkatkan efisiensi.",cn:"（那台机器已被改良以提高效率。）"}],
    synonyms:["perubahan","penyesuaian"], antonyms:[""] },
  { word:"dengan demikian", ipa:"/də.ˈŋan də.mi.ˈki.an/", pos:"konj", root:"demikian", cn:"因此；从而", en:"thus; therefore",
    forms:[{form:"demikian",pos:"adv",mean:"如此；这样"},{form:"dengan demikian",pos:"konj",mean:"因此"},{form:"demikianlah",pos:"adv",mean:"就这样"}],
    examples:[{scene:"写作",id:"Dengan demikian, hujan buatan sangat penting bagi kehidupan.",cn:"（因此，人工降雨对生活非常重要。）"},{scene:"论证",id:"Biayanya murah dan efektif. Dengan demikian, kita bisa menggunakannya.",cn:"（成本低廉且高效。因此，我们可以使用它。）"}],
    synonyms:["oleh karena itu","maka"], antonyms:[""] }
];

// ==================== ASSEMBLE ====================
const output = {
  topicKey: "ukbi_pack1",
  title: "UKBI真题·第1套 / UKBI Paket Soal 1",
  icon: "🅿️1",
  days: 5,
  day1, day2, day3, day4, day5,
  writingModel,
  bitEntries
};

const outPath = '/root/.openclaw/workspace/agents/UKBI/c5_pack1_content.json';
fs.writeFileSync(outPath, JSON.stringify(output, null, 1), 'utf8');

// Validate
JSON.parse(fs.readFileSync(outPath, 'utf8'));

// Stats
const stats = {
  day1: { vocab: day1.vocab.length, scenes: day1.scenes.length, sceneDialogue: day1.scenes.map(s=>s.dialogue.length), speeches: day1.speeches.length, grammar: day1.grammar.length, quiz: day1.examQuiz.questions.length },
  day2: { vocab: day2.vocab.length, scenes: day2.scenes.length, sceneDialogue: day2.scenes.map(s=>s.dialogue.length), speeches: day2.speeches.length, grammar: day2.grammar.length, quiz: day2.examQuiz.questions.length },
  day3: { vocab: day3.vocab.length, scenes: day3.scenes.length, sceneDialogue: day3.scenes.map(s=>s.dialogue.length), speeches: day3.speeches.length, grammar: day3.grammar.length, quiz: day3.examQuiz.questions.length },
  day4: { vocab: day4.vocab.length, scenes: day4.scenes.length, sceneDialogue: day4.scenes.map(s=>s.dialogue.length), speeches: day4.speeches.length, grammar: day4.grammar.length, quiz: day4.examQuiz.questions.length },
  day5: { vocab: day5.vocab.length, scenes: day5.scenes.length, sceneDialogue: day5.scenes.map(s=>s.dialogue.length), speeches: day5.speeches.length, grammar: day5.grammar.length, quiz: day5.examQuiz.questions.length },
  writingModel: { paragraphs: writingModel.paragraphs.length, wordCount: writingModel.wordCount },
  bitEntries: bitEntries.length,
  speechWords: [day1.speeches[0].words, day2.speeches[0].words, day3.speeches[0].words, day4.speeches[0].words, day5.speeches[0].words]
};
console.log('=== STATS ===');
console.log(JSON.stringify(stats, null, 2));
console.log('\n=== FILE WRITTEN ===');
console.log('Path:', outPath);
console.log('Size:', fs.statSync(outPath).size, 'bytes');
