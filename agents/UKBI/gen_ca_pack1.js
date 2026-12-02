// CA_UKBI pack1 内容生成器
// quiz 部分从 ukbi_pack1.json 逐字提取（R2 铁律），教学块为手工编写
const fs = require('fs');
const pack = JSON.parse(fs.readFileSync('/root/.openclaw/workspace/agents/UKBI/ukbi_pack1.json', 'utf8'));

const A2I = { A: 0, B: 1, C: 2, D: 3 };
const strip = opts => opts.map(o => o.replace(/^[A-D]\.\s*/, ''));

function q(list) {
  return list.map(x => ({ q: x.q, opts: strip(x.opts), a: A2I[x.answer], exp: x.exp }));
}

// ---------- Quiz 提取 ----------
const L = pack.listening.questions;
const G = pack.grammar.questions;
const day1Quiz = q(L.filter(x => x.no >= 1 && x.no <= 20));
const day2Quiz = q(L.filter(x => x.no >= 21 && x.no <= 40 && !x.figureRequired)); // no.39 图题跳过
const day3Quiz = q(G.filter(x => x.no >= 1 && x.no <= 25));
const wac = pack.reading.passages;
const day4Quiz = q([...wac[0].questions, ...wac[1].questions, ...wac[2].questions]);
const day5Quiz = q([...wac[3].questions, ...wac[4].questions]);

const day4Passages = wac.slice(0, 3).map(p => ({ title: p.title, text: p.text }));
const day5Passages = wac.slice(3, 5).map(p => ({ title: p.title, text: p.text }));

// ---------- Day1 听力对话·细节与推断 ----------
const day1 = {
  date: '11-26',
  theme: '听力对话·细节与推断',
  vocab: [
    { w: 'pesan', ipa: '/pə.san/', cn: '订购；点（餐）', level: '基础', note: '库已收｜「Saya mau pesan...」点餐万能动词；也可表预订（pesan tiket 订票）' },
    { w: 'mengantar', ipa: '/məŋ.an.tar/', cn: '送去；护送', level: '进阶', note: '库已收｜语篇原形 diantar（被送到）；mengantar ke meja 送到桌前' },
    { w: 'konsultasi', ipa: '/kon.sul.ta.si/', cn: '咨询', level: '进阶', note: 'berkonsultasi tentang kasus 案件咨询；律所场景核心词' },
    { w: 'transaksi', ipa: '/tran.sak.si/', cn: '交易', level: '进阶', note: 'bukti transaksi 交易凭证；商务/法务高频' },
    { w: 'tren', ipa: '/tren/', cn: '趋势', level: '进阶', note: '库已收｜tren positif/meningkat 积极/上升趋势；英语借词' },
    { w: 'penggelapan', ipa: '/pəŋ.ɡə.la.pan/', cn: '侵占；挪用', level: '专业', note: 'penggelapan dana 挪用资金；法律用语（peN- + gelap + -an）' },
    { w: 'ekspansi', ipa: '/ɛks.pan.si/', cn: '扩张；拓展', level: '专业', note: '库已收｜ekspansi pasar 市场扩张；商务会议报告高频' }
  ],
  phrases: [
    { id: 'Selamat siang, Pak.', cn: '中午好，先生。', usage: '服务场所对年长男性问候开场', note: '女性用 Bu；对年轻人可说 Mas/Mbk', level: 'basic' },
    { id: 'Saya mau pesan ...', cn: '我想点……', usage: '食堂/餐厅点餐', note: 'pesan 后接食物名；mau=想要', level: 'basic' },
    { id: 'Total dua puluh lima ribu rupiah.', cn: '总共两万五千盾。', usage: '报总价', note: '金额常逐词读出：dua puluh lima ribu', level: 'basic' },
    { id: 'Samaan saja, ya.', cn: '就按这个数（钱刚好，不用找了）。', usage: '表示不用找零', note: 'sama=相同；口语高频；ya 为语气词', level: 'intermediate' },
    { id: 'Apakah kita akan ...?', cn: '我们会……吗？', usage: '向老师/上级确认安排', note: 'apakah 构成正式疑问句', level: 'intermediate' }
  ],
  patterns: [
    { level: 'basic', cat: '点餐', formula: 'Saya mau pesan [食物] dan [饮料].', cn: '我想点[食物]和[饮料]。', structure: 'Saya + mau + pesan + 食物 + dan + 饮料', grammar: 'mau=想要；pesan=订购；dan 连接两个并列宾语', scene: '食堂/餐厅点餐', ex: ['Saya mau pesan ayam goreng dan segelas es teh manis.（我想点炸鸡和一杯甜冰茶。）', 'Saya mau pesan nasi goreng dan es jeruk.（我想点炒饭和橘子冰。）'], slots: ['食物', '饮料'], reuse: 3 },
    { level: 'basic', cat: '询价', formula: 'Berapa totalnya?', cn: '总共多少钱？', structure: 'Berapa + total + -nya', grammar: 'totalnya=总额（-nya 定指）；Berapa 问数量/价格', scene: '结账', ex: ['Berapa totalnya?（总共多少钱？）', 'Berapa harga semuanya?（全部多少钱？）'], slots: [], reuse: 3 },
    { level: 'intermediate', cat: '咨询', formula: 'Saya ingin berkonsultasi tentang [事项].', cn: '我想咨询关于[事项]的事。', structure: 'Saya + ingin + ber-konsultasi + tentang + 事项', grammar: 'berkonsultasi 为 ber- 派生动词；tentang=关于', scene: '律师事务所/咨询室', ex: ['Saya ingin berkonsultasi tentang kasus penggelapan dana.（我想咨询资金挪用案件。）', 'Saya ingin berkonsultasi tentang kontrak kerja.（我想咨询劳动合同。）'], slots: ['事项'], reuse: 2 },
    { level: 'intermediate', cat: '汇报', formula: 'Data [领域] sudah menunjukkan tren [形容词].', cn: '[领域]数据已呈现[形容词]趋势。', structure: 'Data + 领域 + sudah + menunjukkan + tren + 形容词', grammar: 'sudah+动词表示已然；menunjukkan=显示（meN- 派生）', scene: '会议汇报', ex: ['Data penjualan kita sudah menunjukkan tren positif.（我们的销售数据已呈现积极趋势。）', 'Data pengunjung sudah menunjukkan tren meningkat.（访客数据呈上升趋势。）'], slots: ['领域', '形容词'], reuse: 2 },
    { level: 'professional', cat: '工作安排', formula: 'Pastikan [事项] disiapkan sebelum [时间].', cn: '确保[事项]在[时间]前准备好。', structure: 'Pastikan + 事项 + di-siap-kan + sebelum + 时间', grammar: 'pastikan 祈使句；disiapkan=被准备（di- 被动 + -kan）', scene: '上级布置任务', ex: ['Pastikan anggaran disiapkan sebelum rapat minggu depan.（确保预算在下周会议前准备好。）', 'Pastikan dokumen disiapkan sebelum penandatanganan.（确保文件在签署前准备好。）'], slots: ['事项', '时间'], reuse: 2 }
  ],
  expressions: [
    { level: 'basic', scene: '请求重复', id: 'Maaf, bisa diulang?', cn: '不好意思，能重复一遍吗？', note: 'diulang=被重复；比单说 Maaf? 更礼貌' },
    { level: 'basic', scene: '应答确认', id: 'Baik, Bu. / Baik, Pak.', cn: '好的，老师/先生。', note: '对长辈/上级的标准应答，听力对话高频' },
    { level: 'intermediate', scene: '澄清细节', id: 'Maksudnya bagaimana, ya?', cn: '您的意思是怎样的呢？', note: 'bagaimana=怎样；ya 缓和语气' },
    { level: 'intermediate', scene: '确认时间', id: 'Kapan kita mulai?', cn: '我们什么时候开始？', note: 'kapan=何时；kita mulai=我们开始' },
    { level: 'professional', scene: '确认行动', id: 'Besok saya akan kabari langkah selanjutnya.', cn: '明天我会告知下一步措施。', note: 'kabari=通知（我）（meN-...-i）；langkah selanjutnya=下一步' }
  ],
  affixes: [
    { no: 1, affix: 'ber-', type: '前缀', func: '构成动词：拥有/进行/处于', rule: 'ber- + 词根；词根首字母 r 时省一个 r', derivs: [{ root: 'konsultasi', der: 'berkonsultasi', zh: '咨询' }, { root: 'diskusi', der: 'berdiskusi', zh: '讨论' }, { root: 'kendaraan', der: 'berkendara', zh: '驾车' }], examples: [{ id: 'Klien ingin berkonsultasi tentang kasusnya.', cn: '客户想就案件进行咨询。' }, { id: 'Warga tidak boleh berkendara di kawasan adat.', cn: '居民不得在习俗区域驾车。' }], link: 'ber-' },
    { no: 2, affix: 'be-', type: '前缀', func: '构成动词：处于/进行（应用面较 ber- 窄）', rule: 'be- + 名词/形容词；常见于 kerja/basis 等词', derivs: [{ root: 'kerja', der: 'bekerja', zh: '工作' }, { root: 'kerja sama', der: 'bekerja sama', zh: '合作' }, { root: 'basis', der: 'bebasis', zh: '以…为基础' }], examples: [{ id: 'Saya bekerja di perusahaan tambang nikel.', cn: '我在镍业公司工作。' }, { id: 'Dosen bekerja sama dengan tim akreditasi.', cn: '教师们与认证工作组合作。' }], link: 'be-' },
    { no: 3, affix: 'meN-', type: '前缀', func: '构成主动动词', rule: '词根首辅音同化：p→m, t→n, k→ng, s→ny', derivs: [{ root: 'pesan', der: 'memesan', zh: '订购' }, { root: 'jelaskan', der: 'menjelaskan', zh: '解释' }, { root: 'tulis', der: 'menulis', zh: '写' }], examples: [{ id: 'Putri memesan ayam goreng dan es teh manis.', cn: 'Putri 点了炸鸡和甜冰茶。' }, { id: 'Guru menjelaskan materi tentang ekosistem hutan.', cn: '老师讲解森林生态系统材料。' }], link: 'meN-' },
    { no: 4, affix: 'di-', type: '前缀', func: '构成被动动词', rule: 'di- + 动词原形，动作承受者作主语', derivs: [{ root: 'antar', der: 'diantar', zh: '被送去' }, { root: 'gelapkan', der: 'digelapkan', zh: '被挪用' }, { root: 'tunda', der: 'ditunda', zh: '被推迟' }], examples: [{ id: 'Pesanan akan diantar ke meja sebentar lagi.', cn: '餐点稍后送到桌前。' }, { id: 'Dana itu digelapkan oleh oknum pegawai.', cn: '那笔款被不法员工挪用了。' }], link: 'di-' },
    { no: 5, affix: 'ter-', type: '前缀', func: '被动/意外/状态', rule: 'ter- + 动词/形容词根', derivs: [{ root: 'letak', der: 'terletak', zh: '位于' }, { root: 'kenal', der: 'terkenal', zh: '著名' }, { root: 'urai', der: 'terurai', zh: '被分解' }], examples: [{ id: 'Museum Geologi terletak di kota Bandung.', cn: '地质博物馆位于万隆市。' }, { id: 'Kencur terkenal dapat meredakan batuk.', cn: '高良姜以止咳功效闻名。' }], link: 'ter-' },
    { no: 6, affix: 'peN-/pe-', type: '前缀', func: '构成名词：执行者/工具', rule: 'peN- + 动词根（同化同 meN-）；少数用 pe-', derivs: [{ root: 'jual', der: 'penjual', zh: '卖家' }, { root: 'beli', der: 'pembeli', zh: '买家' }, { root: 'cari', der: 'pencari', zh: '寻找者' }], examples: [{ id: 'Penjual memberikan nomor pesanan kepada pembeli.', cn: '卖家把订单号递给买家。' }, { id: 'Pencari foto langit memilih lokasi yang gelap.', cn: '星空摄影者选择黑暗的场所。' }], link: 'peN-/pe-' },
    { no: 7, affix: 'per-', type: '前缀', func: '反复/加强/使动', rule: 'per- + 动词/形容词根；常再叠 meN- 成 memper-', derivs: [{ root: 'luas', der: 'perluas', zh: '拓宽' }, { root: 'baik', der: 'perbaiki', zh: '修复' }, { root: 'jelas', der: 'perjelas', zh: '阐明' }], examples: [{ id: 'Perusahaan berencana memperluas pasar ke timur.', cn: '公司计划把市场拓展到东部。' }, { id: 'Silakan perjelas maksud kalimat itu.', cn: '请阐明那个句子的意思。' }], link: 'per-' },
    { no: 8, affix: 'memper-/diper-', type: '前缀', func: '使动/加强：使更…', rule: 'memper- + 形容词/动词根；被动 diper-', derivs: [{ root: 'luas', der: 'memperluas', zh: '扩大' }, { root: 'cepat', der: 'mempercepat', zh: '加快' }, { root: 'baik', der: 'memperbaiki', zh: '改善' }], examples: [{ id: 'Pemerintah mempercepat pembangunan infrastruktur.', cn: '政府加快基础设施建设。' }, { id: 'Sistem pasokan air perlu diperbaiki.', cn: '供水系统需要改善。' }], link: 'memper-/diper-' },
    { no: 9, affix: 'se-', type: '前缀', func: '统一/整个；尽可能地', rule: 'se- + 数词/名词/形容词；与 -nya/-mungkin 连用表尽量', derivs: [{ root: 'kaligus', der: 'sekaligus', zh: '同时' }, { root: 'hari', der: 'sehari', zh: '一整天' }, { root: 'ribu', der: 'seribu', zh: '一千' }], examples: [{ id: 'Fotografi langit malam menantang sekaligus memukau.', cn: '夜景摄影既富挑战又迷人。' }, { id: 'Warga menyiapkan air untuk kebutuhan sehari.', cn: '居民准备一天的用水。' }], link: 'se-' },
    { no: 10, affix: 'ke-', type: '前缀', func: '构成名词：状态/性质（多与 -an 连用）', rule: 'ke- + 词根；与 -an 连用构成抽象名词（见词缀 20）', derivs: [{ root: 'satu', der: 'kesatuan', zh: '统一/团结' }, { root: 'hadir', der: 'kehadiran', zh: '出席' }, { root: 'tua', der: 'ketua', zh: '主席' }], examples: [{ id: 'Kesatuan tim menentukan keberhasilan rapat.', cn: '团队齐心决定会议成效。' }, { id: 'Ketua panitia membuka rapat koordinasi.', cn: '筹委会主席主持协调会。' }], link: 'ke-' }
  ],
  quiz: day1Quiz
};

