#!/usr/bin/env python3
"""The page's further English translations (public domain), placed against the established text's lines.

usage: python3 export_tr.py PT7_ROOT OUT_DIR VERSION
Reads translations/ (the transcriptions, page by page, and dutt1896_verses.csv) and, read-only, PT7's master (the
established text's lines, in the order the book file numbers them) and alignment (each line's Calcutta verse).
Writes OUT_DIR/dm-tr-vN.txt: one English header line, then JSON {"translations": {key: [[last line, text, first line], …]}}.

  wortham  B. Hale Wortham, JRAS n.s. 17 (1885), pp. 221–274. He numbers the ślokas as the Calcutta edition does,
           so each of his verses covers the lines of that Calcutta verse.
  dutt     M. N. Dutt, A Prose English Translation of Markandeya Puranam (Calcutta, 1896), pp. 333–379. His paragraphs
           carry no numbers; translations/dutt1896_verses.csv gives the Calcutta verses each paragraph translates
           (found by comparing it with Wortham's numbered verses, and checked by reading the two side by side).

Page files: '# …' heading, '@ …' speaker line, '% …' colophon, '+ …' continues the paragraph from the page before,
'## notes' the page's footnotes ('+' continues a note), other '## …' sections are remarks on the scan, not printed text.
"""
import sys, os, re, json, csv, glob, collections
import pandas as pd

PT7, OUT, V = sys.argv[1:4]
HERE = os.path.dirname(os.path.abspath(__file__))
TR = os.path.join(HERE, '..', 'translations')
HDR = 'Devi Mahatmya study data (stephensiemens.com/devimahatmya). Plain text: one header line, then JSON.\n'
ROMAN = {'LXXXI': 81, 'LXXXII': 82, 'LXXXIII': 83, 'LXXXIV': 84, 'LXXXV': 85, 'LXXXVI': 86, 'LXXXVII': 87,
         'LXXXVIII': 88, 'LXXXIX': 89, 'XC': 90, 'XCI': 91, 'XCII': 92, 'XCIII': 93}
SUP = str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')


# ---------------------------------------------------------------- the established text's lines and their Calcutta verses
M = pd.read_csv(os.path.join(PT7, '08 ESTABLISHING TEXT', 'DeviMahatmya_MASTER_20261225.csv'), dtype=str).fillna('')
A = pd.read_csv(os.path.join(PT7, '04 ALIGNMENT', 'devimahatmya_alignment.csv'), dtype=str).fillna('').set_index('uid')
est = M[M['class'].isin(['verse', 'speaker'])].copy()
est['ui'] = est.uid.astype(int)
est = est.sort_values('ui')
L = [dict(li=i, ch=int(r['dm7'].split('.')[0]), cls=r['class'], cal=A.at[r.uid, 'CAL_verse'] if r.uid in A.index else '')
     for i, (_, r) in enumerate(est.iterrows())]
# The Calcutta text marks the first half of a śloka with its paragraph group (81.3-14.2) and the second with the verse
# (81.3.1): a line's verse is the next single-number mark at or after it in the same chapter.
for i, r in enumerate(L):
    r['v'] = None
    if r['cls'] != 'verse' or not r['cal']: continue
    for k in range(i, min(i + 6, len(L))):
        m = re.match(r'(\d+)\.(\d+)\.\d+$', L[k]['cal'])
        if m and L[k]['ch'] == r['ch']: r['v'] = (int(m[1]), int(m[2])); break
# one mark out of order in the alignment (92.27 where 92.17 belongs, at 12.17): a verse greater than one shortly after it
# takes the number between its neighbours
seq = [r for r in L if r['v']]
for i, r in enumerate(seq):
    later = [x['v'] for x in seq[i + 1:i + 5] if x['v'][0] == r['v'][0]]
    if i and later and r['v'] > min(later) and seq[i - 1]['v'] <= min(later):
        lo, hi = seq[i - 1]['v'], min(later)
        r['v'] = (lo[0], lo[1] + 1) if hi[1] - lo[1] == 2 else lo
seq = [r['v'] for r in L if r['v']]
assert all(x <= y for x, y in zip(seq, seq[1:])), 'Calcutta verses out of order'
LINES = collections.defaultdict(list)
for r in L:
    if r['v']: LINES[r['v']].append(r['li'])


def span(verses):
    """first and last line of these Calcutta verses, taking in a speaker line just before the first"""
    lis = [li for v in verses for li in LINES[v]]
    a, b = min(lis), max(lis)
    while a > 0 and L[a - 1]['cls'] == 'speaker': a -= 1
    return a, b


# ---------------------------------------------------------------- the transcriptions
def clean(s):
    s = re.sub(r'\s+', ' ', s).strip().replace('_', '')
    return re.sub(r'\^(\d+)', lambda m: m[1].translate(SUP), s)


