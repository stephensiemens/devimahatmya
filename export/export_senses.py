#!/usr/bin/env python3
"""The senses Monier-Williams cites from this text (Devīm.) or from the Mārkaṇḍeya Purāṇa (MārkP.), for each dictionary form.

usage: python3 export_senses.py BOOK DICT VOCAB_SQLITE OUT_DIR VERSION
Reads the book file (each dictionary form's Monier-Williams entries, lemma[4]) and the Monier-Williams records in the
Rāmāyaṇa project's vocab.sqlite (read-only). Writes OUT_DIR/dm-book1-senses-vN.txt: one English header line, then JSON
{"lemmas": {lemma index: [[Devīm. sense, …], [], 0, [MārkP. sense, …]]}} in the shared reader's format (the second and third
places are for the Petersburg dictionary, not used here). A sense citing both goes with Devīm.
"""
import sys, os, json, sqlite3, re

BOOK, DICT, VOCAB, OUT, V = sys.argv[1:6]
load = lambda f: json.loads(open(f, encoding='utf-8').read().split('\n', 1)[1])
B = load(BOOK)
db = sqlite3.connect(f'file:{VOCAB}?mode=ro', uri=True)
CITE = re.compile(r'\b(Devīm|MārkP)\.')
out, n_sense, by = {}, 0, {'Devīm': 0, 'MārkP': 0}
for li, L in enumerate(B['lemmas']):
    senses, devim, markp = [], [], []
    for e in L[4]:
        for t, src in db.execute('select text_iast, sources from mw_record where entry_id=? order by ord', (e,)):
            if not CITE.search(src or '') and not CITE.search(t or ''): continue
            if re.search(r'comment\w* on (Devīm|MārkP)', t or ''): continue   # a sense of another word, cited from a commentary's author
            t = re.sub(r'\s+', ' ', t).strip()
            if len(t) > 260: t = t[:259].rsplit(' ', 1)[0] + ' …'
            if t in senses: continue
            senses.append(t)
            cites = set(CITE.findall(t)) | set(CITE.findall(src or ''))
            (devim if 'Devīm' in cites else markp).append(t)
            by['Devīm' if 'Devīm' in cites else 'MārkP'] += 1
    if senses:
        out[str(li)] = [devim, [], 0, markp]
        n_sense += len(senses)
HDR = 'Devi Mahatmya study data (stephensiemens.com/devimahatmya): senses that Monier-Williams cites from the Devi Mahatmya or the Markandeya Purana. Plain text: one header line, then JSON.\n'
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, f'dm-book1-senses-v{V}.txt'), 'w', encoding='utf-8').write(HDR + json.dumps(dict(book=1, text='Devī Māhātmya', lemmas=out), ensure_ascii=False, separators=(',', ':')))
json.dump(dict(senses_lemmas=len(out), senses_n=n_sense, senses_devim=by['Devīm'], senses_markp=by['MārkP']), open(os.path.join(OUT, 'senses_stats.json'), 'w'))
print('dictionary forms with cited senses', len(out), 'senses', n_sense, by)