// ---------- Day2 听力独白·主旨与细节 ----------
const day2 = {
  date: '11-27',
  theme: '听力独白·主旨与细节',
  vocab: [
    { w: 'cadangan', ipa: '/tʃa.daŋ.an/', cn: '储备；备用', level: '基础', note: '库已收｜cadangan air bersih 净水储备；也可指「候选人」' },
    { w: 'pemadaman', ipa: '/pə.ma.da.man/', cn: '断供；停止供应', level: '进阶', note: 'pemadaman air/listrik 停水/停电（peN- + madam + -an）' },
    { w: 'larangan', ipa: '/la.raŋ.an/', cn: '禁令；禁止', level: '进阶', note: 'larangan merokok 禁烟标识常见词（larang + -an）' },
    { w: 'wariskan', ipa: '/wa.ris.kan/', cn: '传承；传下', level: '进阶', note: 'wariskan turun-temurun 世代传承；词根 waris=遗产' },
    { w: 'fosil', ipa: '/fo.sil/', cn: '化石', level: '进阶', note: 'fosil hewan purba 古动物化石；博物馆/科普高频' },
    { w: 'kelestarian', ipa: '/kə.lɛs.ta.ri.an/', cn: '永续；保存', level: '专业', note: '库已收｜kelestarian alam 自然永续（ke- + lestari + -an）' },
    { w: 'akreditasi', ipa: '/a.krə.di.ta.si/', cn: '（院校）认证评估', level: '专业', note: 'kegiatan akreditasi 认证活动；教育行政术语' }
  ],
  phrases: [
    { id: 'kami menyarankan untuk ...', cn: '我们建议……', usage: '公告/广播提建议', note: 'menyarankan untuk + 动词原形', level: 'intermediate' },
    { id: 'memohon maaf atas ketidaknyamanan ini', cn: '对由此带来的不便深表歉意', usage: '公告/广播致歉套语', note: 'atas=对于；ketidaknyamanan=不便（ke-an 派生）', level: 'professional' },
    { id: 'turun-temurun selama ratusan tahun', cn: '数百年来代代相传', usage: '描述传统延续', note: 'turun-temurun=代代；selama + 时段', level: 'intermediate' },
    { id: 'atas pengertian serta kerja samanya', cn: '感谢您的理解与配合', usage: '公函结尾套语', note: 'serta=以及；kerja sama=合作', level: 'professional' },
    { id: 'tanpa terkecuali', cn: '无一例外', usage: '强调全体适用', note: 'terkecuali=例外（ter- 派生）', level: 'intermediate' }
  ],
  patterns: [
    { level: 'basic', cat: '公告开头', formula: 'Dengan ini kami sampaikan pengumuman tentang [事项].', cn: '特此公告关于[事项]的通知。', structure: 'Dengan ini + kami sampaikan + pengumuman + tentang + 事项', grammar: 'dengan ini=特此（正式公函套语）；sampaikan 此处为祈使/陈述', scene: '发布正式通知', ex: ['Dengan ini kami sampaikan pengumuman tentang perubahan jadwal ujian.（特此通知关于考试日程变更的事项。）', 'Dengan ini kami sampaikan informasi tentang pemadaman air bersih.（特此告知关于停水的信息。）'], slots: ['事项'], reuse: 2 },
    { level: 'intermediate', cat: '说明原因', formula: '[事项] disebabkan oleh adanya [原因].', cn: '[事项]是由于存在[原因]造成的。', structure: '事项 + di-sebab-kan + oleh + adanya + 原因', grammar: 'disebabkan oleh=由…造成；adanya=存在（ada 的名词化）', scene: '解释延期/变更原因', ex: ['Penundaan ini disebabkan oleh adanya kegiatan akreditasi.（此次延期是由于认证活动造成的。）', 'Keterlambatan disebabkan oleh adanya gangguan teknis.（延误是由技术故障造成的。）'], slots: ['事项', '原因'], reuse: 2 },
    { level: 'intermediate', cat: '提出建议', formula: 'Kami menyarankan [人群] untuk [动作].', cn: '我们建议[人群][动作]。', structure: 'Kami + menyarankan + 人群 + untuk + 动词', grammar: 'menyarankan=建议（meN- 派生）；untuk + 动词原形', scene: '公告建议', ex: ['Kami menyarankan warga untuk mengisi cadangan air.（我们建议居民储备用水。）', 'Kami menyarankan mahasiswa untuk tetap mempersiapkan diri.（我们建议学生继续做好准备。）'], slots: ['人群', '动作'], reuse: 2 },
    { level: 'intermediate', cat: '时间范围', formula: 'Mulai tanggal [起始] hingga [结束], akan dilakukan [活动].', cn: '从[起始]至[结束]日，将进行[活动]。', structure: 'Mulai tanggal + 日期 + hingga + 日期 + akan + di-laku-kan + 活动', grammar: 'hingga=直到；akan dilakukan=将被进行（将来被动）', scene: '公告时间安排', ex: ['Mulai tanggal 15 hingga 20 Juni, akan dilakukan pemeliharaan pipa.（6月15日至20日将进行管道维护。）', 'Mulai pukul 09.00 hingga 16.00, akan dilakukan pemadaman air.（9点至16点将停水。）'], slots: ['起始', '结束', '活动'], reuse: 2 },
    { level: 'professional', cat: '参观引导', formula: 'Ketika Anda masuk ke [场所], Anda akan menemukan [事物].', cn: '当您进入[场所]时，您将看到[事物]。', structure: 'Ketika + Anda + masuk + ke + 场所 + Anda + akan + menemukan + 事物', grammar: 'ketika=当…时；menemukan=发现/看到（meN- 派生）', scene: '博物馆/工厂导览', ex: ['Ketika Anda masuk ke ruang utama, Anda akan menemukan koleksi fosil.（当您进入主展厅，会看到化石藏品。）', 'Ketika Anda masuk ke kawasan adat, Anda akan melihat rumah tradisional.（进入习俗区域时，您会看到传统房屋。）'], slots: ['场所', '事物'], reuse: 1 }
  ],
  expressions: [
    { level: 'basic', scene: '广播开场', id: 'Selamat pagi pendengar.', cn: '听众朋友们早上好。', note: '广播节目开场套语' },
    { level: 'intermediate', scene: '节目过渡', id: 'Kembali lagi dalam program [节目名].', cn: '欢迎回到[节目名]节目。', note: 'kembali lagi=再次回来' },
    { level: 'intermediate', scene: '致歉预告', id: 'Kami memohon maaf atas ketidaknyamanan ini.', cn: '对带来的不便敬请谅解。', note: '公告/广播标准致歉语' },
    { level: 'intermediate', scene: '致谢听众', id: 'Terima kasih atas pengertiannya.', cn: '感谢您的理解。', note: 'atas + 抽象名词=因…而感谢' },
    { level: 'professional', scene: '规则说明', id: 'Pengunjung diperbolehkan mengambil foto tanpa menggunakan flash.', cn: '参观者可拍照，但请勿使用闪光灯。', note: 'diperbolehkan=被允许（di- + boleh + -kan）；demi=为了' }
  ],
  affixes: [
    { no: 11, affix: '-an', type: '后缀', func: '构成名词：结果/事物/场所', rule: '动词/形容词根 + -an', derivs: [{ root: 'pesan', der: 'pesanan', zh: '订单' }, { root: 'minum', der: 'minuman', zh: '饮料' }, { root: 'makan', der: 'makanan', zh: '食物' }], examples: [{ id: 'Penjual memberi nomor pesanan kepada pembeli.', cn: '卖家给买家订单号。' }, { id: 'Jamu beras kencur adalah minuman tradisional.', cn: '姜糯药饮是传统饮品。' }], link: '-an' },
    { no: 12, affix: '-kan', type: '后缀', func: '构成及物/使役动词', rule: '动词/形容词/名词根 + -kan', derivs: [{ root: 'antar', der: 'antarkan', zh: '送去' }, { root: 'lanjut', der: 'lanjutkan', zh: '继续' }, { root: 'kirim', der: 'kirimkan', zh: '寄给' }], examples: [{ id: 'Penjual akan mengantarkan pesanan ke meja.', cn: '卖家会把餐点送到桌前。' }, { id: 'Mohon lanjutkan pembahasan anggaran.', cn: '请继续讨论预算。' }], link: '-kan' },
    { no: 13, affix: '-i', type: '后缀', func: '构成及物动词：给予/重复/朝向', rule: '动词根 + -i，后接对象（人或地点）', derivs: [{ root: 'kabar', der: 'mengabari', zh: '告知' }, { root: 'hadir', der: 'menghadiri', zh: '出席' }, { root: 'hias', der: 'menghiasi', zh: '装饰' }], examples: [{ id: 'Pengacara akan mengabari langkah hukum besok.', cn: '律师明天告知法律步骤。' }, { id: 'Semua dosen menghadiri rapat akreditasi.', cn: '全体教师参加认证会议。' }], link: '-i' },
    { no: 14, affix: '-nya', type: '后缀', func: '第三人称/定指：他的/那个/该', rule: '名词 + -nya，回指已知事物', derivs: [{ root: 'total', der: 'totalnya', zh: '总额' }, { root: 'jadwal', der: 'jadwalnya', zh: '该日程' }, { root: 'wilayah', der: 'wilayahnya', zh: '该区域' }], examples: [{ id: 'Berapa totalnya?（总额多少？）', cn: '总共多少钱？' }, { id: 'Jadwalnya berlaku mulai minggu depan.', cn: '该日程自下周起生效。' }], link: '-nya' },
    { no: 15, affix: '-ku', type: '后缀', func: '第一人称所有格：我的', rule: '名词 + -ku（口语/书面均可）', derivs: [{ root: 'rumah', der: 'rumahku', zh: '我的家' }, { root: 'laporan', der: 'laporanku', zh: '我的报告' }, { root: 'pendapat', der: 'pendapatku', zh: '我的看法' }], examples: [{ id: 'Saya sudah menyerahkan laporanku.', cn: '我已提交我的报告。' }], link: '-ku' },
    { no: 16, affix: '-mu', type: '后缀', func: '第二人称所有格：你的', rule: '名词 + -mu（亲密/非正式场合）', derivs: [{ root: 'nama', der: 'namamu', zh: '你的名字' }, { root: 'nomor', der: 'nomormu', zh: '你的号码' }, { root: 'pilihan', der: 'pilihanmu', zh: '你的选择' }], examples: [{ id: 'Apa pendapatmu tentang perubahan jadwal ini?', cn: '你对这次日程变更有何看法？' }], link: '-mu' },
    { no: 17, affix: '-lah/-kah/-pun/-tah', type: '后缀', func: '强调/疑问/让步小品词', rule: '-lah 强调；-kah 疑问；-pun 即使/也；-tah 疑问（古体）', derivs: [{ root: 'mari', der: 'marilah', zh: '来吧' }, { root: 'apa', der: 'apakah', zh: '是否' }, { root: 'siapa', der: 'siapapun', zh: '无论谁' }], examples: [{ id: 'Marilah kita mulai rapatnya.', cn: '我们开始开会吧。' }, { id: 'Siapapun boleh berkonsultasi di kantor hukum itu.', cn: '任何人都可以在那家律所咨询。' }], link: '-lah/-kah/-pun/-tah' },
    { no: 18, affix: 'meN-...-kan', type: '环缀', func: '致使/为动动词', rule: 'meN- + 动词根 + -kan', derivs: [{ root: 'antar', der: 'mengantarkan', zh: '送去' }, { root: 'presentasi', der: 'mempresentasikan', zh: '展示' }, { root: 'jelaskan', der: 'menjelaskan', zh: '解释' }], examples: [{ id: 'Pesanan akan diantarkan ke meja Anda.', cn: '订单将被送到您的桌前。' }, { id: 'Siswa akan mempresentasikan ringkasannya minggu depan.', cn: '学生下周将展示他们的摘要。' }], link: 'meN-...-kan' },
    { no: 19, affix: 'meN-...-i', type: '环缀', func: '及物动词：给予/重复/朝向', rule: 'meN- + 动词根 + -i，后接对象', derivs: [{ root: 'kabar', der: 'mengabari', zh: '通知' }, { root: 'hadir', der: 'menghadiri', zh: '出席' }, { root: 'kirim', der: 'mengirimi', zh: '寄给某人' }], examples: [{ id: 'Besok saya akan mengabari hasil analisisnya.', cn: '明天我会通知分析结果。' }, { id: 'Staf mengirimi klien fotokopi bukti transfer.', cn: '员工把转账凭证复印件寄给客户。' }], link: 'meN-...-i' },
    { no: 20, affix: 'ke-...-an', type: '环缀', func: '构成名词：状态/性质', rule: 'ke- + 形容词根 + -an', derivs: [{ root: 'lestari', der: 'kelestarian', zh: '永续' }, { root: 'makmur', der: 'kemakmuran', zh: '繁荣' }, { root: 'tenang', der: 'ketenangan', zh: '宁静' }], examples: [{ id: 'Masyarakat Baduy menjaga kelestarian lingkungannya.', cn: '巴杜依人守护环境的永续。' }, { id: 'Warna biru melambangkan ketenangan dan kepercayaan.', cn: '蓝色象征宁静与信任。' }], link: 'ke-...-an' }
  ],
  quiz: day2Quiz
};