def parse(d, numbered):
    items, ch, last_note = [], None, None
    for f in sorted(glob.glob(os.path.join(TR, d, 'p*.txt')), key=lambda f: int(re.search(r'p(\d+)', f)[1])):
        body, notes, cur = [], [], None
        cur = body
        for ln in open(f, encoding='utf-8').read().split('\n'):
            if ln.startswith('## notes'): cur = notes; continue
            if ln.startswith('## '): cur = None; continue
            if cur is not None and ln.strip(): cur.append(ln.strip())
        page = []
        for s in body:
            if s.startswith('# '):
                h = s[2:].strip()
                m = re.match(r'CHAPTER ([LXCVI]+)\.?$', h) or re.match(r'Book (\d+)\.?$', h)
                if m: ch = ROMAN.get(m[1]) or int(m[1])
                elif re.match(r'(OM\.?|_Salutation to Chandikâ\._|Devî mâhâtmyârambhaḥ\.\^1)$', h):
                    it = dict(ch=81, kind='invocation', text=h); items.append(it); page.append(it)
                continue
            if s.startswith('+'):
                (page[-1] if page else items[-1])['text'] += ' ' + s[1:].strip(); continue
            if s.startswith('@'): it = dict(ch=ch, kind='speaker', text=s[1:].strip())
            elif s.startswith('%') or (not numbered and re.match(r'Thus (far|extends)', s)):
                it = dict(ch=ch, kind='colophon', text=s.lstrip('% ').strip())
            else:
                m = re.match(r'(\d+)\.\s+(.*)', s) if numbered else None
                it = dict(ch=ch, kind='verse', n=int(m[1]), text=m[2]) if m else dict(ch=ch, kind='para', text=s)
            items.append(it); page.append(it)
        for n in notes:
            if n.startswith('+') and last_note: last_note[1] += ' ' + n[1:].strip(); continue
            m = re.match(r'(\d+|\*|†|‡|§)\s+(.*)', n)
            assert m, (f, n)
            mark = ('^' + m[1]) if m[1].isdigit() else m[1]
            hit = [it for it in page if mark in it['text']] or [it for it in items[::-1] if mark in it['text']][:1]
            assert hit, (f, mark)
            last_note = [m[1].translate(SUP) if m[1].isdigit() else m[1], m[2].strip()]
            hit[0].setdefault('notes', []).append(last_note)
    return items


def para(texts, notes, colophon):
    out = [clean(t) for t in texts]
    if colophon: out.append(clean(colophon))
    for mark, nt in notes: out.append(f'{mark} {clean(nt)}')
    return '\n'.join(out)


# Wortham: one paragraph to each numbered verse, with the speaker line(s) before it and the book's closing line after
W = parse('wortham1885', True)
wv, pend = collections.OrderedDict(), []
for it in W:
    if it['kind'] in ('speaker', 'invocation'): pend.append(it); continue
    if it['kind'] == 'colophon': wv[next(reversed(wv))]['colophon'] = it['text']; continue
    wv[(it['ch'], it['n'])] = dict(pre=pend, it=it, colophon=''); pend = []
for ch in range(81, 94):
    ns = [n for c, n in wv if c == ch]
    assert ns == list(range(1, max(LINES_ := [v[1] for v in LINES if v[0] == ch]) + 1)), (ch, 'Wortham verses ≠ Calcutta verses')
wortham = []
for (ch, n), x in wv.items():
    inv = ' '.join(p['text'] for p in x['pre'] if p['kind'] == 'invocation')
    pre = ([inv] if inv else []) + [p['text'] for p in x['pre'] if p['kind'] == 'speaker']
    a, b = span([(ch, n)])
    notes = [nt for p in x['pre'] for nt in p.get('notes', [])] + x['it'].get('notes', [])
    wortham.append([b, para(pre + [x['it']['text']], notes, x['colophon']), a])

# Dutt: his paragraphs (a chapter's closing line joins its last paragraph), grouped as dutt1896_verses.csv says
D = parse('dutt1896', False)
dp = collections.defaultdict(list)
for it in D:
    if it['kind'] == 'colophon': dp[it['ch']][-1]['colophon'] = it['text']; continue
    dp[it['ch']].append(dict(it, colophon=''))
rows = list(csv.DictReader(open(os.path.join(TR, 'dutt1896_verses.csv'), encoding='utf-8')))
for ch in range(81, 94):
    got = [(int(r['para_from']), int(r['para_to'])) for r in rows if int(r['chapter']) == ch]
    assert got[0][0] == 1 and got[-1][1] == len(dp[ch]) and all(x[1] + 1 == y[0] for x, y in zip(got, got[1:])), (ch, 'Dutt paragraphs')
dutt = []
for k, r in enumerate(rows):
    ch, p1, p2 = int(r['chapter']), int(r['para_from']), int(r['para_to'])
    ps = dp[ch][p1 - 1:p2]
    if r['calcutta_from']:
        a, b = span([(ch, v) for v in range(int(r['calcutta_from']), int(r['calcutta_to']) + 1)])
    else:   # lines the Calcutta text lacks, between the paragraphs before and after
        prev = dutt[-1][0]; nxt = rows[k + 1]
        nb = span([(ch, int(nxt['calcutta_from']))])[0]
        a, b = prev + 1, nb - 1
        assert all(L[i]['v'] is None for i in range(a, b + 1)) and b >= a, ('gap', ch, p1)
    if r['note'].startswith('also'):
        while b + 1 < len(L) and L[b + 1]['cls'] == 'verse' and L[b + 1]['v'] is None: b += 1
    dutt.append([b, para([p['text'] for p in ps], [nt for p in ps for nt in p.get('notes', [])], ps[-1]['colophon']), a])

# every paragraph in order, none overlapping the one before
for key, T in (('wortham', wortham), ('dutt', dutt)):
    assert all(x[0] < y[2] for x, y in zip(T, T[1:])), key

os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, f'dm-tr-v{V}.txt'), 'w', encoding='utf-8').write(
    HDR + json.dumps(dict(translations=dict(dutt=dutt, wortham=wortham)), ensure_ascii=False, separators=(',', ':')))
cover = lambda T: sum(x[0] - x[2] + 1 for x in T)
print(f'wortham {len(wortham)} paragraphs, {cover(wortham)} of {len(L)} lines; dutt {len(dutt)} paragraphs, {cover(dutt)} lines')
print('lines neither covers:', sorted(set(range(len(L))) - {i for x in wortham for i in range(x[2], x[0] + 1)} - {i for x in dutt for i in range(x[2], x[0] + 1)}))
