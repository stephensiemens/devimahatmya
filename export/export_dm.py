#!/usr/bin/env python3
"""Export the Devī Māhātmya project's data to the web page's data files (stephensiemens.com/devimahatmya).

Read-only consumer of PT7: 08 ESTABLISHING TEXT (the master CSV, FOOTNOTES), 04 ALIGNMENT (the seven editions' lines,
Pargiter's translation), 03 WITNESSES/witness_GP.csv (Gita Press's Devanagari), 11 PADA ANALYSIS (pada_<date>.csv: the
word analysis), and Monier-Williams from the Rāmāyaṇa project's vocab.sqlite (copied, not changed).

usage: [CORR=sheet1,sheet2] [READER_DIR=…] python3 export_dm.py PT7_ROOT PADA_CSV VOCAB_SQLITE OUT_DIR VERSION
Writes, in the Rāmāyaṇa page's formats (one English header line, then JSON):
  dm-book1-vN.txt       lines, words (with grammar), dictionary forms, notes per line, Pargiter's translation
  dm-book1-dict-vN.txt  the Monier-Williams entries the words use
  dm-book1-eds-vN.txt   (only with EDS=1, never published) every line of the seven editions, the Mitra OCR check
  dm-index-vN.txt       every dictionary form, its count and first place
  dm-alltext-vN.txt     the text in IAST, for searching
Also read: the corrections sheets named in CORR (export/corrections/), and export/senses_chosen.csv (the sense of a word
in this text, where its first Monier-Williams sense does not fit). This exporter makes data v5 on; v2 is export/v2/.
"""
import sys, os, re, json, csv, sqlite3, difflib, unicodedata, collections
import pandas as pd
from indic_transliteration import sanscript

PT7, PADA, VOCAB, OUT, V = sys.argv[1:6]
sys.path.insert(0, os.path.join(PT7, '08 ESTABLISHING TEXT'))
from dm_text import divided, iast as house_iast, SHORT

os.makedirs(OUT, exist_ok=True)
nfc = lambda s: unicodedata.normalize('NFC', str(s))
HDR = 'Devi Mahatmya study data (stephensiemens.com/devimahatmya). Plain text: one header line, then JSON.\n'
SIG = ['GP', 'HKS', 'SN', 'IP', 'CAL', 'BOM', 'CE']
NAMES = {
    'GP': ['Gita Press', 'Durgāsaptaśatī, Gita Press, Gorakhpur, 21st edition'],
    'HKS': ['Hari Krishna Sharma', 'Durgāsaptaśatī with seven commentaries, ed. Hari Krishna Sharma and Vasudeva Sharma (Khemraj Shrikrishnadas, Bombay)'],
    'SN': ['Satyananda', 'Chaṇḍī Pāṭh, Swami Satyananda Saraswati'],
    'IP': ['Kālī', 'In Praise of the Goddess, Devadatta Kālī (2003)'],
    'CAL': ['Calcutta', 'Mārkaṇḍeya Purāṇa, Bibliotheca Indica, Calcutta 1862 (ed. K. M. Banerjea), adhyāyas 81–93'],
    'BOM': ['Bombay', 'Mārkaṇḍeya Purāṇa, Veṅkaṭeśvara Press, Bombay, adhyāyas 78–90'],
    'CE': ['Baroda', 'Mārkaṇḍeyapurāṇam, critical edition, ed. M. L. Wadekar, Oriental Institute, Vadodara 2011, vol. II, adhyāyas 76–88'],
}

M = pd.read_csv(os.path.join(PT7, '08 ESTABLISHING TEXT', 'DeviMahatmya_MASTER_20261225.csv'), dtype=str).fillna('')
A = pd.read_csv(os.path.join(PT7, '04 ALIGNMENT', 'devimahatmya_alignment.csv'), dtype=str).fillna('').set_index('uid', drop=False)
G = pd.read_csv(os.path.join(PT7, '03 WITNESSES', 'witness_GP.csv'), dtype=str).fillna('').drop_duplicates('uid').set_index('uid')
P = pd.read_csv(PADA, dtype=str).fillna('')
db = sqlite3.connect(VOCAB)

DEVD = '०१२३४५६७८९'
devnum = lambda n: ''.join(DEVD[int(c)] for c in str(n))
BIJA = {'ॐ', 'ऐं', 'ह्रीं', 'क्लीं'}
EMEND = {'2530': ('udgrākhyo', 'udagrākhyo')}    # 08/make_established_text.py EMENDATIONS (2.40)


def gp_dev(u, speaker):
    t = re.sub(r'[\s।॥|०-९]+$', '', re.sub(r'॥\s*[०-९]+\s*॥.*$', '', G.at[u, 'devanagari'] if u in G.index else '')).strip()
    if speaker:
        ws = t.split()
        while ws and ws[0] in BIJA: ws.pop(0)
        t = ' '.join(ws)
    if u in EMEND:
        a, b = (sanscript.transliterate(x, sanscript.IAST, sanscript.DEVANAGARI) for x in EMEND[u])
        t = t.replace(a, b, 1)
    return t


# ---------------------------------------------------------------- Devanagari → bare IAST letters, with positions
CONS = dict(zip('कखगघङचछजझञटठडढणतथदधनपफबभमयरलवशषसहळ', ['k', 'kh', 'g', 'gh', 'ṅ', 'c', 'ch', 'j', 'jh', 'ñ', 'ṭ', 'ṭh', 'ḍ', 'ḍh', 'ṇ', 't', 'th', 'd', 'dh', 'n', 'p', 'ph', 'b', 'bh', 'm', 'y', 'r', 'l', 'v', 'ś', 'ṣ', 's', 'h', 'ḻ']))
VOW = dict(zip('अआइईउऊऋॠऌएऐओऔ', ['a', 'ā', 'i', 'ī', 'u', 'ū', 'ṛ', 'ṝ', 'ḷ', 'e', 'ai', 'o', 'au']))
MAT = dict(zip('ािीुूृॄॢेैोौ', ['ā', 'i', 'ī', 'u', 'ū', 'ṛ', 'ṝ', 'ḷ', 'e', 'ai', 'o', 'au']))