// ---------- Day3 语法与词汇·找错辨析 ----------
const day3 = {
  date: '11-28',
  theme: '语法与词汇·找错辨析',
  vocab: [
    { w: 'dana', ipa: '/da.na/', cn: '资金；款项', level: '基础', note: '库已收｜penggelapan dana 挪用资金；dana bantuan 援助款' },
    { w: 'bukti', ipa: '/buk.ti/', cn: '证据；凭证', level: '进阶', note: '库已收｜bukti transfer 转账凭证；mengambil bukti 取证' },
    { w: 'sesuai', ipa: '/sə.su.ai/', cn: '依照；符合', level: '进阶', note: '库已收｜sesuai dengan 按照…（考试高频）' },
    { w: 'berdasarkan', ipa: '/bər.da.sar.kan/', cn: '根据；基于', level: '进阶', note: '库已收｜berdasarkan data 根据数据（公函/报告开头高频）' },
    { w: 'mengatur', ipa: '/məŋ.a.tur/', cn: '安排；管理', level: '进阶', note: '库已收｜mengatur jadwal 安排日程；atur→mengatur（meN- 同化 t→n）' },
    { w: 'direksi', ipa: '/di.rɛk.si/', cn: '董事会；管理层', level: '专业', note: 'keputusan dari direksi 董事会的决定；商务组织架构词' },
    { w: 'penundaan', ipa: '/pə.nun.da.an/', cn: '推迟；延期', level: '专业', note: '库已收｜penundaan ujian 考试延期（peN- + tunda 同化 + -an）' }
  ],
  phrases: [
    { id: 'setiap hari Minggu', cn: '每周日', usage: '频率时间状语', note: 'setiap + 时间名词 = 每…；与 selalu/kadang-kadang 搭配', level: 'basic' },
    { id: 'tepat waktu', cn: '准时', usage: '时间要求', note: 'tepat=恰好/准；tepat waktu 可作谓语或状语', level: 'basic' },
    { id: 'sesuai dengan silabus', cn: '按照教学大纲', usage: '说明依据', note: 'sesuai dengan + 名词=依照…（库已收）', level: 'intermediate' },
    { id: 'oleh karena itu', cn: '因此', usage: '正式因果连接（句首）', note: '同义 karena itu（稍口语）；前面需先陈述原因', level: 'intermediate' },
    { id: 'sementara itu', cn: '与此同时；另一方面', usage: '转换话题或并列补充', note: 'sementara=当…时/暂时（库已收）；itu 指代前文语境', level: 'intermediate' }
  ],
  patterns: [
    { level: 'basic', cat: '频率表达', formula: '[主语] [频率副词] [动词] setiap [时段].', cn: '[主语]每[时段][频率副词][动词]。', structure: '主语 + selalu/kadang-kadang/jarang + 动词 + setiap + 时段', grammar: '印尼语频率副词置于动词前；setiap=每', scene: '描述习惯', ex: ['Mereka selalu main bola setiap hari Minggu.（他们每周日都踢球。）', 'Dia kadang-kadang jogging setiap pagi.（他有时每天早上慢跑。）'], slots: ['频率副词', '动词', '时段'], reuse: 3 },
    { level: 'intermediate', cat: '让步转折', formula: 'Walaupun [从句], [主句].', cn: '尽管[从句]，[主句]。', structure: 'Walaupun + 从句 + 主句', grammar: 'walaupun=尽管，引导让步从句；主句常用 tetap（仍然）', scene: '表达转折', ex: ['Walaupun dia datang terlambat, dia tetap bisa mengikuti pelajaran.（尽管他迟到了，他仍然能听课。）', 'Walaupun hujan, mereka tetap berangkat.（尽管下雨，他们仍然出发。）'], slots: ['从句', '主句'], reuse: 2 },
    { level: 'intermediate', cat: '因果说明', formula: '...; oleh karena itu [结果].', cn: '……；因此[结果]。', structure: '原因句 + oleh karena itu + 结果句', grammar: 'oleh karena itu=因此（较正式，置于句首）', scene: '正式说明因果', ex: ['Biaya produksi naik; oleh karena itu harga diubah.（生产成本上升，因此价格调整。）', 'Cuaca buruk; oleh karena itu penerbangan ditunda.（天气恶劣，因此航班延误。）'], slots: ['结果'], reuse: 2 },
    { level: 'intermediate', cat: '时间从句', formula: 'Ketika [从句], [主句].', cn: '当[从句]时，[主句]。', structure: 'Ketika + 从句 + 主句', grammar: 'ketika=当…时；主从句均用陈述语序', scene: '描述同时发生', ex: ['Ketika saya tiba di kantor, rapat sudah dimulai.（当我到达办公室时，会议已开始。）', 'Ketika guru menjelaskan materi, siswa memperhatikan.（老师讲解材料时，学生认真听。）'], slots: ['从句', '主句'], reuse: 3 },
    { level: 'professional', cat: '并列对比', formula: '[主句1], sedangkan [主句2].', cn: '[主句1]，而[主句2]。', structure: '主句1 + sedangkan + 主句2', grammar: 'sedangkan=而（对比并列连词）；sementara 可作同义替换', scene: '对比两件事', ex: ['Anak-anak bermain di taman, sedangkan orang tuanya sedang menonton.（孩子们在公园玩，而家长们在旁观看。）', 'BBG lebih murah, sedangkan BBM lebih mudah diperoleh.（燃气更便宜，而燃油更易获得。）'], slots: ['主句1', '主句2'], reuse: 2 }
  ],
  expressions: [
    { level: 'basic', scene: '判断正误', id: 'Pilihan yang tidak sesuai kaidah adalah ...', cn: '不符合语法规范的选择是……', note: '考试指令语；kaidah=规范/规则' },
    { level: 'intermediate', scene: '指出错误', id: 'Kata itu tidak lazim dalam konteks ini.', cn: '这个词在这个语境中不常用。', note: 'lazim=常用/规范；语法辨析高频评价句' },
    { level: 'intermediate', scene: '确认正确', id: 'Pola yang benar adalah ...', cn: '正确的句型是……', note: 'pola=句型/模式' },
    { level: 'intermediate', scene: '解释规则', id: 'Bentuk pasif membutuhkan awalan di-.', cn: '被动式需要 di- 前缀。', note: 'bentuk pasif=被动式；awalan=前缀' },
    { level: 'professional', scene: '正式评价', id: 'Kalimat tersebut tidak sesuai kaidah bahasa Indonesia baku.', cn: '该句不符合标准印尼语规范。', note: 'baku=标准语；语言测试正式评语' }
  ],
  affixes: [
    { no: 21, affix: 'per-...-an / peN-...-an', type: '环缀', func: '构成名词：过程/结果/活动', rule: 'per-/peN- + 动词根 + -an', derivs: [{ root: 'banding', der: 'perbandingan', zh: '比较' }, { root: 'tunda', der: 'penundaan', zh: '推迟' }, { root: 'jual', der: 'penjualan', zh: '销售' }], examples: [{ id: 'Perbandingan BBG dan BBM menarik untuk dibahas.', cn: '燃气与燃油的对比很有讨论价值。' }, { id: 'Penundaan ujian disebabkan kegiatan akreditasi.', cn: '考试延期由认证活动造成。' }], link: 'per-...-an / peN-...-an' },
    { no: 22, affix: 'ber-...-an', type: '环缀', func: '相互/反复/延续动作', rule: 'ber- + 动词根 + -an', derivs: [{ root: 'tukar', der: 'bertukar', zh: '交换' }, { root: 'lanjut', der: 'berlanjut', zh: '继续' }, { root: 'beda', der: 'berbeda', zh: '不同' }], examples: [{ id: 'Kedua pihak bertukar dokumen kontrak.', cn: '双方交换合同文件。' }, { id: 'Tradisi ini berlanjut selama ratusan tahun.', cn: '这一传统延续了数百年。' }], link: 'ber-...-an' },
    { no: 23, affix: 'ber-...-kan', type: '环缀', func: '凭借/依据；用…做', rule: 'ber- + 名词根 + -kan', derivs: [{ root: 'dasar', der: 'berdasarkan', zh: '根据' }, { root: 'kisar', der: 'berkisar', zh: '介于' }, { root: 'patok', der: 'berpatokan', zh: '以…为依据' }], examples: [{ id: 'Berdasarkan surat edaran, jadwal pemadaman mulai 15 Juni.', cn: '根据通告，停水自6月15日开始。' }, { id: 'Harga tiket berkisar antara dua puluh dan lima puluh ribu.', cn: '票价介于两万到五万盾之间。' }], link: 'ber-...-kan' },
    { no: 24, affix: 'berke-...-an / berpe-...-an', type: '环缀', func: '处于…状态；具有…属性', rule: 'berke-/berpe- + 词根 + -an', derivs: [{ root: 'limpah', der: 'berkelimpahan', zh: '丰富' }, { root: 'cukup', der: 'berkecukupan', zh: '充裕' }, { root: 'penting', der: 'berkepentingan', zh: '有利害关系' }], examples: [{ id: 'Alam memberikan hasil yang berkelimpahan.', cn: '大自然给予丰饶的产出。' }, { id: 'Semua pihak berkepentingan dalam keberhasilan proyek.', cn: '各方都与项目的成功有利害关系。' }], link: 'berke-...-an / berpe-...-an' },
    { no: 25, affix: '-er-/-el-/-em-（中缀）', type: '中缀', func: '构成相关意义新词（重叠/伴随）', rule: '插入 CVC 词根中间：-em-/-el-/-er-', derivs: [{ root: 'getar', der: 'gemetar', zh: '颤抖' }, { root: 'guruh', der: 'gemuruh', zh: '隆隆声' }, { root: 'tunjuk', der: 'telunjuk', zh: '食指' }], examples: [{ id: 'Dia gemetar ketika berbicara di depan kelas.', cn: '他在全班面前发言时发抖。' }, { id: 'Hujan deras disertai gemuruh petir.', cn: '暴雨伴随隆隆雷声。' }], link: '-er-/-el-/-em-（中缀）' },
    { no: 26, affix: '-wan/-wati', type: '后缀', func: '职业/身份（男/女）', rule: '名词/动词根 + -wan（男）/-wati（女）', derivs: [{ root: 'karya', der: 'karyawan / karyawati', zh: '员工（男/女）' }, { root: 'ilmu', der: 'ilmuwan', zh: '科学家' }, { root: 'wisata', der: 'wisatawan', zh: '游客' }], examples: [{ id: 'Perusahaan memberikan bonus kepada para karyawan.', cn: '公司给员工发奖金。' }, { id: 'Wisatawan memadati Museum Geologi Bandung.', cn: '游客挤满万隆地质博物馆。' }], link: '-wan/-wati' },
    { no: 27, affix: '-man', type: '后缀', func: '构成抽象名词/集合（应用面窄）', rule: '动词/名词根 + -man；多用 peN-...-an 替代', derivs: [{ root: 'sewa', der: 'sewaman', zh: '租赁（业）' }, { root: 'coba', der: 'cobaman', zh: '试验（少用，常用 percobaan）' }, { root: 'tahu', der: 'tahuman', zh: '知识（少用，常用 pengetahuan）' }], examples: [{ id: 'Bisnis sewaman alat berat berkembang di kawasan industri.', cn: '工业区重型设备租赁业在发展。' }, { id: 'Masa sewaman gudang berakhir bulan depan.', cn: '仓库租期下个月结束。' }], link: '-man' },
    { no: 28, affix: '-is/-isme/-isasi/-logi', type: '后缀', func: '学术/现代词汇后缀族', rule: '-is 形容词；-isme 学说；-isasi 化（过程）；-logi 学科', derivs: [{ root: 'modern', der: 'modernisasi', zh: '现代化' }, { root: 'global', der: 'globalisasi', zh: '全球化' }, { root: 'analisis', der: 'menganalisis', zh: '分析（动词）' }], examples: [{ id: 'Modernisasi pertanian meningkatkan produktivitas.', cn: '农业现代化提高生产力。' }, { id: 'Tim hukum menganalisis bukti transfer terlebih dahulu.', cn: '法律团队先分析转账凭证。' }], link: '-is/-isme/-isasi/-logi' },
    { no: 29, affix: 'ku-/kau-', type: '前缀', func: '第一/二人称短形式（客体格）', rule: 'ku-=我（施事后置），kau-=你（古体/文学）', derivs: [{ root: 'beritahu', der: 'kuberitahu', zh: '我告诉你' }, { root: 'katakan', der: 'kaukatakan', zh: '你说（文学体）' }, { root: 'lihat', der: 'kulihat', zh: '我看见' }], examples: [{ id: 'Kuberitahu Anda jadwalnya besok.', cn: '我明天把日程告诉您。' }, { id: 'Apa yang kaulihat di ruang utama?（文学体）', cn: '你在主展厅看见了什么？' }], link: 'ku-/kau-' },
    { no: 30, affix: '-in', type: '后缀', func: '口语动词后缀（雅加达口语，正式场合避免）', rule: '动词 + -in；常伴随首辅音变化（t→n, k→ng）', derivs: [{ root: 'tawar', der: 'nawarin', zh: '给…开价（口语）' }, { root: 'terima', der: 'nerimain', zh: '接受（口语）' }, { root: 'kirim', der: 'ngirimin', zh: '发给（口语）' }], examples: [{ id: 'Dia nawarin harga khusus untuk pelanggan tetap.（口语）', cn: '他给老顾客开特价。' }, { id: 'Tolong ngirimin laporannya ke saya.（口语）', cn: '请把报告发给我。' }], link: '-in' }
  ],
  quiz: day3Quiz
};

