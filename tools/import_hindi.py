"""Apply a native speaker's Hindi corrections back into the simulator.

Usage (from the project folder):
    python tools/import_hindi.py review/hindi_review.csv budget-lens/index.html

For every row where the column "hindi_corrected (fill only if changing)" is filled,
the old Hindi text is replaced with the corrected text in index.html.
A backup of index.html is written next to it first.
"""
import csv
import shutil
import sys

BS = chr(92)  # backslash


def js_quote(text):
    """Escape text the way it appears inside a single-quoted JS string in index.html."""
    return text.replace(BS, BS + BS).replace("'", BS + "'")


def main(csv_path, html_path):
    html = open(html_path, encoding='utf-8').read()
    shutil.copyfile(html_path, html_path + '.bak')
    changed, missing = 0, []
    with open(csv_path, encoding='utf-8-sig', newline='') as f:
        for row in csv.DictReader(f):
            new = (row.get('hindi_corrected (fill only if changing)') or '').strip()
            old = row['hindi_current']
            if not new or new == old:
                continue
            needle = "'" + js_quote(old) + "'"
            count = html.count(needle)
            if count == 0:
                missing.append(old[:40])
                continue
            html = html.replace(needle, "'" + js_quote(new) + "'")
            changed += count
    open(html_path, 'w', encoding='utf-8').write(html)
    print(f'Applied {changed} replacement(s). Backup saved as {html_path}.bak')
    if missing:
        print('Not found (text may have changed since the sheet was exported):')
        for m in missing:
            print('  -', m)


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