def dev_letters(t):
    """[(letter, index in t)] for the letters of a Devanagari string (bare: no spaces, avagraha, candrabindu, punctuation)"""
    out = []
    i = 0
    while i < len(t):
        ch = t[i]
        if ch in CONS:
            for c in CONS[ch]: out.append((c, i))
            nx = t[i + 1] if i + 1 < len(t) else ''
            if nx == '\u093c': i += 1; nx = t[i + 1] if i + 1 < len(t) else ''
            if nx == '्': i += 2; continue
            if nx in MAT:
                for c in MAT[nx]: out.append((c, i + 1))
                i += 2; continue
            out.append(('a', i)); i += 1; continue
        if ch in VOW:
            for c in VOW[ch]: out.append((c, i))
        elif ch == 'ं': out.append(('ṃ', i))
        elif ch == 'ः': out.append(('ḥ', i))
        i += 1
    return out


def bare_iast_pos(s):
    """[(letter, index in s)] for an IAST string: spaces, apostrophes, hyphens, candrabindu dropped; ṁ read as ṃ"""
    s = nfc(s)
    out = []
    for i, ch in enumerate(s):
        if ch in " '’-|.।॥" or ch == '\u0310' or ch == '~': continue
        out.append(('ṃ' if ch == 'ṁ' else ch, i))
    return out


def is_mark(c): return c in MAT or c in 'ंःँ्\u093c'


def akshara_start(t, k):
    while k > 0 and is_mark(t[k]): k -= 1
    return k


def akshara_end(t, k):
    """index after the akshara that contains t[k-1] (marks and a following virama-joined nothing)"""
    while k < len(t) and is_mark(t[k]): k += 1
    return k


# ---------------------------------------------------------------- Monier-Williams
MWC = {}


def mw_entries(slp):
    if not slp: return []
    if slp in MWC: return MWC[slp]
    ids = [r[0] for r in db.execute('select k.entry_id from mw_key k join mw_entry e on e.entry_id = k.entry_id where k.key = ? order by e.ord', (slp,))]
    if not ids:
        ids = [r[0] for r in db.execute('select entry_id from mw_entry where k1_slp1 = ? order by ord', (slp,))]
    MWC[slp] = ids[:6]
    return MWC[slp]


def to_slp(iast_s):
    return sanscript.transliterate(nfc(iast_s).replace('ṁ', 'ṃ'), sanscript.IAST, sanscript.SLP1)


MWDATA = {}


def mw_record(e):
    if e not in MWDATA:
        r = db.execute('select k1_iast, h, pos_gender, gloss_short, text_iast, pc from mw_entry where entry_id = ?', (e,)).fetchone()
        if r:
            txt = r[4] or ''
            MWDATA[e] = [r[0] + (r[1] or ''), r[2] or '', r[3] or '', txt[:900] + ('…' if len(txt) > 900 else ''), r[5] or '']
    return MWDATA.get(e)


def dcs_gloss(m):
    m = re.sub(r'^[^:]{0,24}:\s*', '', m or '')
    parts = [p.strip() for p in m.split(';') if p.strip() and not re.search(r'[äöüß]|verk|gedeih', p)]
    return '; '.join(parts[:3])


# ---------------------------------------------------------------- the lines
feat = lambda f: dict(kv.split('=', 1) for kv in f.split('|') if '=' in kv)
UPOS_OF = collections.Counter()
for _, r in P.iterrows():
    if r['class'] != 'compound' and r['lemma']: UPOS_OF[(r['lemma'], r['upos'])] += 1
best_upos = {}
for (lem, up), n in UPOS_OF.most_common():
    best_upos.setdefault(lem, up)
DCSM = {}
for _, r in P.iterrows():
    if r['class'] != 'compound' and r['lemma'] and r['meaning_dcs'] and r['lemma'] not in DCSM: DCSM[r['lemma']] = r['meaning_dcs']
MWK = {}
for _, r in P.iterrows():
    if r['class'] != 'compound' and r['lemma'] and r['mw_key'] and r['lemma'] not in MWK: MWK[r['lemma']] = r['mw_key']

est = M[M['class'].isin(['verse', 'speaker'])].copy()
est['uid_i'] = est.uid.astype(int)
est = est.sort_values('uid_i')
lines, li_of = [], {}
verse_rows = collections.defaultdict(list)
for _, r in est.iterrows():
    verse_rows[r['dm7']].append(r)
for _, r in est.iterrows():
    ch, vn = (int(x) for x in r['dm7'].split('.'))
    sp = r['class'] == 'speaker'
    d = gp_dev(r['uid'], sp)
    if not sp:
        vr = [x for x in verse_rows[r['dm7']] if x['class'] == 'verse']
        k = [x['uid'] for x in vr].index(r['uid'])
        longm = r['metre'] not in ('anuṣṭubh', '') and len(vr) == 4
        if k == len(vr) - 1: d += f' ॥ {devnum(vn)} ॥'
        elif not longm or k == 1: d += ' ।'
    letter = 'uvāca' if sp else r['line']
    ref = f"{ch}.{vn}" + ('' if sp else r['line'])
    li_of[r['uid']] = len(lines)
    lines.append([ref, ch, vn, letter, d, r['text'], 0, r['uid']])

