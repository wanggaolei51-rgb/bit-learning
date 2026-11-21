#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# CA 话题5 shopping 购物消费：3天 × (7词+5词组+5句型+5表达+5词缀+10题) · v1.3配比
import io, json, os
WS = '/root/.openclaw/workspace/'

def V(w, cn, ipa, lv, note): return {"w": w, "cn": cn, "ipa": ipa, "level": lv, "note": note}
def P(id_, cn, usage, note, lv): return {"id": id_, "cn": cn, "usage": usage, "note": note, "level": lv}
def PA(cat, lv, formula, cn, structure, grammar, scene, ex, slots, reuse):
    return {"cat": cat, "level": lv, "formula": formula, "cn": cn, "structure": structure,
            "grammar": grammar, "scene": scene, "ex": ex, "slots": slots, "reuse": reuse}
def EX(lv, scene, id_, cn, note): return {"level": lv, "scene": scene, "id": id_, "cn": cn, "note": note}
def AF(no, affix, type_, func, rule, derivs, examples):
    return {"no": no, "affix": affix, "type": type_, "func": func, "rule": rule,
            "derivs": derivs, "examples": examples}
def D(root, der, zh): return {"root": root, "der": der, "zh": zh}
def Q(q, opts, a, exp, lv): return {"q": q, "opts": opts, "a": a, "exp": exp, "level": lv}

