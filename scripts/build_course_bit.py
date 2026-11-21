#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# E套10词 + CA话题5新增8词 BIT 九字段入库件
import io, json, os
WS = '/root/.openclaw/workspace/'

def F(form, pos, cn): return {"form": form, "pos": pos, "cn": cn}
def X(scene, id_, cn): return {"scene": scene, "id": id_, "cn": cn}
def E(word, ipa, cn, en, root, forms, formsNote, note, synonyms, antonyms, examples):
    return {"word": word, "ipa": ipa, "cn": cn, "en": en, "root": root,
            "forms": forms, "formsNote": formsNote, "note": note,
            "synonyms": synonyms, "antonyms": antonyms, "examples": examples}

entries = []

# ============ E套 10词（与B/C/D 30词零重复） ============

entries.append(E(
 "sikap", "/ˈsi.kap/", "态度；立场", "attitude; stance",
 "sikap（词根）",
 [F("sikap","名","态度"), F("bersikap","动","持…态度"), F("sikapnya","变形","他/她的态度"), F("sikap positif","短语","积极态度")],
 "ber- 动词化：sikap → bersikap（采取态度）；bersikap terbuka = 持开放态度",
 "UKBI 听力推断题题眼：menanyakan sikap pembicara = 问说话者态度",
 ["pendirian（立场）", "sudut pandang（视角）"],
 [],
 [X("听力推断","Soal terakhir menanyakan sikap pembicara terhadap usulan itu.","（最后一题问说话者对提议的态度。）"),
  X("面试应对","Dia bersikap tenang meskipun ditanya hal sulit.","（尽管被问难题，他态度镇定。）"),
  X("商务沟通","Sikap terbuka memudahkan negosiasi.","（开放的态度让谈判更顺畅。）")]))

entries.append(E(
 "nada", "/ˈna.da/", "语气；音调；色调", "tone; intonation",
 "nada（借词，经葡萄牙语/意大利语 nada 音乐术语）",
 [F("nada","名","语气/音调"), F("nadanya","变形","其语气"), F("nada bicara","短语","说话的语气"), F("nada warna","短语","色调")],
 "借词无派生；音乐域=音高，日常域=语气，绘画域=色调",
 "态度题关键线索：nada suara（语气）比用词更真实；kesal/senang/ragu 藏在这里",
 ["intonasi（语调·近义）", "suasana nada（语气氛围）"],
 [],
 [X("听力推断","Tangkap nadanya: kesal, senang, atau ragu.","（抓住语气：不满、高兴还是犹豫。）"),
  X("日常交流","Jangan salah menafsirkan nada bicaranya.","（别误读他的语气。）"),
  X("演讲技巧","Nada suara yang hangat memikat pendengar.","（温暖的音色吸引听众。）")]))

entries.append(E(
 "implikasi", "/im.pli.ˈka.si/", "隐含意义；暗示；影响", "implication",
 "implisit（含蓄的·借词）→ implikasi（名）",
 [F("implikasi","名","隐含意义"), F("implisit","形","含蓄的"), F("implisitnya","副","含蓄地说")],
 "借词族：implisit（adj）↔ eksplisit（明说的）；implikasi（n）",
 "与 tersurat/tersirat 对举：pernyataan tersurat 字面陈述 vs implikasi 言外之意",
 ["akibat（后果·近义）", "makna tersirat（隐含意思）"],
 ["pernyataan tersurat（字面陈述）"],
 [X("阅读推断","Temukan implikasi dari paragraf terakhir.","（找出最后一段的隐含意义。）"),
  X("商务分析","Keputusan itu punya implikasi biaya besar.","（那个决定有很大的成本影响。）"),
  X("写作审题","Jangan hanya menulis yang tersurat, pikirkan implikasinya.","（别只写字面内容，想想言外之意。）")]))

