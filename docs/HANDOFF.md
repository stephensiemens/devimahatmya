# Devī Māhātmya web page — handoff (live: program v5, data v2)

25 December 2026, New York. On the Mac the same handoff is in `087 DEVI MAHATMYA WEB PAGE/v5 live 2026-12-25/`.

**Repositories (since 25 Dec, evening):**
- this repository holds the text, its exporter, corrections and published files;
- `stephensiemens/sanskrit-reader` holds the shared program (pinned tag in `reader.json`);
- the earlier relay folder `devimahatmya/` in `stephensiemens/ramayana` (branch `devimahatmya-v2`) is superseded.


**Update, 25 Dec 19:20: v9 live.** v8 (Media 445) renamed "Sources" to "References" and calls the seven editions "compared", not "sources"; its 1.2 is "Where the grammar, meanings and translation come from". v9 reworded the sentence on self-containment.

**Update, 25 Dec 19:17: v7 live** (Media 443, sha `1384e126…`, fallback v6). The text is now described plainly as "thirteen chapters of the Mārkaṇḍeya Purāṇa", at Stephen's request to keep the wording secular, not devotional. The Documentation now opens with one summary paragraph instead of the "In brief" list.

**Update, 25 Dec 19:12: v6 live.**
- Program `dm-app-v6.txt` is Media 441, sha `bc2f1c5e…`. Data are still v2. v5 is the fallback.
- Under every chapter heading the page now carries a note on the verse numbering, linked to Documentation 2.3 ("The numbering, and why it is our own").
- The home page and Documentation 2.2 now count the lines the public-domain editions print: 1,204 of 1,226 verse lines have the same words, spelling aside, as Calcutta 1862 or Bombay 1889–90, and 1,016 as both. The exporter computes these figures (`stats.pd`).
- Monier-Williams is now credited to the Cologne Digital Sanskrit Dictionaries (CC BY-SA 4.0).
- The reader is at 1.1.0 (commit 9200406), which adds `CONFIG.chapterNote` and `#about-<id>` links.
- This repository has been **public** since 25 Dec. v6 was the first release fetched from it; the helpers were loaded from `sanskrit-reader/release/release_helpers.js`.
- The 22 verse lines whose words neither public-domain edition prints are listed by `CAL_reading`/`BOM_reading` in 08's master. Adopting a public-domain reading there would reopen the established text, which is Stephen's decision.

## 1. What is live

**https://stephensiemens.com/devimahatmya/** (WordPress page **424**) shows the project's established text:

- 13 chapters, 578 verses, 1,283 lines.
- Devanāgarī, with an IAST view, the project's DM7 numbering, Gita Press letters and Kālī word division.
- Every word is clickable: dictionary form, grammar, and the Monier-Williams entry.
- Search, vocabulary lists for any passage, and a Documentation page.
- F. E. Pargiter's English translation (1904, public domain) under the verses (the Translation button). It was checked against wisdomlib's copy of Pargiter's Canto LXXXI: the wording is the same.

Stephen's rules for the page (25 Dec 2026):

- The editions' own texts are **not** published, because they belong to their publishers. That covers Gita Press, Hari Krishna Sharma, Satyananda, Kālī, Calcutta, Bombay and the Baroda CE. The page names them only as the sources of the established text.
- Translations: only what is legally clear. Today that is Pargiter only.
- The established text itself: publish.

| File (`/wp-content/uploads/2026/12/`) | Media id | sha256 |
|---|---|---|
| `dm-app-v5.txt`: the program, **live** | 439 | `001ced1bec232d7f7d1858524a504783d03553bf050a0b546c906f6692ae5125` |
| `dm-book1-v2.txt`: text, words, grammar, Pargiter | 435 | `46f51d8e6c1bbef9544b3aa57a3d5ec6758bd285f1481e5fd94774784c615ddb` |
| `dm-book1-dict-v2.txt`: Monier-Williams entries | 436 | `bd7965ffb0de58268a3e5d108d7fabbcc00a264d04163ae5f5f252569246ebe0` |
| `dm-index-v2.txt`: every dictionary form | 437 | `627bd750b283772879508a1718f2b27cddf7caf9292f331c0477b10cc8d5f2ca` |
| `dm-alltext-v2.txt`: the text, for search | 438 | `9380538dfeffff5216e27856816527e80f8ff2fbea37a6caa613f34f5196bc1e` |
| `dm-app-v4.txt`: fallback (front page reworded; reads data v1) | 433 | `8a32dbd0…` |
| `dm-app-v3.txt` 431, `dm-app-v2.txt` 429, data v1 425–428, `dm-app-v1.txt` 423 | | earlier, kept |

What changed during the evening of 25 Dec:
- **v3:** corrected header line.
- **v4:** front page "About this text" reworded at Stephen's request: the editions were cross-checked, and the numbering follows the grammar.
- **v5 + data v2:**
  - roman letters "As printed" or "Words divided";
  - the 18 long-metre seams set as in the established text (*doṣair / na*), with their 36 words grey;
  - every line tested by the sandhi rules;
  - 10 analyses corrected by Claude;
  - the Documentation page rewritten as an account of the process.

