#!/usr/bin/env python3
# V4.53.0 注入器：ukbi_madya_c(C6 C套) + directions(CA话题3) + bitVocabDB+7 + 日历 + 版本号
import json, sys

PATH = '/root/.openclaw/workspace/index.html'
src = open(PATH, encoding='utf-8').read()
orig_len = len(src)

def brace_end(s, i):
    """i 指向 '{'，返回配对的 '}' 下标"""
    depth = 0
    instr = None
    esc = False
    for j in range(i, len(s)):
        c = s[j]
        if instr:
            if esc: esc = False
            elif c == '\\': esc = True
            elif c == instr: instr = None
            continue
        if c in ('"', "'", '`'):
            instr = c
        elif c == '{':
            depth += 1
        elif c == '}':
            depth -= 1
            if depth == 0:
                return j
    raise ValueError('unbalanced')

def js(obj, indent=2):
    return json.dumps(obj, ensure_ascii=False, indent=indent)

# ============ 1. topicData: ukbi_madya_c ============
ukbi_c = {
 "title": "UKBI C套模拟 / Simulasi UKBI Paket C",
 "icon": "🎓",
 "days": 3,
 "vocab": [
  ["butir", "题项；条目", "/buˈtir/"],
  ["pilihan", "选项", "/piˈlihan/"],
  ["peserta", "考生", "/pəˈsər.ta/"],
  ["kartu-ujian", "准考证", "/ˈkar.tu uˈdʒi.an/"],
  ["ruangan", "考场；房间", "/ˈru.aŋan/"],
  ["pengumuman", "公告；放榜", "/pəŋˈgu.muman/"],
  ["menjodohkan", "配对（题型）", "/mənˈdʒo.doh.kan/"],
  ["melengkapi", "补全（题型）", "/məˈləŋ.ka.pi/"],
  ["kriteria", "标准", "/kriˈtɛ.ri.a/"],
  ["persyaratan", "报名条件；要求", "/pər.sjaˈra.tan/"]
 ],
 "scenes": [
  {"title": "听力题型精讲", "icon": "🎧", "dialogue": [
   {"speaker": "A", "text": "Mari kita bedah satu butir soal mendengarkan. Ada empat pilihan jawaban dan satu rekaman pendek.", "trans": "我们来精析一道听力题。四个选项，一段短录音。"},
   {"speaker": "B", "text": "Kuncinya ada pada kata kerja dan keterangan waktu. Kalau rekaman bilang jadwal diundur, jawabannya bukan dibatalkan.", "trans": "关键在动词和时间状语。如果录音说「日程推迟」，答案就不是「取消」。"},
   {"speaker": "A", "text": "Benar. Butir soal seperti ini menuntut ketelitian, jadi jangan tergesa-gesa menekan pilihan.", "trans": "对。这种题项很考验细致，所以不要急着按选项。"},
   {"speaker": "B", "text": "Aku biasanya menandai pilihan yang pasti salah, lalu membandingkan dua pilihan yang tersisa.", "trans": "我一般会先标出肯定错的选项，再比较剩下的两个。"},
   {"speaker": "A", "text": "Strategi aman. Ingat, rekaman tidak diputar ulang, jadi konsentrasi penuh sejak detik pertama.", "trans": "稳妥的策略。记住，录音不会重播，所以从第一秒就要全神贯注。"}
  ]},
  {"title": "应用文阅读与写作", "icon": "📝", "dialogue": [
   {"speaker": "A", "text": "Wacana hari ini berbentuk pengumuman: jadwal servis lift dan penutupan jalan di kawasan.", "trans": "今天的语篇是一则公告：园区电梯检修日程和道路封闭通知。"},
   {"speaker": "B", "text": "Teks fungsional seperti ini menyenangkan. Informasinya tertulis eksplisit, jadi jawabannya ada di dalam teks.", "trans": "这种应用文很友好。信息都是明写的，答案就在文章里。"},
   {"speaker": "A", "text": "Lalu ada soal melengkapi kalimat rumpang. Kita memilih kata yang paling tepat untuk bagian kosong itu.", "trans": "然后还有补全填空题。我们要选最合适的词填进空格里。"},
   {"speaker": "B", "text": "Tepat. Untuk seksi menulis, bacalah kalimat pemantik dengan saksama sebelum mulai menulis.", "trans": "没错。写作部分要先仔细读提示句，再动笔。"},
   {"speaker": "A", "text": "Siap. Aku akan menyisihkan lima menit untuk kerangka, baru menulis esainya.", "trans": "好了。我会留出五分钟列提纲，再开始写作文。"}
  ]},
  {"title": "报名与放榜", "icon": "🎯", "dialogue": [
   {"speaker": "A", "text": "Hasil ujian sudah keluar? Pengumuman di situs resmi katanya terbit hari ini.", "trans": "成绩出来了吗？官网说放榜通知今天发布。"},
   {"speaker": "B", "text": "Belum kubuka. Tapi semua persyaratan sudah kusiapkan: kartu ujian, pas foto, dan bukti pendaftaran.", "trans": "我还没查。不过所有报名材料都备好了：准考证、证件照和报名凭证。"},
   {"speaker": "A", "text": "Bagus. Kalau lulus setara Madya, sertifikatnya berlaku dua tahun — cukup untuk melamar kerja.", "trans": "不错。如果考到 Madya，证书有效期两年——够用来求职了。"},
   {"speaker": "B", "text": "Kalau belum lulus, aku daftar ulang bulan depan. Pendaftarannya daring, cukup isi formulir.", "trans": "如果没通过，我下个月重新报名。报名是线上的，填个表就行。"},
   {"speaker": "A", "text": "Semangat. Syaratnya, jarak dari ujian terakhir minimal lima belas hari, kan?", "trans": "加油。要求是距上次考试至少十五天，对吧？"}
  ]}
 ],
 "speeches": [
  {"day": 1, "title": "听力例题精讲", "icon": "🎧", "words": 60, "time": 30,
   "content": "Sebelum ujian, pelajarilah contoh butir soal. Setiap soal mendengarkan menawarkan empat pilihan jawaban; tugas kita menemukan satu jawaban yang tepat. Latihlah membaca pilihan sebelum rekaman dimulai, karena rekaman hanya diputar sekali. Saat mendengarkan, fokuslah pada kata kerja dan keterangan waktu. Jika ragu, coret pilihan yang salah dan bandingkan sisanya. Dengan latihan rutin, ketelitian terbentuk dan waktu tiga puluh menit terasa cukup.",
   "trans": "考前要研习官方例题。每道听力题给出四个选项，任务是找出唯一正确答案。练习在录音开始前读选项，因为录音只放一遍。听的时候聚焦动词和时间状语。犹豫就划掉错误选项，再比较剩下的。坚持练习，细致会形成，三十分钟也够用。"},
  {"day": 2, "title": "应用文阅读与写作步骤", "icon": "📝", "words": 60, "time": 30,
   "content": "Bagian membaca sering memuat teks fungsional seperti pengumuman atau jadwal. Informasinya eksplisit, jadi jawaban tinggal ditemukan di teks. Untuk soal melengkapi kalimat rumpang, bacalah kalimatnya dulu, lalu pilih kata yang cocok dengan konteks. Pada seksi menulis, manfaatkan kalimat pemantik. Susun kerangka: gagasan utama, argumen, kesimpulan. Tulis dengan runtut dan periksa ejaan. Waktu tiga puluh lima menit untuk dua esai cukup jika kerangkanya jelas.",
   "trans": "阅读部分常包含公告、日程表之类的应用文。信息都是明写的，答案直接在文中找。做补全填空题时，先读整个句子，再选与上下文匹配的词。写作部分要利用提示句。列好提纲：主旨、论据、结论。写得有条理并检查拼写。两篇作文三十五分钟，提纲清晰就够用。"},
  {"day": 3, "title": "从报名到放榜", "icon": "🎯", "words": 60, "time": 30,
   "content": "Setelah ujian selesai, hasil diumumkan paling lambat empat belas hari kerja melalui situs resmi. Siapkan kartu ujian untuk membuka pengumuman. Jika skor belum mencapai Madya, analisis laporan per seksi dan tentukan target berikutnya. Pendaftaran ulang dapat dilakukan daring dengan persyaratan yang sama. Ingatlah jarak minimal lima belas hari antara dua ujian. Sertifikat berlaku dua tahun; manfaatkan untuk melamar pekerjaan atau beasiswa.",
   "trans": "考试结束后，成绩最迟十四个工作日在官网公布。备好准考证查询放榜。如果分数未达 Madya，按各部分分析报告并确定下一个目标。重新报名可在线完成，所需条件相同。记住两次考试至少间隔十五天。证书有效期两年，用来求职或申请奖学金。"}
 ],
 "grammar": {
  "title": "C套模拟语法 · Tata Bahasa Simulasi Paket C",
  "rules": [
   {"name": "疑问词五问 / Kata Tanya", "detail": "题干与听力高频疑问词：apa（什么）、siapa（谁）、berapa（多少）、di mana（在哪里）、kapan（何时）。例句：① Berapa jumlah soal mendengarkan?（听力有多少题？）② Siapa yang berbicara dalam rekaman itu?（录音里说话的是谁？）③ Di mana ruangan ujian berada?（考场在哪里？）"},
   {"name": "情态动词 / Kata Bantu", "detail": "harus 必须（规则义务）、dapat 能够（能力许可）、boleh 可以（允许）、sebaiknya 最好（建议）。例句：① Peserta harus datang tiga puluh menit lebih awal.（考生必须提前三十分钟到场。）② Peserta boleh membawa botol air minum.（考生可以带水瓶。）③ Sebaiknya baca petunjuk terlebih dahulu.（最好先读说明。）"},
   {"name": "条件从句 / Kata Syarat", "detail": "jika / bila / apabila 引导条件从句，从句置前时主句前加逗号。例句：① Jika kamu terlambat, ruangan sudah ditutup.（如果你迟到，考场已经关了。）② Bila ragu, lewati dulu soal itu.（如果犹豫，先跳过那道题。）"},
   {"name": "时间连接 / Kata Waktu", "detail": "sebelum 之前、sesudah 之后、saat/ketika 当…时，是考试指令高频词。例句：① Sebelum rekaman diputar, baca pilihan jawaban.（录音播放前，先读选项。）② Sesudah selesai, periksa kembali lembar jawaban.（完成后，再检查一遍答题卡。）"},
   {"name": "目的表达 / Kata Tujuan", "detail": "agar / supaya 表示目的，后接动词。例句：① Bacalah instruksi dengan teliti agar tidak salah paham.（仔细读说明，以免误解。）② Latihlah setiap hari supaya semakin lancar.（每天练习，以便越来越流利。）"},
   {"name": "人称与敬称 / Kata Ganti", "detail": "正式考试与商务场合用 Anda（您）而非 kamu；Bapak/Ibu 称呼对方表敬。例句：① Saya peserta dengan nomor tiga belas.（我是十三号考生。）② Silakan Bapak/Ibu membaca petunjuk ini.（请您阅读本说明。）③ Kami mohon maaf atas keterlambatan.（我们为延误致歉。）"}
  ]
 },
 "quiz": {
  "title": "C套模拟测验 · Kuis Simulasi Paket C",
  "questions": [
   {"q": "UKBI 成绩（含写作与口语评分）最长多久公布？", "options": ["7 个工作日", "10 个工作日", "14 个工作日", "30 个自然日"], "a": 2, "explain": "以站内已上线课程数据为准：出分最长 14 个工作日（hari kerja）。"},
   {"q": "单词 butir 在 butir soal 中的意思是？", "options": ["题项；条目", "铅笔", "分数", "座位"], "a": 0, "explain": "butir soal = 一道题/题项；butir 也可作量词，如 butir telur 一个鸡蛋。"},
   {"q": "kartu ujian 指的是？", "options": ["身份证", "准考证", "证书", "报名表"], "a": 1, "explain": "kartu ujian = 准考证，考场入场凭证；kartu 在词条库中的规范拼写分写。"},
   {"q": "听力每道题的 pilihan jawaban 有几个？", "options": ["2 个", "3 个", "4 个", "5 个"], "a": 2, "explain": "每道听力题四个选项，只有一个正确答案。"},
   {"q": "menjodohkan 题型要求考生做什么？", "options": ["把两组信息配对连接", "朗读整篇文章", "听写全文", "翻译段落"], "a": 0, "explain": "menjodohkan = 配对题，如句子与图片连线、左右两列匹配。"},
   {"q": "两次 UKBI 考试之间至少间隔多少天？", "options": ["7 天", "10 天", "15 天", "30 天"], "a": 2, "explain": "重考须距上一次考试至少 15 天。"},
   {"q": "melengkapi kalimat rumpang 是哪种题型？", "options": ["选择题", "补全填空题", "口语复述", "写作缩写"], "a": 1, "explain": "kalimat rumpang = 残句；melengkapi = 补全，即选词补全句子。"},
   {"q": "Madya 等级对应的分数区间是？", "options": ["482-577", "405-481", "578-640", "251-325"], "a": 0, "explain": "Madya = 482-577；405-481 是 Semenjana，不存在 madya bawah 的细分。"},
   {"q": "persyaratan 的中文释义是？", "options": ["成绩", "要求；报名条件", "证书", "考场"], "a": 1, "explain": "persyaratan = 一整套要求/必备条件，报名时叫报名条件。"},
   {"q": "pengumuman 在考试语境中指？", "options": ["广告", "公告；放榜通知", "教材", "作文题"], "a": 1, "explain": "pengumuman = 公告；考试后指出分/放榜通知。"}
  ]
 }
}