# ---------------------------------------------------------------- long-metre seams (25 Dec 2026)
# Where a word runs across the boundary of two pādas, the established text (08/make_established_text.py, SEAMS; the project's
# ruling of 19 Sep 2026) writes a consonant carried over by sandhi at the end of the first line (doṣair / na jñāyase) and
# hyphenates a compound or word that is cut (paripūrṇacandra- / bimbānukāri). The master's text column keeps Gita Press's
# raw cut (doṣai / rna); the roman lines here follow the established text. Gita Press's Devanāgarī is unchanged.
_src = open(os.path.join(PT7, '08 ESTABLISHING TEXT', 'make_established_text.py'), encoding='utf-8').read()
_i = _src.index('SEAMS = {'); SEAMS = eval(_src[_i + 8:_src.index('}', _i) + 1])
SEAM_A, SEAM_B, SEAM_FRAG = {}, {}, {}      # uid of pāda A / B → the other; uid → carried fragment
_uids = [l[7] for l in lines]
for ub, (la, fb, new_) in SEAMS.items():
    if ub not in li_of: continue
    ib = li_of[ub]; ia = ib - 1; ua = lines[ia][7]
    ta, tb = lines[ia][5], lines[ib][5]
    assert ta.endswith(la) and tb.startswith(fb), (ub, ta, tb)
    joined = ta[:-len(la)] + new_ + tb[len(fb):]
    LA = len(ta.replace(' ', '')); k = 0; pos_ = None
    for i_, c_ in enumerate(joined):
        if not c_.isspace(): k += 1
        if k == LA: pos_ = i_ + 1; break
    a_line, b_line = joined[:pos_], joined[pos_:]
    frag = b_line.split(' ')[0]
    if b_line.startswith(' '): na_, nb_ = a_line, b_line.strip(); frag = ''
    elif not re.search(r'[aāiīuūṛṝḷḹeo]', frag): na_, nb_ = a_line + frag, b_line[len(frag):].strip()
    else: na_, nb_ = a_line + '-', b_line; frag = ''
    lines[ia][5], lines[ib][5] = na_, nb_
    SEAM_A[ua], SEAM_B[ub], SEAM_FRAG[ub] = ub, ua, frag

# ---------------------------------------------------------------- the words
lemmas, lem_idx, freq = [], {}, collections.Counter()
words, wiast = [], []
problems = []
cpd_n = 0


def lemma_id(lem, upos, gloss_dcs='', slp=''):
    key = (lem, upos)
    if key not in lem_idx:
        k_ = slp or MWK.get(lem, '') or to_slp(lem)
        es = mw_entries(k_)
        if not es and k_:
            # Monier-Williams writes a final t as d (kvacid, kiṃcid) and a nasal before a consonant as anusvāra (26 Dec 2026)
            # and a causative stem (upaśobhay, vimohay) has its root under the simple verb (upaśubh, vimuh)
            cau = re.sub(r'ay$', '', k_) if k_.endswith('ay') and len(k_) > 4 else ''
            cau2 = re.sub(r'o(?=[^aAiIuUfFeEoO]+$)', 'u', re.sub(r'e(?=[^aAiIuUfFeEoO]+$)', 'i', re.sub(r'Ar(?=[^aAiIuUfFeEoO]*$)', 'f', cau))) if cau else ''
            for k2 in dict.fromkeys([k_[:-1] + 'd' if k_.endswith('t') else '', re.sub(r'[YNRn](?=[kKgGcCjJwWqQtTdDpPbB])', 'M', k_), cau, cau2,
                                     re.sub(r'A(?=[^aAiIuUfFeEoO]+$)', 'a', cau) if cau else '']):
                if k2 and k2 != k_ and mw_entries(k2): es = mw_entries(k2); break
        gl, src = '', 'p'
        if es:
            # Of the entries under the headword, the first whose part of speech fits the word goes first, and its first sense is
            # the short meaning (26 Dec 2026): ca the conjunction, not the letter ca; tu the particle, not the verb tu; a verb's
            # root entry, not a noun of the same spelling. An entry that is only a cross-reference ("&c. See saṃ-√ sṛ") is passed over.
            best, bs = None, -999
            for i_, e_ in enumerate(es):
                rec = mw_record(e_)
                if not rec or not rec[2]: continue
                pg, g_ = rec[1], rec[2]
                sc = -i_
                if not pg and re.search(r'letter of the alphabet|the dental nasal|sibilants|guttural letter', g_): sc -= 50
                nominal = bool(re.search(r'\b(m|f|n|mfn)\.|mf\(', pg))
                if upos in ('ADV', 'PART', 'CONJ', 'SCONJ', 'ADP', 'INTJ'):
                    sc += 10 if 'ind' in pg else 0
                elif upos == 'VERB':
                    sc += 10 if g_.startswith('to ') else (-5 if 'ind' in pg else 0)
                elif upos == 'PRON' and 'pron' in rec[3][:120]:
                    sc += 12
                elif upos in ('NOUN', 'ADJ', 'PRON', 'NUM', 'PROPN'):
                    sc += 10 if nominal else (-10 if (not pg and g_.startswith('to ')) else 0)
                if sc > bs: best, bs = e_, sc
            if best is not None:
                gl, src = mw_record(best)[2], 'f'
                es = [best] + [x for x in es if x != best]
            es = es[:3]
        if not gl:
            g = dcs_gloss(gloss_dcs or DCSM.get(lem, ''))
            if g: gl, src = g, 'd'
        lem_idx[key] = len(lemmas)
        lemmas.append([lem, sanscript.transliterate(nfc(lem), sanscript.IAST, sanscript.DEVANAGARI), upos, gl, es, 0, -1, '', 0, '', src, 0])
    return lem_idx[key]


