// Part 2: Full content generation appended to gen_c5.js
// This file will be concatenated with gen_c5.js content

const fs = require('fs');
const pack = JSON.parse(fs.readFileSync('/root/.openclaw/workspace/agents/UKBI/ukbi_pack1.json', 'utf8'));

// Re-declare helpers (standalone)
const stripPrefix = (opt) => opt.replace(/^[A-D]\.\s*/, '');
const a2i = (letter) => ({A:0,B:1,C:2,D:3})[letter];
function buildQ(q) {
  return { no: q.no, q: q.q, opts: q.opts.map(stripPrefix), a: a2i(q.answer), explain: q.exp };
}

// ======== EXAM QUIZ ========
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

// ======== PASSAGES ========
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

module.exports = { day1Quiz, day2Quiz, day3Quiz, day4Quiz, day5Quiz, day1Passage, day2Passage, day3Passage, day4Passage, day5Passage };
