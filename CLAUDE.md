# Rules for work in devimahatmya

**Never commit or publish an edition's text.** That covers Gita Press, Hari Krishna Sharma, Satyananda, Kālī, Calcutta, Bombay and the Baroda critical edition: their texts belong to their publishers (Stephen, 25 Dec 2026). This repository may become public. The established text, the word analysis and Pargiter's 1904 translation (public domain) may be published.

**Translations:** only what is legally clear. Coburn, Satyananda and Kālī are modern and stay out.

**The page.** stephensiemens.com/devimahatmya is WordPress page 424; its files are `dm-…`.
- Release from the built-in browser with Stephen's WordPress session. Never type, ask for or store a password.
- New file names for every release; never delete Media without his explicit OK.
- Never touch the Rāmāyaṇa: page 73 and the files `rce-…`.
- Test before switching the page, and read the public page after.

**Builds.**
- `./build.sh` must reproduce every file already in `site/`.
- Corrections go into `export/corrections/`. Claude's carry `by` = Claude and are never presented as a scholar's check.
- The word analysis is unreviewed, and the page must keep saying so.

**The archive** is on Stephen's Mac (`_SANSKRIT DEVI MAHATMYA PT7`) and stays out of git. Its standing rules:
- The DM numbering and 08 ESTABLISHING TEXT are not reopened.
- The vol. II critical-edition capture is closed: report findings, don't edit.
- Never run `build_alignment_v3.py`.
- Nothing on the Mac is deleted: superseded files move to `_superseded_<date>/` or `_to_delete/`.

**The shared reader** (`stephensiemens/sanskrit-reader`) is pinned by commit in `reader.json`. Change it there, under its own rules, then move the pin.

**Git.** Commit and push only when Stephen asks for the work. Later changes go on a branch and are merged when he agrees.