# ---------------------------------------------------------------- site rules on top of the 1 Oct pada build (logged; to be moved
# into 11 PADA ANALYSIS/tools/RULINGS.tsv): the resolver of 1 Oct prefers a declined reading over an indeclinable one even where
# the corpus has the indeclinable thousands of times more often (api read as ap 'water', iti as it, evam as eva, tatra as tṛ).
# Rule: where the build's runner-up is an indeclinable of the same form and the corpus counts it at least three times as often
# as the chosen analysis, take the indeclinable. 'sa' is excluded (the pronoun before a consonant). tataḥ (no runner-up; read as
# the participle of tan) is the adverb tatas.
ALT = re.compile(r'^(\S+) (ADV|PART|CONJ|INTJ|SCONJ)\s+\((\d+)\)')
FORM_RULES = {'tataḥ': ('tatas', 'ADV'), 'yataḥ': ('yatas', 'ADV')}
rule_log = []


def site_rule(r):
    if r['pausa'] in FORM_RULES and r['upos'] not in ('ADV',):
        return FORM_RULES[r['pausa']]
    m = ALT.match(r['alt_analysis'])
    if r['status'] == 'lexicon-ambiguous' and m and r['pausa'] != 'sa':
        try: n0 = int(r['analysis_count'] or 1)
        except ValueError: n0 = 1
        if int(m.group(3)) >= 3 * max(1, n0):
            return (m.group(1), m.group(2))
    return None


# ---------------------------------------------------------------- hand corrections (25 Dec 2026)
# The analysis is automatic. Every word is listed in OUT/word_review.csv; a reader marks a word checked (ok = x) or fills the
# *_fix columns, and the filled sheet is passed back as CORR=<path>. A row applies only if its form still matches the word at
# that place (uid + n), so a sheet made from an older build cannot misplace a correction; misses are printed.
# Several sheets may be given, separated by commas; a later sheet wins. A row whose `by` column is "project" is a correction
# made by the project (shown as "corrected by the project"); any other row is a reader's check ("checked by hand").
CORR = {}
for corr_path in [x for x in os.environ.get('CORR', '').split(',') if x.strip()]:
    for c in csv.DictReader(open(corr_path.strip(), encoding='utf-8-sig')):
        fx = {k: (c.get(k + '_fix') or '').strip() for k in ('form', 'lemma', 'upos', 'feats', 'members', 'member_lemmas', 'chunk')}
        ok = (c.get('ok') or '').strip().lower() in ('x', 'y', 'yes', 'ok', '1')
        if ok or any(fx.values()) or (c.get('note') or '').strip():
            CORR[(c['uid'].strip(), int(c['n']))] = (nfc(c['form'].strip()), ok, fx, (c.get('note') or '').strip(),
                                                     (c.get('by') or '').strip())
corr_used, corr_miss, review, word_un = 0, [], [], []

# Corrections that change how the printed letters are divided into words (26 Dec 2026). `n` always counts the words of a
# line as the automatic analysis gave them.
#   split: form_fix holds several forms separated by spaces, and chunk_fix the printed letters of each, separated by |
#          (tasyāgrataḥ → "tasya agrataḥ", chunks "tasyā|grataḥ"); lemma_fix, upos_fix, feats_fix, members_fix and
#          member_lemmas_fix then hold one value per form, separated by spaces ("-" for none).
#   join:  form_fix "+" adds the word's printed letters to the word before it and removes it (dā + pyāyate → āpyāyate);
#          the word before carries the correction of the whole.
#   drop:  form_fix "-" removes a word whose printed letters belong to the line before (the carried "ṣv" of a seam).
# A compound that runs on across two quarter-lines has members_fix ending in "+" on the first line and beginning with "+"
# on the second: its parts on both lines make one compound.
P['_n'] = P.groupby('uid', sort=False).cumcount() + 1
_rows, SEAM_B_DROPPED = [], set()
for _, r in P.iterrows():
    cc = CORR.get((r['uid'], int(r['_n'])))
    if cc and cc[0] != nfc(r['pausa']): cc = None
    fx = cc[2] if cc else {}
    if fx.get('form') == '+':
        prev = _rows[-1]; assert prev['uid'] == r['uid'], ('join across lines', r['uid'], r['pausa'])
        prev['chunk'] = prev['chunk'] + r['chunk']; corr_used += 1; continue
    if fx.get('form') == '-':
        if int(r['_n']) == 1: SEAM_B_DROPPED.add(r['uid'])
        corr_used += 1; continue
    if fx.get('form') and ' ' in fx['form']:
        forms = fx['form'].split(' '); chunks = fx['chunk'].split('|')
        assert len(chunks) == len(forms) and ''.join(chunks) == r['chunk'], ('split', r['uid'], r['chunk'], chunks)
        col = {k: (fx[k].split(' ') if fx[k] else [''] * len(forms)) for k in ('lemma', 'upos', 'feats', 'members', 'member_lemmas')}
        for k in col: assert len(col[k]) == len(forms), ('split column', k, r['uid'], fx[k])
        for j, f in enumerate(forms):
            r2 = r.copy(); r2['chunk'] = chunks[j]; r2['pausa'] = f; r2['_split'] = cc[4] or 'project'
            for k in col:
                v = col[k][j]; r2[k] = '' if v == '-' else v
            r2['class'] = 'compound' if '+' in r2['members'] else 'word'
            r2['mw_key'] = ''; r2['meaning_dcs'] = ''; r2['alt_analysis'] = ''; r2['status'] = 'fixed'
            _rows.append(r2)
        corr_used += 1; continue
    r2 = r.copy(); r2['_split'] = ''
    if fx.get('chunk'): r2['chunk'] = fx['chunk']
    _rows.append(r2)
