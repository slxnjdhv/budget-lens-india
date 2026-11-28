import csv
import sys

src, out = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
BS = chr(92)  # backslash


def strings(text):
    """Return single-quoted JS string literals (unescaped) in order."""
    res, i, n = [], 0, len(text)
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
            res.append(''.join(buf))
            i = j + 1
        else:
            i += 1
    return res


def section(start, end):
    a = s.index(start)
    return s[a:s.index(end, a)]


def pairs(text):
    it = strings(text)
    return dict(zip(it[0::2], it[1::2]))


stx = section('const STR = {', 'const GLOSS = {')
cut = stx.index('\n  hi: {')
en, hi = pairs(stx[:cut]), pairs(stx[cut:])
rows = [('interface', k, en[k], hi.get(k, '')) for k in en]

gl = section('const GLOSS = {', 'let lang = ')
for line in gl.splitlines()[1:]:
    line = line.strip()
    if 'en: [' not in line:
        continue
    key = line.split(':', 1)[0]
    v = strings(line)
    if len(v) == 4:
        rows += [('glossary term', key, v[0], v[2]), ('glossary definition', key, v[1], v[3])]

ch = section('const CHALLENGES = [', 'function renderChallenges')
for blk in ch.split("{ id: '")[1:]:
    cid = blk.split("'", 1)[0]
    e3 = strings(blk[blk.index('en: ['):blk.index('hi: [')])
    h3 = strings(blk[blk.index('hi: ['):blk.index('check:')])
    for n, part in enumerate(['title', 'goal', 'hint']):
        rows.append(('challenge ' + part, cid, e3[n], h3[n]))

qz = section('function quizQuestions', 'function renderQuiz')
for seg in qz.split('H ? ')[1:]:
    h_part, rest = seg.split(' : ', 1)
    if h_part.lstrip().startswith('['):
        hv = strings(h_part)
        ev = strings(rest[:rest.index(']') + 1])
        rows += [('quiz option', '', a, b) for a, b in zip(ev, hv)]
    else:
        hv = strings(h_part)
        ev = strings(rest.split('\n')[0])
        rows.append(('quiz text', '', ev[0], hv[0]))

with open(out, 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.writer(f)
    w.writerow(['section', 'key', 'english', 'hindi_current', 'hindi_corrected (fill only if changing)', 'reviewer_comment'])
    for r in rows:
        w.writerow(list(r) + ['', ''])

counts = {}
for r in rows:
    counts[r[0]] = counts.get(r[0], 0) + 1
print(len(rows), 'rows', counts)
print('missing hindi:', [r[1] or r[2][:30] for r in rows if not r[3]])