topic = {
 "title": "话题5: 购物消费",
 "icon": "🛍️",
 "level": "adv",
 "days": 3,
 "intro": "承接话题4餐饮点餐，本话题走进购物消费全场景：Day1 商场选购（尺码/试穿/材质），Day2 价格与议价（折扣/促销/传统市场砍价），Day3 退换与售后（换货/退款/保修/投诉）。镍冶炼园区商务采购视角，即学即用。",
 "day1": {
  "date": "2026-11-22",
  "theme": "商场选购",
  "vocab": [
   V("ukuran", "尺寸；尺码", "/ˈu.ku.ran/", "基础", "买衣服鞋第一问；ukuran 来自 ukur（量）+ -an"),
   V("pas", "合身的；正好的", "/pas/", "基础", "sepatunya pas = 鞋合脚；pas juga = 正好也是"),
   V("mencoba", "试穿；试用", "/mən.ˈtʃo.ba/", "进阶", "口语省 me- 说 coba；boleh dicoba = 能试吗"),
   V("motif", "花纹；图案", "/mo.ˈtif/", "进阶", "与 corak 近义；motif batik 是固定搭配"),
   V("bahan", "材质；布料", "/ˈba.han/", "进阶", "bahan katun（棉）/sutra（丝）/kulit（皮），挑礼品必问"),
   V("etalase", "橱窗；陈列货架", "/e.ta.ˈla.sə/", "专业", "荷兰语借词 etalage；lihat-lihat etalase = 逛橱窗"),
   V("merek", "品牌；商标", "/ˈmə.rək/", "基础", "merek terkenal 名牌；jangan tertipu merek palsu（假牌）")
  ],
  "phrases": [
   P("ada ukuran lain?", "还有别的尺码吗？", "试衣不合身时", "可用 S/M/L 或 37/38/39（鞋）；也可问 ukuran lebih besar（大一码）", "basic"),
   P("boleh dicoba?", "可以试穿吗？", "拿起商品问店员", "被动式 dicoba 更礼貌；口语 Boleh coba? 也行", "basic"),
   P("pas di badan", "（穿在）身上合身", "照镜子评价", "di badan = 在身上；口语升级 pas banget（超合身）", "basic"),
   P("lihat-lihat dulu", "先随便看看", "婉拒店员的跟随", "完整句：Cuma lihat-lihat, terima kasih.", "intermediate"),
   P("warna lain ada?", "有别的颜色吗？", "选颜色时", "warna = 颜色；断货回答 habis stok，可订说 bisa dipesan", "professional")
  ],
  "patterns": [
   PA("问尺码", "basic", "Ada ukuran [尺码]?", "有[尺码]吗？", "Ada + ukuran + 尺码", "Ada 表示『有』；尺码可用 M/40/42 或 besar/kecil（大/小码）", "服装店问码",
    ["Ada ukuran empat puluh dua?（有 42 码吗？）", "Ada ukuran lebih besar?（有大一码的吗？）", "Ada ukuran kecil untuk anak?（有儿童小码吗？）"],
    ["尺码"], "没有就说 habis / habis stok（断货）"),
   PA("试穿请求", "intermediate", "Boleh saya coba [衣物]? Ruang ganti di mana?", "我能试穿[衣物]吗？试衣间在哪？", "Boleh saya coba + 名词；Ruang ganti + di mana", "boleh 征求许可；ruang ganti（试衣间）是固定词", "商场试衣",
    ["Boleh saya coba kemeja ini? Ruang ganti di mana?（我能试这件衬衫吗？试衣间在哪？）", "Boleh saya coba sepatunya?（我能试这双鞋吗？）", "Boleh saya coba dulu sebelum beli?（买之前能先试试吗？）"],
    ["衣物"], "店员回应：Silakan, ruang ganti di sebelah sana（请，试衣间在那边）"),
   PA("材质询问", "professional", "[衣物] ini bahannya apa? Katun atau sutra?", "这件[衣物]是什么材质？棉还是丝？", "指示词 + ini + bahannya apa", "bahan + -nya 定指『这料子的』；列两选项是礼貌问法", "挑礼品",
    ["Kemeja ini bahannya apa? Katun atau sutra?（这件衬衫什么料？棉还是丝？）", "Tas ini bahan kulit asli?（这包是真皮吗？）", "Selendang ini bahannya tipis atau tebal?（这条围巾料薄还是厚？）"],
    ["衣物"], "常见材质：katun 棉/sutra 丝/kulit 皮/linen 麻/polyester 涤纶"),
   PA("闲逛婉拒", "basic", "Cuma lihat-lihat dulu, terima kasih.", "先随便看看，谢谢。", "Cuma + 动词重叠 + dulu", "cuma = 只；动词重叠表随意尝试；dulu = 先", "店员迎上来时",
    ["Cuma lihat-lihat dulu, terima kasih.（先随便看看，谢谢。）", "Kita lihat-lihat dulu ya.（我们先逛逛哈。）", "Cuma tanya harga dulu.（先问问价。）"],
    [], "店员回应：Silakan, saya di sini saja（请便，我就在这边）"),
   PA("决定购买", "intermediate", "Yang ini saja. Boleh dibungkus?", "就这件了。能包起来吗？", "Yang ini saja + Boleh di-动词", "yang ini = 这个；saja = 就；dibungkus 被动式更礼貌", "柜台结账前",
    ["Yang ini saja. Boleh dibungkus?（就这件，能包起来吗？）", "Yang biru saja, ukuran M.（就蓝色的，M 码。）", "Saya ambil dua. Boleh dibungkus terpisah?（我拿两件，分开包行吗？）"],
    [], "bungkus 是口语；正式用 dikemas（包装）")
  ],
  "expressions": [
   EX("basic", "进鞋店问码", "Sepatu ini ukuran berapa yang tersedia?", "这双鞋有哪些码？", "tersedia = 库存有；鞋码常用 39-44"),
   EX("basic", "礼貌问价", "Permisi, berapa harga yang ini?", "打扰一下，这个多少钱？", "正式说法；口语 Berapaan ini? / Berapa ini?"),
   EX("intermediate", "夸商品质量", "Bahan katunnya adem dan tidak mudah kusut.", "这棉料凉快而且不易皱。", "adem = 凉快；kusut = 皱；夸材质常用句式"),
   EX("intermediate", "试探折扣", "Kalau beli dua, bisa dapat potongan harga?", "买两件能便宜点吗？", "商场固定价少还价；批发店/市场更能谈"),
   EX("professional", "批量采购", "Kami mau pesan seragam untuk seratus karyawan.", "我们想订一百名员工的制服。", "seragam = 制服；批量采购找 toko grosir（批发店）")
  ],
  "affixes": [
   AF(1, "meN- 及物前缀（同化）", "前缀", "名词/不及物 → 及物动词", "c/t/d/j/z 前 N 同化为 n：coba→mencoba；t 前同化：tukar→menukar",
    [D("coba", "mencoba", "试穿"), D("ukur", "mengukur", "测量"), D("tukar", "menukar", "更换")],
    [{"id": "Saya mencoba sepatu itu.（我试了那双鞋。）", "cn": ""}, {"id": "Pelayan mengukur kaki saya.（店员量了我的脚。）", "cn": ""}]),
   AF(2, "di-...-kan 被动使役环缀", "环缀", "及物动词的礼貌被动式", "比 di- 更强调『被使做』；购物请求常见",
    [D("bungkus", "dibungkus", "被打包"), D("kemas", "dikemas", "被包装"), D("kirim", "dikirim", "被寄送")],
    [{"id": "Barangnya boleh dicoba dulu.（商品可以先试。）", "cn": ""}, {"id": "Pesanan akan dikirim besok.（订单明天寄出。）", "cn": ""}]),
   AF(3, "ber- 状态前缀", "前缀", "名词 → 处于/具有该状态的动词", "直接加词根；描述商品性状",
    [D("motif", "bermotif", "带花纹"), D("warna", "berwarna", "带颜色"), D("kualitas", "berkualitas", "有品质的")],
    [{"id": "Kain ini bermotif khas Jawa.（这块布是爪哇特色花纹。）", "cn": ""}, {"id": "Toko itu terkenal berkualitas.（那家店以品质著称。）", "cn": ""}]),
   AF(4, "pe-...-an 名物化环缀（变体 peng-）", "环缀", "动词 → 名词：动作或结果", "ukur → pengukuran（测量/尺码）；ganti → penggantian",
    [D("ukur", "pengukuran", "测量"), D("ganti", "penggantian", "更换"), D("pesan", "pemesanan", "订购")],
    [{"id": "Pengukuran badan gratis di sini.（这里免费量体。）", "cn": ""}, {"id": "Penggantian barang cacat wajib dilayani.（瑕疵品更换必须受理。）", "cn": ""}]),
   AF(5, "se- 相同/配对前缀", "前缀", "表『同一/相配』", "seukuran（同尺寸）、sepasang（一双/一对）、sehangat（同样暖）",
    [D("ukuran", "seukuran", "同尺寸"), D("pasang", "sepasang", "一双"), D("harga", "seharga", "同价")],
    [{"id": "Kami seukuran, bisa pinjam baju.（我俩同尺码，可以互借衣服。）", "cn": ""}, {"id": "Sepatu dijual sepasang.（鞋按双卖。）", "cn": ""}])
  ],
  "quiz": [
   Q("ukuran 的动词词根是？", ["ukur（量）", "ukuran", "mengukur", "pengukuran"], 0, "ukur → ukuran（尺寸）；mengukur 及物动词；pengukuran 名词。", "basic"),
   Q("「可以试穿吗？」最礼貌的说法是？", ["Boleh dicoba?", "Coba!", "Saya coba", "Dicoba ya"], 0, "被动式 + boleh 征求许可最礼貌。", "basic"),
   Q("「pas di badan」的意思是？", ["穿在身上合身", "放在柜台上", "价格合适", "颜色鲜艳"], 0, "pas = 正好/合身；di badan = 在身上。", "basic"),
   Q("bahan 在购物语境中指？", ["材质", "价格", "品牌", "包装"], 0, "bahan katun/sutra/kulit = 棉/丝/皮。", "basic"),
   Q("想婉拒跟随的店员，应说？", ["Cuma lihat-lihat dulu, terima kasih.", "Pergi!", "Jangan lihat saya.", "Mahal sekali!"], 0, "cuma + 重叠动词 + dulu 是标准婉拒。", "intermediate"),
   Q("mencoba 的构词是？", ["meN- + coba（N 同化）", "di- + coba", "ber- + coba", "pe- + coba"], 0, "c 前 N 同化为 n：meN- + coba → mencoba。", "intermediate"),
   Q("「就这件了」印尼语常用？", ["Yang ini saja.", "Ini saja tidak.", "Yang itu bukan.", "Saja ini."], 0, "yang ini saja = 就这个。", "intermediate"),
   Q("etalase 的词源与意思是？", ["荷兰语借词，橱窗/陈列货架", "阿拉伯语，价格", "英语，折扣", "爪哇语，品牌"], 0, "etalase ← 荷兰语 etalage，指临街陈列。", "professional"),
   Q("bermotif 的构词与意思是？", ["ber- + motif = 带花纹的", "be- + rmotif", "motif 的被动式", "motif 的使动式"], 0, "ber- 状态前缀：具有该属性。", "professional"),
   Q("批量订一百件制服，更高效的去处是？", ["toko grosir（批发店）", "warung 小摊", "pasar malam 夜市", "kantor pos 邮局"], 0, "grosir = 批发；批量采购谈价空间更大。", "professional")
  ]
 },
 "day2": {
  "date": "2026-11-23",
  "theme": "价格与议价",
  "vocab": [
   V("harga", "价格", "/ˈhar.ɡa/", "基础", "berapa harganya = 多少钱；naik/turun 搭配涨跌"),
   V("diskon", "折扣", "/ˈdis.kon/", "基础", "diskon 20% = 八折；dapat diskon = 享受折扣"),
   V("promo", "促销；优惠活动", "/ˈpro.mo/", "基础", "promosi 的缩略；promo bulan ini = 本月促销"),
   V("menawar", "讨价还价", "/mə.ˈna.war/", "进阶", "在 pasar tradisional 是天经地义，商场固定价不必砍"),
   V("potongan", "减价；折扣额", "/po.ˈtoŋ.an/", "进阶", "potong（切）+ -an；potongan harga 固定搭配"),
   V("pedagang", "商贩；摊主", "/pə.ˈda.ɡaŋ/", "进阶", "dagang（经商）+ pe- 施事；与 pembeli（买家）相对"),
   V("pasar tradisional", "传统市场", "/ˈpa.sar tra.di.si.ˈo.nal/", "专业", "可议价场景；与 toko/modern mall 相对；生鲜特产首选")
  ],
  "phrases": [
   P("berapa harganya?", "这个多少钱？", "问价开场", "正式；口语 Berapaan? / Berapa ini?；回答 seratus ribu（十万盾）", "basic"),
   P("bisa kurang?", "能便宜点吗？", "传统市场砍价", "口语万能砍价句；礼貌版 Bisa kurang sedikit?（便宜一点点行吗）", "basic"),
   P("harga pas", "实价；一口价", "店家亮底牌", "pas = 固定不动；听完可决定去留，别硬砍", "intermediate"),
   P("dapat diskon", "享受折扣", "促销期间", "dapat = 获得；学生/会员常用 kartu member 换 diskon", "intermediate"),
   P("pasar tradisional", "传统市场", "说明采购地点", "与 minimarket/mall 相对；特产 batik、香料、水果首选", "professional")
  ],
  "patterns": [
   PA("问价骨架", "basic", "Berapa harga [商品]?", "[商品]多少钱？", "Berapa harga + 名词", "berapa 问数量/价格；harga 可省略成 Berapa [商品]nya?", "柜台问价",
    ["Berapa harga batik ini?（这块巴迪多少钱？）", "Berapa harga sepasang sepatu itu?（那双鞋多少钱？）", "Berapa harga kopi Gayo sekilogram?（迦幼咖啡一公斤多少钱？）"],
    ["商品"], "回答模板：seratus lima puluh ribu rupiah（十五万盾）"),
   PA("砍价请求", "intermediate", "Kalau beli [数量], bisa kurang?", "买[数量]的话能便宜吗？", "Kalau + 条件, bisa kurang", "kalau 引导条件；kurang 此处 = 少要点钱；量比单砍有效", "传统市场议价",
    ["Kalau beli dua, bisa kurang?（买俩能便宜点吗？）", "Kalau ambil lima, berapa satuannya?（拿五个，单价多少？）", "Kalau langganan, ada harga khusus?（老客户有专门价吗？）"],
    ["数量"], "店家答 Bisa, untuk Anda（行，给您面子）或 Harga pas（一口价）"),
   PA("价格比较", "intermediate", "Lebih murah di [地点] daripada di sini.", "在[地点]比在这儿便宜。", "Lebih + murah + di 地点 + daripada", "lebih...daripada 比较级；murah 便宜 / mahal 贵", "货比三家",
    ["Lebih murah di pasar daripada di toko.（市场里比店里便宜。）", "Di grosir lebih murah daripada di mall.（批发市场比商场便宜。）", "Musim panen lebih murah daripada musim hujan.（收获季比雨季便宜。）"],
    ["地点"], "murah 反义 mahal；说太贵用 kemahalan（贵得离谱）"),
   PA("决定购买", "basic", "Saya ambil [数量].", "我要[数量]。", "Saya ambil + 数量/商品", "ambil = 拿；购物决断句；也可说 Saya beli", "敲定成交",
    ["Saya ambil dua.（我要两件。）", "Saya ambil yang ini saja.（我就拿这件。）", "Saya ambil sekilogram.（我要一公斤。）"],
    ["数量"], "店员接话：Baik, saya bungkus（好，给您包上）"),
   PA("嫌贵退场", "basic", "Kemahalan, nanti saja deh.", "太贵了，以后再说吧。", "Ke-...-an 程度环缀 + nanti saja", "kemahalan = 贵过头；nanti saja = 以后再说；deh 语气词缓和", "放弃购买",
    ["Kemahalan, nanti saja deh.（太贵了，以后再说。）", "Masih kemahalan buat saya.（对我来说还是太贵。）", "Kalau segitu, saya mikir dulu.（那价的话，我先想想。）"],
    [], "礼貌退场不丢人；印尼砍价文化接受转身走人再被叫回")
  ],
  "expressions": [
   EX("basic", "问折扣", "Ada diskon untuk pembelian pertama?", "首单有折扣吗？", "pembelian pertama = 首次购买；e-commerce 高频"),
   EX("intermediate", "问促销期限", "Promo ini berlaku sampai kapan?", "这个促销有效到什么时候？", "berlaku = 有效；sampai kapan = 到何时"),
   EX("intermediate", "说明行情", "Di pasar bisa ditawar, di toko tidak.", "市场能砍价，店里不行。", "ditawar 是 menawar 的被动；行情常识句"),
   EX("intermediate", "一口价回应", "Itu harga pas, tidak bisa kurang.", "那是一口价，不能再少。", "harga pas 固定搭配；听后可决定去留"),
   EX("professional", "扫码支付", "Boleh bayar dengan QRIS atau transfer?", "能刷 QRIS 或转账吗？", "QRIS 是印尼统一扫码支付标准；市场摊主也常用")
  ],
  "affixes": [
   AF(1, "-an 名词化后缀", "后缀", "动词 → 名词：动作/结果", "potong → potongan（减价）；tawar → tawaran（报价）",
    [D("potong", "potongan", "折扣额"), D("tawar", "tawaran", "报价"), D("bayar", "bayaran", "款项")],
    [{"id": "Ada potongan harga lima persen.（有 5% 折扣。）", "cn": ""}, {"id": "Tawarannya terlalu rendah.（他的报价太低。）", "cn": ""}]),
   AF(2, "meN-i 及物化（施加于对象）", "环缀", "向…提出动作", "menawar（砍价）→ menawari（向…报价）；tawar 词首 t 同化为 n",
    [D("tawar", "menawar", "讨价还价"), D("tawar", "menawari", "向…报价"), D("harga", "menghargai", "尊重·不同源")],
    [{"id": "Ia menawar hingga separuh harga.（他砍到半价。）", "cn": ""}, {"id": "Penjual menawari kami harga khusus.（摊主给我们报了个特价。）", "cn": ""}]),
   AF(3, "ter- 最高级前缀", "前缀", "表『最…』", "termurah 最便宜 / termahal 最贵；购物比较高频",
    [D("murah", "termurah", "最便宜"), D("mahal", "termahal", "最贵"), D("baik", "terbaik", "最好")],
    [{"id": "Toko ini termurah di kawasan ini.（这家店是本区最便宜的。）", "cn": ""}, {"id": "Kualitas terbaik, harga termurah.（品质最好，价格最低。）", "cn": ""}]),
   AF(4, "ke-...-an 程度环缀（II）", "环缀", "表『过于…』", "mahal → kemahalan（贵得离谱）；替代硬砍价的是礼貌退场",
    [D("mahal", "kemahalan", "太贵"), D("murah", "kemurahan", "过于便宜·罕用"), D("jauh", "kejauhan", "太远")],
    [{"id": "Barang bagus tapi kemahalan.（东西好但贵过头。）", "cn": ""}, {"id": "Lokasinya kejauhan dari kantor.（位置离办公室太远。）", "cn": ""}]),
   AF(5, "pe- 施事前缀", "前缀", "动词 → 做该事的人", "dagang → pedagang（商贩）；与 pembeli（买家）相对",
    [D("dagang", "pedagang", "商贩"), D("beli", "pembeli", "买家"), D("jual", "penjual", "卖家")],
    [{"id": "Pedagang pasar ramah-ramah.（市场摊主都很热情。）", "cn": ""}, {"id": "Pembeli boleh menawar.（买家可以砍价。）", "cn": ""}])
  ],
  "quiz": [
   Q("harga 对应的中文是？", ["价格", "尺码", "材质", "品牌"], 0, "harga naik/turun = 价格涨/跌。", "basic"),
   Q("「能便宜点吗？」口语万能句是？", ["Bisa kurang?", "Boleh mahal?", "Harga apa?", "Kurang jauh"], 0, "bisa kurang = 能少点吗；市场砍价开场。", "basic"),
   Q("diskon 20% 意味着付原价的？", ["80%", "20%", "120%", "50%"], 0, "印尼 diskon 说法与中文一致：20% 即减两成。", "basic"),
   Q("potongan harga 中 potongan 的构词是？", ["potong（切）+ -an", "po- + tongan", "potong + -kan", "me- + potongan"], 0, "-an 名词化：切下的部分 → 减价/折扣额。", "intermediate"),
   Q("menawar 与 menawari 的区别是？", ["砍价 vs 向…报价", "完全同义", "及物 vs 不及物", "现在 vs 过去"], 0, "-i 表示动作施加于对象：menawari pembeli = 向买家报价。", "intermediate"),
   Q("harga pas 的意思是？", ["一口价；实价", "高价", "临时价", "批发价"], 0, "pas = 固定；harga pas 不接受再砍。", "intermediate"),
   Q("termurah 的构词是？", ["ter- 最高级：最便宜", "te- + rmurah", "meN- 及物化", "di- 被动"], 0, "ter- + murah → termurah。", "intermediate"),
   Q("kemahalan 表达的是？", ["贵得离谱（主观程度）", "非常便宜", "刚好合适", "免费"], 0, "ke-...-an(II) 表过度：mahal → kemahalan。", "professional"),
   Q("pedagang 与 pembeli 的关系是？", ["商贩 vs 买家", "老板 vs 品牌", "店 vs 货架", "价格 vs 折扣"], 0, "pe- 施事前缀构词的一对反义角色。", "professional"),
   Q("在传统市场想表示『买五件谈单价』，应说？", ["Kalau ambil lima, berapa satuannya?", "Lima mahal tidak?", "Satu lima bisa?", "Ambil apa?"], 0, "satuannya = 单价；以量换价是议价核心策略。", "professional")
  ]
 },
 "day3": {
  "date": "2026-11-24",
  "theme": "退换与售后",
  "vocab": [
   V("menukar", "更换；调换", "/mu.ˈna.kar/", "基础", "meN- + tukar（t 同化为 n）；tukar tambah = 以旧换新"),
   V("pengembalian", "退货；退款", "/pəŋ.əm.ˈba.li.an/", "进阶", "kembali（回）→ peng-...-an；pengembalian uang = 退款"),
   V("garansi", "保修；质保", "/ɡa.ˈran.si/", "基础", "英语借词 warranty；garansi resmi 官方保修；bergaransi 有保修"),
   V("keluhan", "投诉；意见", "/kə.ˈlu.han/", "进阶", "keluh（叹苦）+ -an；menyampaikan keluhan = 提出投诉"),
   V("cacat", "瑕疵；缺陷", "/ˈtʃa.tʃat/", "进阶", "barang cacat = 瑕疵品；视觉/功能缺陷均可用"),
   V("purna jual", "售后（服务）", "/pur.na dʒu.ˈal/", "专业", "purna（后）+ jual（售）；layanan purna jual 固定搭配"),
   V("kemasan", "包装", "/kə.ˈma.san/", "基础", "kemas（包装）+ -an；kemasan rusak = 包装破损，退换凭证之一")
  ],
  "phrases": [
   P("bisa ditukar?", "能换吗？", "商品有问题时", "完整版 Barang ini bisa ditukar?；凭 nota（购物凭证）", "basic"),
   P("nota pembelian", "购物小票/凭证", "退换必备", "与 struk 同义；没有凭证多数店家拒绝退换", "basic"),
   P("garansi resmi", "官方保修", "电子/家电场景", "garansi toko（店保）vs garansi resmi（厂保）", "intermediate"),
   P("layanan purna jual", "售后服务", "咨询保障", "印尼客服开场常用：Layanan purna jual, ada yang bisa kami bantu?", "professional"),
   P("uang kembali", "退款", "退货诉求", "口语 refund 也通用；完整句 Saya minta uang kembali.（我要求退款）", "intermediate")
  ],
  "patterns": [
   PA("换货陈述", "basic", "Saya mau tukar [商品]. Ada cacat.", "我要换[商品]。有瑕疵。", "Saya mau + 动词 + 商品 + 原因", "mau 后接动词原形；先说诉求再给原因更礼貌", "柜台换货",
    ["Saya mau tukar kemeja ini. Ada cacat di jahitannya.（我要换这件衬衫，缝线处有瑕疵。）", "Saya mau tukar ukuran, terlalu kecil.（我要换尺码，太小了。）", "Saya mau tukar barang yang rusak.（我要换损坏的商品。）"],
    ["商品"], "店员答：Bisa, bawa notanya（行，带上小票）"),
   PA("退款请求", "intermediate", "Bisa [uang kembali/refund]? Saya kembalikan [商品].", "能退款吗？我退回[商品]。", "Bisa + 名词；Saya kembalikan + 商品", "uang kembali 官方说法，refund 口语通行；kembalikan 及物『退回』", "协商退款",
    ["Bisa uang kembali? Saya kembalikan tas ini.（能退款吗？我退这个包。）", "Bisa refund penuh, bukan voucher?（能全额退款吗，不要代金券？）", "Kalau tidak bisa ditukar, saya minta uang kembali.（如果不能换，我要求退款。）"],
    ["商品"], "部分店只给 voucher（代金券），付款前问清政策"),
   PA("保修询问", "intermediate", "Garansinya berlaku berapa lama?", "保修期多久？", "Garansi + -nya 定指 + berlaku（有效）+ 时长", "berlaku = 生效/有效；回答 dua tahun / satu tahun", "买电子产品",
    ["Garansinya berlaku berapa lama?（保修期多久？）", "Garansi berlaku sejak tanggal pembelian.（保修自购买日起算。）", "Kalau rusak, di mana servis resminya?（坏了的话官方维修点在哪？）"],
    [], "servis resmi 官方维修；toko tidak melayani garansi rusak（人为损坏不保）"),
   PA("提出投诉", "professional", "Saya mau menyampaikan keluhan tentang [事项].", "我想就[事项]提出投诉。", "Saya mau + meN-动词 + keluhan + tentang", "menyampaikan（陈述）正式；keluhan tentang = 关于…的投诉", "客服热线/柜台",
    ["Saya mau menyampaikan keluhan tentang kualitas barang.（我要就商品质量投诉。）", "Keluhan saya tentang pengiriman yang terlambat.（我投诉的是配送延迟。）", "Saya mau mengajukan komplain resmi.（我要提出正式投诉。）"],
    ["事项"], "印尼消协 YLKI；大型商场有 meja pengaduan（投诉台）"),
   PA("出示凭证", "basic", "Ini notanya, saya beli [时间] di sini.", "这是小票，我[时间]在这儿买的。", "Ini + notanya + 主谓 + 时间/地点", "notanya 定指『那张小票』；beli 过去语境无需变位", "柜台交涉开场",
    ["Ini notanya, saya beli kemarin di sini.（这是小票，我昨天在这儿买的。）", "Ini struknya, belum seminggu.（这是小票，还不到一周。）", "Saya beli online, ini bukti pesanannya.（我网购的，这是订单凭证。）"],
    ["时间"], "凭证三件套：nota + kartu garansi + kemasan（包装）")
  ],
  "expressions": [
   EX("basic", "指出瑕疵", "Barang ini ada cacat, saya mau komplain.", "这商品有瑕疵，我要投诉。", "ada cacat = 有瑕疵；komplain 名词/动词通用"),
   EX("intermediate", "换码请求", "Apakah bisa ditukar dengan ukuran lain?", "能换成别的尺码吗？", "Apakah 正式疑问前缀；ditukar dengan = 换成"),
   EX("intermediate", "保修说明", "Garansi berlaku dua tahun untuk kerusakan mesin.", "机器故障保修两年。", "kerusakan（损坏）来自 rusak；人为损坏不保"),
   EX("professional", "退款时效", "Pengembalian dana tujuh hari kerja.", "七个工作日内退款。", "dana = 资金；hari kerja 工作日，比自然日严格"),
   EX("professional", "商家致歉", "Mohon maaf, kami ganti yang baru.", "抱歉，我们给您换新的。", "ganti yang baru = 换新的；标准售后致歉句")
  ],
  "affixes": [
   AF(1, "peng-...-an 名物化环缀（变体 pengem-）", "环缀", "动词 → 名词：动作/过程", "kembali → pengembalian（退回）；em- 插入同化",
    [D("kembali", "pengembalian", "退货/退款"), D("embal", "pengembalian", "退回"), D("ganti", "penggantian", "更换")],
    [{"id": "Pengembalian dana diproses tujuh hari.（退款七个工作日到账。）", "cn": ""}, {"id": "Biaya penggantian gratis.（更换免费。）", "cn": ""}]),
   AF(2, "ber- 拥有状态前缀", "前缀", "具有某种保障", "garansi → bergaransi（有保修的）；反义 tanpa garansi（无保修）",
    [D("garansi", "bergaransi", "有保修的"), D("nota", "bernota", "带小票的·罕用"), D("kualitas", "berkualitas", "有品质的")],
    [{"id": "Semua produk bergaransi resmi.（全部产品官方保修。）", "cn": ""}, {"id": "Beli barang bergaransi saja.（只买有保修的货。）", "cn": ""}]),
   AF(3, "ke-...-an 名词化（I）", "环缀", "动词 → 抽象名词", "rusak → kerusakan（损坏情况）；cacat → kecacatan（缺陷状态）",
    [D("rusak", "kerusakan", "损坏"), D("cacat", "kecacatan", "瑕疵状态"), D("laku", "kelakuan", "品行·罕用")],
    [{"id": "Kerusakan mesin ditanggung garansi.（机器故障属保修范围。）", "cn": ""}, {"id": "Kecacatan produk diperiksa sebelum kirim.（发货前检查产品瑕疵。）", "cn": ""}]),
   AF(4, "meN- 及物化（t 同化 n）", "前缀", "t/d 开头词根同化为 n", "tukar → menukar；kembali → mengembalikan（退回及物）",
    [D("tukar", "menukar", "更换"), D("kembali", "mengembalikan", "退回"), D("kirim", "mengirimkan", "寄出")],
    [{"id": "Saya menukar ukuran yang salah.（我换掉了错误的尺码。）", "cn": ""}, {"id": "Toko mengembalikan uang saya.（店家退了我的钱。）", "cn": ""}]),
   AF(5, "se- 整体/同一前缀", "前缀", "表『整个/同一』", "semua 全部；sekalian 顺带；segera? — 不同源", 
    [D("mua", "semua", "全部"), D("kalian", "sekalian", "顺便/一并"), D("orang", "seorang", "一位")],
    [{"id": "Semua barang cacat diganti.（所有瑕疵品都更换。）", "cn": ""}, {"id": "Beli sekalian garansinya.（顺便把保修一起买了。）", "cn": ""}])
  ],
  "quiz": [
   Q("menukar 的构词是？", ["meN- + tukar（t 同化为 n）", "di- + tukar", "ber- + tukar", "pe- + tukar"], 0, "t 开头词根加 meN- 同化为 menukar。", "basic"),
   Q("pengembalian uang 的意思是？", ["退款", "发货", "涨价", "保修"], 0, "kembali（回）→ pengembalian；uang kembali 同义。", "basic"),
   Q("退换商品最重要的凭证是？", ["nota pembelian（购物小票）", "口头描述", "店员记忆", "包装盒颜色"], 0, "无凭证多数店家拒绝退换。", "basic"),
   Q("garansi 的同源状态形容词是？", ["bergaransi（有保修的）", "megaransi", "digaransi", "tugaransi"], 0, "ber- 状态前缀：bergarsi 表示『带保修』。", "intermediate"),
   Q("「我要求退款」的完整表达是？", ["Saya minta uang kembali.", "Saya kasih uang.", "Uang saya bagus.", "Kembali saya."], 0, "minta = 要求；uang kembali = 退款。", "intermediate"),
   Q("keluhan 来自哪个词根？", ["keluh（叹苦）+ -an", "luh + ke-an", "kelu + han", "hilir（下游）"], 0, "keluh → keluhan（投诉/苦衷）。", "intermediate"),
   Q("kerusakan 与 rusak 的关系是？", ["ke-...-an(I) 抽象名词化：损坏情况", "meN- 及物化", "ter- 最高级", "se- 同一"], 0, "rusak → kerusakan，描述损坏状态/情况。", "professional"),
   Q("purna jual 的含义是？", ["售后", "预售", "批发", "拍卖"], 0, "purna（后）+ jual（售）；layanan purna jual = 售后服务。", "professional"),
   Q("「包装破损」印尼语是？", ["kemasan rusak", "rusak kemas", "kemasannya baik", "packing hilang"], 0, "kemasan（包装）+ rusak（损坏）。", "basic"),
   Q("正式提出投诉的礼貌开场是？", ["Saya mau menyampaikan keluhan tentang…", "Keluhan! Sekarang!", "Anda salah!", "Barang jelek!"], 0, "menyampaikan keluhan tentang = 就…提出投诉，语体正式。", "professional")
  ]
 }
}

out = WS + 'agents/BIT/courses/ca_shopping.json'
os.makedirs(WS + 'agents/BIT/courses/', exist_ok=True)
with io.open(out, 'w', encoding='utf-8') as f:
    json.dump(topic, f, ensure_ascii=False, indent=1)
n_vocab = sum(len(topic[d]['vocab']) for d in ['day1','day2','day3'])
n_pat = sum(len(topic[d]['patterns']) for d in ['day1','day2','day3'])
n_expr = sum(len(topic[d]['expressions']) for d in ['day1','day2','day3'])
n_q = sum(len(topic[d]['quiz']) for d in ['day1','day2','day3'])
n_af = sum(len(topic[d]['affixes']) for d in ['day1','day2','day3'])
print('OK ca shopping ->', out)
print('vocab:%d phrases:%d patterns:%d expr:%d affixes:%d quiz:%d' % (n_vocab, 15, n_pat, n_expr, n_af, n_q))