// ---------- Day4 阅读·说明文精析 ----------
const day4 = {
  date: '11-29',
  theme: '阅读·说明文精析（色彩/高良姜/夜景摄影）',
  readingPassage: day4Passages,
  vocab: [
    { w: 'kesan', ipa: '/kə.san/', cn: '印象', level: '基础', note: '库已收｜memberikan kesan 给人以…印象；视觉/营销高频' },
    { w: 'merangsang', ipa: '/mə.raŋ.saŋ/', cn: '刺激；激发', level: '进阶', note: 'merangsang nafsu makan 刺激食欲；rangsang→merangsang（meN-）' },
    { w: 'menantang', ipa: '/mə.nan.taŋ/', cn: '有挑战性的', level: '进阶', note: '库已收｜menantang sekaligus memukau 既挑战又迷人' },
    { w: 'redup', ipa: '/rə.dup/', cn: '暗淡；微弱', level: '进阶', note: 'bintang yang redup 暗淡的星光；摄影/天气文本高频' },
    { w: 'pencernaan', ipa: '/pən.tʃər.nan/', cn: '消化', level: '进阶', note: 'sistem pencernaan 消化系统；cerna→pencernaan（peN- 同化 c→n）' },
    { w: 'simbolisme', ipa: '/sim.bo.lis.me/', cn: '象征意义', level: '专业', note: 'makna dan simbolisme warna 色彩的含义与象征；艺术/营销术语' },
    { w: 'antiinflamasi', ipa: '/an.ti.in.fla.ma.si/', cn: '抗炎（的）', level: '专业', note: 'sifat antiinflamasi 抗炎特性；医药说明高频' }
  ],
  phrases: [
    { id: 'nafsu makan', cn: '食欲', usage: '饮食/健康话题', note: 'nafsu=欲望；merangsang nafsu makan 刺激食欲', level: 'basic' },
    { id: 'melambangkan ketenangan', cn: '象征宁静', usage: '色彩含义表达', note: 'melambangkan=象征（meN- 派生）；lambang=象征（名词）', level: 'intermediate' },
    { id: 'ciri khas', cn: '特色；特征', usage: '描述独特之处', note: 'khas=特有的；如 ciri khas batik keraton 宫廷蜡染特色', level: 'intermediate' },
    { id: 'ramah lingkungan', cn: '环保的', usage: '描述产品/做法', note: 'ramah=友好；字面「对环境友好」', level: 'intermediate' },
    { id: 'meredakan batuk dan pilek', cn: '缓解咳嗽和感冒', usage: '医药话题', note: 'meredakan=缓解（meN- + reda + -kan）', level: 'professional' }
  ],
  patterns: [
    { level: 'basic', cat: '下定义', formula: '[A] adalah [B] yang [关系从句].', cn: '[A]是[关系从句]的[B]。', structure: 'A + adalah + B + yang + 从句', grammar: 'yang 引导定语从句修饰其前名词；阅读长难句核心结构', scene: '说明文开头下定义', ex: ['Kencur adalah rempah yang kaya akan senyawa minyak atsiri.（高良姜是富含精油化合物的香料。）', 'Fotografi langit malam adalah genre yang menantang sekaligus memukau.（夜景摄影是既挑战又迷人的体裁。）'], slots: ['A', 'B', '从句'], reuse: 3 },
    { level: 'intermediate', cat: '因果链', formula: '[主句] karena [原因].', cn: '[主句]，因为[原因]。', structure: '主句 + karena + 原因从句', grammar: 'karena=因为，可前置可后置；阅读中常后置增加定位难度', scene: '解释原因', ex: ['Restoran menggunakan warna merah karena warna itu merangsang nafsu makan.（餐厅使用红色，因为这种颜色刺激食欲。）', 'Daun tampak hijau karena cahaya hijau dipantulkan kembali ke mata kita.（叶子呈绿色是因为绿光被反射回我们的眼睛。）'], slots: ['主句', '原因'], reuse: 3 },
    { level: 'intermediate', cat: '转折对比', formula: '[陈述1]. Sebaliknya, [陈述2].', cn: '[陈述1]。相反，[陈述2]。', structure: '陈述1 + Sebaliknya + 陈述2', grammar: 'sebaliknya=相反（句首连接副词）', scene: '对比两种情况', ex: ['Ruangan berwarna oranye terkesan hangat dan ramah. Sebaliknya, ruangan berwarna biru muda terkesan menenangkan.（橙色房间显得温暖亲切；相反，浅蓝色房间显得宁静。）', 'Bukaan lensa lebar menangkap cahaya lebih banyak. Sebaliknya, kecepatan rana terlalu lambat membuat bintang tampak bergerak.（大光圈进光更多；相反，快门过慢会让星星显得移动。）'], slots: ['陈述1', '陈述2'], reuse: 2 },
    { level: 'intermediate', cat: '并列递进', formula: 'Selain itu, [补充句].', cn: '此外，[补充句]。', structure: 'Selain itu + 主句', grammar: 'selain itu=此外（连接性状语，置于句首）', scene: '补充说明', ex: ['Selain itu, kencur dipercaya dapat membantu melancarkan pencernaan.（此外，高良姜被认为能促进消化。）', 'Selain itu, fotografer sering menggunakan aplikasi peta bintang.（此外，摄影师经常使用星图应用。）'], slots: ['补充句'], reuse: 3 },
    { level: 'professional', cat: '让步转折', formula: 'Meskipun [让步从句], [主句].', cn: '尽管[让步从句]，[主句]。', structure: 'Meskipun + 从句 + 主句', grammar: 'meskipun=尽管；同义 walaupun', scene: '学术/说明文让步', ex: ['Meskipun memiliki banyak manfaat, penggunaan kencur tetap perlu diperhatikan.（尽管益处多多，高良姜的使用仍需注意。）', 'Meskipun menantang, fotografi langit malam dapat dikuasai siapa pun dengan persiapan matang.（尽管有挑战性，只要准备充分，人人都能掌握夜景摄影。）'], slots: ['让步从句', '主句'], reuse: 2 }
  ],
  expressions: [
    { level: 'basic', scene: '下定义', id: '... adalah salah satu [类别] yang [形容词].', cn: '……是最[形容词]的[类别]之一。', note: '说明文开头引出对象：Kencur adalah salah satu jenis rempah...' },
    { level: 'intermediate', scene: '举例', id: 'Misalnya, [例子].', cn: '例如，……。', note: 'misalnya=例如；信号词后常出考点' },
    { level: 'intermediate', scene: '引用研究', id: 'Penelitian menunjukkan bahwa [结论].', cn: '研究表明……。', note: 'menunjukkan bahwa=表明；主旨题信号句' },
    { level: 'intermediate', scene: '顺序列举', id: 'Pertama, ... Kedua, ... Ketiga, ...', cn: '第一……第二……第三……。', note: '益处列举框架，写作第二段可复用' },
    { level: 'professional', scene: '总结立场', id: 'Dengan demikian, [结论].', cn: '由此可见，……。', note: 'dengan demikian=因此（正式）；文末结论信号' }
  ],
  affixes: [
    { no: 1, affix: 'ber-', type: '前缀', func: '构成动词：拥有/进行/处于', rule: 'ber- + 词根；词根首字母 r 时省一个 r（本轮第 2 轮，例词取自阅读语篇）', derivs: [{ root: 'makna', der: 'bermakna', zh: '有意义' }, { root: 'peran', der: 'berperan', zh: '发挥作用' }, { root: 'warna', der: 'berwarna-warni', zh: '五彩缤纷' }], examples: [{ id: 'Setiap warna bermakna berbeda dalam budaya Indonesia.', cn: '每种颜色在印尼文化中含义不同。' }, { id: 'Kencur berperan penting dalam pengobatan tradisional.', cn: '高良姜在传统医药中发挥重要作用。' }], link: 'ber-' },
    { no: 2, affix: 'be-', type: '前缀', func: '构成动词：处于/进行（应用面较 ber- 窄）', rule: 'be- + 名词/形容词；常见于 kerja/basis 等词', derivs: [{ root: 'kerja', der: 'bekerja', zh: '工作' }, { root: 'kerja sama', der: 'bekerja sama', zh: '合作' }, { root: 'basis', der: 'bebasis', zh: '以…为基础' }], examples: [{ id: 'Sebagian fotografer bekerja di lapangan pada malam hari.', cn: '一些摄影师夜间在野外工作。' }, { id: 'Jamu beras kencur bebasis resep turun-temurun.', cn: '姜糯药饮采用世代相传的配方。' }], link: 'be-' },
    { no: 3, affix: 'meN-', type: '前缀', func: '构成主动动词', rule: '词根首辅音同化：p→m, t→n, k→ng, s→ny', derivs: [{ root: 'pengaruh', der: 'memengaruhi', zh: '影响' }, { root: 'rangsang', der: 'merangsang', zh: '刺激' }, { root: 'cipta', der: 'menciptakan', zh: '创造' }], examples: [{ id: 'Warna dapat memengaruhi suasana hati seseorang.', cn: '颜色能影响人的情绪。' }, { id: 'Ruang berwarna hangat menciptakan kesan yang ramah.', cn: '暖色房间营造亲切的印象。' }], link: 'meN-' },
    { no: 4, affix: 'di-', type: '前缀', func: '构成被动动词', rule: 'di- + 动词原形，动作承受者作主语', derivs: [{ root: 'kaitkan', der: 'dikaitkan', zh: '被关联' }, { root: 'gunakan', der: 'digunakan', zh: '被使用' }, { root: 'pantulkan', der: 'dipantulkan', zh: '被反射' }], examples: [{ id: 'Warna merah sering dikaitkan dengan keberanian.', cn: '红色常被关联于勇气。' }, { id: 'Cahaya hijau dipantulkan kembali ke mata kita.', cn: '绿光被反射回我们的眼睛。' }], link: 'di-' },
    { no: 5, affix: 'ter-', type: '前缀', func: '被动/意外/状态', rule: 'ter- + 动词/形容词根', derivs: [{ root: 'tarik', der: 'tertarik', zh: '被吸引' }, { root: 'urai', der: 'terurai', zh: '被分解' }, { root: 'kenal', der: 'terkenal', zh: '著名' }], examples: [{ id: 'Fotografer lokal maupun mancanegara tertarik pada keindahan langit malam.', cn: '国内外摄影师都被夜空之美吸引。' }, { id: 'Cahaya putih terurai menjadi tujuh warna.', cn: '白光分解为七种颜色。' }], link: 'ter-' },
    { no: 6, affix: 'peN-/pe-', type: '前缀', func: '构成名词：执行者/工具', rule: 'peN- + 动词根（同化同 meN-）；少数用 pe-', derivs: [{ root: 'guna', der: 'pengguna', zh: '使用者' }, { root: 'teliti', der: 'peneliti', zh: '研究员' }, { root: 'minat', der: 'peminat', zh: '爱好者' }], examples: [{ id: 'Pengguna kamera profesional mengatur bukaan lensa dengan teliti.', cn: '专业相机使用者仔细调节光圈。' }, { id: 'Para peneliti menemukan sifat antiinflamasi kencur.', cn: '研究人员发现了高良姜的抗炎特性。' }], link: 'peN-/pe-' },
    { no: 7, affix: 'per-', type: '前缀', func: '反复/加强/使动', rule: 'per- + 动词/形容词根；常再叠 meN- 成 memper-', derivs: [{ root: 'banyak', der: 'perbanyak', zh: '使增多' }, { root: 'jelas', der: 'perjelas', zh: '阐明' }, { root: 'luas', der: 'perluas', zh: '拓宽' }], examples: [{ id: 'Perbanyak latihan soal sebelum ujian UKBI.', cn: 'UKBI 考前多刷题。' }, { id: 'Artikel ini memperjelas teknik dasar fotografi malam.', cn: '本文阐明夜景摄影的基本技巧。' }], link: 'per-' },
    { no: 8, affix: 'memper-/diper-', type: '前缀', func: '使动/加强：使更…', rule: 'memper- + 形容词/动词根；被动 diper-', derivs: [{ root: 'besar', der: 'memperbesar', zh: '放大' }, { root: 'kuat', der: 'memperkuat', zh: '加强' }, { root: 'tinggi', der: 'mempertinggi', zh: '提高' }], examples: [{ id: 'Bukaan lebar memperbesar jumlah cahaya yang masuk.', cn: '大光圈增加进光量。' }, { id: 'Pemerintah memperkuat sistem pasokan air bersih.', cn: '政府加强净水供应系统。' }], link: 'memper-/diper-' },
    { no: 9, affix: 'se-', type: '前缀', func: '统一/整个；尽可能地', rule: 'se- + 数词/名词/形容词；与 -nya/-mungkin 连用表尽量', derivs: [{ root: 'kaligus', der: 'sekaligus', zh: '同时' }, { root: 'dunia', der: 'sedunia', zh: '全世界' }, { root: 'hari', der: 'sehari', zh: '一整天' }], examples: [{ id: 'Petani menanam dengan jarak tertentu sekaligus memastikan cahaya optimal.', cn: '农民按一定间距种植，同时确保光照最佳。' }, { id: 'Kurma dikenal luas sedunia sebagai buah kering kaya nutrisi.', cn: '椰枣作为高营养干果享誉全球。' }], link: 'se-' },
    { no: 10, affix: 'ke-', type: '前缀', func: '构成名词：状态/性质（多与 -an 连用）', rule: 'ke- + 词根；与 -an 连用构成抽象名词（见词缀 20）', derivs: [{ root: 'satu', der: 'kesatuan', zh: '统一/团结' }, { root: 'hadir', der: 'kehadiran', zh: '出席/存在' }, { root: 'tua', der: 'ketua', zh: '主席' }], examples: [{ id: 'Kehadiran polusi cahaya mengganggu hasil foto.', cn: '光污染的存在干扰成像效果。' }, { id: 'Kesatuan warna dan bentuk menciptakan desain yang efektif.', cn: '色彩与形态的统一造就有效的设计。' }], link: 'ke-' }
  ],
  quiz: day4Quiz
};