entries.append(E(
 "gaya", "/ˈga.ja/", "风格；方式；派头", "style; manner",
 "gaya（梵语借词 gaya 经由印尼语固化）",
 [F("gaya","名","风格"), F("bergaya","形","有风格的"), F("gayanya","变形","其风格"), F("gaya hidup","短语","生活方式")],
 "ber- 形容词化：bergaya（有派头的）",
 "写作题审题词：gaya formal/santai/persuasif；日常：gaya hidup（生活方式）高频",
 ["corak（风格·近义）", "model（款式）"],
 [],
 [X("写作审题","Tentukan dulu gaya yang diminta: formal atau santai.","（先确定要求的风格：正式还是随和。）"),
  X("人物描述","Dia bergaya sederhana meski punya jabatan tinggi.","（他虽居高位，作风却很简朴。）"),
  X("生活方式","Gaya hidup sehat meningkatkan konsentrasi belajar.","（健康的生活方式提升学习专注力。）")]))

entries.append(E(
 "logika", "/lo.ˈgi.ka/", "逻辑；推理", "logic; reasoning",
 "logika（希腊语经荷兰语 logica 借词）",
 [F("logika","名","逻辑"), F("logis","形","合逻辑的"), F("illogis","形","不合逻辑的·借词")],
 "借词族：logika（n）↔ logis（adj）；⚠️ 勿拼 ilogis，标准借词 illogis",
 "写后朗读自检核心：memeriksa logika dan kelancaran tulisan",
 ["penalaran（推理）", "akal sehat（常识）"],
 ["illogis（不合逻辑）"],
 [X("写作自检","Baca ulang untuk memeriksa logika paragraf.","（重读一遍检查段落逻辑。）"),
  X("辩论场景","Argumenmu logis dan mudah diikuti.","（你的论证合逻辑、好跟。）"),
  X("试题分析","Jawaban itu tidak masuk akal, melanggar logika teks.","（那个答案不合理，违背了文本逻辑。）")]))

entries.append(E(
 "rinci", "/ˈrin.tʃi/", "详细的；详尽的", "detailed; elaborate",
 "rinci（词根）",
 [F("rinci","形","详细的"), F("rincian","名","明细"), F("merinci","动","详细说明"), F("secara rinci","短语","详细地")],
 "-an 名词化：rinci → rincian（明细/细目）；ke-...-an? 不用",
 "细节题关键词：detail rinci；单据场景 rincian biaya（费用明细）商务高频",
 ["detail（细节·借词）", "teliti（细致）"],
 ["ringkas（简要的）", "umum（笼统的）"],
 [X("阅读理解","Soalnya meminta detail rinci dari wacana.","（题目要求语篇的详细细节。）"),
  X("财务商务","Minta rincian biaya sebelum tanda tangan kontrak.","（签字前要费用明细。）"),
  X("工作汇报","Laporkan kemajuan proyek secara rinci.","（详细汇报项目进展。）")]))

entries.append(E(
 "tampilan", "/tam.ˈpi.lan/", "呈现；外观；展示界面", "appearance; presentation; display",
 "tampil（出现/展示）→ -an 名词化",
 [F("tampil","动","出场/展示"), F("tampilan","名","呈现/外观"), F("menampilkan","动","展示·及物")],
 "-an 名词化：tampil → tampilan；meN-...-kan → menampilkan（使展示）",
 "多域词：文档呈现（tampilan dokumen）、仪表外观、UI 界面",
 ["penampilan（表现·近义）", "wajah（脸面·口语）"],
 [],
 [X("文档评价","Tampilan laporan perlu rapi dan profesional.","（报告呈现要整洁专业。）"),
  X("商品选购","Ia menilai barang dari tampilan luar.","（他从外观评估商品。）"),
  X("软件应用","Tampilan aplikasi belajarnya sederhana.","（学习应用的界面很简洁。）")]))