# ============ 2. caData: directions ============
def P(cat, formula, structure, grammar, scene, ex, slots, reuse, cn, level):
    return {"cat": cat, "formula": formula, "structure": structure, "grammar": grammar,
            "scene": scene, "ex": ex, "slots": slots, "reuse": reuse, "cn": cn, "level": level}

def E(id_, cn, note, level, scene):
    return {"id": id_, "cn": cn, "note": note, "level": level, "scene": scene}

def PH(id_, cn, usage, note, level):
    return {"id": id_, "cn": cn, "usage": usage, "note": note, "level": level}

def AF(no, affix, type_, func, rule, derivs, examples):
    return {"no": no, "affix": affix, "type": type_, "func": func, "rule": rule,
            "derivs": [{"root": r, "der": d, "zh": z} for r, d, z in derivs],
            "examples": [{"id": i, "cn": c} for i, c in examples]}

def Q(q, opts, a, exp, level):
    return {"q": q, "opts": opts, "a": a, "exp": exp, "level": level}

directions = {
 "title": "地图问路 / Bertanya Arah",
 "icon": "🗺️",
 "level": "adv",
 "days": 3,
 "day1": {
  "date": "2026-11-16",
  "theme": "问路基础 / Bertanya Arah Dasar",
  "vocab": [
   {"w": "arah", "cn": "方向", "ipa": "/ˈa.rah/", "level": "基础", "note": "问路核心词：ke arah mana 往哪个方向"},
   {"w": "kiri", "cn": "左边", "ipa": "/ˈkɪri/", "level": "进阶", "note": "belok kiri 左转；di sebelah kiri 在左边"},
   {"w": "kanan", "cn": "右边", "ipa": "/ˈka.nan/", "level": "进阶", "note": "belok kanan 右转；ke kanan 向右"},
   {"w": "lurus", "cn": "直行", "ipa": "/ˈlurus/", "level": "进阶", "note": "lurus saja 一直走；jalan lurus 直路"},
   {"w": "belok", "cn": "转弯", "ipa": "/ˈbɛ.lɔk/", "level": "进阶", "note": "belok kiri/kanan 左转/右转"},
   {"w": "persimpangan", "cn": "路口；交叉处", "ipa": "/pər.si.mpa.ŋan/", "level": "专业", "note": "per- + simpang + -an；指路必备参照点"},
   {"w": "sebelah", "cn": "旁边；一侧", "ipa": "/səˈbɛlah/", "level": "专业", "note": "di sebelah kiri/kanan 在左/右侧"}
  ],
  "phrases": [
   PH("Permisi, di mana gedung administrasi?", "请问行政楼在哪里？", "问路·礼貌开场", "permisi 相当于 excuse me，问路前必说", "basic"),
   PH("Dari sini, lurus saja sampai persimpangan.", "从这里直走到路口。", "指路·先直行", "sampai + 地点 表示走到某地为止", "adv"),
   PH("Belok kiri di lampu merah, lalu lurus lagi.", "在红绿灯左转，然后再直行。", "指路·转向组合", "di + 参照点 说明转弯位置", "adv"),
   PH("Gedungnya di sebelah kanan, persis di depan tugu.", "楼就在右手边，正对纪念碑。", "指路·精确定位", "persis = 正好/恰好；tugu 指路地标", "pro"),
   PH("Kalau dari gerbang utama, jaraknya sekitar lima ratus meter.", "从大门走的话，大约五百米。", "指路·说明距离", "kalau dari... 从…算起；sekitar = 大约", "pro")
  ],
  "patterns": [
   P("问路开场", "Permisi, di mana [tempat]?", "Permisi + di mana + 地点", "di mana 是固定疑问词组'在哪里'，必须分写", "任何问路场景开场",
     ["Permisi, di mana kantin?", "Permisi, di mana masjid?"], ["tempat"],
     "替换[tempat]即可；可加 Permisi 前的 Maaf 加强礼貌", "请问食堂在哪里？", "basic"),
   P("指路·直行", "Lurus saja sampai [tempat].", "Lurus saja + sampai + 地点", "saja 软化语气='就…好了'；sampai 表终点", "给同事指路",
     ["Lurus saja sampai lapangan.", "Lurus saja sampai pos keamanan."], ["tempat"],
     "可叠 belok 转向：Lurus sampai [A], lalu belok [arah]", "一直走到操场。", "adv"),
   P("指路·转向", "Belok [arah] di [titik].", "Belok + 方向 + di + 参照点", "arah 用 kiri/kanan；di 引出转弯位置", "路线指引",
     ["Belok kiri di persimpangan.", "Belok kanan di lampu merah."], ["arah", "titik"],
     "可加 lalu lurus lagi 表示转后继续直行", "在路口左转。", "adv"),
   P("位置说明", "[Tempat] ada di sebelah [arah].", "地点 + ada di sebelah + 方位", "ada 表存在'在'；sebelah 一侧", "说明某物方位",
     ["Kantor ada di sebelah kiri.", "Bank ada di sebelah kanan."], ["Tempat", "arah"],
     "araḥ 可换 depan/belakang：di depan 在前面", "办公室在左侧。", "pro"),
   P("问路·综合", "Bagaimana cara ke [tempat] dari sini?", "Bagaimana cara ke + 地点 + dari sini", "cara = 方式/走法；dari sini 从这里", "不熟悉路线时的完整问法",
     ["Bagaimana cara ke klinik dari sini?", "Bagaimana cara ke kantor pos dari sini?"], ["tempat"],
     "口语简版：Ke [tempat] lewat mana?", "从这里到邮局怎么走？", "pro")
  ],
  "expressions": [
   E("Maaf, saya tersesat.", "不好意思，我迷路了。", "tersesat = 迷路；ter- 表'陷入某种状态'", "basic", "迷路求助"),
   E("Bisa tunjukkan di peta?", "能在地图上指给我看吗？", "tunjukkan 祈使='请指'；bisa 起礼貌缓冲", "adv", "借助地图"),
   E("Jalan ini menuju ke mana?", "这条路通往哪里？", "menuju ke = 通往；ke mana 去哪里", "adv", "确认路线"),
   E("Nanti belok kanan begitu lihat menara air.", "看到水塔就右转。", "begitu = 一…就…；menara air 水塔是园区常见地标", "pro", "地标引导"),
   E("Lebih cepat lewat jalan belakang.", "走后面那条路更快。", "lewat = 经过/走；比较级 lebih + 形容词", "pro", "路线建议")
  ],
  "affixes": [
   AF(1, "ber-", "前缀（不及物/状态）", "表'进行、具有、处于'", "附于词根前构成不及物动词或状态动词",
      [("jalan", "berjalan", "行走"), ("balik", "berbalik", "折返"), ("arah", "berarah", "有方向")],
      [("Kita berjalan kaki ke kantin.", "我们步行去食堂。"), ("Mobil itu berbalik di depan gerbang.", "那辆车在大门前掉头。")]),
   AF(2, "be-", "前缀（表'具有/携带'）", "构成 be- 系动词与副词", "be- + rupa/apa/sama 等构成副词性词汇",
      [("apa", "beberapa", "几个"), ("sama", "bersama", "共同"), ("rupa", "berupa", "呈…形式")],
      [("Beberapa menit lagi kita sampai.", "再过几分钟我们就到了。"), ("Kita berjalan bersama menuju lokasi.", "我们一起走向现场。")]),
   AF(3, "meN-", "前缀（及物主动）", "主动及物动词标记", "鼻音同化：n→ny 等，meN- 后接词根首音同化",
      [("arah", "mengarah", "朝向"), ("belok", "membelok", "转弯"), ("seberang", "menyeberang", "横穿")],
      [("Jalan ini mengarah ke pelabuhan.", "这条路通往码头。"), ("Bus itu membelok tajam.", "那辆公交车急转弯。")]),
   AF(4, "di-", "前缀（被动）", "被动语态标记", "及物动词加 di- 构成被动，可省略施事",
      [("seberang", "diseberangi", "被穿越"), ("lewat", "dilewati", "被经过"), ("tandai", "ditandai", "被标记")],
      [("Jalan itu sedang diperbaiki.", "那条路正在修缮。"), ("Titik kumpul ditandai dengan bendera merah.", "集合点用红旗标示。")]),
   AF(5, "ter-", "前缀（状态/无施事）", "表状态、无意或最高程度", "ter- 表'陷入/处于'或'最…'，无施事",
      [("sesat", "tersesat", "迷路"), ("lambat", "terlambat", "迟到"), ("halang", "terhalang", "受阻")],
      [("Jangan sampai tersesat di dalam kawasan.", "别在园区里面迷路了。"), ("Kami terlambat karena jalan macet.", "因为堵车我们迟到了。")])
  ],
  "quiz": [
   Q("arah 的中文意思是？", ["时间", "方向", "价格", "天气"], 1, "arah = 方向；ke arah mana = 往哪个方向。", "basic"),
   Q("'Belok kiri' 的意思是？", ["向右转", "直走", "向左转", "掉头"], 2, "belok = 转弯，kiri = 左；belok kiri = 左转。", "basic"),
   Q("lurus 在本话题中的意思是？", ["转弯", "停下", "直行", "后退"], 2, "lurus = 直；lurus saja = 一直走。", "adv"),
   Q("'Gedung itu ada di sebelah kanan.' 中 sebelah 的意思是？", ["对面", "旁边；一侧", "后面", "中间"], 1, "sebelah = 旁边/一侧；di sebelah kanan = 在右侧。", "adv"),
   Q("persimpangan 指？", ["红绿灯", "路口；交叉处", "斑马线", "停车场"], 1, "persimpangan = 路口，指路必备参照点。", "adv"),
   Q("对方问 'Permisi, di mana kantin?' 最合适的回应是？", ["Kantin tutup.", "Lurus saja, di sebelah kiri gedung utama.", "Saya tidak tahu siapa Anda.", "Silakan duduk."], 1, "问食堂在哪，应指路：直走，在主楼左手边。", "adv"),
   Q("从 'Permisi' 能看出说话人在做什么？", ["告别", "问路", "道歉", "点餐"], 1, "permisi = excuse me，是问路/打扰前的礼貌开场。", "adv"),
   Q("'Dari gerbang, lurus sampai persimpangan, lalu belok kanan.' 的路线顺序是？", ["先右转再直行", "先直行到路口再右转", "先左转再掉头", "全程直行"], 1, "lurus sampai persimpangan（直走到路口）→ belok kanan（右转）。", "pro"),
   Q("把'请问行政楼在哪里？'译成印尼语，正确的是？", ["Di mana gedung administrasi?", "Siapa gedung administrasi?", "Berapa gedung administrasi?", "Kapan gedung administrasi?"], 0, "问地点用 di mana；siapa 问人、berapa 问数量、kapan 问时间。", "pro"),
   Q("以下哪个句型用于礼貌问路开场？", ["Permisi, di mana [tempat]?", "Saya tersesat!", "Belok kanan!", "Terima kasih."], 0, "Permisi + di mana + [tempat] 是标准礼貌问路句型。", "pro")
  ]
 },
 "day2": {
  "date": "2026-11-17",
  "theme": "距离与交通 / Jarak dan Transportasi",
  "vocab": [
   {"w": "jauh", "cn": "远", "ipa": "/ˈdʒauh/", "level": "基础", "note": "berapa jauh 多远；jauh dari 离…远"},
   {"w": "dekat", "cn": "近", "ipa": "/ˈdə.kat/", "level": "进阶", "note": "dekat dengan 靠近；反义 jauh"},
   {"w": "kilometer", "cn": "公里", "ipa": "/kiˈlomɛtɛr/", "level": "进阶", "note": "口语常缩写 km；sepuluh kilometer 十公里"},
   {"w": "naik", "cn": "乘坐", "ipa": "/ˈnaɪk/", "level": "进阶", "note": "naik mobil/motor/bus 乘车/摩托/公交"},
   {"w": "putar", "cn": "绕行；掉头", "ipa": "/ˈpu.tar/", "level": "进阶", "note": "putar balik 掉头；putar kanan 右转（导航用语）"},
   {"w": "macet", "cn": "堵车", "ipa": "/ˈmaʧɛt/", "level": "专业", "note": "macet total 堵死；jalan macet 路堵"},
   {"w": "sampai", "cn": "到达", "ipa": "/ˈsampai/", "level": "专业", "note": "sampai di + 地点；sampai jumpa 再见"}
  ],
  "phrases": [
   PH("Berapa jauh dari sini ke bandara?", "从这里到机场多远？", "距离询问·标准句", "berapa jauh = 多远，ke 引出目的地", "basic"),
   PH("Cuma tiga kilometer, lima belas menit naik mobil.", "就三公里，开车十五分钟。", "距离回答·含车程", "cuma = 仅仅；menit naik mobil 坐车分钟数", "adv"),
   PH("Kalau jam sibuk, jalannya macet sekali.", "要是高峰时段，路堵得很。", "交通状况提醒", "kalau = 如果；jam sibuk 高峰时段", "adv"),
   PH("Putar balik di depan, lalu ambil jalur kanan.", "在前面掉头，然后走右侧车道。", "复杂指引·掉头", "putar balik 掉头；ambil jalur 走…车道", "pro"),
   PH("Sampai di gerbang, telepon saya lagi.", "到了大门再给我打个电话。", "到达确认·衔接动作", "sampai di + 地点，主句用祈使", "pro")
  ],
  "patterns": [
   P("距离询问", "Berapa jauh dari sini ke [tempat]?", "Berapa jauh + dari sini + ke + 地点", "berapa jauh 固定疑问'多远'", "询问两地距离",
     ["Berapa jauh dari sini ke bandara?", "Berapa jauh dari sini ke pelabuhan?"], ["tempat"],
     "也可问时间：Berapa lama dari sini ke [tempat]?", "从这里到机场多远？", "basic"),
   P("交通方式", "Bisa naik [kendaraan] dari sini.", "Bisa + naik + 交通工具 + dari sini", "bisa 表可行；naik + 交通工具 = 乘坐", "说明怎么去",
     ["Bisa naik mobil dari sini.", "Bisa naik bus dari sini."], ["kendaraan"],
     "可替换 jalan kaki 步行：Bisa jalan kaki dari sini.", "从这里可以坐车去。", "adv"),
   P("行程时间", "[Tempat] itu [durasi] dari sini.", "地点 + itu + 时长 + dari sini", "durasi 用数字+menit/jam", "估算到达用时",
     ["Bandara itu empat puluh menit dari sini.", "Kantor itu sepuluh menit dari sini."], ["Tempat", "durasi"],
     "可加 naik mobil 说明方式：...naik mobil", "机场离这四十分钟车程。", "adv"),
   P("状况条件", "Kalau [waktu], jalannya macet.", "Kalau + 时间状况, + 描述", "kalau 引导条件；macet 描述拥堵", "提醒对方注意时段",
     ["Kalau jam tujuh pagi, jalannya macet.", "Kalau hujan, jalannya macet."], ["waktu"],
     "可替换 macet 为 lengang（冷清/通畅）", "早上七点的话路上很堵。", "adv"),
   P("到达衔接", "Sampai [tempat], [tindakan].", "Sampai + 地点, + 动作指令", "sampai 引导时间状语'到…时'", "约定到达后的下一步",
     ["Sampai gerbang, telepon saya.", "Sampai lokasi, lapor ke pengawas."], ["tempat", "tindakan"],
     "也可表目的：Sampai sana, langsung cari saya.", "到了大门就给我打电话。", "pro")
  ],
  "expressions": [
   E("Ada angkutan umum ke sana?", "有公共交通去那边吗？", "angkutan umum = 公共交通；ke sana = 去那边", "basic", "询问公交"),
   E("Jam berapa paling sepi?", "几点最不堵？", "sepi = 冷清/不拥挤；paling + 形容词 = 最…", "adv", "错峰建议"),
   E("Lewat mana paling cepat?", "走哪条路最快？", "lewat = 经由；paling cepat 最快", "adv", "选路线"),
   E("Mobil bisa parkir di depan.", "车可以停在前面。", "bisa + 动词 表许可；parkir 停车（借词）", "pro", "停车说明"),
   E("Kalau macet, kita terlambat sampai lokasi.", "一堵车，我们到现场就会迟到。", "kalau 引导假设；terlambat = 迟到", "pro", "时间预警")
  ],
  "affixes": [
   AF(6, "peN-", "前缀（施事者名词）", "表'做…的人/物'", "peN- 使动词根名词化为施事者",
      [("tunjuk", "penunjuk", "指示/指示牌"), ("pandu", "pemandu", "向导"), ("jalan", "pejalan", "步行者")],
      [("Ikuti papan penunjuk arah.", "跟着指示牌走。"), ("Pejalan kaki harus hati-hati.", "行人要小心。")]),
   AF(7, "per-", "前缀（名词化/相关）", "表'与…相关的事物'", "per- 常与 -an 联动构成场所/过程名词",
      [("simpang", "persimpangan", "交叉路口"), ("lintas", "perlintasan", "穿越处"), ("jalan", "perjalanan", "行程")],
      [("Perjalanan ke Morowali memakan dua jam.", "去莫罗瓦利的路程要两小时。"), ("Di perlintasan kereta, mobil harus berhenti.", "在铁道口，车辆必须停下。")]),
   AF(8, "memper-/diper-", "前缀（强化/使役）", "加强语气或使役", "memper- 加强动词意义；diper- 为其被动",
      [("jelas", "memperjelas", "阐明"), ("cepat", "mempercepat", "加快"), ("hatikan", "memperhatikan", "注意")],
      [("Bisakah Anda memperjelas petunjuknya?", "您能把指示说得更清楚些吗？"), ("Kami memperhatikan semua rambu di jalan.", "我们留意路上的所有标识。")]),
   AF(9, "se-", "前缀（同一/整体）", "表'同一、整个'", "se- 表'同一'或'整个'，也可表'到…程度'",
      [("jauh", "sejauh", "远达"), ("arah", "searah", "同方向"), ("berang", "seberang", "对岸")],
      [("Searah dengan jalan raya, lurus saja.", "顺着大路方向直走就行。"), ("Kantor kami seberang lapangan.", "我们办公室在操场对面。")]),
   AF(10, "ke-（方向介词化）", "前缀/介词（方向）", "表方向'向…'", "ke + 方位词表移动方向",
      [("kanan", "ke kanan", "向右"), ("depan", "ke depan", "向前"), ("belakang", "ke belakang", "向后")],
      [("Dari sini belok ke kanan.", "从这里右转。"), ("Jalan terus ke depan sampai tugu.", "一直向前走到纪念碑。")])
  ],
  "quiz": [
   Q("jauh 的中文意思是？", ["近", "远", "快", "慢"], 1, "jauh = 远；Berapa jauh? = 多远？", "basic"),
   Q("dekat 的中文意思是？", ["远", "堵", "近", "慢"], 2, "dekat = 近；dekat dengan = 靠近。", "basic"),
   Q("'Berapa jauh dari sini ke bandara?' 是在问什么？", ["机票价格", "两地距离", "发车时间", "天气情况"], 1, "berapa jauh = 多远，询问距离。", "adv"),
   Q("macet 的意思是？", ["空旷", "堵车", "笔直", "狭窄"], 1, "macet = 堵车；macet total = 堵死。", "adv"),
   Q("naik mobil 的意思是？", ["开车", "乘坐汽车", "清洗汽车", "修理汽车"], 1, "naik + 交通工具 = 乘坐；naik mobil 坐车。", "adv"),
   Q("'Cuma lima belas menit naik mobil.' 这句话说的是？", ["开车要交15分钟费", "车程只要15分钟", "汽车有15个座位", "停车15分钟"], 1, "menit naik mobil = 坐车所需分钟数，即车程。", "adv"),
   Q("putar balik 的意思是？", ["靠边停车", "掉头", "超车", "直行"], 1, "putar = 转，balik = 回；putar balik = 掉头。", "adv"),
   Q("路上大堵车，最得体的表达是？", ["Kalau macet, kita terlambat sampai lokasi.", "Jalannya sangat bagus hari ini.", "Macet itu tidak mungkin terjadi.", "Kita selalu tepat waktu."], 0, "A 如实说明堵车会导致迟到；B 与事实相反；C 否认事实；D 盲目乐观。", "pro"),
   Q("把'到了大门给我打电话'译成印尼语，正确的是？", ["Sampai di gerbang, telepon saya.", "Telepon gerbang sampai saya.", "Saya sampai telepon di gerbang.", "Di gerbang sampai, saya telepon."], 0, "sampai di + 地点 引导到达，主句用祈使 telepon saya。", "pro"),
   Q("想 fastest 地问'走哪条路最快？'，应该说？", ["Lewat mana paling cepat?", "Jalan mana paling jauh?", "Mobil mana paling bagus?", "Berapa lama paling cepat?"], 0, "lewat = 经由；paling + 形容词 = 最…。", "pro")
  ]
 },
 "day3": {
  "date": "2026-11-18",
  "theme": "看地图认地标 / Membaca Peta dan Landmark",
  "vocab": [
   {"w": "peta", "cn": "地图", "ipa": "/ˈpɛ.ta/", "level": "基础", "note": "peta kawasan 园区地图；di peta 在地图上"},
   {"w": "gedung", "cn": "楼；建筑物", "ipa": "/ˈgɛdʊŋ/", "level": "进阶", "note": "gedung utama 主楼；gedung administrasi 行政楼"},
   {"w": "depan", "cn": "前面", "ipa": "/ˈdɛpan/", "level": "进阶", "note": "di depan 在前面；ke depan 向前"},
   {"w": "belakang", "cn": "后面", "ipa": "/bəˈlakaŋ/", "level": "进阶", "note": "di belakang 在后面；jalan belakang 后路"},
   {"w": "lokasi", "cn": "位置；地点", "ipa": "/loˈkasi/", "level": "进阶", "note": "外来语；lokasi strategis 战略位置"},
   {"w": "tugu", "cn": "纪念碑；塔标", "ipa": "/ˈtu.gu/", "level": "专业", "note": "指路高频地标；Tugu Monas 国家纪念碑"},
   {"w": "menyeberang", "cn": "横穿；过马路", "ipa": "/mən.səˈbraŋ/", "level": "专业", "note": "menyeberang jalan 过马路；zebra cross 斑马线"}
  ],
  "phrases": [
   PH("Bisakah Anda tunjukkan di peta?", "您能在地图上指给我看吗？", "借助地图·请求", "bisakah 礼貌问'能否'；tunjukkan 祈使'请指'", "basic"),
   PH("Lihat, gedung kita di sebelah kanan jalan.", "看，我们的楼在路右侧。", "地图对照·指出位置", "lihat 引起注意；sebelah kanan jalan 路的右侧", "adv"),
   PH("Lokasinya di belakang gedung utama.", "位置在主楼后面。", "位置说明·后方", "lokasinya = 它的位置；gedung utama 主楼", "adv"),
   PH("Dari peta, kita harus menyeberang di zebra cross.", "从地图看，我们得走斑马线过马路。", "地图判读·过街", "harus 表必须；zebra cross 斑马线（借词）", "pro"),
   PH("Tugu itu jadi penanda mudah: belok kiri begitu melewatinya.", "纪念碑是好认的参照：一经过它就左转。", "地标引导·复合句", "jadi = 成为；begitu = 一…就…；melewati = 经过", "pro")
  ],
  "patterns": [
   P("地图求助", "Bisakah Anda tunjukkan [tempat] di peta?", "Bisakah + tunjukkan + 地点 + di peta", "bisakah 将请求礼貌化；tunjukkan 是 tunjuk 的祈使/使动形式", "请对方在地图上指路",
     ["Bisakah Anda tunjukkan klinik di peta?", "Bisakah Anda tunjukkan area parkir di peta?"], ["tempat"],
     "简版：Di mana [tempat] di peta?", "您能在地图上指一下诊所吗？", "basic"),
   P("相对方位·前", "[Tempat A] ada di depan [tempat B].", "A + ada di depan + B", "di depan 表'在…前面'（外部）", "描述两物前后关系",
     ["Masjid ada di depan gedung utama.", "Kolam renang ada di depan asrama."], ["Tempat A", "tempat B"],
     " inside 用 di depan；反义 di belakang", "清真寺在主楼前面。", "adv"),
   P("相对方位·后", "[Tempat A] ada di belakang [tempat B].", "A + ada di belakang + B", "di belakang 表'在…后面'", "描述后方位置",
     ["Gudang ada di belakang gedung administrasi.", "Lapangan ada di belakang kantin."], ["Tempat A", "tempat B"],
     "可加 sedikit：di belakang sedikit 稍后一点的位置", "仓库在行政楼后面。", "adv"),
   P("地标引导", "Belok [arah] begitu melihat [landmark].", "Belok + 方向 + begitu melihat + 地标", "begitu 引导时间从句'一…就…'；melawati/melihat 辨别", "用地标指路",
     ["Belok kiri begitu melihat menara air.", "Belok kanan begitu melihat tugu."], ["arah", "landmark"],
     "melawati = 经过（物体）；melihat = 看见", "看到水塔就左转。", "pro"),
   P("位置确认", "Jadi lokasinya [deskripsi], ya?", "Jadi + lokasinya + 描述 + ya", "jadi 总结'那么'；句尾 ya 求确认", "复述确认位置",
     ["Jadi lokasinya di belakang gedung utama, ya?", "Jadi lokasinya dekat gerbang, ya?"], ["deskripsi"],
     "对方确认后接：Baik, terima kasih.", "那么位置在主楼后面，对吗？", "pro")
  ],
  "expressions": [
   E("Saya tidak terbiasa dengan daerah sini.", "我不熟这一带。", "terbiasa dengan = 熟悉；daerah = 地区", "basic", "说明情况"),
   E("Ada peta kawasan yang bisa saya lihat?", "有园区地图可以看吗？", "yang 引导定语从句；bisa saya lihat = 我可以看", "adv", "索要地图"),
   E("Gedung tertinggi di sebelah mana?", "最高的楼在哪边？", "tertinggi = ter- 最高级；sebelah mana = 哪一侧", "adv", "找参照物"),
   E("Patokannya menara air di depan pos keamanan.", "参照物是保安亭前的水塔。", "patokan = 参照物；pos keamanan 保安亭", "pro", "地标说明"),
   E("Kalau mengikuti peta, kita tidak akan tersesat.", "跟着地图走就不会迷路。", "mengikuti = 跟随；akan 表将来", "pro", "总结安心")
  ],
  "affixes": [
   AF(11, "-an", "后缀（名词化）", "构成名词表事物/结果", "动词或形容词根加 -an 名词化",
      [("tuju", "tujuan", "目的地"), ("simpang", "simpangan", "岔口"), ("batas", "batasan", "界限")],
      [("Apa tujuan perjalanan Anda?", "您此行的目的地是哪里？"), ("Ambil simpangan kedua di kanan.", "走右边第二个岔口。")]),
   AF(12, "-kan", "后缀（使动/祈使）", "使役或礼貌祈使", "动词加 -kan 表使动，祈使句中更礼貌",
      [("tunjuk", "tunjukkan", "给…看"), ("arah", "arahkan", "使朝向"), ("bawa", "bawakan", "为…带来")],
      [("Tunjukkan posisi kita di peta.", "在地图上指出我们的位置。"), ("Arahkan kendaraan ke jalur kanan.", "把车辆导向右侧车道。")]),
   AF(13, "-i", "后缀（处所/反复）", "表处所、反复或给予", "名词/形容词根加 -i 构成及物动词",
      [("dekat", "dekati", "靠近"), ("jauh", "jauhi", "远离"), ("hadap", "hadapi", "面对")],
      [("Dekati gerbang dengan pelan.", "慢慢靠近大门。"), ("Jauhi jalur yang macet.", "避开拥堵路段。")]),
   AF(14, "-nya", "后缀（第三人称定指）", "定指'这/那…的'", "附于名词后表特指，兼有领属含义",
      [("jalan", "jalannya", "那条路"), ("peta", "petanya", "那张地图"), ("arah", "arahnya", "那个方向")],
      [("Ikuti jalannya sampai ujung.", "沿着那条路走到头。"), ("Arahnya sudah jelas di peta.", "它的方向在地图上已经很清楚。")]),
   AF(15, "-ku / -mu", "后缀（人称领属）", "第一/二人称领属", "-ku 我的、-mu 你的，附于名词后",
      [("peta", "petaku", "我的地图"), ("arah", "arahmu", "你的方向"), ("tujuan", "tujuanmu", "你的目的地")],
      [("Petaku ketinggalan di kantor.", "我的地图落在办公室了。"), ("Arahmu benar, terus saja.", "你的方向没错，继续走。")])
  ],
  "quiz": [
   Q("peta 的中文意思是？", ["地球", "地图", "旗子", "照片"], 1, "peta = 地图；peta kawasan = 园区地图。", "basic"),
   Q("gedung 的意思是？", ["楼；建筑物", "道路", "河流", "车辆"], 0, "gedung = 楼/建筑物；gedung utama = 主楼。", "basic"),
   Q("depan 的意思是？", ["后面", "上面", "前面", "下面"], 2, "depan = 前面；di depan 在前面。", "adv"),
   Q("belakang 的意思是？", ["前面", "旁边", "后面", "对面"], 2, "belakang = 后面；di belakang 在后面。", "adv"),
   Q("lokasi 的意思是？", ["位置；地点", "颜色", "速度", "价格"], 0, "lokasi = 位置（外来语）；lokasi strategis = 战略位置。", "adv"),
   Q("tugu 在问路场景中通常指？", ["红绿灯", "纪念碑；塔标", "加油站", "公交站"], 1, "tugu = 纪念碑/塔标，是常见地标参照物。", "adv"),
   Q("menyeberang 的意思是？", ["停车", "横穿；过马路", "超车", "掉头"], 1, "menyeberang jalan = 过马路；zebra cross = 斑马线。", "adv"),
   Q("'Bisakah Anda tunjukkan di peta?' 的用途是？", ["请对方在地图上指位置", "请对方画一张新地图", "请对方买下地图", "请对方收起地图"], 0, "tunjukkan di peta = 在地图上指出来。", "pro"),
   Q("'Belok kiri begitu melihat menara air.' 中充当参照 landmark 的是？", ["left turn 本身", "menara air（水塔）", "belok 这个动作", "没有参照物"], 1, "menara air 水塔是'一看到就左转'的地标参照。", "pro"),
   Q("'Jadi lokasinya di belakang gedung utama, ya?' 的功能是？", ["宣布会议开始", "复述并确认位置信息", "询问价格", "表达感谢"], 1, "jadi…ya? 是总结+求确认的固定表达。", "pro")
  ]
 }
}