// ---------- Day5 写作与口语·满分策略 ----------
const day5 = {
  date: '11-30',
  theme: '写作与口语·满分策略',
  readingPassage: day5Passages,
  vocab: [
    { w: 'manfaat', ipa: '/man.fa.at/', cn: '益处；好处', level: '基础', note: '库已收｜berbagai manfaat 各种益处；写作列举万能词' },
    { w: 'terurai', ipa: '/tə.ru.ai/', cn: '（被）分解；展开', level: '进阶', note: 'cahaya terurai menjadi spektrum 光色散为光谱（ter- 状态）' },
    { w: 'perbandingan', ipa: '/pər.ban.diŋ.an/', cn: '比较；对比', level: '进阶', note: '库已收｜perbandingan BBG dan BBM 燃气燃油对比（口语真题话题）' },
    { w: 'kekeringan', ipa: '/kə.kə.riŋ.an/', cn: '干旱', level: '进阶', note: 'mengatasi kekeringan 应对干旱（写作真题 hujan buatan 核心词）' },
    { w: 'sembelit', ipa: '/səm.bə.lit/', cn: '便秘', level: '进阶', note: 'mencegah sembelit 预防便秘；健康类阅读高频' },
    { w: 'presipitasi', ipa: '/prə.si.pi.ta.si/', cn: '降水', level: '专业', note: 'merangsang presipitasi 促成降水；气象术语（写作题用）' },
    { w: 'emisi', ipa: '/e.mi.si/', cn: '排放', level: '专业', note: '库已收｜emisi lebih rendah 更低排放；环境比较话题核心' }
  ],
  phrases: [
    { id: 'pertama-tama', cn: '首先', usage: '写作/口语段首列举', note: '同 pertama；更强调开端', level: 'basic' },
    { id: 'selain itu', cn: '此外', usage: '递进补充', note: '最常用写作连接词之一', level: 'basic' },
    { id: 'oleh karena itu', cn: '因此', usage: '因果论证（正式）', note: '口语可用 jadi 替代', level: 'intermediate' },
    { id: 'dengan demikian', cn: '由此可见；因而', usage: '结论推进', note: 'demikian=这样；正式连接词', level: 'intermediate' },
    { id: 'menurut saya', cn: '依我看', usage: '口语/写作引观点', note: 'menurut + 人 = 依某人之见', level: 'basic' }
  ],
  patterns: [
    { level: 'basic', cat: '口语开场', formula: 'Menurut saya, [观点句].', cn: '依我看，[观点句]。', structure: 'Menurut saya + 观点句', grammar: 'menurut=根据/依；menurut saya 引观点，后接完整句', scene: '口语/写作表达观点', ex: ['Menurut saya, BBG lebih ramah lingkungan daripada BBM.（我认为燃气比燃油更环保。）', 'Menurut saya, hujan buatan penting untuk mengatasi kekeringan.（我认为人工降雨对应对干旱很重要。）'], slots: ['观点句'], reuse: 3 },
    { level: 'basic', cat: '列举框架', formula: 'Pertama, [论点1]. Kedua, [论点2]. Ketiga, [论点3].', cn: '第一，[论点1]；第二，[论点2]；第三，[论点3]。', structure: 'Pertama + 句 + Kedua + 句 + Ketiga + 句', grammar: 'pertama/kedua/ketiga 列举标记；写作第二段主体框架', scene: '写作主体段列举益处', ex: ['Pertama, kurma memberikan energi cepat. Kedua, seratnya melancarkan pencernaan. Ketiga, kaliumnya mengatur tekanan darah.（第一，椰枣提供快速能量；第二，其纤维促进消化；第三，其钾调节血压。）'], slots: ['论点1', '论点2', '论点3'], reuse: 2 },
    { level: 'intermediate', cat: '因果论证', formula: '...; oleh karena itu [结论句].', cn: '……；因此[结论句]。', structure: '原因句 + oleh karena itu + 结论句', grammar: '正式因果连接词置于句首；前面需先陈述原因', scene: '写作因果推进', ex: ['Kandungan gulanya tinggi; oleh karena itu penderita diabetes harus berhati-hati.（含糖量高，因此糖尿病患者须谨慎。）', 'Emisi BBG lebih rendah; oleh karena itu BBG lebih ramah lingkungan.（燃气排放更低，因此更环保。）'], slots: ['结论句'], reuse: 3 },
    { level: 'intermediate', cat: '对比论证', formula: 'Dibandingkan dengan [A], [B] lebih [形容词].', cn: '与[A]相比，[B]更[形容词]。', structure: 'Dibandingkan dengan + A + B + lebih + 形容词', grammar: 'dibandingkan dengan=与…相比；lebih + 形容词构成比较级', scene: '口语/写作比较', ex: ['Dibandingkan dengan BBM, BBG menghasilkan emisi yang lebih rendah.（与燃油相比，燃气排放更低。）', 'Dibandingkan dengan kurma kering, kurma segar tidak terlalu manis.（与干椰枣相比，新鲜椰枣不那么甜。）'], slots: ['A', 'B', '形容词'], reuse: 2 },
    { level: 'professional', cat: '总结收尾', formula: 'Dengan demikian, dapat disimpulkan bahwa [结论]. Harapannya, [期望].', cn: '由此可见，可以得出结论：[结论]。期望[期望]。', structure: 'Dengan demikian + dapat disimpulkan bahwa + 结论 + Harapannya + 期望', grammar: 'dapat disimpulkan bahwa=可以总结为（被动式）；harapannya=期望', scene: '写作第三段收尾', ex: ['Dengan demikian, dapat disimpulkan bahwa hujan buatan bermanfaat untuk mengatasi kekeringan. Harapannya, teknologi ini semakin ramah lingkungan.（由此可见，人工降雨有利于缓解干旱。期望这项技术越来越环保。）'], slots: ['结论', '期望'], reuse: 2 }
  ],
  expressions: [
    { level: 'basic', scene: '口语开场', id: 'Saya akan mempresentasikan pendapat saya tentang [话题].', cn: '我将就[话题]发表我的看法。', note: 'presentation 标准开场' },
    { level: 'intermediate', scene: '表达观点', id: 'Saya berpendapat bahwa [观点].', cn: '我认为[观点]。', note: 'berpendapat=认为（比 saya pikir 正式）' },
    { level: 'intermediate', scene: '递进强调', id: 'Bahkan, [递进句].', cn: '甚至，[递进句]。', note: 'bahkan=甚至；口语提分词' },
    { level: 'intermediate', scene: '让步转折', id: 'Di sisi lain, [对比句].', cn: '另一方面，[对比句]。', note: 'di sisi lain=另一方面' },
    { level: 'professional', scene: '致谢收尾', id: 'Terima kasih atas perhatiannya.', cn: '感谢大家的聆听。', note: 'atas perhatiannya=感谢您的关注（固定搭配）' }
  ],
  affixes: [
    { no: 11, affix: '-an', type: '后缀', func: '构成名词：结果/事物/场所', rule: '动词/形容词根 + -an（本轮第 2 轮，例词取自阅读语篇）', derivs: [{ root: 'kandung', der: 'kandungan', zh: '含量' }, { root: 'tampil', der: 'tampilan', zh: '外观/显示' }, { root: 'makan', der: 'makanan', zh: '食物' }], examples: [{ id: 'Kandungan gula alami kurma cukup tinggi.', cn: '椰枣的天然含糖量相当高。' }, { id: 'Tampilan warna biru memberikan kesan profesional.', cn: '蓝色外观给人专业感。' }], link: '-an' },
    { no: 12, affix: '-kan', type: '后缀', func: '构成及物/使役动词', rule: '动词/形容词/名词根 + -kan', derivs: [{ root: 'tingkat', der: 'tingkatkan', zh: '提高' }, { root: 'lancar', der: 'lancarkan', zh: '使通畅' }, { root: 'tambah', der: 'tambahkan', zh: '添加' }], examples: [{ id: 'Teknik budidaya dapat meningkatkan produktivitas tanaman.', cn: '栽培技术能提高作物生产力。' }, { id: 'Serat dalam kurma melancarkan sistem pencernaan.', cn: '椰枣中的纤维使消化系统通畅。' }], link: '-kan' },
    { no: 13, affix: '-i', type: '后缀', func: '构成及物动词：给予/重复/朝向', rule: '动词根 + -i，后接对象（人或地点）', derivs: [{ root: 'hubung', der: 'menghubungi', zh: '联系' }, { root: 'kenal', der: 'mengenali', zh: '辨认' }, { root: 'hadir', der: 'menghadiri', zh: '出席' }], examples: [{ id: 'Silakan menghubungi kantor hukum untuk berkonsultasi.', cn: '请联系律师事务所咨询。' }, { id: 'Dia mampu mengenali jenis mineral hanya dengan melihatnya.', cn: '他仅看一眼就能辨认矿物种类。' }], link: '-i' },
    { no: 14, affix: '-nya', type: '后缀', func: '第三人称/定指：他的/那个/该', rule: '名词 + -nya，回指已知事物', derivs: [{ root: 'kandung', der: 'kandungannya', zh: '其含量' }, { root: 'laju', der: 'lajunya', zh: '其速率' }, { root: 'hasil', der: 'hasilnya', zh: '其结果' }], examples: [{ id: 'Kandungannya kaya serat dan kalium.', cn: '它富含纤维和钾。' }, { id: 'Laju fotosintesis bergantung pada intensitas cahaya.', cn: '光合作用速率取决于光强。' }], link: '-nya' },
    { no: 15, affix: '-ku', type: '后缀', func: '第一人称所有格：我的', rule: '名词 + -ku（口语/书面均可）', derivs: [{ root: 'kesimpulan', der: 'kesimpulanku', zh: '我的结论' }, { root: 'harapan', der: 'harapanku', zh: '我的期望' }, { root: 'jawaban', der: 'jawabanku', zh: '我的回答' }], examples: [{ id: 'Kesimpulanku, BBG lebih hemat dalam jangka panjang.', cn: '我的结论是，燃气长期更省钱。' }], link: '-ku' },
    { no: 16, affix: '-mu', type: '后缀', func: '第二人称所有格：你的', rule: '名词 + -mu（亲密/非正式场合）', derivs: [{ root: 'jawaban', der: 'jawabanmu', zh: '你的回答' }, { root: 'presentasi', der: 'presentasimu', zh: '你的展示' }, { root: 'pendapat', der: 'pendapatmu', zh: '你的看法' }], examples: [{ id: 'Apa pendapatmu tentang perbandingan ini?', cn: '你对这个对比有什么看法？' }], link: '-mu' },
    { no: 17, affix: '-lah/-kah/-pun/-tah', type: '后缀', func: '强调/疑问/让步小品词', rule: '-lah 强调；-kah 疑问；-pun 即使/也；-tah 疑问（古体）', derivs: [{ root: 'mari', der: 'marilah', zh: '来吧' }, { root: 'apa', der: 'apakah', zh: '是否' }, { root: 'siapa', der: 'siapapun', zh: '无论谁' }], examples: [{ id: 'Marilah kita mulai presentasinya.', cn: '让我们开始展示吧。' }, { id: 'Apakah BBG lebih efisien daripada BBM?', cn: '燃气是否比燃油更高效？' }], link: '-lah/-kah/-pun/-tah' },
    { no: 18, affix: 'meN-...-kan', type: '环缀', func: '致使/为动动词', rule: 'meN- + 动词根 + -kan', derivs: [{ root: 'kembali', der: 'mengembalikan', zh: '使恢复' }, { root: 'tingkat', der: 'meningkatkan', zh: '提高' }, { root: 'lanjut', der: 'melanjutkan', zh: '继续' }], examples: [{ id: 'Kurma dikonsumsi saat berbuka untuk mengembalikan energi.', cn: '椰枣在开斋时食用以恢复能量。' }, { id: 'Lampu LED merah dan biru meningkatkan produktivitas tanaman.', cn: '红蓝 LED 灯提高作物生产力。' }], link: 'meN-...-kan' },
    { no: 19, affix: 'meN-...-i', type: '环缀', func: '及物动词：给予/重复/朝向', rule: 'meN- + 动词根 + -i，后接对象', derivs: [{ root: 'hadir', der: 'menghadiri', zh: '出席' }, { root: 'kabar', der: 'mengabari', zh: '告知' }, { root: 'hias', der: 'menghiasi', zh: '装饰' }], examples: [{ id: 'Seluruh mahasiswa diharapkan menghadiri seminar itu.', cn: '全体学生都应出席该讲座。' }, { id: 'Panitia akan mengabari peserta jadwal presentasi.', cn: '筹委会将通知参与者展示日程。' }], link: 'meN-...-i' },
    { no: 20, affix: 'ke-...-an', type: '环缀', func: '构成名词：状态/性质', rule: 'ke- + 形容词根 + -an', derivs: [{ root: 'sehat', der: 'kesehatan', zh: '健康' }, { root: 'kering', der: 'kekeringan', zh: '干旱' }, { root: 'subur', der: 'kesuburan', zh: '肥沃' }], examples: [{ id: 'Kurma berkontribusi pada kesehatan jantung.', cn: '椰枣有益于心脏健康。' }, { id: 'Hujan buatan dikembangkan untuk mengatasi kekeringan.', cn: '人工降雨技术为应对干旱而开发。' }], link: 'ke-...-an' }
  ],
  quiz: day5Quiz,
  speakingPrep: {
    topic: 'BBG vs BBM 比较（Perbandingan BBG dan BBM）',
    outline: [
      'Pendahuluan: BBG (Bahan Bakar Gas) dan BBM (Bahan Bakar Minyak) adalah dua jenis bahan bakar yang umum digunakan.（开场：燃气与燃油是两种常用燃料，先给定义。）',
      'Penggunaan: BBM lebih umum karena infrastruktur luas; BBG terbatas pada kendaraan tertentu namun lebih aman.（使用：燃油因基础设施广而更普及；燃气限于特定车辆但更安全。）',
      'Dampak lingkungan: BBG menghasilkan emisi lebih rendah dan lebih ramah lingkungan dibandingkan BBM.（环境影响：燃气排放更低、更环保——这是最有力的论点。）',
      'Efisiensi biaya: BBG lebih murah dalam jangka panjang, meskipun konversi awal membutuhkan biaya.（成本效率：燃气长期更便宜，尽管初期改装要花钱。）',
      'Kesimpulan: Pilihan tergantung kebutuhan, anggaran, dan kepedulian lingkungan; ke depan BBG sebaiknya didorong.（结论：选择取决于需求、预算与环保意识；建议推广燃气。）'
    ]
  },
  writingPrep: {
    topic: 'hujan buatan（人工降雨）',
    paragraphs: [
      'Paragraf 1 (Pendahuluan): Hujan buatan merupakan teknologi modifikasi cuaca untuk mengatasi kekeringan. Teknologi ini menyebarkan zat kimia ke awan untuk merangsang terjadinya presipitasi.（第一段·引言：人工降雨是应对干旱的天气改良技术——定义+原理两句即可。）',
      'Paragraf 2 (Manfaat): Pertama, mengatasi kekeringan yang berdampak pada pertanian dan air bersih. Kedua, membantu membersihkan udara dari polusi. Ketiga, mencegah kebakaran hutan dan lahan.（第二段·益处：用 Pertama/Kedua/Ketiga 三点框架，每点一句。）',
      'Paragraf 3 (Penutup): Berdasarkan uraian tersebut, hujan buatan bermanfaat mengatasi kekeringan dan polusi udara. Harapannya, teknologi ini dikembangkan lebih lanjut agar lebih efektif dan ramah lingkungan.（第三段·结论：复述立场+未来期望，用 Berdasarkan/Harapannya 收尾。）'
    ]
  }
};