entries.append(E(
 "tersurat", "/tər.ˈsu.rat/", "字面的；明说的（内容）", "explicit; stated in the text",
 "surat（写）→ ter-...? 实为 ter- + surat（被写出）的形容词化",
 [F("surat","名/动根","信/写"), F("tersurat","形","字面的"), F("tersirat","形","隐含的·对照"), F("pernyataan tersurat","短语","字面陈述")],
 "ter- + 动词根 = 状态形容词：tersurat（被写明的）↔ tersirat（被暗示的）",
 "阅读题二分法核心：tersurat 文中有原话，tersirat 要推断——选项混二者即是陷阱",
 ["eksplisit（明说的·借词）", "tertulis（书面的）"],
 ["tersirat（隐含的）", "implisit（含蓄的）"],
 [X("阅读辨析","Jawaban tersurat langsung ada di teks.","（字面答案文中直接有。）"),
  X("审题提醒","Beda soal tersurat dan tersirat, baca petunjuknya.","（分清字面题和推断题，读题干。）"),
  X("合同条款","Syaratnya tersurat jelas dalam kontrak.","（条款在合同里写得明明白白。）")]))

entries.append(E(
 "pernyataan", "/pər.nja.ˈta.an/", "陈述；表述；声明", "statement; declaration",
 "nyata（明显的）→ pe-...-an 名词化",
 [F("nyata","形","明显的"), F("pernyataan","名","陈述"), F("menyatakan","动","声明/表达"), F("pernyataan resmi","短语","正式声明")],
 "pe-...-an 名词化：nyata → pernyataan；meN- → menyatakan（表达）",
 "态度题载体：sikap 藏在 pernyataan 里；新闻域 pernyataan resmi（官方声明）",
 ["pernyataan resmi（正式声明）", "ucapan（话语·口语）"],
 [],
 [X("听力推断","Catat kesan dari setiap pernyataan penting.","（给每条重要陈述记下印象。）"),
  X("新闻语境","Kantor berita menyiarkan pernyataan resmi.","（通讯社播发了正式声明。）"),
  X("会议记录","Pernyataan peserta dicatat dalam notulen.","（与会者的陈述记入会议纪要。）")]))

entries.append(E(
 "narasi", "/na.ˈra.si/", "叙述；记叙文", "narrative",
 "narasi（拉丁语 narratio 经荷兰语借词）",
 [F("narasi","名","叙述"), F("naratif","形","叙事性的"), F("menceritakan","动","讲述·同源根 cerita")],
 "借词族：narasi（n）↔ naratif（adj）；同源口语根 cerita（故事）→ menceritakan",
 "写作第三题型：narasi 重 alur（脉络）——awal 开端、pergulatan 冲突、penyelesaian 结局",
 ["cerita（故事·口语）", "kisah（事迹·文学）"],
 [],
 [X("写作题型","Untuk narasi, urutan peristiwa harus jelas.","（写叙述文，事件顺序必须清楚。）"),
  X("文学讨论","Narasi pendek itu gayanya ringan.","（那篇短篇叙述笔调轻松。）"),
  X("工作报告","Laporannya berubah jadi narasi perjalanan dinas.","（他的报告写成了出差见闻录。）")]))

# ============ CA 话题5 新增 8词 ============

entries.append(E(
 "motif", "/mo.ˈtif/", "花纹；图案；主题动机", "motif; pattern",
 "motif（法语/荷兰语借词）",
 [F("motif","名","花纹"), F("bermotif","形","带花纹的"), F("motif batik","短语","巴迪花纹"), F("motifnya","变形","其图案")],
 "ber- 状态化：bermotif（带花纹的）；借词无其他派生",
 "与 corak 近义；batik 语境：motif parang（巴兰纹）、kawung（卡纹）是经典纹样名",
 ["corak（花纹·近义）", "pola（图案）"],
 [],
 [X("选购布料","Motif batik ini khas Pekalongan.","（这个巴迪花纹是北加浪岸特色。）"),
  X("服装描述","Kemejanya bermotif halus dan elegan.","（他的衬衫纹样细腻优雅。）"),
  X("室内设计","Motif ukiran dindingnya terinspirasi flora lokal.","（墙雕图案取材本地植物。）")]))

