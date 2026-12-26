// ---------- Documentation: how the text and its word analysis were made ----------
const STATS = /*STATS*/{};
function aboutHTML() {
  const S = STATS, n = x => fmt(x || 0), g = S.grey || {}, gs = S.gloss_src || {}, H = S.how || {}, P = S.proof || {};
  const hrow = (k, label) => `<tr><td>${label}</td><td>${n(H[k])}</td></tr>`;
  return `<a class="back" href="#">‹ Chapters</a>
<h1>Documentation</h1>
<p class="sub">How this text and its word analysis were made. Devī Māhātmya (Mārkaṇḍeya Purāṇa, the thirteen chapters in praise of the Goddess). State of ${S.date || ''}.</p>

<h2>In brief</h2>
<ol class="brief">
<li><b>Transcribe.</b> Seven printed editions were typed from their pages, letter for letter, misprints included.</li>
<li><b>Compare.</b> The seven were set side by side, half-verse by half-verse. Wherever one or two of them stood apart, the printed page was read again.</li>
<li><b>Establish.</b> One reading text was settled from the comparison, with the project's own verse numbering, in which the grammar of the Sanskrit decides how lines group into verses.</li>
<li><b>Separate the words.</b> The sandhi that joins Sanskrit words in writing was undone by its own rules. Every separation was proven by joining the words again and getting back the printed letters.</li>
<li><b>Identify each word.</b> Each separated form was looked up among word forms that scholars have already analysed, which gives its dictionary form and grammar.</li>
<li><b>Give its meaning.</b> The dictionary form leads to its entry in Monier-Williams's dictionary.</li>
<li><b>Check.</b> What the page shows is tested again by the rules of sandhi. What could not be confirmed is shown in <span class="uncx">grey</span>, and corrections are recorded.</li>
</ol>

<h2>1. Sources</h2>
<h3>1.1 The seven editions</h3>
<ul>
<li><b>Gita Press</b>: <i>Durgāsaptaśatī</i>, Gita Press, Gorakhpur, 21st edition.</li>
<li><b>Hari Krishna Sharma</b>: <i>Durgāsaptaśatī</i> with seven Sanskrit commentaries, ed. Hari Krishna Sharma and Vasudeva Sharma, Khemraj Shrikrishnadas, Bombay.</li>
<li><b>Satyananda</b>: <i>Chaṇḍī Pāṭh</i>, Swami Satyananda Saraswati.</li>
<li><b>Kālī</b>: Devadatta Kālī, <i>In Praise of the Goddess: The Devīmāhātmya and Its Meaning</i>, 2003.</li>
<li><b>Calcutta</b>: <i>The Mārkaṇḍeya Purāṇa</i>, ed. K. M. Banerjea, Bibliotheca Indica, Calcutta, 1862 (adhyāyas 81–93).</li>
<li><b>Bombay</b>: the Veṅkaṭeśvara Press text of the <i>Mārkaṇḍeyapurāṇa</i>, Bombay, 1889–90 (adhyāyas 78–90).</li>
<li><b>Baroda</b>: <i>Mārkaṇḍeyapurāṇam</i>, critically edited by M. L. Wadekar, Oriental Institute, M. S. University of Baroda, Vadodara, 2011, vol. II (adhyāyas 76–88).</li>
</ul>
<p>The editions' own texts are not reproduced here: they belong to their publishers. The transcriptions and the record of every reading are kept in the project's archive.</p>
<h3>1.2 For the words and the translation</h3>
<ul>
<li><b>DCS</b>: O. Hellwig, <i>The Digital Corpus of Sanskrit</i>, used under CC BY 4.0. It supplies ${n(306810)} analysed word forms from many texts. It has analysed only the first fifteen verses of the Devī Māhātmya itself.</li>
<li><b>Heritage</b>: G. Huet, <i>The Sanskrit Heritage Site</i> (INRIA), segmenter and morphological analyser, run offline.</li>
<li><b>Monier-Williams</b>: M. Monier-Williams, <i>A Sanskrit–English Dictionary</i>, Oxford, 1899, in the digitization of the Cologne Digital Sanskrit Dictionaries (Cologne University, sanskrit-lexicon.uni-koeln.de), used under CC BY-SA 4.0. The dictionary material on this site is shared under the same licence.</li>
<li><b>Pargiter</b>: F. E. Pargiter, <i>The Mārkaṇḍeya Purāṇa, translated with notes</i>, Calcutta, 1904. It is in the public domain.</li>
</ul>
<p>Everything shown is held on this site. The page asks no outside service for anything.</p>

<h2>2. The text</h2>
<h3>2.1 Transcription and comparison</h3>
<p>Each edition was transcribed diplomatically: every line as its page prints it, misprints recorded, not corrected. The seven transcriptions were aligned line by line. Where one or two editions differed from the rest, the place was read again on the printed page, so that a difference between the editions is a difference in the books and not in the typing.</p>
<p>Baroda was read twice from its pages by two readers, and every disagreement was settled on the image. The reading was checked against the edition's own index of verse quarters. In December 2026 a machine reading (OCR) of the same scan was compared with it: the two agree on 1,230 of 1,286 lines. 55 of the other 56 were looked at on the image (the last differs only in punctuation), and none showed an error in the first reading.</p>
<h3>2.2 The wording</h3>
<p>Nearly all of the text stands in the public-domain editions: of its ${n(S.pd && S.pd.lines)} lines of verse, ${n(S.pd && S.pd.cal_or_bom)} have the same words, spelling aside, as Calcutta (1862) or Bombay (1889–90), and ${n(S.pd && S.pd.both)} as both. Where the editions differ in wording, the text keeps the reading of Gita Press. It is the text most widely used for recitation, and in the project's checks it proved accurately printed: one misprint was found in ${n(1354)} lines. That misprint is corrected here (2.40 <i>udagrākhyo</i>, which the other six print, for <i>udgrākhyo</i>). No line is added or left out. The speaker lines (<i>ṛṣir uvāca</i> and the like) are given plainly, without the bīja syllables some printings set before them.</p>
<h3 id="doc-numbering">2.3 The numbering, and why it is our own</h3>
<p>The verse numbers are the project's own: 578 verses (chapters 1 to 13: 78, 68, 41, 36, 76, 20, 25, 61, 39, 28, 50, 38, 18). A verse is normally two half-verses, or four quarter-verses in the long metres.</p>
<p>The editions disagree where a stretch has an odd number of lines. Gita Press, for example, prints 42 verses of a single line, and about half of them cut a sentence in two. Here the grammar decides: a verse holds a whole sentence, list or speech, and does not break off a sentence that runs on into the next. 428 of the 578 verses are exactly Gita Press's; the other 150 are regrouped. Baroda's numbers were consulted but not followed: from 4.32, 8.55 and 11.23 they run one ahead of ours.</p>
<p>A reference such as 5.12 on this site therefore means this project's chapter 5, verse 12. In 428 verses it is also Gita Press's number; elsewhere it may not be. A concordance of our numbers with Gita Press's and Baroda's is kept in the project's archive.</p>
<h3>2.4 Spacing</h3>
<p>The Devanāgarī is spaced as Gita Press prints it. The roman letters can be read two ways: <b>as printed</b>, spaced like the Devanāgarī, or with the <b>words divided</b> wherever the sandhi lets them stand apart (<i>kathyate 'ṣṭamaḥ</i>, <i>tad utpattiṃ</i>), as Kālī prints the roman text, with 25 divisions added by hand where his edition leaves a join unmarked. Neither way undoes the sandhi itself; that is what "Split sandhi" does (3.1).</p>
<p>In the long metres a word sometimes runs across the boundary of two quarter-verses. Gita Press cuts it at the syllable (<i>doṣai</i> | <i>rna jñāyase</i>). The divided roman text writes the carried consonant at the end of the first line (<i>doṣair</i> | <i>na jñāyase</i>), and hyphenates a compound that is cut (<i>paripūrṇacandra-</i> | <i>bimbānukāri</i>). There are ${n(S.seams)} such places.</p>

<h2>3. The words</h2>
<p>Every word has been analysed by machine, by the steps below. The analysis has <b>not yet been checked by a scholar</b>.</p>
<h3>3.1 Separating the words (sandhi)</h3>
<p>Written Sanskrit joins its words as they are spoken: <i>tat</i> and <i>utpattim</i> are printed <i>tad utpattiṃ</i>; <i>ca</i> and <i>api</i> become <i>cāpi</i>; <i>kathyate</i> and <i>aṣṭamaḥ</i> become <i>kathyate 'ṣṭamaḥ</i>. The joins follow fixed rules: <i>a</i> + <i>a</i> gives <i>ā</i>; <i>-aḥ</i> before <i>a-</i> gives <i>-o '</i>; <i>-t</i> before <i>c-</i> gives <i>-cc-</i>; and so on.</p>
<p>The project's program holds these rules in the forward direction, from separate words to printed letters. At every join it tries each way the printed letters could have come from two words. It keeps only the cuts whose pieces are attested words, preferring the reading the corpus knows best and the one its neighbours in the verse agree with. Then it <b>joins the pieces again by the same rules</b>: a separation is accepted only if this gives back the printed letters exactly. A second program, which ignores the printed spaces and cuts the bare letters on its own, was run beside the first; every line where the two disagreed was listed and sorted by cause for review.</p>
<p>"Split sandhi" shows the result under each line: each word in its own form, the parts of a compound joined by hyphens.</p>
<h3>3.2 Identifying each word</h3>
<p>The program does not cut endings off by rule; a Sanskrit form often allows several cuts. It looks the whole form up in the DCS's list of forms that scholars have analysed in other texts, each with its dictionary form and grammar. <i>Uvāca</i> is listed as the root <i>vac</i>, perfect, third person singular; <i>jagatām</i> as <i>jagat</i>, genitive plural. Where a form has more than one analysis, the one the corpus uses most often is taken, unless a word it agrees with in the same verse (an adjective with its noun, a subject with its verb) decides otherwise. The panel then shows the other analyses.</p>
<p>Forms the corpus lacks went to the Heritage engine, which works from the grammar itself: it generates the inflected forms of its stems and roots by the rules of Pāṇini's grammar and finds the one printed. Compounds are divided into parts that are attested words.</p>
<p>One rule was added afterwards. Where the corpus has a form as an indeclinable (<i>api</i>, <i>iti</i>, <i>tatra</i>, <i>evam</i>) at least three times as often as the declined reading the program chose, the page shows the indeclinable (${n(S.rules)} words). <i>Tataḥ</i> and <i>yataḥ</i> are taken as adverbs.</p>
<h3>3.3 Meanings</h3>
<p>Each dictionary form leads to its entry in Monier-Williams, which the word's panel shows in full. The short meaning beside a word is the dictionary's first sense (${n(gs.f)} dictionary forms). Where Monier-Williams has no entry, it is the meaning in the DCS word list (${n(gs.d)}); ${n(gs.p)} forms have none yet. The meanings have not yet been chosen for their sense in this text.</p>
<h3>3.4 Checks, and how sure each word is</h3>
<p>Every line the page shows is tested again: the separated words, joined by the rules of sandhi, must give the printed letters. ${n(P.ok)} lines pass. The ${n(P.seam)} lines of the long-metre seams are not yet tested, and the ${n(S.seam_words)} words at the seams are grey until they are analysed as single words. Analyses that failed a check and were corrected by the project are marked so in the word's panel (${n(S.corrected)} words).</p>
<table><tr><th>How the analysis was found</th><th>words</th></tr>
${hrow('lexicon', 'a single analysis in the corpus')}${hrow('lexicon (ambiguous)', 'the commonest of several in the corpus')}${hrow('compound division', 'compound divided automatically')}${hrow('site rule (indeclinable)', 'indeclinable, by the rule in 3.2')}${hrow('Heritage engine', 'Heritage engine')}${hrow('Heritage engine (compound)', 'Heritage engine, compound')}${hrow('corrected by the project', 'corrected by the project')}${hrow('checked by hand', 'checked by hand')}${hrow('unresolved', 'not identified (grey)')}${hrow('seam (word across two half-lines; not analysed)', 'at a seam, not yet analysed (grey)')}
</table>
<p>Counted as separated words, a compound once. With the parts of compounds counted separately: ${n(S.words)} words, ${n(S.lemmas)} dictionary forms.</p>

<h2>4. The translation</h2>
<p>The translation is Pargiter's (1904), shown paragraph by paragraph after the verses it covers. It was made from the printed text of its day, so it may differ where the established text does. His footnote marks are kept; the footnotes are not shown.</p>

<h2>5. Responsibility</h2>
<p>Stephen Siemens directs the project and makes its editorial decisions. The transcriptions, comparisons, word analyses and this documentation were made by Claude, an AI model by Anthropic, working under his direction. They have not been checked by a scholar. Every decision is recorded with its basis in the project's archive, so that it can be verified against the printed editions.</p>

<h2>6. Open work</h2>
<ul>
<li>Analyse the words at the long-metre seams as single words, and test those lines.</li>
<li>Check the word analysis word by word. Each correction is recorded in a table and the analysis is rebuilt from it.</li>
<li>Choose each meaning for its sense in this text.</li>
</ul>

<h2>7. Revisions</h2>
<p>25 December 2026: first version. Later the same day:</p>
<ul>
<li>roman text as printed or with words divided;</li>
<li>the long-metre seams set as in the established text;</li>
<li>every line tested by the rules of sandhi;</li>
<li>${n(S.corrected)} analyses corrected;</li>
<li>a note on the verse numbering under each chapter heading, and the count of lines the public-domain editions print (2.2).</li>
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
