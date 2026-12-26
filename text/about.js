// ---------- Documentation: how the text and its word analysis were made ----------
const STATS = /*STATS*/{};
function aboutHTML() {
  const S = STATS, n = x => fmt(x || 0), g = S.grey || {}, gs = S.gloss_src || {}, H = S.how || {}, P = S.proof || {};
  const hrow = (k, label) => `<tr><td>${label}</td><td>${n(H[k])}</td></tr>`;
  const prow = (k, label) => H[k] ? `<tr><td>${label}</td><td>${n(H[k])}</td></tr>` : '';
  return `<a class="back" href="#">‹ Chapters</a>
<h1>Documentation</h1>
<p class="sub">Outlined below is the process behind the Sanskrit text of the Devī Māhātmya, thirteen chapters from the Mārkaṇḍeya Purāṇa, and its word analysis. Last updated ${S.date || ''}.</p>

<p class="lead">The project on this webpage, stephensiemens.com/devimahatmya, contains the Sanskrit text of the Devī Māhātmya, built from a comparison of seven printed editions, with the sandhi undone and every word parsed and linked to its entry in Monier-Williams. Any word not yet confidently analysed, and so not yet certain in meaning, is shown in <b class="uncx">grey</b>.</p>

<h2>1. References</h2>
<h3>1.1 Editions compared</h3>
<ul>
<li><b>Gita Press</b>: <i>Durgāsaptaśatī</i>, Gita Press, Gorakhpur, 21st edition.</li>
<li><b>Hari Krishna Sharma</b>: <i>Durgāsaptaśatī</i> with seven Sanskrit commentaries, edited by Hari Krishna Sharma and Vasudeva Sharma, Khemraj Shrikrishnadas, Bombay.</li>
<li><b>Satyananda</b>: <i>Chaṇḍī Pāṭh</i>, Swami Satyananda Saraswati.</li>
<li><b>Kālī</b>: Devadatta Kālī, <i>In Praise of the Goddess: The Devīmāhātmya and Its Meaning</i>, 2003.</li>
<li><b>Calcutta</b>: <i>The Mārkaṇḍeya Purāṇa</i>, edited by K. M. Banerjea, Bibliotheca Indica, Calcutta, 1862, chapters 81–93.</li>
<li><b>Bombay</b>: <i>Mārkaṇḍeyapurāṇa</i>, Veṅkaṭeśvara Press, Bombay, 1889–90, chapters 78–90.</li>
<li><b>Baroda</b>: <i>Mārkaṇḍeyapurāṇam</i>, critical edition by M. L. Wadekar, Oriental Institute, M. S. University of Baroda, Vadodara, 2011, volume II, chapters 76–88.</li>
</ul>
<p>Their texts are not reproduced here.</p>
<h3>1.2 Where the grammar, meanings and translation come from</h3>
<ul>
<li><b>Digital Corpus of Sanskrit</b>, by O. Hellwig, used under CC BY 4.0: about ${n(300000)} word forms already analysed in other texts.</li>
<li><b>Sanskrit Heritage</b>, by G. Huet, INRIA: a morphological analyser, for forms the corpus lacks.</li>
<li><b>Monier-Williams</b>, <i>A Sanskrit–English Dictionary</i>, Oxford, 1899, from the Cologne Digital Sanskrit Dictionaries, Cologne University: digital edition © 2014 The Sanskrit Library and Thomas Malten, used under CC BY-NC-SA 3.0. The dictionary material on this site is shared under the same licence, for non-commercial use.</li>
<li><b>vidyut</b>, by the Ambuda project, used under the MIT licence: a program that derives Sanskrit word forms by the rules of Pāṇini's grammar, for the declension and conjugation tables.</li>
<li><b>Pargiter</b>, F. E., <i>The Mārkaṇḍeya Purāṇa, translated with notes</i>, Calcutta, 1904.</li>
<li><b>Dutt</b>, M. N., <i>A Prose English Translation of Markandeya Puranam</i>, Calcutta, 1896, pp. 333–379.</li>
<li><b>Wortham</b>, B. Hale, "Translation of Books 81–93 of the Mârkaṇḍeya Purâṇa", <i>Journal of the Royal Asiatic Society</i>, new series, 17, 1885, pp. 221–274.</li>
</ul>
<p>All of this material is stored on this site, so the page works without relying on any outside service.</p>

<h2>2. The text</h2>
<h3>2.1 Transcription and comparison</h3>
<p>Each edition was typed exactly as printed, misprints included. The seven were then lined up line by line, and wherever one or two disagreed with the rest, the printed page was checked again, so that a difference between them reflects the books themselves and not a typing slip. The Baroda edition was read twice, independently, and then checked against a machine reading of the same scan; no errors in the reading turned up.</p>
<h3>2.2 The wording</h3>
<p>The text agrees closely with the nineteenth-century printings of the Mārkaṇḍeya Purāṇa: ${n(S.pd && S.pd.cal_or_bom)} of its ${n(S.pd && S.pd.lines)} lines of verse have the same words as the Calcutta or Bombay edition, and ${n(S.pd && S.pd.both)} as both. Where the editions differ in wording, it follows Gita Press, the edition most widely used for recitation. One misprint there is corrected: <i>udagrākhyo</i> at 2.40, as the other six read. No line is added or left out, and the speaker lines are given plainly.</p>
<h3 id="doc-numbering">2.3 The numbering, and why it differs</h3>
<p>The verse numbers follow no single edition: 578 verses in all. A verse is usually two half-lines, or four quarter-lines in the longer metres. Where the editions group an odd number of lines differently, the grammar decides, so that a verse holds a complete sentence and never breaks one off in the middle. Gita Press, for example, prints 42 single-line verses, and about half of them split a sentence in two.</p>
<p>As a result the numbers here match Gita Press's in 428 verses and differ in 150, and Baroda's run one ahead from 4.32, 8.56 and 11.23. A reference such as 5.12 on this site means chapter 5, verse 12 in this numbering.</p>
<h3>2.4 Spacing</h3>
<p>The roman text can follow the Devanāgarī's spacing, or put a space between every word that the sandhi lets stand apart, as in <i>kathyate 'ṣṭamaḥ</i>. Either way the letters are the same; Sandhi: Split is what undoes the sandhi itself.</p>

<h2>3. The words</h2>
<p>Every word has been analysed by computer. The analysis has <b>not yet been checked by a scholar</b>.</p>
<h3>3.1 Undoing sandhi</h3>
<p>Written Sanskrit runs its words together as they are spoken: <i>tat</i> and <i>utpattim</i> are printed <i>tad utpattiṃ</i>, and <i>ca</i> and <i>api</i> become <i>cāpi</i>. These joins follow fixed rules, such as <i>a</i> + <i>a</i> giving <i>ā</i>.</p>
<p>The analysis applies the rules in reverse. It tries every way the printed letters could have come from separate words and keeps only splits whose pieces are real, attested words, preferring the most common reading and the one that fits its neighbours. It then rejoins the pieces by the same rules and accepts a split only if that gives back the printed letters exactly. A second, independent program split the bare letters on its own, and every line where the two disagreed was set aside for review. Sandhi: Split shows the result under each line, each word in the form it has before a pause (<i>punaḥ</i>, not <i>punar</i>).</p>
<h3>3.2 Identifying each word</h3>
<p>Rather than cutting off endings by rule, the program looks up the whole form in the Digital Corpus of Sanskrit, which lists forms already analysed in other texts with their dictionary form and grammar: <i>uvāca</i>, for instance, is the perfect of <i>vac</i>, third person singular. When a form can be read more than one way, the most common reading is taken unless a neighbouring word it agrees with points elsewhere, and the word's panel shows the alternatives.</p>
<p>Forms the corpus lacks went to the Sanskrit Heritage analyser, which generates word forms from the rules of Pāṇini's grammar. Compounds are split into parts that are themselves attested words. One adjustment was made afterwards: where the corpus uses a form far more often as an indeclinable, such as <i>api</i>, <i>iti</i> or <i>tatra</i>, the page shows the indeclinable.</p>
<h3>3.3 Meanings</h3>
<p>The meanings are Monier-Williams's own; none is written here. Once a word's dictionary form is found, it is matched to its Monier-Williams entry: the short meaning beside the word is the entry's first sense, the entry opens below it, and a long entry can be read in full. Where Monier-Williams has no entry, the gloss from the Digital Corpus of Sanskrit is shown. ${n(gs.p)} forms have no meaning yet, and the meanings have not yet been chosen for their sense in this text.</p>
<p>Where Monier-Williams cites a sense from the Devī Māhātmya (Devīm., ${n(S.senses_devim)} senses) or from the Mārkaṇḍeya Purāṇa (MārkP., ${n(S.senses_markp)}), the word's panel lists it. A citation of the Purāṇa may be to another of its chapters.</p>
<h3>3.4 Tables</h3>
<p>The word's panel shows its declension or conjugation, generated by vidyut from the dictionary form and the grammar found. A table is shown only where it gives the printed form in the cell that grammar names: for ${n(S.par_noun)} of the ${n(S.par_noun_all)} nouns, adjectives and pronouns outside compounds, ${n(S.par_part)} of the ${n(S.par_part_all)} participles, and ${n(S.par_verb)} of the ${n(S.par_verb_all)} finite verbs. The rest, chiefly forms of the epic language that Pāṇini's grammar does not generate and analyses that are in doubt, have no table for now.</p>
<h3>3.5 Checks</h3>
<p>Every line is tested again before it is shown: the separated words, rejoined by the rules of sandhi, must give back the printed letters. ${n(P.ok)} lines pass. The ${n(P.seam)} lines where a word runs across two quarter-lines of the longer metres are not yet tested, and the words there are shown in grey for now. Analyses that failed a check have been corrected and are marked in the word's panel.</p>
<table><tr><th>How each word was identified</th><th>words</th></tr>
${prow('lexicon', 'one analysis in the corpus')}${prow('lexicon (ambiguous)', 'the most common of several')}${prow('compound division', 'compound split automatically')}${prow('site rule (indeclinable)', 'indeclinable, by the adjustment above')}${prow('Heritage engine', 'Sanskrit Heritage')}${prow('Heritage engine (compound)', 'Sanskrit Heritage, compound')}${prow('corrected by the project', 'corrected after a failed check')}${prow('checked by hand', 'checked by hand')}${prow('unresolved', 'not identified, shown in grey')}${prow('seam (word across two half-lines; not analysed)', 'across two quarter-lines, shown in grey')}
</table>

<h2>4. The translations</h2>
<p>Three English translations, all in the public domain, can be shown after the verses each paragraph covers; the menu beside the Translation button chooses one. Each was made from a printed text of its day, so it occasionally differs from this text.</p>
<ul>
<li><b>Pargiter</b> (1904) translates in paragraphs of several verses. His footnote marks are kept, but not the notes themselves.</li>
<li><b>Dutt</b> (1896) gives roughly a paragraph to each verse, unnumbered. Each paragraph was placed by comparing it with Wortham's numbered verses.</li>
<li><b>Wortham</b> (1885) numbers his verses as the Calcutta edition does, so lines that edition lacks have no paragraph of his. He shortens 2.39–2.46, as his note there says.</li>
</ul>
<p>Dutt's and Wortham's notes follow their paragraphs, and their spellings are kept as printed.</p>

<h2>5. In progress</h2>
<p>Milestones currently in process, to be implemented at a future date:</p>
<ul>
<li>Analysing the words that run across two quarter-lines in the longer metres.</li>
<li>A word-by-word review of the analysis.</li>
<li>Meanings chosen for their sense in this text.</li>
</ul>`;
}
function showAbout() {
  $('.home').hidden = true; $('.bookview').hidden = true; $('.search').hidden = true;
  $('.credits').hidden = true;
  const a = $('.about'); a.hidden = false;
  if (!a.innerHTML) a.innerHTML = aboutHTML();
  document.title = 'Documentation – ' + TITLE_HOME;
  window.scrollTo(0, Math.max(0, ROOT.getBoundingClientRect().top + window.scrollY - 40));
  started = true;
}
async function downloadChanges(b) {}