P = pd.DataFrame(_rows).reset_index(drop=True)
cpd_open = None       # a compound running on into the next quarter-line: (cpd_n, parts so far)
STATUS_NOTE = {'lexicon': '', 'lexicon-ambiguous': '', 'heritage': 'heritage', 'heritage-compound': 'heritage', 'compound-parse': 'cpd', 'review': 'review', 'checked': 'checked', 'fixed': 'fixed'}
for uid, g in P.groupby('uid', sort=False):
    if uid not in li_of: problems.append(('no line', uid)); continue
    li = li_of[uid]
    ref, ch, vn, letter, dline, iline, _, _ = lines[li]
    # IAST offsets of each word's printed slice, in order
    pos, spans = 0, []
    g_first, g_last = g.index[0], g.index[-1]
    for ix_, r in g.iterrows():
        sl = nfc(r['chunk'])
        if uid in SEAM_A and ix_ == g_last: sl = sl + SEAM_FRAG[SEAM_A[uid]]
        if uid in SEAM_B and ix_ == g_first and SEAM_FRAG[uid] and sl.startswith(SEAM_FRAG[uid]): sl = sl[len(SEAM_FRAG[uid]):]
        while pos < len(iline) and iline[pos] == ' ': pos += 1
        if iline.startswith(sl, pos):
            spans.append((pos, pos + len(sl))); pos += len(sl)
        else:
            j = iline.find(sl, pos)
            if j < 0:
                # two words joined by a correction may stand apart in the printed spacing (asmad gataṃ)
                m_ = re.compile(' ?'.join(map(re.escape, sl))).search(iline, pos)
                if not m_: problems.append(('slice', uid, sl, iline)); spans.append((pos, pos)); continue
                spans.append((m_.start(), m_.end())); pos = m_.end(); continue
            spans.append((j, j + len(sl))); pos = j + len(sl)
    # IAST letters ↔ Devanagari characters
    ib, db_ = bare_iast_pos(iline), dev_letters(dline)
    sm = difflib.SequenceMatcher(None, [c for c, _ in ib], [c for c, _ in db_], autojunk=False)
    i2d = {}
    for op, a1, a2, b1, b2 in sm.get_opcodes():
        if op == 'equal':
            for k in range(a2 - a1): i2d[ib[a1 + k][1]] = db_[b1 + k][1]
        elif op == 'replace':
            for k in range(a2 - a1): i2d[ib[a1 + k][1]] = db_[min(b1 + k, b2 - 1)][1]
    if sm.ratio() < 0.97: problems.append(('letters', uid, round(sm.ratio(), 3)))

    def dspan(s, e):
        ks = [i2d[k] for k in range(s, e) if k in i2d]
        if not ks: return (0, 0)
        a, b = akshara_start(dline, min(ks)), akshara_end(dline, max(ks) + 1)
        # a final consonant joined to the next word's consonant (स्त in -sinas tadā) makes one conjunct: it belongs to both
        # words, so their spans overlap and the page shows them as one clickable unit (as the Rāmāyaṇa page does: vāg|vidāṃ)
        while b < len(dline) and dline[b - 1] == '्' and dline[b] in CONS: b = akshara_end(dline, b + 1)
        while a > 1 and dline[a - 1] == '्': a = akshara_start(dline, a - 2)
        if a > 0 and dline[a - 1] == 'ऽ': a -= 1
        return (a, b)
    rows = list(g.iterrows())
    for n, ((_, r), (s, e)) in enumerate(zip(rows, spans)):
        ds, de = dspan(s, e)
        r0, cnote = r, ''
        cc = None if r['_split'] else CORR.get((uid, int(r['_n'])))
        if cc and cc[2]['form'] in ('+', '-'): cc = None
        if cc and cc[0] != nfc(r['pausa']):
            corr_miss.append((uid, n + 1, cc[0], r['pausa'])); cc = None
        if cc:
            r = r.copy(); fx = cc[2]; cnote = cc[3]
            for k in ('lemma', 'upos', 'feats', 'members', 'member_lemmas'):
                if fx[k]: r[k] = '' if fx[k] == '-' else fx[k]
            if fx['form'] and ' ' not in fx['form']: r['pausa'] = fx['form']
            if fx['lemma']: r['mw_key'] = ''; r['meaning_dcs'] = ''
            if fx['members']: r['class'] = 'compound' if '+' in r['members'] else 'word'
            if fx['lemma'] and not fx['members']: r['class'] = 'word' if r['class'] == 'compound' and '+' not in r['members'] else r['class']
            r['status'] = 'fixed' if cc[4].lower() in ('project', 'claude') else 'checked'; r['alt_analysis'] = ''
            corr_used += 1
        same_token = n + 1 < len(spans) and spans[n + 1][0] == e      # the next word starts in the same printed word
        F = feat(r['feats'])
        gram = {k2: F[k1] for k1, k2 in (('Case', 'case'), ('Gender', 'gender'), ('Number', 'number'), ('Person', 'person'), ('Tense', 'tense'),
                                          ('Mood', 'mood'), ('Voice', 'voice'), ('VerbForm', 'verbform')) if k1 in F}
        st_ = r['status']
        chk = 'u' if (st_ == 'review' or r['class'] == 'unknown') and st_ not in ('checked', 'fixed') else ''
        is_seam = (uid in SEAM_A and n == len(rows) - 1) or (uid in SEAM_B and n == 0 and uid not in SEAM_B_DROPPED)      # automatic compound divisions: said in the panel, not grey
        alt = r['alt_analysis'] if st_ == 'lexicon-ambiguous' and len(r['alt_analysis']) < 160 else ''
        src = STATUS_NOTE.get(st_, '')
        if is_seam and st_ not in ('checked', 'fixed'):
            chk, src, alt = 'u', 'seam', ''
        if r['class'] == 'compound' and r['members'] and '+' in r['members']:
            runs_on, goes_on = r['members'].endswith('+'), r['members'].startswith('+')
            mem, mlem = r['members'].strip('+').split('+'), r['member_lemmas'].strip('+').split('+')
            if len(mlem) != len(mem): mlem = mem
            if goes_on and cpd_open: k0 = cpd_open[1]
            else: cpd_n += 1; k0 = 0
            cpd_open = (cpd_n, k0 + len(mem)) if runs_on else None
            for k, (mf, ml) in enumerate(zip(mem, mlem)):
                last = k == len(mem) - 1 and not runs_on
                up = r['upos'] if last and r['upos'] else best_upos.get(ml, 'NOUN')
                lx = lemma_id(ml, up, '', '')
                gm = gram if last else {'case': 'Cpd'}
                words.append([li, ds, de, mf, lx, gm, cpd_n, k0 + k + 1, 1 if last else 0, 0, '', -1, -1, 0, '', 1 if (same_token and last) else 0,
                              chk, '', '', alt if last else '', src]); word_un.append((uid, int(r0['_n'])))
                wiast.append([s, e, 1 if (same_token and last) else 0])
                freq[lx] += 1
                if lemmas[lx][6] < 0: lemmas[lx][6] = li
        else:
            cpd_open = None
            lem = r['lemma'] or r['pausa']
            up = r['upos'] or ('X' if chk == 'u' else '')
            sr = site_rule(r) if st_ not in ('checked', 'fixed') and not is_seam else None
            if sr:
                rule_log.append([r['uid'], r['dm7_ref'], r['pausa'], f"{lem} {up} {r['feats']}", f"{sr[0]} {sr[1]}"])
                lem, up, gram, alt = sr[0], sr[1], {}, f"{r['lemma']} {r['upos']} {r['feats']}".strip()
                src = 'rule'
            # a word changed by a site rule takes its dictionary entry from its new dictionary form, not from the old analysis
            lx = lemma_id(lem, up, '' if sr else r['meaning_dcs'], '' if sr else r['mw_key'])
            words.append([li, ds, de, r['pausa'], lx, gram, 0, 0, 0, 0, '', -1, -1, 0, '', 1 if same_token else 0, chk, '', '', alt, src]); word_un.append((uid, int(r0['_n'])))
            wiast.append([s, e, 1 if same_token else 0])
            freq[lx] += 1
            if lemmas[lx][6] < 0: lemmas[lx][6] = li
        w_last = words[-1]; L_ = lemmas[w_last[4]]
        how = {'lexicon': 'lexicon', 'lexicon-ambiguous': 'lexicon (ambiguous)', 'heritage': 'Heritage engine',
               'heritage-compound': 'Heritage engine (compound)', 'compound-parse': 'compound division', 'review': 'unresolved',
               'checked': 'checked by hand', 'fixed': 'corrected by the project'}.get(st_, st_)
        if is_seam and st_ not in ('checked', 'fixed'): how = 'seam (word across two half-lines; not analysed)'
        if w_last[20] == 'rule': how = 'site rule (indeclinable)'
        review.append([uid, ref, int(r0['_n']), r0['pausa'], L_[0], L_[2], r['feats'] if w_last[20] != 'rule' else '',
                       r['members'] if r['class'] == 'compound' else '', r['member_lemmas'] if r['class'] == 'compound' else '',
                       L_[3][:90], how, 'yes' if chk == 'u' else '', w_last[19][:120],
                       'x' if cc and cc[1] else '', *(cc[2][k] if cc else '' for k in ('form', 'lemma', 'upos', 'feats', 'members', 'member_lemmas')), cnote,
                       cc[4] if cc else ''])
