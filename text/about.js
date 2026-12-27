// ---------- Documentation: how the text and its word analysis were made ----------
const STATS = /*STATS*/{};
function aboutHTML() {
  const S = STATS, n = x => fmt(x || 0);
  return `<a class="back" href="#">‹ Chapters</a>
<h1>Documentation</h1>
<p class="sub">Outlined below is the process behind the Sanskrit text of the Devī Māhātmya, thirteen chapters from the Mārkaṇḍeya Purāṇa, and its word analysis. Last updated ${S.date || ''}.</p>

<p class="lead">The project on this webpage, stephensiemens.com/devimahatmya, contains the Sanskrit text of the Devī Māhātmya, built out of a comparison of seven printed editions, with the sandhi split and every word parsed and linked to its entry in Monier-Williams.</p>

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
<h3>1.2 Sources for the grammar, word meanings and translations</h3>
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
<p>Each edition was typed exactly as printed, misprints included. The seven were then compared line by line. Wherever one or two disagreed with the rest, their transcription was checked against the book, to confirm that the difference is in the book and not a typing mistake.</p>
<h3>2.2 The wording</h3>
<p>The text agrees closely with the nineteenth-century printings of the Mārkaṇḍeya Purāṇa: ${n(S.pd && S.pd.cal_or_bom)} of its ${n(S.pd && S.pd.lines)} lines of verse have the same words as the Calcutta or Bombay edition. Where the editions differ in wording, it follows Gita Press, the edition most widely used for recitation, line for line. The one exception is 2.40, where it reads <i>udagrākhyo</i> with the other six editions. Every line is also the wording of at least one other edition. The speaker lines are given plainly.</p>
<h3 id="doc-numbering">2.3 The numbering</h3>
<p>The verse numbers follow no single edition. A verse is usually two lines; in the longer metres each of the two is printed over two lines. In this text the lines are grouped into verses by grammatical agreement, by sense and by metre: words that agree, and ideas that belong together, stay within one verse wherever that can be determined. There are 578 verses; the numbers match Gita Press's in 428 and differ in 150. A reference such as 5.12 on this site means chapter 5, verse 12 in this numbering.</p>
<h3>2.4 Spacing</h3>
<p>The roman text can follow the Devanāgarī's spacing, or put a space between every word that the sandhi lets stand apart, as in <i>kathyate 'ṣṭamaḥ</i>. Either way the letters are the same; to split the sandhi itself, choose Sandhi: Split.</p>

<h2>3. The words</h2>
<p>Every word was analysed by computer, and the analysis was then corrected line by line. Corrected words are marked in the word's panel.</p>
<h3>3.1 Splitting sandhi</h3>
<p>Written Sanskrit runs its words together as they are spoken: <i>tat</i> and <i>utpattim</i> are printed <i>tad utpattiṃ</i>, and <i>ca</i> and <i>api</i> become <i>cāpi</i>. These joins follow fixed rules, such as <i>a</i> + <i>a</i> giving <i>ā</i>.</p>
<p>The analysis applies the rules in reverse. It tries every way the printed letters could have come from separate words and keeps only splits whose pieces are attested words, preferring the most common reading and the one that fits its neighbours. It then rejoins the pieces by the same rules and accepts a split only if that gives back the printed letters exactly. Sandhi: Split shows the result under each line, each word in the form it has before a pause (<i>punaḥ</i>, not <i>punar</i>).</p>
<h3>3.2 Identifying each word</h3>
<p>The program looks up the whole form in the Digital Corpus of Sanskrit, which lists forms already analysed in other texts with their dictionary form and grammar: <i>uvāca</i>, for instance, is the perfect of <i>vac</i>, third person singular. When a form can be read more than one way, the most common reading is taken unless a neighbouring word it agrees with points elsewhere, and the word's panel shows the alternatives.</p>
<p>Forms the corpus lacks went to the Sanskrit Heritage analyser, which generates word forms from the rules of Pāṇini's grammar. Compounds are split into parts that are themselves attested words.</p>
<h3>3.3 Meanings</h3>
<p>The meanings are Monier-Williams's. The short meaning beside a word is the first sense of its entry that fits its part of speech, or, for ${n(S.senses_chosen)} words whose first sense does not fit this text (<i>niśumbha</i> is first ‘killing’, <i>muni</i> ‘impulse’), the sense that does. The entry opens below it, and a long entry can be read in full. Where Monier-Williams has no entry, or none that fits, the gloss from the Digital Corpus of Sanskrit is shown.</p>
<p>Where Monier-Williams cites a sense from the Devī Māhātmya (Devīm.) or from the Mārkaṇḍeya Purāṇa (MārkP.), the word's panel lists it.</p>
<h3>3.4 Tables</h3>
<p>The word's panel shows its declension or conjugation, generated by vidyut from the dictionary form and the grammar found. Forms of the epic language that Pāṇini's grammar does not generate have no table.</p>

<h2>4. The translations</h2>
<p>Three English translations can be shown after the verses each paragraph covers; the menu beside the Translation button chooses one.</p>
<ul>
<li><b>Pargiter</b> (1904) translates in paragraphs of several verses. His footnote marks are kept, but not the notes themselves.</li>
<li><b>Dutt</b> (1896) gives roughly a paragraph to each verse.</li>
<li><b>Wortham</b> (1885) numbers his verses as the Calcutta edition does, so lines that edition lacks have no paragraph of his.</li>
</ul>
<p>Dutt's and Wortham's notes follow their paragraphs.</p>`;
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