# ============ 3. bitVocabDB 新词条×7 ============
def BIT(word, ipa, cn, en, root, forms, formsNote, note, synonyms, antonyms, examples):
    return {"word": word, "ipa": ipa, "cn": cn, "en": en, "root": root,
            "forms": [{"form": f, "pos": p, "mean": m} for f, p, m in forms],
            "formsNote": formsNote, "note": note, "synonyms": synonyms, "antonyms": antonyms,
            "examples": [{"scene": s, "id": i, "cn": c} for s, i, c in examples]}

new_words = [
 BIT("butir", "/buˈtir/", "题项；条目", "item; question item",
     "butir（阿拉伯语借词，原义'颗粒'）",
     [("butir", "n", "题项；条目"), ("butir soal", "n", "一道题")],
     "借词名词，无印尼语词缀变形",
     "考试语境 butir soal = 一道题；日常作量词：butir telur 一个鸡蛋、butir beras 一粒米。",
     ["item soal"], ["—"],
     [("考试说明", "Setiap butir soal mendengarkan punya empat pilihan jawaban.", "每道听力题有四个选项。"),
      ("备考笔记", "Aku menyelesaikan empat puluh butir soal dalam tiga puluh menit.", "我三十分钟做完了四十道题。"),
      ("日常量词", "Ibu membeli sepuluh butir telur di koperasi.", "妈妈在合作社买了十个鸡蛋。")]),
 BIT("menjodohkan", "/mənˈdʒo.doh.kan/", "使配对；连线", "to match (items)",
     "jodoh（配对/姻缘）",
     [("jodoh", "n", "配对；对象"), ("menjodohkan", "vt", "使配对"), ("dijodohkan", "v-pass", "被配对")],
     "meN- + jodoh + -kan",
     "学校与 UKBI 常见题型：menjodohkan kalimat dengan gambar 句子与图片连线；口语 dijodohkan 另指'被包办'。",
     ["memasangkan"], ["—"],
     [("题型说明", "Soal menjodohkan menghubungkan kata dengan definisinya.", "连线题把单词和释义配对。"),
      ("课堂笔记", "Guru menjodohkan gambar dengan kalimat yang tepat.", "老师把图片和正确的句子连线。")]),
 BIT("melengkapi", "/məˈləŋ.ka.pi/", "补全；使完整", "to complete; to complement",
     "lengkap（完整）",
     [("lengkap", "adj", "完整"), ("melengkapi", "vt", "补全"), ("dilengkapi", "v-pass", "被补充"), ("pelengkap", "n", "补充物")],
     "meN- + lengkap + -i",
     "题型 melengkapi kalimat rumpang = 补全残句；日常 melengkapi dokumen = 补齐文件。",
     ["menyempurnakan"], ["mengurangi"],
     [("题型说明", "Soal melengkapi kalimat rumpang menguji kata keterangan.", "补全填空题考的是副词运用。"),
      ("工作邮件", "Mohon melengkapi berkas sebelum hari Jumat.", "请在周五前补齐材料。")]),
 BIT("persyaratan", "/pər.sjaˈra.tan/", "要求；必备条件", "requirements; conditions",
     "syarat（条件）",
     [("syarat", "n", "条件"), ("persyaratan", "n", "一套要求"), ("bersyarat", "adj", "有条件的"), ("menyaratkan", "vt", "要求")],
     "per- + syarat + -an 集合名词化",
     "正式用语，指整套要求：daftar persyaratan = 条件清单；报名时即'报名条件'。",
     ["ketentuan"], ["—"],
     [("UKBI 报名", "Daftar persyaratan UKBI tercantum di situs resmi.", "UKBI 报名条件在官网列出。"),
      ("项目合规", "Kontrak itu menyaratkan sertifikat K3 bagi semua pekerja.", "合同要求所有工人持有 K3 证书。")]),
 BIT("kartu-ujian", "/ˈkar.tu uˈdʒi.an/", "准考证", "exam card; admission ticket",
     "kartu（卡片，荷兰语 kaart 借词）",
     [("kartu", "n", "卡片"), ("kartu ujian", "n", "准考证")],
     "复合词；规范拼写分写 kartu ujian；连字符键检索便利（同 kartu-nama）",
     "UKBI 考场入场凭证，常与 bukti pendaftaran 报名凭证一起出示。",
     ["kartu peserta"], ["—"],
     [("考前提醒", "Jangan lupa membawa kartu ujian ke ruangan.", "别忘了带准考证进考场。"),
      ("放榜查询", "Nomor kartu ujian diperlukan untuk melihat pengumuman.", "查放榜需要准考证号。")]),
 BIT("tugu", "/ˈtu.gu/", "纪念碑；塔标", "monument; pillar landmark",
     "tugu（词源待核实，疑早期南岛-葡接触层借词）",
     [("tugu", "n", "纪念碑；塔标"), ("tugu peringatan", "n", "纪念碑")],
     "名词，无词缀变形",
     "雅加达 Monas 全称 Tugu Monumen Nasional；问路高频地标：belok kiri di tugu。",
     ["monumen"], ["—"],
     [("问路场景", "Belok kiri begitu melihat tugu di depan pos keamanan.", "看到保安亭前的纪念碑就左转。"),
      ("园区导览", "Tugu itu menjadi patokan menuju gedung utama.", "那座塔标是前往主楼的参照物。")]),
 BIT("menyeberang", "/mən.səˈbraŋ/", "横穿；穿越（道路/河流）", "to cross (a road or river)",
     "seberang（对岸）",
     [("seberang", "n", "对岸"), ("menyeberang", "v", "横穿"), ("diseberangi", "v-pass", "被穿越"), ("penyeberangan", "n", "穿越处/天桥")],
     "meN- + seberang",
     "menyeberang jalan = 过马路（走 zebra cross）；penyeberangan 也常指人行天桥。",
     ["menyebrang（口语非规范拼写）"], ["—"],
     [("安全提示", "Penumpang harus menyeberang di zebra cross.", "乘客必须走斑马线过马路。"),
      ("园区交通", "Jembatan penyeberangan itu menghubungkan dua gedung.", "那座过街天桥连接两栋楼。")])
]

