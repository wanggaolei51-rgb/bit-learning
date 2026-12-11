#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
fix_1211.py — 2026-12-11 用户投诉修复：
  1) 71 词 forms mean 空 + pos=变形 占位全部填实（含 simbolisme / konversi）
  2) 4 个编辑残留 form 修正（etalase / pasar tradisional / direksi / sembelit）
  3) 新增 4 词条：rempah-rempah / senyawa / rimpang / minyak atsiri（12-04 CA Day9 同步）
  4) implementasi 词条 schema 归位（pos→n、note 补实、例句补 3、字段序标准）
逐词条精准替换，不整库重排。
"""
import json, re, sys

PATH = 'index.html'
html = open(PATH, encoding='utf-8').read()

DB_START = html.find('const bitVocabDB = {') + len('const bitVocabDB = ')
depth, i = 0, DB_START
while True:
    c = html[i]
    if c == '{': depth += 1
    elif c == '}':
        depth -= 1
        if depth == 0: break
    i += 1
DB_END = i + 1  # 含收尾 }
db_raw = html[DB_START:DB_END]
db = json.loads(db_raw)

# ---------- 1. forms 填实表: word -> [(form, pos, mean), ...] 全量替换该 entry 的 forms ----------
FILLS = {
"acak":[("acak","形/动","随机；混乱"),("mengacak","动","搅拌；打乱"),("diacak","被动","被搅乱"),("acak-acakan","形","乱糟糟"),("soal acak","短语","随机出题")],
"akreditasi":[("akreditasi","名","认证（评估）"),("mengakreditasi","及物动词","对…进行认证评估"),("terakreditasi","被动/状态","已获认证的")],
"antiinflamasi":[("antiinflamasi","形/名","抗炎的（药）"),("inflamasi","名","炎症"),("antiinflamasi alami","短语","天然抗炎成分")],
"berkas":[("berkas","名","文件；档案"),("berkas kerja","短语","工作文件"),("berkas elektronik","短语","电子档案"),("berkas rahasia","短语","机密文件")],
"berteduh":[("berteduh","动词","避雨；遮阳休息"),("teduh","形","阴凉"),("keteduhan","名词","阴凉处")],
"bulu":[("bulu","名","毛；羽毛"),("berbulu","形","长毛的"),("bulu tangkis","短语","羽毛球（运动）"),("bulu mata","短语","睫毛")],
"cacat":[("cacat","形/名","有缺陷的；缺陷"),("bercacat","形","有缺陷的"),("kecacatan","名","缺陷；瑕疵")],
"cemas":[("cemas","形","焦虑的"),("kecemasan","名","忧虑"),("mencemaskan","动","为…担忧"),("cemas berlebihan","短语","过度焦虑")],
"corak":[("corak","名","花纹；风格"),("bercorak","形","带花纹的"),("corak khas","短语","特色图案"),("bercorak modern","短语","现代风格")],
"direksi":[("direksi","名","董事会；管理层"),("anggota direksi","短语","董事会成员"),("ruang direksi","短语","董事会议室")],
"dugaan":[("duga","词根","猜测（词根）"),("menduga","动","推测；怀疑"),("dugaan","名","推测；嫌疑"),("diduga","被动","被怀疑"),("terduga","形","涉嫌的")],
"durasi":[("durasi","名","时长"),("berdurasi","形","时长为…的"),("durasi panjang","短语","长时长")],
"etalase":[("etalase","名","橱窗"),("di etalase","短语","在橱窗里"),("etalase toko","短语","店面橱窗")],
"fakta":[("fakta","名","事实"),("berfakta","形","基于事实的"),("faktual","形","事实的；真实的"),("nonfakta","名","非事实")],
"gaya":[("gaya","名","风格；派头"),("bergaya","形","有风格的"),("gayanya","变形","其风格（gaya+nya）"),("gaya hidup","短语","生活方式")],
"gelisa":[("gelisa","形","焦躁的"),("gelisah","形","坐立不安的"),("kegelisahan","名","焦躁不安"),("bergelisah","动","躁动不安")],
"genre":[("genre","名","体裁；类型")],
"implikasi":[("implikasi","名","隐含影响；暗示"),("implisit","形","含蓄的"),("implisitnya","副","含蓄地；其隐含义")],
"interaktif":[("interaktif","形","互动式的"),("interaktivitas","名","互动性")],
"istilah":[("istilah","名","术语"),("beristilah","形","使用术语的"),("mengistilahkan","动","命名；称为"),("istilah teknis","短语","技术术语")],
"jebakan":[("jebak","动","设陷阱（词根）"),("menjebak","动","设圈套陷害"),("jebakan","名","陷阱"),("terjebak","被动","落入圈套")],
"keluhan":[("keluh","动根","诉苦"),("keluhan","名","投诉；怨言"),("mengeluh","动","抱怨"),("kotak keluhan","短语","意见箱")],
"kemahiran":[("mahir","形","熟练的"),("kemahiran","名","熟练；技能"),("memahirkan","动","使熟练"),("berkemahiran","形","有技能的")],
"keputusan":[("putus","动","断；决"),("memutuskan","动","决定"),("keputusan","名","决定"),("diputuskan","被动","被决定"),("pemutusan","名","终止；断开")],
"kering":[("kering","形","干燥的"),("mengering","动","变干"),("kekeringan","名","干旱"),("keringat","名","汗")],
"kesepakatan":[("sepakat","形","意见一致"),("kesepakatan","名","协议；约定"),("menyepakati","动","商定"),("disepakati","被动","达成一致")],
"konsultasi":[("konsultasi","名","咨询；磋商"),("berkonsultasi","动词","咨询"),("berkonsultasi tentang","动词","就…咨询"),("konsultasikan","口语","咨询吧（口语缩略，规范：berkonsultasi）")],
"konversi":[("konversi","名","转换；改装"),("mengonversi","及物动词","转换；改装"),("dikonversi","被动","被转换")],
"kuah":[("kuah","名","汤汁"),("berkuah","形","带汁的"),("kuah kental","短语","浓汁")],
"kurusan":[("kurus","形","瘦的"),("mengurus","动","变瘦；操办"),("kurusan","形","瘦了不少的"),("kekurusan","名","过瘦")],
"langganan":[("langganan","名","订阅；常客"),("melanggan","动","订阅"),("pelanggan","名","顾客"),("berlangganan","动","订阅")],
"logika":[("logika","名","逻辑；推理"),("logis","形","合逻辑的"),("illogis","形","不合逻辑的")],
"memalukan":[("malu","形","害羞；惭愧"),("memalukan","形","丢脸的"),("kemaluan","名","私处；羞耻"),("mempermalukan","动","使丢脸")],
"mempengaruhi":[("pengaruh","名","影响"),("mempengaruhi","动","影响"),("dipengaruhi","被动","受到影响"),("berpengaruh","动","有影响")],
"mendekati":[("dekat","形","近"),("mendekati","动","接近"),("pendekatan","名","接近；方法"),("terdekat","形","最近的")],
"mengecoh":[("mengecoh","动","欺骗；误导"),("terkecoh","被动","上当受骗"),("pengecoh","名","骗子"),("pengecohan","名","欺骗行为")],
"menjelang":[("jelang","词根","前夕"),("menjelang","动/介","临近；在…前夕"),("menjelang tidur","短语","临睡前")],
"menukar":[("tukar","动根","换"),("menukar","动","交换"),("ditukar","被动","被更换"),("tukar tambah","短语","以旧换新"),("menukarkan","动","兑换；调换")],
"model":[("model","名","模型；款式"),("model soal","短语","题型"),("model pakaian","短语","服装款式"),("memodelkan","动","建模")],
"motif":[("motif","名","花纹；动机"),("bermotif","形","有花纹的"),("motif batik","短语","巴迪克纹样"),("motifnya","变形","其纹样")],
"nada":[("nada","名","音调；语气"),("nadanya","变形","其语气（nada+nya）"),("nada bicara","短语","说话语气"),("nada warna","短语","色调")],
"pasar tradisional":[("pasar","名","市场"),("pasar tradisional","短语","传统市场"),("pasar modern","短语","现代市场（对比项）")],
"pedagang":[("dagang","动根","经商"),("pedagang","名","商贩"),("berdagang","动","做生意"),("perdagangan","名","贸易")],
"pemahaman":[("paham","形/动","理解；懂得"),("memahami","动","理解"),("pemahaman","名","理解力"),("dipahami","被动","被理解"),("pemahaman bacaan","短语","阅读理解")],
"pencernaan":[("pencernaan","名词","消化（过程）"),("mencerna","主动","消化"),("mencernakan","主动","使消化"),("dicerna","被动","被消化")],
"penguasaan":[("kuasa","名","权力；能力"),("menguasai","动","掌握；控制"),("penguasaan","名","掌握；控制"),("berkuasa","动","掌权"),("dikuasai","被动","被掌控")],
"perayaan":[("raya","形/词根","盛大"),("perayaan","名","庆典"),("merayakan","动","庆祝"),("dirayakan","被动","被庆祝"),("Hari Raya","短语","重大节日")],
"performa":[("performa","名","表现；性能"),("performa puncak","短语","峰值性能"),("performa terbaik","短语","最佳表现"),("performa hidangan","短语","菜品水准")],
"pernyataan":[("nyata","形","明显的"),("pernyataan","名","陈述；声明"),("menyatakan","动","表明"),("pernyataan resmi","短语","官方声明")],
"petunjuk":[("tunjuk","动","指"),("menunjuk","动","指向"),("menunjukkan","动","出示；表明"),("petunjuk","名","指引；说明"),("ditunjukkan","被动","被指示")],
"pola":[("pola","名","模式；图案"),("berpola","形","有规律的"),("pola pengerjaan","短语","解题模式"),("pola hidup","短语","生活方式")],
"presipitasi":[("presipitasi","名","降水（量）"),("curah hujan","短语","降雨量")],
"purna jual":[("purna","词根","之后；完成"),("jual","动根","卖"),("layanan purna jual","短语","售后服务"),("purna tugas","短语","退休；卸任")],
"redup":[("redup","形","暗淡的"),("meredup","主动","（光/火势）变弱"),("keredupan","名词","暗淡；衰退")],
"rinci":[("rinci","形","详细的"),("rincian","名","明细"),("merinci","动","详细说明"),("secara rinci","短语","详细地")],
"sambil":[("sambil","连","一边…一边"),("sambil lalu","短语","顺路；捎带"),("sambil jalan","短语","边走边…"),("sambil tersenyum","短语","微笑着")],
"sederhananya":[("sederhana","形","简单的"),("kesederhanaan","名","简朴"),("menyederhanakan","动","简化"),("sederhananya","副","简言之")],
"sembelit":[("sembelit","名","便秘"),("sembelitan","不规范","（不标准形式，规范用 sembelit）")],
"sementara":[("sementara","副/连","暂时；而"),("sementara itu","短语","与此同时"),("untuk sementara","短语","暂时地"),("kesementaraan","名","临时状态")],
"sesungguhnya":[("sungguh","形","真的"),("sungguhnya","副","确实"),("sesungguhnya","副","事实上"),("kesungguhan","名","诚意；认真")],
"sikap":[("sikap","名","态度"),("bersikap","动","采取态度"),("sikapnya","变形","他/她的态度"),("sikap positif","短语","积极态度")],
"simbolisme":[("simbolisme","名","象征主义；象征意义"),("simbol","名","象征；符号"),("simbolis","形","象征性的"),("simbolisasi","名","象征化")],
"struk":[("struk","名","小票"),("struk belanja","短语","购物小票"),("nota","近义","单据"),("kwitansi","近义","收据")],
"tagihan":[("menagih","动","催收"),("tagihan","名","账单"),("ditagih","被动","被催缴"),("penagih","名","催收人"),("tagihan bulanan","短语","月度账单")],
"tampak":[("tampak","动","显得；可见"),("kelihatan","近义","看见"),("menampakkan","动","使显现"),("tampaknya","副","看来")],
"tersurat":[("surat","名/动根","写；书信"),("tersurat","形","字面的；明说的"),("tersirat","形","暗含的"),("pernyataan tersurat","短语","明说的内容")],
"terurai":[("terurai","被动/状态","被解开；化解"),("mengurai","主动","解开；梳理"),("urai","词根","解开"),("urai masalah","短语","化解问题")],
"traktir":[("traktir","动","请客"),("traktiran","名","请客（的一餐）"),("mentraktir","动","请客"),("ditraktir","被动","被请客")],
"transaksi":[("transaksi","名","交易"),("transaksi elektronik","短语","电子交易"),("bukti transaksi","短语","交易凭证")],
"wariskan":[("wariskan","动","传承"),("mewariskan","主动","传给后代"),("diwariskan","被动","被传承"),("pewarisan","名词","传承（过程）"),("warisan","名","遗产")],
"yakin":[("yakin","形","确信的"),("keyakinan","名","信念"),("meyakinkan","动","使确信"),("diyakini","被动","被认为"),("yakin diri","短语","自信")],
}

for w, forms_t in FILLS.items():
    if w not in db:
        print('!! 未找到词条:', w); continue
    db[w]['forms'] = [{"form":f,"pos":p,"mean":m} for f,p,m in forms_t]

# ---------- 2. 新增 4 词条（12-04 CA Day9 同步缺口） ----------
NEW = {
"rempah-rempah":{
 "word":"rempah-rempah","ipa":"/rəm.ˈpah rəm.ˈpah/","pos":"n",
 "root":"rempah（香料）→ 叠词 rempah-rempah",
 "cn":"香料；各种香料","en":"spices",
 "forms":[{"form":"rempah","pos":"单数","mean":"香料"},{"form":"rempah-rempah","pos":"叠词","mean":"各种香料"}],
 "formsNote":"惯用叠词 rempah-rempah 表「各类香料」的总称；单说 rempah 指香料这一类。",
 "note":"12-04 CA Day9 P2 首词：泛指各类香料；课文专讲 kencur（山柰）这一种。",
 "synonyms":["bumbu（调料）"],"antonyms":["-"],
 "examples":[
   {"scene":"CA课文","id":"Kencur adalah salah satu jenis rempah-rempah yang digunakan dalam pengobatan tradisional.","cn":"山柰是用于传统医学的一种香料。"},
   {"scene":"国情","id":"Indonesia kaya akan rempah-rempah.","cn":"印尼盛产香料。"},
   {"scene":"烹饪","id":"Tambahkan rempah-rempah ke dalam masakan agar lebih harum.","cn":"加入香料让菜肴更香。"}]},
"senyawa":{
 "word":"senyawa","ipa":"/sə.ˈna.wa/","pos":"n",
 "root":"senyawa（基础词，无词缀）",
 "cn":"化合物","en":"compound",
 "forms":[{"form":"senyawa","pos":"名词","mean":"化合物"},{"form":"bersenyawa","pos":"动词","mean":"化合；结合"}],
 "formsNote":"senyawa 名词；bersenyawa 动词（化学结合/共处）。",
 "note":"12-04 CA Day9 P2：senyawa minyak atsiri 精油成分。化学高频：senyawa kimia 化合物、senyawa organik 有机化合物。",
 "synonyms":["-"],"antonyms":["unsur（元素）","campuran（混合物）"],
 "examples":[
   {"scene":"CA课文","id":"Rimpang kencur kaya akan senyawa minyak atsiri, flavonoid, dan alkaloid.","cn":"山柰根茎富含精油化合物、类黄酮和生物碱。"},
   {"scene":"化学","id":"Air adalah senyawa dari hidrogen dan oksigen.","cn":"水是氢和氧的化合物。"},
   {"scene":"健康","id":"Senyawa aktif dalam kencur membantu meredakan nyeri sendi.","cn":"山柰中的活性成分有助于缓解关节疼痛。"}]},
"rimpang":{
 "word":"rimpang","ipa":"/rim.ˈpaŋ/","pos":"n",
 "root":"rimpang（基础词）",
 "cn":"根茎","en":"rhizome",
 "forms":[{"form":"rimpang","pos":"名词","mean":"根茎"}],
 "formsNote":"无派生词缀；植物学基础词，对应英语 rhizome。",
 "note":"12-04 CA Day9 P2 核心词：kencur 的可食药用部分即 rimpang（根状茎）。",
 "synonyms":["rizom（根茎·专业借词）"],"antonyms":["-"],
 "examples":[
   {"scene":"CA课文","id":"Tanaman ini memiliki rimpang yang kaya akan senyawa minyak atsiri.","cn":"这种植物的根茎富含精油化合物。"},
   {"scene":"草药","id":"Rimpang jahe sering digunakan untuk membuat jamu.","cn":"姜根茎常用于制作草本药。"},
   {"scene":"农业","id":"Petani memanen rimpang kencur setelah delapan bulan tanam.","cn":"农民种植八个月后采收山柰根茎。"}]},
"minyak atsiri":{
 "word":"minyak atsiri","ipa":"/min.ˈjak at.ˈsi.ri/","pos":"n",
 "root":"minyak（油）+ atsiri（挥发性的——阿拉伯语借词）",
 "cn":"精油","en":"essential oil",
 "forms":[{"form":"minyak","pos":"名词","mean":"油"},{"form":"atsiri","pos":"形容词","mean":"挥发性的"},{"form":"minyak atsiri","pos":"固定搭配","mean":"精油"}],
 "formsNote":"minyak（油）+ atsiri（挥发性）→ minyak atsiri 精油；同类：minyak goreng 食用油、minyak tanah 煤油。",
 "note":"12-04 CA Day9 P2：senyawa minyak atsiri 精油成分。atsiri 几乎只见于本搭配。",
 "synonyms":["minyak esensial（精油·专业借词）"],"antonyms":["-"],
 "examples":[
   {"scene":"CA课文","id":"Rimpang kencur kaya akan senyawa minyak atsiri, flavonoid, dan alkaloid.","cn":"山柰根茎富含精油化合物、类黄酮和生物碱。"},
   {"scene":"日化","id":"Minyak atsiri sering dipakai dalam produk perawatan tubuh.","cn":"精油常用于身体护理产品。"},
   {"scene":"萃取","id":"Minyak atsiri diekstraksi dari bunga melalui penyulingan.","cn":"精油通过蒸馏从花朵中萃取。"}]},
}

# ---------- 3. implementasi schema 归位 ----------
db['implementasi'] = {
 "word":"implementasi","ipa":"/im.plə.mən.ˈta.si/","pos":"n",
 "root":"implementasi（借词：英 implementation / 荷 implementatie）",
 "cn":"实施","en":"implementation",
 "forms":[{"form":"implementasi","pos":"名词","mean":"实施"},{"form":"mengimplementasikan","pos":"及物动词","mean":"实施；执行"},{"form":"terimplementasi","pos":"被动/状态","mean":"已实施"},{"form":"implementor","pos":"名词","mean":"实施者"}],
 "formsNote":"implementasi 名词；mengimplementasikan 动词；terimplementasi 被动（已实施）；implementor 名词（实施者）。",
 "note":"UKBI 写作高频：implementasi kebijakan 政策实施、implementasi tahap akhir 末期实施；动词位用 mengimplementasikan。",
 "synonyms":["pelaksanaan（执行——本土词）","penerapan（应用）"],
 "antonyms":["penundaan（搁置）"],
 "examples":[
   {"scene":"项目管理","id":"Implementasi sistem ERP baru memasuki fase uji coba paralel.","cn":"新 ERP 系统的实施进入并行测试阶段。"},
   {"scene":"脱碳减排","id":"Implementasi harga karbon diperluas ke sektor industri yang intensif energi.","cn":"碳定价的实施扩大至高耗能工业部门。"},
   {"scene":"UKBI写作","id":"Diharapkan implementasinya terus diperbaiki dan ramah lingkungan.","cn":"望其实施不断改进且环境友好。"}]}

# ---------- 4. 新词条插入位（锚点后） ----------
ANCHORS = {"rempah-rempah":"rempah" if "rempah" in db else "redup",
           "senyawa":"sembelit","rimpang":"rinci","minyak atsiri":"minyak" if "minyak" in db else "mengecoh"}
for nw, ent in NEW.items():
    if nw in db:
        print('!! 已存在，跳过:', nw); continue
    anchor = ANCHORS[nw]
    if anchor not in db:
        db[nw] = ent; continue
    newdb = {}
    for k, v in db.items():
        newdb[k] = v
        if k == anchor:
            newdb[nw] = ent
    db = newdb

# ---------- 5. 序列化（保序、紧凑、非 ASCII 直出） ----------
out = json.dumps(db, ensure_ascii=False, separators=(',', ':'))

# ---------- 6. 校验后写回 ----------
parsed = json.loads(out)  # 必可解析
assert all((f.get('mean') or '').strip() for e in parsed.values() for f in (e.get('forms') or [])), '仍有空 mean!'
new_html = html[:DB_START] + out + html[DB_END:]
# 区域级校验：从写回后的文件中重新抽取 bitVocabDB 并解析
res = new_html[new_html.find('const bitVocabDB = {') + len('const bitVocabDB = '):]
d2, k = 0, 0
while True:
    c = res[k]
    if c == '{': d2 += 1
    elif c == '}':
        d2 -= 1
        if d2 == 0: break
    k += 1
re_parsed = json.loads(res[:k+1])
assert len(re_parsed) == len(parsed), '写回后词条数不一致'
open(PATH, 'w', encoding='utf-8').write(new_html)
print('OK: 写入完成。词条总数:', len(parsed))
empt = [w for w,e in parsed.items() for f in (e.get('forms') or []) if not (f.get('mean') or '').strip()]
print('剩余空 mean:', empt)
ph = [w for w,e in parsed.items() for f in (e.get('forms') or []) if f.get('pos')=='变形']
print('剩余 pos=变形:', ph)