for i, L in enumerate(lemmas): L[5] = freq[i]

# ---------------------------------------------------------------- meanings chosen for this text (26 Dec 2026)
# export/senses_chosen.csv names, for words whose first Monier-Williams sense does not fit this text (niśumbha 'killing',
# raktabīja 'pomegranate tree', praharṣa), the sense that does: `gloss` is copied word for word from a Monier-Williams entry
# under the word's headword (or under `key`, another headword: īśvarī under īśvara), and the script checks that the entry
# contains it; that entry then opens first. A row with src = dcs takes the words from the Digital Corpus of Sanskrit's gloss
# instead, where Monier-Williams has no fitting entry. Nothing is written here that the dictionaries do not say.
sense_used, sense_miss = 0, []
_sp = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'senses_chosen.csv')
if os.path.exists(_sp):
    _by_lem = collections.defaultdict(list)
    for i, L in enumerate(lemmas): _by_lem[L[0]].append(i)
    _norm = lambda t: re.sub(r'\s+', ' ', t or '')

    def _keys(lem):
        k = to_slp(lem); out = [k]
        if k.endswith('t'): out.append(k[:-1] + 'd')
        out.append(re.sub(r'[YNRn](?=[kKgGcCjJwWqQtTdDpPbB])', 'M', k))
        return list(dict.fromkeys(out))
    for c in csv.DictReader(open(_sp, encoding='utf-8')):
        lem_, up_, g = nfc(c['lemma']), (c.get('upos') or '').strip(), nfc(c['gloss'])
        idx = [i for i in _by_lem.get(lem_, []) if not up_ or lemmas[i][2] == up_]
        if not idx: sense_miss.append((lem_, up_, 'no such word')); continue
        if (c.get('src') or '').strip() == 'dcs':
            if g not in DCSM.get(lem_, ''): sense_miss.append((lem_, up_, 'not in the DCS gloss')); continue
            for i in idx: lemmas[i][3], lemmas[i][10] = g, 'd'
            sense_used += 1; continue
        found = None
        for k in _keys(nfc(c.get('key') or '') or lem_):
            ids = [r[0] for r in db.execute('select k.entry_id from mw_key k join mw_entry e on e.entry_id = k.entry_id where k.key = ? order by e.ord', (k,))]
            ids += [r[0] for r in db.execute('select entry_id from mw_entry where k1_slp1 = ? order by ord', (k,))]
            for e in dict.fromkeys(ids):
                t_, gs_ = db.execute('select text_iast, gloss_short from mw_entry where entry_id = ?', (e,)).fetchone()
                if g in _norm(t_) or g in _norm(gs_): found = e; break
            if found: break
        if not found: sense_miss.append((lem_, up_, 'not in Monier-Williams')); continue
        mw_record(found)
        for i in idx:
            L = lemmas[i]; L[3], L[10] = g, 'm'; L[4] = [found] + [x for x in L[4] if x != found][:2]
        sense_used += 1
    print(f'meanings chosen for this text: {sense_used}; not applied {len(sense_miss)} {sense_miss[:10]}')

