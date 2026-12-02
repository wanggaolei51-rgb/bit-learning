// Validation script for c5_pack1_content.json
const fs = require('fs');
const pack = JSON.parse(fs.readFileSync('/root/.openclaw/workspace/agents/UKBI/ukbi_pack1.json', 'utf8'));
const out = JSON.parse(fs.readFileSync('/root/.openclaw/workspace/agents/UKBI/c5_pack1_content.json', 'utf8'));

let errors = [];
let warnings = [];

// 1. Top-level keys
const reqTop = ['topicKey','title','icon','days','day1','day2','day3','day4','day5','writingModel','bitEntries'];
reqTop.forEach(k => { if (!out[k]) errors.push(`Missing top-level key: ${k}`); });

// 2. Day structure
for (let d = 1; d <= 5; d++) {
  const dk = `day${d}`;
  const day = out[dk];
  if (!day) { errors.push(`Missing ${dk}`); continue; }
  
  // vocab: 10 items, each [word, cn, ipa]
  if (!Array.isArray(day.vocab) || day.vocab.length !== 10) errors.push(`${dk}.vocab count != 10`);
  day.vocab.forEach((v,i) => {
    if (!Array.isArray(v) || v.length !== 3) errors.push(`${dk}.vocab[${i}] not [word,cn,ipa]`);
  });
  
  // scenes: 3 items, each with 5 dialogue
  if (!Array.isArray(day.scenes) || day.scenes.length !== 3) errors.push(`${dk}.scenes count != 3`);
  day.scenes.forEach((s,i) => {
    if (!s.title || !s.icon) errors.push(`${dk}.scenes[${i}] missing title/icon`);
    if (!Array.isArray(s.dialogue) || s.dialogue.length !== 5) errors.push(`${dk}.scenes[${i}].dialogue != 5`);
    s.dialogue.forEach((d2,j) => {
      if (!d2.speaker || !d2.text || !d2.trans) errors.push(`${dk}.scenes[${i}].dialogue[${j}] missing fields`);
    });
  });
  
  // speeches: 1 item, 50-60 words
  if (!Array.isArray(day.speeches) || day.speeches.length !== 1) errors.push(`${dk}.speeches != 1`);
  else {
    const sp = day.speeches[0];
    if (sp.words < 50 || sp.words > 60) errors.push(`${dk}.speeches[0].words=${sp.words} not in 50-60`);
  }
  
  // grammar: 6 items
  if (!Array.isArray(day.grammar) || day.grammar.length !== 6) errors.push(`${dk}.grammar != 6`);
  
  // examQuiz
  const eq = day.examQuiz;
  if (!eq) { errors.push(`${dk}.examQuiz missing`); continue; }
  if (!eq.title || !eq.passage || !eq.passage.title || !eq.passage.text) errors.push(`${dk}.examQuiz.passage incomplete`);
  if (!Array.isArray(eq.questions) || eq.questions.length !== 10) errors.push(`${dk}.examQuiz.questions != 10`);
  else eq.questions.forEach((q,i) => {
    if (typeof q.no !== 'number') errors.push(`${dk}.examQuiz.q[${i}].no not number`);
    if (!q.q) errors.push(`${dk}.examQuiz.q[${i}] missing q`);
    if (!Array.isArray(q.opts) || q.opts.length !== 4) errors.push(`${dk}.examQuiz.q[${i}].opts != 4`);
    if (typeof q.a !== 'number' || q.a < 0 || q.a > 3) errors.push(`${dk}.examQuiz.q[${i}].a invalid: ${q.a}`);
    if (!q.explain) errors.push(`${dk}.examQuiz.q[${i}] missing explain`);
    // Check no "A." prefix in opts
    q.opts.forEach((o,j) => {
      if (/^[A-D]\.\s/.test(o)) errors.push(`${dk}.examQuiz.q[${i}].opts[${j}] still has prefix: ${o.substring(0,10)}`);
    });
  });
}

// 3. Verify questions match pack verbatim
function verifyQuiz(dayKey, packSection, packQuestions) {
  const quiz = out[dayKey].examQuiz.questions;
  quiz.forEach(q => {
    const orig = packQuestions.find(p => p.no === q.no);
    if (!orig) { warnings.push(`${dayKey}: q.no=${q.no} not found in pack`); return; }
    if (q.q !== orig.q) errors.push(`${dayKey}: q.no=${q.no} text mismatch`);
    const stripped = orig.opts.map(o => o.replace(/^[A-D]\.\s*/, ''));
    if (JSON.stringify(q.opts) !== JSON.stringify(stripped)) errors.push(`${dayKey}: q.no=${q.no} opts mismatch`);
    const origA = ({A:0,B:1,C:2,D:3})[orig.answer];
    if (q.a !== origA) errors.push(`${dayKey}: q.no=${q.no} answer mismatch: got ${q.a}, want ${origA}`);
    if (q.explain !== orig.exp) errors.push(`${dayKey}: q.no=${q.no} explain mismatch`);
  });
}

