// C5 Pack1 Content Generator
const fs = require('fs');
const pack = JSON.parse(fs.readFileSync('/root/.openclaw/workspace/agents/UKBI/ukbi_pack1.json', 'utf8'));

// ======== HELPERS ========
// Strip "A. " prefix from options
const stripPrefix = (opt) => opt.replace(/^[A-D]\.\s*/, '');
// Convert answer letter to 0-3 index
const a2i = (letter) => ({A:0,B:1,C:2,D:3})[letter];
// Build examQuiz question from pack question object
function buildQ(q) {
  return {
    no: q.no,
    q: q.q,
    opts: q.opts.map(stripPrefix),
    a: a2i(q.answer),
    explain: q.exp
  };
}

// ======== EXAM QUIZ SELECTIONS ========
// Day1: listening questions 1-20 (dialogs)
const day1Nos = [1,2,3,6,8,11,13,16,18,20];
const day1Quiz = pack.listening.questions.filter(q=>day1Nos.includes(q.no)).map(buildQ);

// Day2: listening questions 21-40 (monologs)
const day2Nos = [21,23,24,26,28,30,32,33,36,40];
const day2Quiz = pack.listening.questions.filter(q=>day2Nos.includes(q.no)).map(buildQ);

// Day3: grammar questions 1-25
const day3Nos = [2,4,8,9,10,12,19,20,23,24];
const day3Quiz = pack.grammar.questions.filter(q=>day3Nos.includes(q.no)).map(buildQ);

// Day4: reading questions (from wacana1 & wacana2, renumbered to global)
// wacana1: q1-8 => global 1-8, wacana2: q1-8 => global 9-16
const w1 = pack.reading.passages[0];
const w2 = pack.reading.passages[1];
const day4Picks = [
  {passage:w1, localNo:1, globalNo:1},
  {passage:w1, localNo:3, globalNo:3},
  {passage:w1, localNo:5, globalNo:5},
  {passage:w1, localNo:7, globalNo:7},
  {passage:w1, localNo:8, globalNo:8},
  {passage:w2, localNo:2, globalNo:10},
  {passage:w2, localNo:3, globalNo:11},
  {passage:w2, localNo:5, globalNo:13},
  {passage:w2, localNo:6, globalNo:14},
  {passage:w2, localNo:8, globalNo:16},
];
const day4Quiz = day4Picks.map(({passage, localNo, globalNo}) => {
  const q = passage.questions.find(x=>x.no===localNo);
  const bq = buildQ(q);
  bq.no = globalNo;
  return bq;
});

// Day5: mixed review (writing/speaking knowledge + high-frequency traps)
const day5Quiz = [
  // Remaining listening important concepts
  (()=>{const q=pack.listening.questions.find(x=>x.no===5);return buildQ(q);})(),
  (()=>{const q=pack.listening.questions.find(x=>x.no===15);return buildQ(q);})(),
  // Grammar traps not yet used
  (()=>{const q=pack.grammar.questions.find(x=>x.no===3);return buildQ(q);})(),
  (()=>{const q=pack.grammar.questions.find(x=>x.no===14);return buildQ(q);})(),
  (()=>{const q=pack.grammar.questions.find(x=>x.no===18);return buildQ(q);})(),
  // Reading from wacana3 & wacana4
  (()=>{const q=pack.reading.passages[2].questions.find(x=>x.no===3);const b=buildQ(q);b.no=19;return b;})(),
  (()=>{const q=pack.reading.passages[3].questions.find(x=>x.no===4);const b=buildQ(q);b.no=28;return b;})(),
  (()=>{const q=pack.reading.passages[4].questions.find(x=>x.no===3);const b=buildQ(q);b.no=35;return b;})(),
  (()=>{const q=pack.reading.passages[4].questions.find(x=>x.no===6);const b=buildQ(q);b.no=38;return b;})(),
  // One more grammar
  (()=>{const q=pack.grammar.questions.find(x=>x.no===25);return buildQ(q);})(),
];

console.log('Quiz counts:', day1Quiz.length, day2Quiz.length, day3Quiz.length, day4Quiz.length, day5Quiz.length);
console.log('Day4 first q no:', day4Quiz[0].no, 'Day5 q nos:', day5Quiz.map(q=>q.no).join(','));

// ======== PASSAGES ========
const d1 = pack.listening.transcripts;
const day1Passage = {
  title: 'Percakapan 1-4 · Di Kantin, Kelas, Kantor Hukum & Ruang Rapat',
  text: d1.filter(t=>t.id.includes('dialog')).map(t=>t.text).join('\n\n---\n\n')
};
const day2Passage = {
  title: 'Teks 1-4 · Kabar Pagi, Masyarakat Baduy, Pengumuman Ujian & Museum Geologi',
  text: d1.filter(t=>t.id.includes('monolog')).map(t=>t.text).join('\n\n---\n\n')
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
  title: 'Seksi IV · Menyunting Teks — Tugas Karangan: Hujan Buatan',
  text: pack.writing.instructions + '\n\n' + pack.speaking.instructions
};

console.log('Passages built OK');
