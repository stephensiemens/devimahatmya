# Rules for work in devimahatmya

**Never commit or publish an edition's text.** That covers Gita Press, Hari Krishna Sharma, Satyananda, Kālī, Calcutta, Bombay and the Baroda critical edition: their texts belong to their publishers. This repository may become public. The established text, the word analysis and Pargiter's 1904 translation (public domain) may be published.

**Translations:** only what is legally clear. Coburn, Satyananda and Kālī are modern and stay out.

**Public wording.** The page and this repository name no person and say nothing about how the work was produced beyond what the Documentation describes. The word analysis is described as automatic and unreviewed until it is reviewed.

**The page.** stephensiemens.com/devimahatmya is WordPress page 424; its files are `dm-…`.
- Release from a browser with the owner's WordPress session. Never type, ask for or store a password.
- New file names for every release; never delete Media without the owner's explicit OK.
- Never touch the Rāmāyaṇa: page 73 and the files `rce-…`.
- Test before switching the page, and read the public page after.

**Builds.**
- `./build.sh` must reproduce every file already in `site/`.
- Corrections go into `export/corrections/`. The project's own carry `by` = project and are never presented as a scholar's check.
- The word analysis is unreviewed, and the page must keep saying so.

**The archive** is kept privately (`_SANSKRIT DEVI MAHATMYA PT7`) and stays out of git, as do internal notes and the revision list. Its standing rules:
- The DM numbering and 08 ESTABLISHING TEXT are not reopened.
- The vol. II critical-edition capture is closed: report findings, don't edit.
- Never run `build_alignment_v3.py`.
- Nothing on the Mac is deleted: superseded files move to `_superseded_<date>/` or `_to_delete/`.

**The shared reader** (`stephensiemens/sanskrit-reader`) is pinned by commit in `reader.json`. Change it there, under its own rules, then move the pin.

**Git.** Commit and push only when the owner asks for the work. Changes go on a branch and are merged when the owner agrees.