# ---------------------------------------------------------------- the sandhi proof of what the page shows (25 Dec 2026)
# The separated words of each line, as the page shows them under "Split sandhi" (compound members joined), are put
# together again by the rules of external sandhi (tools/sandhi.py, the pada mission's own module, unchanged) and must give
# the printed letters exactly. A line that does not is reported, and the word where every path fails is shown grey.
# the module comes with the shared reader (sanskrit-reader/tools); READER_DIR points at a checkout of it
sys.path.insert(0, os.path.join(os.environ.get('READER_DIR', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '.reader')), 'tools'))
import sandhi as SANDHI
by_line = collections.defaultdict(list)
for wi, w in enumerate(words): by_line[w[0]].append(wi)
seam_lines = {li_of[u] for u in list(SEAM_A) + list(SEAM_B) if u in li_of}
proof_ok, proof_fail, proof_rows, proof_skip = 0, 0, [], 0
# A long-metre seam is tested as one: the quarter-lines a word runs across are joined (a cut word without its hyphen)
# and their words checked together (26 Dec 2026, when the seam words were analysed).
seam_a_li = {li_of[u] for u in SEAM_A if u in li_of}
seam_b_li = {li_of[u] for u in SEAM_B if u in li_of}
proof_groups = []
for li, wis in by_line.items():
    if li in seam_b_li: continue
    if li not in seam_a_li: proof_groups.append((li, lines[li][5], wis, 1)); continue
    text_, wis_, l_ = lines[li][5], list(wis), li
    while l_ in seam_a_li:
        l_ += 1
        text_ = (text_[:-1] if text_.endswith('-') else text_ + ' ') + lines[l_][5]
        wis_ += by_line.get(l_, [])
    proof_groups.append((li, text_, wis_, l_ - li + 1)); proof_skip += l_ - li + 1
for li, line, wis, nl_ in proof_groups:
    forms = [words[wi][3] for wi in wis]
    cpd = {k for k in range(len(wis) - 1) if words[wis[k]][6] and words[wis[k]][6] == words[wis[k + 1]][6]}
    ok_, labels, info = SANDHI.check(line, forms, cpd)
    if ok_: proof_ok += nl_; continue
    proof_fail += nl_
    best = info
    hit = wis[-1]
    for wi in wis:
        if wiast[wi] and words[wi][0] == li and len(SANDHI.letters(line[:wiast[wi][0]])) <= best: hit = wi
    grp = [wi for wi in wis if wi == hit or (words[hit][6] and words[wi][6] == words[hit][6])]
    for wi in grp:
        words[wi][16] = 'u'
        if words[wi][20] not in ('checked',): words[wi][20] = 'proof'
    proof_rows.append([lines[li][7], lines[li][0], line, ' '.join(forms), words[hit][3], word_un[hit][1]])
with open(f'{OUT}/sandhi_proof_failures.tsv', 'w', encoding='utf-8', newline='') as fo:
    w_ = csv.writer(fo, delimiter='\t'); w_.writerow(['uid', 'ref', 'line', 'separated words', 'word where it fails', 'n']); w_.writerows(proof_rows)
print(f'sandhi proof: {proof_ok} lines rebuilt exactly, {proof_fail} not (grey); {proof_skip} of them tested in seams')

# ---------------------------------------------------------------- notes, the editions, Pargiter, the OCR
notes = {}
for _, r in est.iterrows():
    li = li_of[r['uid']]
    ns = [x.strip() for x in r['footnotes'].split(' | ') if x.strip()]
    differ = [s for s in SIG[1:] if r.get(f'{s}_reading', '')]
    if ns or differ:
        notes[li] = [ns, differ]
eds_rows = []
allm = M.copy(); allm['uid_i'] = allm.uid.astype(int); allm = allm.sort_values('uid_i')
for _, r in allm.iterrows():
    u = r['uid']; a = A.loc[u]
    e = {}
    for s in SIG:
        t = a[f'{s}_iast'].strip()
        if not t: continue
        dv = a.get(f'{s}_devanagari', '') or (G.at[u, 'devanagari'] if s == 'GP' and u in G.index else '')
        dv = re.sub(r'॥\s*[०-९]+\s*॥.*$', '', dv).strip(' ।॥|')
        e[s] = [a[f'{s}_verse'], house_iast(divided(a, s)), dv]
    eds_rows.append([u, r['ref'], r['class'], li_of.get(u, -1), e,
                     [r['MITRA_reading'], r['mitra_vs_ce']] if r.get('MITRA_page', '') else []])