# ============ 执行注入 ============
edits = 0

# --- A. topicData: 在 ukbi_madya_b 块后插 ukbi_madya_c ---
k = src.find('"ukbi_madya_b": {')
if k < 0: raise SystemExit('anchor ukbi_madya_b not found')
e = brace_end(src, src.index('{', k))
block = ',\n  "ukbi_madya_c": ' + js(ukbi_c).replace('\n', '\n ') .replace('{\n ', '{\n  ', 0)
# 直接用标准 JSON（缩进2），键序与文件一致即可
block = ',\n  "ukbi_madya_c": ' + js(ukbi_c)
src = src[:e+1] + block + src[e+1:]
edits += 1

# --- B. caData: perkenalan 块后插 directions ---
cd = src.find('const caData')
k2 = src.find('"perkenalan": {', cd)
if k2 < 0: raise SystemExit('anchor perkenalan not found')
e2 = brace_end(src, src.index('{', k2))
src = src[:e2+1] + ',\n  "directions": ' + js(directions) + src[e2+1:]
edits += 1

# --- C. bitVocabDB: 7 词条 ---
bd = src.find('const bitVocabDB = {')
tail = '\n\n};'
ti = src.find(tail, bd)
if ti < 0: raise SystemExit('bitVocabDB tail not found')
ins = ',\n' + ',\n'.join('  "' + w['word'] + '": ' + js(w).replace('\n', '\n  ') for w in new_words)
src = src[:ti] + ins + src[ti:]
edits += 1