entries.append(E(
 "etalase", "/e.ta.ˈla.sə/", "橱窗；陈列货架", "display window; showcase",
 "etalase（荷兰语 etalage 借词）",
 [F("etalase","名","橱窗"), F("di etalase","短语","在橱窗里"), F("mengetalase? — 无","-","-")],
 "借词无派生；固定搭配：lihat-lihat etalase（逛橱窗）、barang etalase（陈列品）",
 "荷兰语借词群之一（与 kantor、resep 同源轨迹）；购物场景起点词",
 ["jendela toko（店窗·描述语）", "rak pajang（陈列架）"],
 [],
 [X("逛街场景","Sepatu itu menarik perhatian di etalase.","（那双鞋在橱窗里很抢眼。）"),
  X("商品陈列","Barang etalase tidak dijual terpisah?","（陈列品不单卖吗？）"),
  X("促销布置","Etalase toko dihias menjelang perayaan.","（店橱窗在庆典前布置一新。）")]))

entries.append(E(
 "pedagang", "/pə.ˈda.ɡaŋ/", "商贩；摊主；商人", "trader; vendor",
 "dagang（经商）→ pe- 施事前缀",
 [F("dagang","动根","经商/贸易"), F("pedagang","名","商贩"), F("berdagang","动","做买卖"), F("perdagangan","名","贸易")],
 "pe- 施事：dagang → pedagang（经商的人）；ber- → berdagang（做买卖）",
 "市场场景主角：与 pembeli（买家）相对；pe- 施事派生是商贸词族核心",
 ["penjual（卖家·近义）", "saudagar（巨商·文学）"],
 ["pembeli（买家）"],
 [X("传统市场","Pedagang pasar ramah dan suka bercanda.","（市场摊主热情又爱开玩笑。）"),
  X("商务洽谈","Kami kerja sama dengan pedagang grosir lokal.","（我们与本地批发商贩合作。）"),
  X("经济话题","Pedagang kecil terdampak kenaikan harga.","（小商贩受涨价冲击。）")]))

entries.append(E(
 "pasar tradisional", "/ˈpa.sar tra.di.si.ˈo.nal/", "传统市场", "traditional market",
 "pasar（波斯语 bazar 借词）+ tradisional（借词）",
 [F("pasar","名","市场"), F("pasar tradisional","短语","传统市场"), F("berpasar? — 少用","-","-")],
 "固定复合：pasar tradisional ↔ pasar modern/mall；与 toko（固定店铺）相对",
 "砍价文化主场：menawar 在这里天经地义；特产首选采购地",
 ["pasar（市场）", "bazaar（集市·借词）"],
 ["toko modern（现代商店）"],
 [X("议价场景","Di pasar tradisional harga bisa ditawar.","（在传统市场价钱能砍。）"),
  X("采购行程","Belanja bahan segar setiap pagi di pasar tradisional.","（每天早上去传统市场买新鲜食材。）"),
  X("文化观察","Pasar tradisional mencerminkan ekonomi rakyat.","（传统市场折射民生经济。）")]))

entries.append(E(
 "menukar", "/mu.ˈna.kar/", "更换；调换；兑换", "to exchange; to replace",
 "tukar（换）→ meN- 及物化（t 同化为 n）",
 [F("tukar","动根","换"), F("menukar","动","更换"), F("ditukar","被动","被换"), F("tukar tambah","短语","以旧换新"), F("menukarkan","动","替换成")],
 "meN- 同化：t 开头 → menukar（非 mentukar）；tukar tambah = 以旧换新（车/家电）",
 "售后核心动词：menukar ukuran（换码）、menukar barang cacat（换瑕疵品）",
 ["mengganti（更换·近义）", "tukar-menukar（互换）"],
 [],
 [X("售后换货","Saya mau menukar ukuran yang kekecilan.","（我要换小了的尺码。）"),
  X("货币兑换","Menukar uang asing di bank resmi.","（在银行换外币。）"),
  X("以旧换新","Mobil tua ditukar tambah dengan yang baru.","（旧车折价换了新车。）")]))

