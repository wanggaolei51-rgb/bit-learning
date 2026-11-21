#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# C6 ukbi_madya_e E套课程内容：10词零重复(B/C/D 30词外, 全库新增) + 3场景×5句 + 3短文50-60词 + 6语法 + 15题quiz
import io, json, os
WS = '/root/.openclaw/workspace/'

topic = {
 "title": "UKBI E套模拟 / Simulasi UKBI Paket E",
 "icon": "🎓",
 "days": 3,
 "vocab": [
  ["sikap", "态度；立场", "/ˈsi.kap/"],
  ["nada", "语气；音调", "/ˈna.da/"],
  ["implikasi", "隐含意义；暗示", "/im.pli.ˈka.si/"],
  ["gaya", "风格；方式", "/ˈga.ja/"],
  ["logika", "逻辑；推理", "/lo.ˈgi.ka/"],
  ["rinci", "详细的；详尽的", "/ˈrin.tʃi/"],
  ["tampilan", "呈现；外观；展示", "/tam.ˈpi.lan/"],
  ["tersurat", "字面的；明说的", "/tər.ˈsu.rat/"],
  ["pernyataan", "陈述；表述；声明", "/pər.nja.ˈta.an/"],
  ["narasi", "叙述；记叙", "/na.ˈra.si/"]
 ],
 "scenes": [
  {"title": "听力推断：态度与语气", "icon": "🎧",
   "dialogue": [
    {"speaker": "A", "text": "Soal mendengarkan bagian akhir sering menanyakan sikap pembicara, bukan isi pembicaraannya.",
     "trans": "听力后半部分的题常问说话者的态度，而不是谈话内容。"},
    {"speaker": "B", "text": "Benar. Kita harus menangkap nadanya — kesal, senang, atau ragu — dari intonasi dan pilihan katanya.",
     "trans": "对。我们要从语调和用词里抓住语气——不满、高兴还是犹豫。"},
    {"speaker": "A", "text": "Contohnya, kalau dia bilang 'haduh, ya sudahlah', sikapnya lelah menyerah, bukan setuju.",
     "trans": "比如他说『唉，算了』，那态度是疲惫放弃，不是同意。"},
    {"speaker": "B", "text": "Strateginya: catat kesan singkat di setiap pernyataan penting, lalu cocokkan dengan pilihan sikap yang tersedia.",
     "trans": "策略是：给每条重要陈述记下简短印象，再和选项里的态度匹配。"},
    {"speaker": "A", "text": "Dan hati-hati, pilihan yang hanya menyebut isi pembicaraan sering kali menjadi pengalihan.",
     "trans": "还要小心，只复述谈话内容的选项往往就是干扰项。"}
   ]},
  {"title": "长难句与指代追踪", "icon": "🧩",
   "dialogue": [
    {"speaker": "A", "text": "Kalimat panjang dalam wacana sering punya banyak klausa. Pecah dulu menjadi subjek, predikat, dan keterangan.",
     "trans": "语篇里的长句常带很多从句。先拆成主语、谓语和状语三部分。"},
    {"speaker": "B", "text": "Setuju. Lalu perhatikan kata 'itu', 'tersebut', dan 'mereka' — semuanya merujuk ke bagian mana.",
     "trans": "同意。然后留意『itu』『tersebut』『mereka』这些词——它们各自指回哪里。"},
    {"speaker": "A", "text": "Soal merujuk favorit bertanya: kata 'mereka' pada paragraf dua merujuk pada apa? Jawabannya harus dicari di konteks sebelumnya.",
     "trans": "指代题最爱考：第二段的『他们』指谁？答案必须到前文语境里找。"},
    {"speaker": "B", "text": "Kalau terasa teknis, tandai nomor kalimat dan buat panah penunjuk. Cara ini mengurangi salah tafsir.",
     "trans": "嫌复杂就给句子编号、画指示箭头，这样能减少误读。"},
    {"speaker": "A", "text": "Dan bedakan pernyataan tersurat dengan implikasi. Yang tersurat ada di teks; yang tersirat harus disimpulkan.",
     "trans": "还要区分字面陈述和隐含意义。字面的文中有原话，隐含的要靠推断。"}
   ]},
  {"title": "写作风格与叙述", "icon": "🖊️",
   "dialogue": [
    {"speaker": "A", "text": "Bagian menulis dimulai dari pembacaan kritis topik. Tentukan dulu gaya yang diminta: formal, santai, atau persuasif.",
     "trans": "写作部分从审题开始。先确定要求的风格：正式、随和还是说服性。"},
    {"speaker": "B", "text": "Tugas esai pertama biasanya surat atau pendapat — gaya formal dengan salam pembuka dan penutup yang tepat.",
     "trans": "第一篇 essay 一般是书信或观点题——正式风格要有规范的开头和结尾。"},
    {"speaker": "A", "text": "Untuk narasi atau cerita, urutan peristiwa harus jelas: awal, pergulatan, lalu penyelesaian.",
     "trans": "叙述文要写清事件顺序：开端、冲突、结局。"},
    {"speaker": "B", "text": "Paragraf yang baik membawa satu ide utama dan kalimat pendukung yang rinci. Jangan menumpuk ide.",
     "trans": "好段落只承载一个中心思想，用详细的支撑句展开。别堆观点。"},
    {"speaker": "A", "text": "Setelah selesai, baca sekali lagi dengan suara pelan untuk memeriksa logika dan kelancaran.",
     "trans": "写完后轻声朗读一遍，检查逻辑和流畅度。"}
   ]}
 ],
 "speeches": [
  {"day": 1, "title": "听力态度题的解法", "icon": "🎧", "words": 50, "time": 30,
   "content": "Soal mendengarkan tidak selalu menanyakan isi. Sering kali pertanyaannya: bagaimana sikap pembicara? Untuk menjawabnya, dengarkan nada suara dan kata penanda emosi seperti 'sayangnya' atau 'untungnya'. Catat kesan singkat di setiap pernyataan penting. Setelah rekaman selesai, cocokkan kesan itu dengan pilihan jawaban. Latihan ini melatih telinga menangkap makna di balik kata-kata.",
   "trans": "听力题不一定总考内容。问题常常是：说话者态度如何？要答这类题，听语气和情感标记词，比如『可惜』『幸好』。在重要陈述旁记下简短印象。录音结束后把印象与选项匹配。这个练习训练耳朵捕捉话语背后的含义。"},
  {"day": 2, "title": "拆解长难句", "icon": "🧩", "words": 54, "time": 30,
   "content": "Kalimat panjang dalam tes membaca terlihat menakutkan, tapi caranya sederhana. Temukan dulu predikat inti, lalu subjeknya. Setelah itu, periksa kata ganti seperti 'itu', 'mereka', dan 'tersebut' — cari nomina yang mereka wakili di kalimat sebelumnya. Garisi setiap klausa dan beri panah penunjuk. Dengan latihan rutin, waktu membaca satu wacana bisa turun drastis tanpa mengurangi pemahaman.",
   "trans": "阅读测试里的长句看着吓人，但方法很简单。先找核心谓语，再找主语。然后检查『itu』『mereka』『tersebut』这类代词——回前一句找它们代表的名词。给每个从句画线并标指示箭头。坚持练习，读一篇语篇的时间能大幅减少而不影响理解。"},
  {"day": 3, "title": "让写作连贯", "icon": "🖊️", "words": 56, "time": 30,
   "content": "Penulis pemula sering menumpuk kalimat tanpa alur. Padahal esai yang baik terasa mengalir. Gunakan kata penghubung seperti 'pertama', 'selain itu', dan 'akhirnya' untuk menuntun pembaca. Setiap paragraf membawa satu ide utama, dijelaskan dengan kalimat rinci. Baca kembali tulisan dengan suara pelan; bagian yang terasa patah biasanya butuh transisi. Gaya bahasamu harus konsisten dari awal sampai akhir.",
   "trans": "新手写作常常堆砌句子没有条理。好 essay 要读起来流畅。用连接词如『首先』『此外』『最后』引导读者。每段只承载一个中心思想，用详细句子展开。写完轻声朗读；感觉生硬的地方通常缺过渡。语言风格要首尾一致。"}
 ],
 "grammar": {
  "title": "E套模拟语法 · Tata Bahasa Simulasi Paket E",
  "rules": [
   {"name": "情感标记词 kata penanda emosi / Kata Penanda Emosi",
    "detail": "sayangnya（可惜）、untungnya（幸好）、syukurlah（谢天谢地）置于句首，直接揭示说话者态度，是听力态度题路标。例句：① Sayangnya, jawaban itu keliru.（可惜那个答案是错的。）② Untungnya, waktu masih tersisa.（幸好时间还有剩。）"},
   {"name": "回指后缀 -nya / Pronomina Rujukan",
    "detail": "-nya 在语篇中常回指前文名词：kebijakan itu → kebijakannya（该政策）；指代题高频考点。例句：① Wacana membahas kebijakan baru. Isinya mengejutkan.（语篇讨论新政策。其内容令人惊讶。）② Tim itu menang. Pelatihnya gembira.（那支队赢了。它的教练很高兴。）"},
   {"name": "段落连接词 selain itu / Konjungsi Antarparagraf",
    "detail": "selain itu（此外）、di sisi lain（另一方面）承接段落，是写作连贯的核心工具。例句：① Selain itu, biayanya lebih murah.（此外，费用更便宜。）② Di sisi lain, waktu tempuhnya panjang.（另一方面，耗时很长。）"},
   {"name": "让步连词 meskipun / Meskipun",
    "detail": "meskipun（尽管）引导让步从句，主句常有 tetap（仍然）。例句：① Meskipun sulit, ia tetap mencoba.（尽管难，他仍然尝试。）② Narasi itu panjang meskipun gayanya ringan.（那篇叙述很长，尽管笔调轻松。）"},
   {"name": "呈现动词 terlihat/terasa / Kata Kerja Tampilan",
    "detail": "terlihat（显得）、terasa（感觉）、tampak（看似）描述呈现效果，议论与评价高频。例句：① Kalimat panjang itu terlihat rumit.（那个长句看着复杂。）② Esai itu terasa mengalir.（那篇 essay 读起来流畅。）"},
   {"name": "引用格式 kutipan / Kutipan",
    "detail": "印尼语直接引语用双引号 \"...\"，引用词语用单引号 '...'。阅读题常考引号内措辞的含义。例句：① Dia berkata, \"Saya setuju.\"（他说：「我同意。」）② Kata 'tersebut' merujuk pada nomina sebelumnya.（『tersebut』一词指代前面的名词。）"}
  ]
 },
 "quiz": {
  "title": "E套模拟测验 · Kuis Simulasi Paket E",
  "questions": [
   {"q": "单词 sikap 的中文意思是？", "options": ["态度；立场", "尺寸；尺码", "价格；价值", "逻辑；推理"], "a": 0,
    "explain": "sikap = 态度/立场；听力推断题核心词。"},
   {"q": "听力态度题应优先依据什么判断？", "options": ["语气语调与情感标记词", "语速快慢", "说话人年龄", "背景杂音大小"], "a": 0,
    "explain": "态度藏在 nada（语气）里；sayangnya/untungnya 等标记词是路标。"},
   {"q": "nada 在听力语境中指？", "options": ["语气；音调", "谈话内容", "选项数量", "文章标题"], "a": 0,
    "explain": "nada = 语气/音调；与 isi（内容）相对。"},
   {"q": "「sayangnya」一词表达的态度是？", "options": ["遗憾；可惜", "庆幸", "愤怒", "冷漠"], "a": 0,
    "explain": "sayangnya = 可惜/遗憾，是负面但克制的情感标记。"},
   {"q": "implikasi 的中文意思是？", "options": ["隐含意义；暗示", "字面内容", "直接证据", "干扰选项"], "a": 0,
    "explain": "implikasi = 隐含意义；与 pernyataan tersurat（字面陈述）相对。"},
   {"q": "pernyataan 的构词分析正确的是？", "options": ["pe-...-an 环缀，来自 nyata（明显的）", "me- 及物化前缀", "ber- 相互态前缀", "ter- 最高级前缀"], "a": 0,
    "explain": "nyata（明显的）→ pernyataan（陈述）；同源动词 menyatakan（表达）。"},
   {"q": "拆解阅读长难句的第一步是？", "options": ["找核心谓语与主语", "逐词查词典", "直接跳过不读", "先读选项再猜"], "a": 0,
    "explain": "先定位 predikat inti 和 subjek，再看从句与修饰成分。"},
   {"q": "「Kata 'mereka' pada paragraf dua merujuk pada...」属于哪种题型？", "options": ["指代题", "主旨题", "态度题", "拼写题"], "a": 0,
    "explain": "merujuk（指代）类题要回前文找所指名词。"},
   {"q": "tersurat 与 tersirat 的区别是？", "options": ["字面的文中明说 vs 隐含需推断", "两者都是字面义", "两者都需推断", "tersurat 只用于口语"], "a": 0,
    "explain": "tersurat = 明写的内容；tersirat = 要推断的言外之意。"},
   {"q": "gaya 在写作评分语境中指？", "options": ["风格；文风", "字数", "题目类型", "答题卡"], "a": 0,
    "explain": "gaya = 风格；书信用 gaya formal，故事可用 gaya santai。"},
   {"q": "UKBI 第一篇 esai（书信/观点）应使用哪种风格？", "options": ["正式风格，含规范开头结尾", "网络缩写体", "诗歌体", "全是俚语"], "a": 0,
    "explain": "以站内 ukbi_real 课为准：esai 第一篇为书信体，要求正式语域。"},
   {"q": "narasi（叙述文）的核心要求是？", "options": ["事件顺序清楚：开端-冲突-结局", "词汇越华丽越好", "段落越多越好", "引用越多越好"], "a": 0,
    "explain": "叙述文评分先看 alur（脉络）是否清晰连贯。"},
   {"q": "让段落连贯最常用的手段是？", "options": ["连接词如 selain itu/akhirnya", "多用感叹号", "每段换字体", "全用大写字母"], "a": 0,
    "explain": "kata penghubung 引导读者，是写作连贯的第一工具。"},
   {"q": "logika 的中文意思是？", "options": ["逻辑；推理", "语法规则", "语气音调", "叙述结构"], "a": 0,
    "explain": "logika = 逻辑；写后朗读就是检查 logika 与 kelancaran。"},
   {"q": "检查自己作文最实用的方法是？", "options": ["轻声朗读检查逻辑与流畅", "只看开头结尾", "默读越快越好", "完全不再看第二遍"], "a": 0,
    "explain": "朗读能暴露断裂的句子和缺失的过渡，是 E 套 Day3 推荐方法。"}
  ]
 }
}

out = WS + 'agents/BIT/courses/ukbi_madya_e.json'
os.makedirs(WS + 'agents/BIT/courses/', exist_ok=True)
with io.open(out, 'w', encoding='utf-8') as f:
    json.dump(topic, f, ensure_ascii=False, indent=1)
n_ex = sum(len(s['dialogue']) for s in topic['scenes'])
w = [len(sp['content'].split()) for sp in topic['speeches']]
print('OK ukbi_madya_e ->', out)
print('vocab:%d scenes:%d dialogues:%d speeches_words:%s grammar:%d quiz:%d' % (
    len(topic['vocab']), len(topic['scenes']), n_ex, w, len(topic['grammar']['rules']), len(topic['quiz']['questions'])))