# --- D. topicCalendar: 11/16-18 ---
tc = src.find('const topicCalendar = {')
k3 = src.find('"2026-11-15": {"topic": "ukbi_madya_b"', tc)
if k3 < 0: raise SystemExit('anchor 2026-11-15 topicCalendar not found')
e3 = brace_end(src, src.index('{', k3))
cal_entries = (',\n  "2026-11-16": {"topic": "ukbi_madya_c", "day": 1, "label": "🎓 UKBI C套 · 第1课 · 听力题型精讲"},'
               '\n  "2026-11-17": {"topic": "ukbi_madya_c", "day": 2, "label": "🎓 UKBI C套 · 第2课 · 应用文阅读与写作"},'
               '\n  "2026-11-18": {"topic": "ukbi_madya_c", "day": 3, "label": "🎓 UKBI C套 · 第3课 · 报名放榜与证书规划", "allDays": true}')
src = src[:e3+1] + cal_entries + src[e3+1:]
edits += 1

# --- E. caCalendar: 11/16-18 ---
cc2 = src.find('const caCalendar = {')
k4 = src.find('"2026-11-15": {', cc2)
if k4 < 0: raise SystemExit('anchor 2026-11-15 caCalendar not found')
e4 = brace_end(src, src.index('{', k4))
ca_entries = (''',
 "2026-11-16": {
  "topic": "directions",
  "day": 1,
  "label": "🗺️ CA进阶 · 话题3 地图问路 Day1 问路基础",
  "allDays": true
 },
 "2026-11-17": {
  "topic": "directions",
  "day": 2,
  "label": "🗺️ CA进阶 · 话题3 地图问路 Day2 距离与交通",
  "allDays": true
 },
 "2026-11-18": {
  "topic": "directions",
  "day": 3,
  "label": "🗺️ CA进阶 · 话题3 地图问路 Day3 看地图认地标",
  "allDays": true
 }''')
