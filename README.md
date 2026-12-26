# Devī Māhātmya

The established text of the Devī Māhātmya (Mārkaṇḍeya Purāṇa, the thirteen chapters in praise of the Goddess), with an analysis of every word, as published at **[stephensiemens.com/devimahatmya](https://stephensiemens.com/devimahatmya/)**. The page runs on the shared reading program [stephensiemens/sanskrit-reader](https://github.com/stephensiemens/sanskrit-reader), pinned by commit in `reader.json`.

## Layout

| | |
|---|---|
| `site/` | The files published on the page, exactly as uploaded: the program `dm-app-vN.txt` and the data `dm-book1-vN.txt` (text, words, grammar, Pargiter's translation), `dm-book1-dict-vN.txt` (Monier-Williams entries), `dm-index-vN.txt`, `dm-alltext-vN.txt`. Each is one header line followed by base64 (the program) or JSON (the data). |
| `text/` | This text's part of the program: `head.js` (settings, chapters, home page, styles), `about.js` (the Documentation page), `text.json`, `release.json` (data-file versions), `stats.json`. |
| `export/export_dm.py` | Writes the data files from the project's archive. It reads the established text, Gita Press's Devanāgarī, the word analysis (`11 PADA ANALYSIS`), Monier-Williams and Pargiter's translation. It also lays out the long-metre seams, tests every line by the rules of sandhi, and applies the corrections. |
| `export/corrections/` | Corrections to the automatic word analysis, one sheet per source. A row with `by` = Claude is the project's correction, marked "Corrected by the project" on the page. Stephen's rows are marked "Checked by hand". |
| `review/` | `word_review.csv` (every word, for checking and correcting), `sandhi_proof_failures.tsv`, `site_rules_applied.tsv`. |
| `docs/` | The handoff and the guide to correcting the word analysis. |
| `tests/` | Browser tests against a local copy of the page. |
| `build.sh` | `./build.sh app N` builds the program; `./build.sh data V <PT7> <pada.csv> <vocab.sqlite>` builds the data. A built file that already exists in `site/` must come out identical. |

The project's archive is not in this repository: the editions' transcriptions, the collation, the word analysis and the dictionary database are kept on Stephen's Mac (`_SANSKRIT DEVI MAHATMYA PT7`). The editions' texts belong to their publishers and are not published here or on the page.

## Releasing

1. Build and test.
2. Copy the new files into `site/`, then commit and push.
3. In the built-in browser, on `https://stephensiemens.com/robots.txt`, paste `sanskrit-reader/release/release_helpers.js` and set:
   ```js
   var T = { repo: 'stephensiemens/devimahatmya', dir: 'site', prefix: 'dm', page: 424, slug: 'devimahatmya',
             title: 'Devī Māhātmya', base: '/wp-content/uploads/2026/12/' };
   ```
4. Run, in order:
   - `up(name, sha256, commit)` for each new file;
   - `pre(N, N-1, '#rce .home .edition')`;
   - `sw(N, N-1)`.
   Then read the public page.

`up` reads the file from GitHub's public raw address, so it needs this repository to be public. While it is private, release through the relay folder `devimahatmya/site/` of `stephensiemens/ramayana`, as v2–v5 were.

## Sources and licences

- **The text** was established from seven printed editions (listed on the page's Documentation). Where they differ in wording it keeps the readings of Gita Press's *Durgāsaptaśatī* (Gorakhpur, 21st ed.), with one misprint corrected. The verse numbering and its grouping are the project's own. The roman word division follows Devadatta Kālī's printed roman text, with 25 divisions added by hand. No edition's text, notes, apparatus or translation is reproduced.
- **Word analysis.** The analysed word forms come from the Digital Corpus of Sanskrit (O. Hellwig), used under CC BY 4.0. Forms the corpus lacks were analysed with the Sanskrit Heritage engine (G. Huet, INRIA).
- **Dictionary.** The Monier-Williams entries (`site/dm-book1-dict-*`, and the glosses in the other data files) are taken from the Cologne Digital Sanskrit Dictionaries (Cologne University, https://www.sanskrit-lexicon.uni-koeln.de), digitization of M. Monier-Williams, *A Sanskrit–English Dictionary*, Oxford, 1899. They are used under CC BY-SA 4.0, and that dictionary material is shared under the same licence.
- **Translation.** F. E. Pargiter, *The Mārkaṇḍeya Purāṇa*, Calcutta, 1904: public domain.
- **The project's own code and data** (numbering, word analysis and corrections, programs): no licence has been declared yet. All rights are reserved by Stephen Siemens until one is.

## State

Live since 25 December 2026: program v5, data v2. See `docs/HANDOFF.md`.