- **Page content**: the loader asks for v5, falls back to v4, and adds `?v=5`. It is the same as `page_content_devimahatmya_v3.html` with the numbers changed (`dm_release_helpers_v2.js`, `loader(5, 4, BASE)`).
- **Sources** are on GitHub at `stephensiemens/ramayana`, branch **`devimahatmya-v2`** (commits 0f6d330, 9fb5d82, 2fb36ca, 8909855). The branch has **not been merged into main**. Its `devimahatmya/site/` holds the uploaded files; `devimahatmya/src/v2/` holds everything in this folder except `out/`.
- **Checks at release:**
  - Before switching, the program was drawn in a hidden frame.
  - After switching, the public page was read: #about and 4.6 drawn, no page errors, no "undefined".
  - All five files return 200 without a sign-in.
  - Page 73 (the Rāmāyaṇa) and the `rce-` files were not touched. Nothing was deleted.

## 2. This repository

See `README.md` for the layout and `CLAUDE.md` for the rules.

## 3. The word analysis (what "parsing" is here)

It is all automatic and nothing has been checked by hand yet. For each word:

- the sandhi is undone by rule (11 PADA ANALYSIS, proven by redoing the sandhi forward);
- the form is looked up among 306,810 analysed forms from the Digital Corpus of Sanskrit (CC BY 4.0), taking the commonest analysis when there is more than one;
- words the DCS lacks go to the Sanskrit Heritage engine;
- compounds are divided from attested words;
- the meaning is Monier-Williams's first sense.

GRETIL gives no grammar. The DCS has this text analysed only for 1.1–1.15.

The words split up as follows:

| | words |
|---|---|
| Single analysis in the corpus | 4,106 |
| Commonest of several | 1,305 |
| Automatic compound division | 897 |
| Site rule (indeclinable) | 384 |
| Heritage engine | 267 |
| Unresolved, shown grey | 123 |

**Checks now built into the exporter:**
- **Sandhi proof.** `tools/sandhi.py` is the pada mission's module, unchanged. The separated words of every line, as "Split sandhi" shows them, must rebuild the printed letters.
  - Data v2 result: 1,247 of 1,247 lines pass.
  - The 36 lines of the 18 seams are not tested.
  - A failing line greys its word and is listed in `out/sandhi_proof_failures.tsv`.
  - The proof catches impossible divisions, not wrong-but-possible ones.
- **Seams.** The October pada build cut the 18 long-metre seams at Gita Press's raw pāda break, which produced junk tokens (*eta* | *nnītaṃ* read as the verb *e*). The roman lines now follow `08/make_established_text.py` SEAMS. The 36 seam tokens are grey (`src` = `seam`) until the pada build joins each seam.
- **Corrections.** `corrections/claude_corrections_20261225.csv` holds 10 rows, `by` = Claude, marked "Corrected by the project" in the panel. 9 lines had failed the proof with the compound divisions shown (e.g. *ap-rīti-ṣu*, *tat-manas-kau*, *sam-mānitā*, *namas-yate*); one more word in 13.9 had its case wrong.
  - Run with `CORR=corrections/claude_corrections_20261225.csv[,<Stephen's sheet>]`; a later sheet wins.
  - Columns: `form_fix` (the separated form shown), `lemma_fix`, `upos_fix`, `feats_fix`, `members_fix`, `member_lemmas_fix`, `ok`, `note`, `by`.
- **Still wrong and known:**
  - 2.30b *sa* + *aṭṭahāsam* shown as the pronoun *sa*: it is *sāṭṭahāsam*, "with loud laughter". Merging two rows needs the pada build.
  - 2.30b *nanādoccaiḥ* is unresolved (grey).
  - The other words on seam lines are untested.

**Correction path for Stephen:**
1. He marks or corrects rows in `out/word_review.csv`.
2. Claude reruns with both sheets, bumps the data-file numbers, builds the next program version and releases (section 4).

## 4. Releasing a new version

See `README.md`, section "Releasing".

## 5. Open

- **Merge** branch `devimahatmya-v2` into main on the relay (Stephen's call).
- **Menu and links:** the page is not in the site menu, and the Rāmāyaṇa page does not link to it.
- **Witness scans:** Stephen first wanted the page to hold each witness. That stopped with the publish rule above. Calcutta 1862 and Bombay 1889–90 are out of copyright and could be shown later, if he wants them. Every other witness is a modern publication.
- **Translation detection:** of the translations held, only Pargiter is clear to publish. Coburn, Satyananda and Kālī are modern. Kanhaiyālāl's Hindi exists only as garbled OCR. The project's own draft covers 1.1–1.10 only.
- **Pada build:** rerun `11 PADA ANALYSIS` with each long-metre seam joined into one unit (as `08` SEAMS does), so the 36 seam words get real analyses.
- **RULINGS:** move the exporter's site rule (and later hand corrections) into `11 PADA ANALYSIS/tools/RULINGS.tsv` and rerun the pada build, so the rule lives in one place.
- **Meanings:** 239 dictionary forms have no Monier-Williams or DCS gloss.