// Day1 & Day2: listening questions
verifyQuiz('day1', 'listening', pack.listening.questions);
verifyQuiz('day2', 'listening', pack.listening.questions);
// Day3: grammar
verifyQuiz('day3', 'grammar', pack.grammar.questions);
// Day4: reading (check by matching global no against wacana1+2 questions)
const w1qs = pack.reading.passages[0].questions.map((q,i) => ({...q, no: q.no})); // 1-8
const w2qs = pack.reading.passages[1].questions.map((q,i) => ({...q, no: q.no + 8})); // 9-16
const allReading = [...w1qs, ...w2qs];
verifyQuiz('day4', 'reading', allReading);

// Day5 is mixed - spot check a few
console.log('Day5 quiz nos:', out.day5.examQuiz.questions.map(q=>q.no).join(','));

// 4. Writing model
const wm = out.writingModel;
if (!wm || !Array.isArray(wm.paragraphs) || wm.paragraphs.length !== 3) errors.push('writingModel.paragraphs != 3');
if (wm.wordCount < 200 || wm.wordCount > 250) errors.push(`writingModel.wordCount=${wm.wordCount} not in 200-250`);
// Check no forbidden words in writing model
const forbidden = ['presipitasi', 'modifikasi', 'presipitasi buatan'];
const wmText = wm.paragraphs.join(' ').toLowerCase();
forbidden.forEach(f => {
  if (wmText.includes(f)) errors.push(`writingModel contains forbidden word: ${f}`);
});

// 5. bitEntries: check all required fields
const bitFields = ['word','ipa','pos','root','cn','en','forms','examples','synonyms','antonyms'];
out.bitEntries.forEach((e,i) => {
  bitFields.forEach(f => {
    if (!(f in e)) errors.push(`bitEntries[${i}](${e.word||'?'}): missing field ${f}`);
  });
  if (!Array.isArray(e.examples) || e.examples.length !== 2) errors.push(`bitEntries[${i}](${e.word}): examples != 2`);
  else e.examples.forEach((ex,j) => {
    if (!ex.scene || !ex.id || !ex.cn) errors.push(`bitEntries[${i}].examples[${j}]: missing fields`);
  });
  if (!Array.isArray(e.forms) || e.forms.length < 1) errors.push(`bitEntries[${i}](${e.word}): forms empty`);
});

// 6. Check no duplicate words in bitEntries
const seen = new Set();
out.bitEntries.forEach(e => {
  const k = e.word.toLowerCase();
  if (seen.has(k)) errors.push(`Duplicate bitEntry word: ${k}`);
  seen.add(k);
});

// 7. Check vocab words are not duplicated within a day
for (let d = 1; d <= 5; d++) {
  const words = out[`day${d}`].vocab.map(v => v[0].toLowerCase());
  const wset = new Set(words);
  if (wset.size !== words.length) errors.push(`day${d}: duplicate vocab words`);
}

// 8. Verify bitEntries words are NOT in existing bitVocabDB
const html = fs.readFileSync('/root/.openclaw/workspace/index.html', 'utf8');
const marker = 'const bitVocabDB = {';
const start = html.indexOf(marker);
if (start !== -1) {
  let depth = 0, end = -1;
  for (let i = start + marker.length - 1; i < html.length; i++) {
    if (html[i] === '{') depth++;
    else if (html[i] === '}') { depth--; if (depth === 0) { end = i; break; } }
  }
  if (end !== -1) {
    const dbText = html.substring(start + marker.length - 1, end + 1);
    try {
      const db = JSON.parse(dbText);
      out.bitEntries.forEach(e => {
        const k = e.word.toLowerCase();
        if (db[k]) errors.push(`bitEntry "${k}" already exists in bitVocabDB!`);
      });
      // Check vocab EXISTS claims
      for (let d = 1; d <= 5; d++) {
        out[`day${d}`].vocab.forEach(v => {
          const k = v[0].toLowerCase();
          // Words not in bitEntries should be in db (they're marked as EXISTS)
          if (!seen.has(k) && !db[k]) {
            warnings.push(`day${d} vocab "${k}" not in bitVocabDB and not in bitEntries`);
          }
        });
      }
    } catch(e) { errors.push('Failed to parse bitVocabDB: ' + e.message); }
  }
}

// 9. Speech word count re-verify
for (let d = 1; d <= 5; d++) {
  const sp = out[`day${d}`].speeches[0];
  const actualWords = sp.content.split(/\s+/).filter(Boolean).length;
  if (actualWords !== sp.words) warnings.push(`day${d}: speech words field=${sp.words}, actual=${actualWords}`);
  if (actualWords < 50 || actualWords > 60) errors.push(`day${d}: speech actual word count ${actualWords} out of 50-60`);
}

console.log('=== VALIDATION RESULTS ===');
console.log('Errors:', errors.length);
errors.forEach(e => console.log('  ❌', e));
console.log('Warnings:', warnings.length);
warnings.forEach(w => console.log('  ⚠️', w));
if (errors.length === 0) console.log('\n✅ ALL CHECKS PASSED');
