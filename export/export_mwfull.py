"""The Monier-Williams entries that the dictionary file shortens (over 900 letters, ending "…"), in full.

    python3 export/export_mwfull.py DICT_FILE VOCAB_SQLITE OUT_DIR V   →  OUT_DIR/dm-mwfull-vV.txt

DICT_FILE is the published dm-book1-dict-vN.txt; VOCAB_SQLITE is the Rāmāyaṇa project's vocab.sqlite, the same copy
of the Cologne Digital Sanskrit Dictionaries' Monier-Williams that export_dm.py reads (CC BY-NC-SA 3.0). Each full text
must begin with the shortened text of the dictionary file, letter for letter."""
import json, sqlite3, sys
dict_file, vocab, out, V = sys.argv[1:5]
t = open(dict_file, encoding='utf-8').read()
mw = json.loads(t[t.index('\n') + 1:])['mw']
db = sqlite3.connect(vocab)
full = {}
for e, m in mw.items():
    if not m[3].endswith('…'): continue
    txt = db.execute('select text_iast from mw_entry where entry_id = ?', (e,)).fetchone()[0]
    assert txt[:900] == m[3][:-1], f'entry {e}: the full text does not continue the dictionary file\'s'
    full[e] = txt
LIC = 'CC BY-SA 4.0' if int(V) < 2 else 'CC BY-NC-SA 3.0'      # v1 kept as published; the licence corrected from v2
HDR = ('Devi Mahatmya study data (stephensiemens.com/devimahatmya): Monier-Williams entries in full, from the Cologne '
       f'Digital Sanskrit Dictionaries ({LIC}). Plain text: one header line, then JSON.\n')
open(f'{out}/dm-mwfull-v{V}.txt', 'w', encoding='utf-8').write(HDR + json.dumps(full, ensure_ascii=False, separators=(',', ':')))
print(f'{len(full)} entries in full, {sum(map(len, full.values()))} letters')
