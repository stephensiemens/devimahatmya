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
<p>The verse numbers follow no single edition. A verse is usually two lines; in the longer metres each of the two is printed over two lines. In this text the lines are grouped into verses by grammatical agreement, by sense and by metre: words that agree, and ideas that belong together, stay within one verse wherever that can be determined. There are 578 verses. A reference such as 5.12 on this site means chapter 5, verse 12 in this numbering.</p>
<h3>2.4 Spacing</h3>
<p>The roman transliteration can be arranged to follow the Devanāgarī's spacing, or to place a space between every word that the sandhi lets stand apart, as in <i>kathyate 'ṣṭamaḥ</i>. Either way the letters are the same; to split the sandhi itself, choose Sandhi: Split.</p>

<h2>3. The words</h2>
<p>A computer program first separated the words of each line, identified each one, and attached its grammar and meaning. The result was then corrected line by line. A corrected word is marked as such in the panel that opens when it is clicked.</p>
<h3>3.1 Splitting sandhi</h3>
<p>In written Sanskrit, neighbouring words are joined as they are in speech: <i>tat</i> and <i>utpattim</i> are printed <i>tad utpattiṃ</i>, and <i>ca</i> and <i>api</i> become <i>cāpi</i>. The joins follow fixed rules, such as <i>a</i> + <i>a</i> becoming <i>ā</i>.</p>
<p>To separate the words, the program applies these rules in reverse. For each line it works out the ways in which the printed letters can be divided into words, and keeps a division only if every piece is a word found in other Sanskrit texts. Where more than one division is possible, it prefers the more common words. Each division is then tested: its words, joined again by the same rules, must give back the printed letters exactly.</p>
<p>Sandhi: Split shows the separated words under each line, each in the form it has when it stands alone (<i>punaḥ</i>, not <i>punar</i>).</p>
<h3>3.2 Identifying each word</h3>
<p>Each separated word is then looked up in the Digital Corpus of Sanskrit. For every word form in the texts it covers, the corpus records the dictionary form and the grammar: <i>uvāca</i>, for instance, is the perfect of <i>vac</i>, third person singular. A form that can be analysed in more than one way is given its most common analysis, unless its agreement with a neighbouring word shows that another is right. The other possibilities are listed in the word's panel.</p>
<p>Forms not in the corpus were analysed by the Sanskrit Heritage analyser, which derives word forms from the rules of Pāṇini's grammar. Compounds are divided into their member words.</p>
<h3>3.3 Meanings</h3>
<p>The meanings come from Monier-Williams's dictionary. Beside each word is a short meaning: the first sense its entry gives for that part of speech. For ${n(S.senses_chosen)} words the first sense is not the one meant in this text, and the sense that is meant is shown instead: <i>muni</i>, for example, is first ‘impulse, eagerness’ and here ‘a saint, sage, seer’. The dictionary entry follows the short meaning; a long entry is shortened and can be opened in full. Where Monier-Williams has no suitable entry, the meaning given in the Digital Corpus of Sanskrit is shown.</p>
<p>Where Monier-Williams cites a sense from the Devī Māhātmya (Devīm.) or from the Mārkaṇḍeya Purāṇa (MārkP.), the word's panel lists that sense.</p>
<h3>3.4 Tables</h3>
<p>The word's panel also gives its declension or conjugation table, generated by the program vidyut from the dictionary form. Some forms of epic Sanskrit fall outside the rules of Pāṇini's grammar, which vidyut follows, and those words have no table.</p>

<h2>4. The translations</h2>
<p>Three English translations are available. The Translation button shows one of them, each paragraph beneath the verses it translates; the menu beside the button selects which.</p>
<ul>
<li><b>Pargiter</b> (1904) translates several verses to a paragraph. His footnote numbers remain in the text, in square brackets; the notes themselves are not included.</li>
<li><b>Dutt</b> (1896) gives roughly one paragraph to each verse.</li>
<li><b>Wortham</b> (1885) follows the verse numbering of the Calcutta edition, so lines that are not in that edition have no translation by him.</li>
</ul>
<p>Dutt's and Wortham's own notes are placed after the paragraphs they belong to.</p>`;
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
