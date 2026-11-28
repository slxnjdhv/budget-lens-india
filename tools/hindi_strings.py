"""Locate every English/Hindi text pair in budget-lens/index.html, with exact positions.

Shared by export_hindi.py and import_hindi.py so that a correction is written back to
exactly one place (by location id), never by searching for matching text.
"""
import re

BS = chr(92)  # backslash


def literals(text, offset=0):
    """Single-quoted JS string literals in text: list of (value, start, end) in file positions.
    start/end cover the literal including its quotes."""
    out, i, n = [], 0, len(text)
    while i < n:
        if text[i] == "'":
            j, buf = i + 1, []
            while j < n and text[j] != "'":
                if text[j] == BS and j + 1 < n:
                    buf.append(text[j + 1])
                    j += 2
                else:
                    buf.append(text[j])
                    j += 1
            out.append((''.join(buf), offset + i, offset + j + 1))
            i = j + 1
        else:
            i += 1
    return out


def js_quote(value):
    return "'" + value.replace(BS, BS + BS).replace("'", BS + "'") + "'"


def _section(s, start, end):
    a = s.index(start)
    b = s.index(end, a)
    return a, s[a:b]


def locate(s):
    """Return a list of dicts: location, section, english, hindi, span (start, end) of the Hindi literal."""
    rows = []

    # Interface strings: STR = { en: {...}, hi: {...} }
    a, stx = _section(s, 'const STR = {', 'const GLOSS = {')
    cut = stx.index('\n  hi: {')
    en_lits = literals(stx[:cut], a)
    hi_lits = literals(stx[cut:], a + cut)
    en = {en_lits[k][0]: en_lits[k + 1][0] for k in range(0, len(en_lits) - 1, 2)}
    for k in range(0, len(hi_lits) - 1, 2):
        key, val = hi_lits[k], hi_lits[k + 1]
        rows.append({'location': 'interface:' + key[0], 'section': 'interface', 'english': en.get(key[0], ''),
                     'hindi': val[0], 'span': (val[1], val[2])})

    # Glossary: one entry per line, 4 literals: en term, en definition, hi term, hi definition
    a, gl = _section(s, 'const GLOSS = {', 'let lang = ')
    pos = a
    for line in gl.splitlines(keepends=True):
        m = re.match(r'\s*(\w+): \{ en: \[', line)
        if m:
            v = literals(line, pos)
            if len(v) == 4:
                for idx, part in ((2, 'term'), (3, 'definition')):
                    rows.append({'location': f'glossary:{m.group(1)}:{part}', 'section': 'glossary ' + part,
                                 'english': v[idx - 2][0], 'hindi': v[idx][0], 'span': (v[idx][1], v[idx][2])})
        pos += len(line)

    # Challenges: en: [title, goal, hint], hi: [title, goal, hint]
    a, ch = _section(s, 'const CHALLENGES = [', 'function renderChallenges')
    for m in re.finditer(r"\{ id: '(\w+)', en: \[", ch):
        cid = m.group(1)
        hi_at = ch.index('hi: [', m.end())
        check_at = ch.index('check:', hi_at)
        e3 = literals(ch[m.end():hi_at], a + m.end())
        h3 = literals(ch[hi_at:check_at], a + hi_at)
        for n, part in enumerate(('title', 'goal', 'hint')):
            rows.append({'location': f'challenge:{cid}:{part}', 'section': 'challenge ' + part,
                         'english': e3[n][0], 'hindi': h3[n][0], 'span': (h3[n][1], h3[n][2])})

    # Quiz: expressions of the form  H ? <hindi> : <english>
    a, qz = _section(s, 'function quizQuestions', 'function renderQuiz')
    for qn, m in enumerate(re.finditer(r'H \? ', qz)):
        start = m.end()
        if qz[start] == '[':
            h_end = qz.index(']', start) + 1
            e_start = qz.index('[', h_end)
            e_end = qz.index(']', e_start) + 1
            hv = literals(qz[start:h_end], a + start)
            ev = literals(qz[e_start:e_end], a + e_start)
            for j, (h, e) in enumerate(zip(hv, ev)):
                rows.append({'location': f'quiz:{qn}:{j}', 'section': 'quiz option', 'english': e[0],
                             'hindi': h[0], 'span': (h[1], h[2])})
        else:
            hv = literals(qz[start:qz.index(' : ', start)], a + start)[0]
            rest = qz.index(' : ', start) + 3
            ev = literals(qz[rest:qz.index('\n', rest)], a + rest)[0]
            rows.append({'location': f'quiz:{qn}:0', 'section': 'quiz text', 'english': ev[0],
                         'hindi': hv[0], 'span': (hv[1], hv[2])})
    return rows


TAG = re.compile(r'</?[a-zA-Z][^>]*>')
PLACEHOLDER = re.compile(r'\{(\w+)\}')
TERM = re.compile(r'\[\[(\w+)\|')


def problems(old, new):
    """Reasons a corrected Hindi string would break the app (empty list = safe)."""
    p = []
    if '\n' in new or '\r' in new:
        p.append('contains a line break')
    if '</script' in new.lower():
        p.append('contains </script>')
    if sorted(TAG.findall(new)) != sorted(TAG.findall(old)):
        p.append('HTML tags differ from the original (keep <b>, <strong> exactly as they were)')
    if sorted(PLACEHOLDER.findall(new)) != sorted(PLACEHOLDER.findall(old)):
        p.append('placeholders like {v} differ from the original')
    if sorted(TERM.findall(new)) != sorted(TERM.findall(old)):
        p.append('glossary links [[term|...]] differ from the original')
    return p