par, prev = [], None
for _, r in allm.iterrows():
    u = r['uid']; t = A.at[u, 'translation_en_pargiter'].strip()
    if not t: continue
    li = li_of.get(u, -1)
    if par and par[-1][1] == t:
        if li >= 0: par[-1][0] = li
    else:
        par.append([li, t])
par = [p for p in par if p[0] >= 0]

# ---------------------------------------------------------------- write
book = dict(book=1, name='Devī Māhātmya', nameDev='देवीमाहात्म्य', lines=[l[:7] for l in lines], words=words, wiast=wiast,
            lemmas=lemmas, notes=notes if os.environ.get('EDS') == '1' else {}, pargiter=par)
mw = {e: mw_record(e) for L in lemmas for e in L[4] if mw_record(e)}
open(f'{OUT}/dm-book1-v{V}.txt', 'w', encoding='utf-8').write(HDR + json.dumps(book, ensure_ascii=False, separators=(',', ':')))
open(f'{OUT}/dm-book1-dict-v{V}.txt', 'w', encoding='utf-8').write(HDR + json.dumps(dict(mw=mw, par={}), ensure_ascii=False, separators=(',', ':')))
# The editions' texts belong to their publishers: the eds file
# is written only on request (EDS=1) and is not published; the book file carries no notes naming the editions.
if os.environ.get('EDS') == '1':
    open(f'{OUT}/dm-book1-eds-v{V}.txt', 'w', encoding='utf-8').write(HDR + json.dumps(dict(sig=SIG, names=NAMES, rows=eds_rows), ensure_ascii=False, separators=(',', ':')))
first = {}
for w in words:
    first.setdefault(w[4], f"{lines[w[0]][1]}.{lines[w[0]][2]}")
idx = [[L[0], L[2], ', '.join(x.strip() for x in L[3].split(';')[0].split(',')[:2])[:48], [L[5]], [first.get(i, '')]] for i, L in enumerate(lemmas) if L[5]]
idx.sort(key=lambda x: -x[3][0])
open(f'{OUT}/dm-index-v{V}.txt', 'w', encoding='utf-8').write(HDR + json.dumps(dict(books=[1], lemmas=idx), ensure_ascii=False, separators=(',', ':')))
alltext = {1: [[l[1], l[2], l[5]] for l in lines]}
open(f'{OUT}/dm-alltext-v{V}.txt', 'w', encoding='utf-8').write(HDR + json.dumps(dict(books=[1], lines=alltext), ensure_ascii=False, separators=(',', ':')))

with open(f'{OUT}/word_review.csv', 'w', encoding='utf-8-sig', newline='') as fo:
    w_ = csv.writer(fo)
    w_.writerow(['uid', 'ref', 'n', 'form', 'lemma', 'upos', 'feats', 'members', 'member_lemmas', 'meaning', 'how found', 'grey',
                 'alternative', 'ok', 'form_fix', 'lemma_fix', 'upos_fix', 'feats_fix', 'members_fix', 'member_lemmas_fix', 'note', 'by'])
    w_.writerows(review)
print('corrections: applied', corr_used, '; not matching the current text', len(corr_miss), corr_miss[:5])
with open(f'{OUT}/site_rules_applied.tsv', 'w', encoding='utf-8', newline='') as fo:
    w_ = csv.writer(fo, delimiter='\t'); w_.writerow(['uid', 'ref', 'form', 'pada build (1 Oct)', 'site']); w_.writerows(rule_log)
print('site rules applied to', len(rule_log), 'words:', collections.Counter(x[2] for x in rule_log).most_common(12))
grey = collections.Counter(w[16] for w in words)
print(f'lines {len(lines)}; words {len(words)} ({cpd_n} compounds split into members); lemmas {len(lemmas)}; mw entries {len(mw)}; '
      f'grey {dict(grey)}; lines with notes {len(notes)}; edition rows {len(eds_rows)}; Pargiter paragraphs {len(par)}')
print('glosses:', collections.Counter(L[10] for L in lemmas))
print('problems:', len(problems), problems[:8])
# lines whose words (spelling aside, as in the master's *_reading columns) are printed by a public-domain edition we hold
_v = M[M['class'] == 'verse']
_ag = lambda r, s_: bool(r[f'{s_}_verse']) and not r[f'{s_}_reading']
PD = dict(lines=len(_v), cal_or_bom=int(sum(_ag(r, 'CAL') or _ag(r, 'BOM') for _, r in _v.iterrows())),
          both=int(sum(_ag(r, 'CAL') and _ag(r, 'BOM') for _, r in _v.iterrows())))
json.dump(dict(pd=PD, proof=dict(ok=proof_ok, fail=proof_fail, seam=proof_skip), how=dict(collections.Counter(r[10] for r in review)),
               corrected=sum(1 for r in review if r[10] == 'corrected by the project'), checked=sum(1 for r in review if r[10] == 'checked by hand'),
               seams=len(SEAMS), seam_words=sum(1 for r in review if r[10].startswith('seam')), rules=len(rule_log), review_rows=len(review), lines=len(lines), words=len(words), compounds=cpd_n, lemmas=len(lemmas), mw=len(mw), grey=dict(grey),
               notes=len(notes), eds_rows=len(eds_rows), pargiter=len(par),
               status=dict(collections.Counter(P.status)), gloss_src=dict(collections.Counter(L[10] for L in lemmas)), senses_chosen=sense_used),
          open(f'{OUT}/stats.json', 'w'), ensure_ascii=False, indent=1)
