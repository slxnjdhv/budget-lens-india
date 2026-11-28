"""Apply a native speaker's Hindi corrections back into the simulator, safely.

Usage (from the project folder):
    python tools/import_hindi.py review/hindi_review.csv budget-lens/index.html

Each correction is written to exactly one place, identified by the "location" column, so
words that appear in several places (such as "आयकर") are only changed where the reviewer
asked. A correction is skipped, with a reason, if:
  - the text in the app changed since the sheet was exported,
  - it contains a line break or </script>,
  - it changes HTML tags, {placeholders} or [[glossary links]].
A timestamped backup of index.html is saved first, and line endings are preserved.
"""
import csv
import datetime as dt
import pathlib
import shutil
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from hindi_strings import js_quote, locate, problems  # noqa: E402

try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except AttributeError:
    pass


def main(csv_path, html_path):
    html = open(html_path, encoding='utf-8', newline='').read()
    where = {r['location']: r for r in locate(html)}
    edits, skipped = [], []
    with open(csv_path, encoding='utf-8-sig', newline='') as f:
        for row in csv.DictReader(f):
            new = row.get('hindi_corrected (fill only if changing)') or ''
            new = new.rstrip('\r\n')
            if not new.strip():
                continue
            loc = row.get('location', '')
            target = where.get(loc)
            if not target:
                skipped.append((loc or '(no location)', 'location not found; export a fresh sheet'))
                continue
            if target['hindi'] != row['hindi_current']:
                skipped.append((loc, 'the Hindi text in the app changed since this sheet was exported'))
                continue
            if new == target['hindi']:
                continue
            bad = problems(target['hindi'], new)
            if bad:
                skipped.append((loc, '; '.join(bad)))
                continue
            edits.append((target['span'], js_quote(new), loc))

    if not edits:
        print('No corrections applied.')
    else:
        stamp = dt.datetime.now().strftime('%Y%m%d-%H%M%S')
        backup = f'{html_path}.{stamp}.bak'
        shutil.copyfile(html_path, backup)
        for (start, end), literal, _ in sorted(edits, key=lambda e: e[0][0], reverse=True):
            html = html[:start] + literal + html[end:]
        with open(html_path, 'w', encoding='utf-8', newline='') as f:
            f.write(html)
        print(f'Applied {len(edits)} correction(s). Backup: {backup}')
    for loc, why in skipped:
        print(f'Skipped {loc}: {why}')
    return 0


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1], sys.argv[2]))