// ---------- 组装 ----------
const out = {
  caKey: 'ukbi_pack1',
  title: 'CA·UKBI第1套 / CA UKBI Paket 1',
  icon: '🅿️1',
  level: 'UKBI备考',
  days: 5,
  day1, day2, day3, day4, day5
};

const path = '/root/.openclaw/workspace/agents/UKBI/ca_pack1_content.json';
fs.writeFileSync(path, JSON.stringify(out, null, 2), 'utf8');
console.log('WRITTEN:', path, fs.statSync(path).size, 'bytes');

// ---------- 自查 ----------
const back = JSON.parse(fs.readFileSync(path, 'utf8'));
const days = ['day1', 'day2', 'day3', 'day4', 'day5'];
let ok = true;
const assert = (cond, msg) => { if (!cond) { ok = false; console.log('FAIL:', msg); } };

assert(back.caKey === 'ukbi_pack1', 'caKey');
assert(back.days === 5, 'days');
for (const d of days) {
  const day = back[d];
  const nV = day.vocab.length, nP = day.phrases.length, nPa = day.patterns.length;
  const nE = day.expressions.length, nA = day.affixes.length, nQ = day.quiz.length;
  console.log(`${d}: date=${day.date} theme="${day.theme}" vocab=${nV} phrases=${nP} patterns=${nPa} expressions=${nE} affixes=${nA} quiz=${nQ}${day.readingPassage ? ' passages=' + day.readingPassage.length : ''}`);
  assert(nV === 7, d + ' vocab=7');
  assert(nP === 5, d + ' phrases=5');
  assert(nPa === 5, d + ' patterns=5');
  assert(nE === 5, d + ' expressions=5');
  assert(nA === 10, d + ' affixes=10');
  // patterns 必带 cn
  day.patterns.forEach((p, i) => assert(p.cn && p.cn.length > 0, `${d} patterns[${i}] 缺 cn`));
  day.patterns.forEach((p, i) => assert(Array.isArray(p.ex) && p.ex.length >= 1, `${d} patterns[${i}] ex 非数组`));
  // vocab level 合法
  day.vocab.forEach((v, i) => assert(['基础', '进阶', '专业'].includes(v.level), `${d} vocab[${i}] level=${v.level}`));
  // quiz a 索引合法
  day.quiz.forEach((q, i) => assert(q.a >= 0 && q.a < q.opts.length, `${d} quiz[${i}] a 越界`));
  // affixes derivs/examples 数量
  day.affixes.forEach((a, i) => assert(a.derivs.length >= 2, `${d} affixes[${i}] derivs<2`));
}
assert(back.day1.quiz.length === 20, 'day1 quiz=20 (实际 ' + back.day1.quiz.length + ')');
assert(back.day2.quiz.length === 19, 'day2 quiz=19（no.39 图题跳过，实际 ' + back.day2.quiz.length + '）');
assert(back.day3.quiz.length === 25, 'day3 quiz=25');
assert(back.day4.quiz.length === 24, 'day4 quiz=24');
assert(back.day5.quiz.length === 16, 'day5 quiz=16');
assert(back.day4.readingPassage.length === 3, 'day4 passages=3');
assert(back.day5.readingPassage.length === 2, 'day5 passages=2');
assert(back.day5.speakingPrep && back.day5.speakingPrep.outline.length === 5, 'speakingPrep');
assert(back.day5.writingPrep && back.day5.writingPrep.paragraphs.length === 3, 'writingPrep');