entries.append(E(
 "keluhan", "/kə.ˈlu.han/", "投诉；怨言；苦衷", "complaint; grievance",
 "keluh（叹苦）→ -an 名词化",
 [F("keluh","动根","叹苦"), F("keluhan","名","投诉"), F("mengeluh","动","抱怨"), F("kotak keluhan","短语","意见箱")],
 "-an 名词化：keluh → keluhan；meN- → mengeluh（发牢骚）",
 "售后场景正式词：menyampaikan keluhan（提出投诉）；比 komplain 更本地化",
 ["komplain（投诉·借词）", "gugatan（诉状·法律）"],
 ["pujian（表扬）", "apresiasi（赞赏）"],
 [X("提出投诉","Saya mau menyampaikan keluhan tentang kualitas.","（我要就质量提出投诉。）"),
  X("客户服务","Kotak keluhan diisi setiap minggu.","（意见箱每周都有人投。）"),
  X("日常吐槽","Jangan terlalu sering mengeluh di kantor.","（别在办公室老是抱怨。）")]))

entries.append(E(
 "cacat", "/ˈtʃa.tʃat/", "瑕疵；缺陷", "defect; flaw",
 "cacat（词根）",
 [F("cacat","形/名","瑕疵"), F("bercacat","形","有瑕疵的"), F("kecacatan","名","缺陷状态")],
 "ber- 状态化：bercacat（有瑕疵的）；ke-...-an → kecacatan（缺陷）",
 "退换货法定理由：barang cacat（瑕疵品）；勿与 cacar（天花）混淆",
 ["rusak（损坏·近义）", "cemar（污点·文学）"],
 ["sempurna（完美无瑕）", "utuh（完好）"],
 [X("售后场景","Barang ini cacat, saya mau ditukar.","（这商品有瑕疵，我要换。）"),
  X("质量检查","Produk bercacat ditolak di QC.","（有瑕疵的产品在质检被拒。）"),
  X("建筑验收","Kecacatan bangunan dicatat konsultan.","（建筑缺陷由顾问记录。）")]))

entries.append(E(
 "purna jual", "/pur.na dʒu.ˈal/", "售后（服务）", "after-sales (service)",
 "purna（梵语『后/完成』）+ jual（售）",
 [F("purna","词根","完成/之后"), F("jual","动根","卖"), F("layanan purna jual","短语","售后服务"), F("purna tugas","短语","退役/离任")],
 "固定复合：purna jual ↔ pra jual（售前）；purna tugas = 退役（军职/任期）",
 "商务保障词：买车/设备必问 layanan purna jual；客服部自称 divisi purna jual",
 ["purna jual", "servis purna jual（售后服务·同义）"],
 ["pra jual（售前）"],
 [X("采购谈判","Layanan purna jual termasuk dalam kontrak.","（售后服务写进了合同。）"),
  X("客服开场","Divisi purna jual, ada yang bisa kami bantu?","（售后服务部，有什么可以帮您？）"),
  X("品牌评价","Merek itu unggul di purna jual.","（那个品牌赢在售后。）")]))

data = {"entries": entries}
os.makedirs(WS + 'agents/BIT/notes/', exist_ok=True)
out = WS + 'agents/BIT/notes/course_1122_bit.json'
with io.open(out, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print('OK %d BIT entries -> %s | examples: %d' % (len(entries), out, sum(len(e['examples']) for e in entries)))
