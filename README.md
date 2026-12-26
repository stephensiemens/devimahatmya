# Devī Māhātmya

The established text of the Devī Māhātmya (thirteen chapters of the Mārkaṇḍeya Purāṇa), with an analysis of every word, as published at **[stephensiemens.com/devimahatmya](https://stephensiemens.com/devimahatmya/)**. The page runs on the shared reading program [stephensiemens/sanskrit-reader](https://github.com/stephensiemens/sanskrit-reader), pinned by commit in `reader.json`.

## Layout

| | |
|---|---|
| `site/` | The files published on the page, exactly as uploaded: the program `dm-app-vN.txt` and the data `dm-book1-vN.txt` (text, words, grammar, Pargiter's translation), `dm-book1-dict-vN.txt` (Monier-Williams entries and, from v3, the declension and conjugation tables; v4 adds participles; v6 has the corrected analysis of 26 Dec 2026), `dm-book1-senses-vN.txt` (the senses Monier-Williams cites from the Devī Māhātmya or the Mārkaṇḍeya Purāṇa), `dm-index-vN.txt`, `dm-alltext-vN.txt`, `dm-mwfull-vN.txt` (the Monier-Williams entries the dictionary file shortens, in full), `dm-tr-vN.txt` (Dutt's and Wortham's translations). Each is one header line followed by base64 (the program) or JSON (the data). |
| `text/` | This text's part of the program: `head.js` (settings, chapters, home page, styles), `about.js` (the Documentation page), `text.json`, `release.json` (data-file versions), `stats.json`. |
| `export/export_dm.py` | Writes the data files from the project's archive. It reads the established text, Gita Press's Devanāgarī, the word analysis (`11 PADA ANALYSIS`), Monier-Williams and Pargiter's translation. It also lays out the long-metre seams, tests every line by the rules of sandhi (the two quarter-lines of a seam together), applies the corrections, and takes the sense of a word in this text from `export/senses_chosen.csv`. Data v2 was made by the exporter frozen in `export/v2/`. |
| `export/export_tr.py` | Writes `dm-tr-vN.txt` from `translations/`, placing each paragraph against the lines it translates (by the Calcutta verse numbers, read from the project's archive). |
| `export/export_par.py`, `export/export_senses.py` | Add the declension and conjugation tables to a released book and dictionary file (generated with vidyut 0.4.0, `pip install vidyut==0.4.0` and `vidyut.download_data`), and write the cited senses from Monier-Williams. `./build.sh data` rewrites `text/stats.json`; run `par` and `senses` after it. |
| `translations/` | Two public-domain translations, transcribed page by page: M. N. Dutt (1896, `dutt1896/`, pp. 333–379) and B. Hale Wortham (1885, `wortham1885/`, pp. 221–274). `dutt1896_verses.csv` gives the Calcutta verses each of Dutt's unnumbered paragraphs translates. |
| `export/senses_chosen.csv` | For words whose first Monier-Williams sense does not fit this text, the sense that does (`gloss` must be text of the entry, or of the Digital Corpus of Sanskrit's word list when `src` = dcs). |
| `export/corrections/` | Corrections to the automatic word analysis, one sheet per source; the sheet of 26 Dec 2026 comes from reading every line through, and applies from data v5. Rows with `by` = project are marked "Corrected by the project" on the page; a reader's checked rows are marked "Checked by hand". |
| `review/` | `word_review.csv` (every word, for checking and correcting), `sandhi_proof_failures.tsv`, `site_rules_applied.tsv`. |
| `tests/` | Browser tests against a local copy of the page. |
| `build.sh` | `./build.sh app N` builds the program; `./build.sh data V <PT7> <pada.csv> <vocab.sqlite>` builds the data; `./build.sh mwfull V <vocab.sqlite>` and `./build.sh tr V <PT7>` build the full dictionary entries and the translations; `./build.sh par 5 6 <vidyut-data>` and `./build.sh senses 6 2 <vocab.sqlite>` build the tables and the cited senses (v4 was `par 2 4`, senses v1 `senses 4 1`; data v5 is an intermediate build, not published, made by `./build.sh data 5`). A built file that already exists in `site/` must come out identical. |

The project's archive is not in this repository: the editions' transcriptions, the collation, the word analysis and the dictionary database are kept privately. The editions' texts belong to their publishers and are not published here or on the page.

## Releasing

1. Build and test.
2. Copy the new files into `site/`, then commit and push.
3. In a browser signed in to stephensiemens.com, on `https://stephensiemens.com/robots.txt`, paste `sanskrit-reader/release/release_helpers.js` and set:
   ```js
   var T = { repo: 'stephensiemens/devimahatmya', dir: 'site', prefix: 'dm', page: 424, slug: 'devimahatmya',
             title: 'Devī Māhātmya', base: '/wp-content/uploads/2026/12/' };
   ```
4. Run, in order:
   - `up(name, sha256, commit)` for each new file;
   - `pre(N, N-1, '#rce .home .edition')`;
   - `sw(N, N-1)`.
   Then read the public page.

`up` reads the file from GitHub's public raw address (this repository is public since 25 December 2026; v2–v5 were released through the relay folder `devimahatmya/site/` of `stephensiemens/ramayana`).

## References and licences

- **The text** was established by comparing seven printed editions (listed on the page's Documentation). Where they differ in wording it keeps the readings of Gita Press's *Durgāsaptaśatī* (Gorakhpur, 21st ed.), with one misprint corrected. The verse numbering and its grouping are the project's own. The roman word division follows Devadatta Kālī's printed roman text, with 25 divisions added by hand. No edition's text, notes, apparatus or translation is reproduced.
- **Word analysis.** The analysed word forms come from the Digital Corpus of Sanskrit (O. Hellwig), used under CC BY 4.0. Forms the corpus lacks were analysed with the Sanskrit Heritage engine (G. Huet, INRIA). The declension and conjugation tables are generated with vidyut (the Ambuda project, MIT licence).
- **Dictionary.** The Monier-Williams entries (`site/dm-book1-dict-*`, `site/dm-mwfull-*`, `site/dm-book1-senses-*`, and the glosses in the other data files) are taken from the Cologne Digital Sanskrit Dictionaries (Cologne University, https://www.sanskrit-lexicon.uni-koeln.de), digital edition of M. Monier-Williams, *A Sanskrit–English Dictionary*, Oxford, 1899, © 2014 The Sanskrit Library and Thomas Malten. Its header file (`mwheader.xml`) licenses it under Creative Commons Attribution-NonCommercial-ShareAlike 3.0 (https://creativecommons.org/licenses/by-nc-sa/3.0/); that dictionary material is shared here under the same licence, for non-commercial use only.
- **Translations**, all public domain: F. E. Pargiter, *The Mārkaṇḍeya Purāṇa*, Calcutta, 1904; M. N. Dutt, *A Prose English Translation of Markandeya Puranam*, Calcutta, 1896; B. Hale Wortham, "Translation of Books 81–93 of the Mârkaṇḍeya Purâṇa", *Journal of the Royal Asiatic Society*, n.s. 17 (1885), 221–274.
- **The project's own code and data** (numbering, word analysis and corrections, programs): no licence has been declared yet. All rights are reserved until one is.