// 词缀编号检查：day1 1-10, day2 11-20, day3 21-30, day4 1-10, day5 11-20
const nos = d => back[d].affixes.map(a => a.no).join(',');
assert(nos('day1') === '1,2,3,4,5,6,7,8,9,10', 'day1 affix nos: ' + nos('day1'));
assert(nos('day2') === '11,12,13,14,15,16,17,18,19,20', 'day2 affix nos: ' + nos('day2'));
assert(nos('day3') === '21,22,23,24,25,26,27,28,29,30', 'day3 affix nos: ' + nos('day3'));
assert(nos('day4') === '1,2,3,4,5,6,7,8,9,10', 'day4 affix nos: ' + nos('day4'));
assert(nos('day5') === '11,12,13,14,15,16,17,18,19,20', 'day5 affix nos: ' + nos('day5'));

// quiz 原题保真抽检：与 pack 逐字比对 q/opts/exp
const quizChecks = [
  ['day1', L.filter(x => x.no >= 1 && x.no <= 20)],
  ['day2', L.filter(x => x.no >= 21 && x.no <= 40 && !x.figureRequired)],
  ['day3', G],
  ['day4', [...wac[0].questions, ...wac[1].questions, ...wac[2].questions]],
  ['day5', [...wac[3].questions, ...wac[4].questions]]
];
let qTotal = 0, qBad = 0;
for (const [dn, src] of quizChecks) {
  src.forEach((s, i) => {
    qTotal++;
    const mine = back[dn].quiz[i];
    if (mine.q !== s.q) { qBad++; console.log(`QUIZ-MISMATCH ${dn}[${i}].q`); }
    if (JSON.stringify(mine.opts) !== JSON.stringify(strip(s.opts))) { qBad++; console.log(`QUIZ-MISMATCH ${dn}[${i}].opts`); }
    if (mine.exp !== s.exp) { qBad++; console.log(`QUIZ-MISMATCH ${dn}[${i}].exp`); }
    if (mine.a !== A2I[s.answer]) { qBad++; console.log(`QUIZ-MISMATCH ${dn}[${i}].a`); }
  });
}
console.log(`quiz fidelity: ${qTotal - qBad}/${qTotal} verbatim PASS`);

// 阅读语篇保真
['day4', 'day5'].forEach(dn => {
  const src = dn === 'day4' ? wac.slice(0, 3) : wac.slice(3, 5);
  src.forEach((p, i) => {
    assert(back[dn].readingPassage[i].title === p.title, `${dn} passage[${i}].title`);
    assert(back[dn].readingPassage[i].text === p.text, `${dn} passage[${i}].text 不保真`);
  });
});
console.log('passage fidelity: PASS');

console.log(ok ? '=== ALL CHECKS PASS ===' : '=== CHECKS FAILED ===');