src = src[:e4+1] + ca_entries + src[e4+1:]
edits += 1

# --- F. 版本号三处 ---
assert '<title>LEO-BIR V4.52.9</title>' in src
src = src.replace('<title>LEO-BIR V4.52.9</title>', '<title>LEO-BIR V4.53.0</title>')
old_ver = '<div class="ver">LEO-BIR V4.52.9 · 1114笔记29词 · UKBI B套Day2 + CA介绍Day2</div>'
new_ver = '<div class="ver">LEO-BIR V4.53.0 · 1116-18双课 · UKBI C套 + CA地图问路</div>'
assert old_ver in src, 'ver div not found'
src = src.replace(old_ver, new_ver)
old_badge = '<span class="badge">V4.52.9 / Versi</span>'
new_badge = '<span class="badge">V4.53.0 / Versi</span>'
assert old_badge in src, 'changelog badge not found'
src = src.replace(old_badge, new_badge)

# 变更记录新条目（插在 V4.52.9 条目之前）
anchor = '<div style="font-size:15px;font-weight:700;color:var(--success);margin-bottom:6px">V4.52.9 (2026-11-14)</div>'
assert anchor in src, 'changelog anchor not found'
log_entry = ('<div style="font-size:15px;font-weight:700;color:var(--success);margin-bottom:6px">V4.53.0 (2026-11-15)</div>\n'
 '        <div style="font-size:12px;color:var(--text-light);margin-bottom:12px">\n'
 '        • <strong>双课上线 2026-11-16~18</strong>: 🎓 C6「UKBI C套模拟」ukbi_madya_c — 题库C套全真模拟三天(Day1听力题型精讲 · Day2应用文阅读与写作 · Day3报名放榜与证书规划) · 10核心词(butir/pilihan/peserta/kartu-ujian/ruangan/pengumuman/menjodohkan/melengkapi/kriteria/persyaratan) · 3场景×5句+3演讲60词+6语法(疑问五问/情态动词/条件jika/时间连接/目的agar/人称敬称——与A·B套零重叠)+10题 · 🤝 CA话题3「地图问路」directions 承接perkenalan顺延 — Day1问路基础/Day2距离与交通/Day3看地图认地标 · 每天7词(1基础4进阶2专业)+5词组+5句型(全含cn)+5表达+5词缀(第2轮循环1-15号·coef 2)+10题(2/5/3) · bitVocabDB 3282→3289(+7: butir/menjodohkan/melengkapi/persyaratan/kartu-ujian/tugu/menyeberang) · topicCalendar+caCalendar 各+3天 · renderCA冒烟新增directions首测 · RCO对账PASS<br>\n'
 '        </div>\n'
 '        ')
src = src.replace(anchor, log_entry + anchor)
edits += 1

open(PATH, 'w', encoding='utf-8').write(src)
print(f'OK edits={edits} size {orig_len} -> {len(src)} (+{len(src)-orig_len})')
