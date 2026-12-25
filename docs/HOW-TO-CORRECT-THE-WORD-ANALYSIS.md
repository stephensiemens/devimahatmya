# How to correct the word analysis

25 December 2026 · for stephensiemens.com/devimahatmya (v2)

## What the page shows, and where it comes from

Click any word on the page and the side panel gives its dictionary form, part of speech, grammar (case, gender, number; or tense, mood, person, number) and meaning. All of it was worked out automatically. None of it has been checked by hand yet.

- **Word division.** `11 PADA ANALYSIS` (1 October 2026) undoes the sandhi of every line by rule. Each division was proven by redoing the sandhi forward: 1,283 of 1,283 lines come back letter for letter.
- **Grammar and dictionary form.** Each word was looked up in a list of 306,810 analysed forms from the Digital Corpus of Sanskrit (Oliver Hellwig, CC BY 4.0). Where a form has more than one possible analysis, the one used most often in the corpus was taken. Words not in the list went to the Sanskrit Heritage engine (Gérard Huet, INRIA). Compounds were divided from a list of attested words.
- **Meanings.** Monier-Williams (1899), first sense, from the Rāmāyaṇa project's `vocab.sqlite`: 1,770 of 2,164 dictionary forms. 155 more have the DCS's short gloss. 239 have no meaning yet.
- **Site rule.** In 384 places the automatic analysis took a declined word over a much commoner indeclinable (api read as *ap* "water", iti as *it*, tatra as a verb, tataḥ as a participle). The exporter corrects these and logs each one in `out/site_rules_applied.tsv`. The panel shows what the automatic analysis had.
- **GRETIL** has plain e-texts only, with no grammar. The DCS has analysed only DM 1.1–1.15 of this text itself, which is why our own pipeline does the rest.

How sure each word is (column `how found` in the sheet):

| how found | words |
|---|---|
| lexicon (a single analysis in the corpus) | 4,106 |
| lexicon (ambiguous: the commonest analysis was taken) | 1,305 |
| compound division | 897 |
| site rule (indeclinable) | 384 |
| Heritage engine | 129 |
| Heritage engine (compound) | 138 |
| unresolved (grey on the page) | 123 |

## How to correct it

1. Open `out/word_review.csv` in Numbers or Excel. It has one row per word as the page shows it (compounds as one row, with their members). That is 7,082 rows (data v2: some rows now show the project's corrections already filled in).
2. For a word that is right, put `x` in **ok**. The page will then say "Checked by hand".
3. For a word that is wrong, fill only the columns that change:
   - **form_fix**: the separated form shown under "Split sandhi", if that is wrong, e.g. `sammatāḥ` for `sammatā`.
   - **lemma_fix**: the dictionary form in IAST, e.g. `tatas`.
   - **upos_fix**: the part of speech, one of NOUN, PROPN, ADJ, PRON, VERB, ADV, PART, CONJ, SCONJ, INTJ, NUM.
   - **feats_fix**: the grammar, written like the `feats` column, e.g. `Case=Gen|Gender=Fem|Number=Sing` or `Tense=Past|Mood=Ind|Person=3|Number=Sing`.
   - **members_fix** and **member_lemmas_fix**: a compound's division, with `+` between parts, e.g. `sūrya+tanayaḥ` and `sūrya+tanaya`.
   - A single `-` empties a field.
   - **note** is optional, for your own record.
4. Save as CSV (UTF-8). Keep the uid, n and form columns as they are. A correction is applied only if the word at that uid and n is still the same form, so a sheet made from an older build cannot misplace anything. Rows that no longer match are listed when the export runs.
5. Give the saved sheet to Claude ("apply my word corrections").

Good places to start: the 123 grey words (`grey` = yes), then "Heritage engine", then "lexicon (ambiguous)", where the column **alternative** shows the other analyses.

## What Claude then does

```
CORR=corrections/claude_corrections_20261225.csv,word_review.csv python3 export_dm.py <PT7> <pada csv> <vocab.sqlite> out 3
```

Then: bump the data-file numbers in `release.json` to 3, build the next program version, test, push to the relay and release, as in the handoff. Every build also tests each line by the rules of sandhi and greys any word whose division cannot rebuild the printed letters.

The project's own corrections (10 so far, after the sandhi test) are in `corrections/claude_corrections_20261225.csv`, with `by` = Claude. The page marks them "Corrected by the project", and yours "Checked by hand". Corrections that should outlive the site also go into `11 PADA ANALYSIS/tools/RULINGS.tsv`.
