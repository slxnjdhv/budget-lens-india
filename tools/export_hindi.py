"""Export every English/Hindi text pair from the simulator to a CSV for a native-speaker review.

Usage (from the project folder):
    python tools/export_hindi.py budget-lens/index.html review/hindi_review.csv

The reviewer fills only the "hindi_corrected" column. Apply the corrections with import_hindi.py.
"""
import csv
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from hindi_strings import locate  # noqa: E402

HEADER = ['location', 'section', 'english', 'hindi_current', 'hindi_corrected (fill only if changing)', 'reviewer_comment']


def main(src, out):
    s = open(src, encoding='utf-8', newline='').read()
    rows = locate(s)
    pathlib.Path(out).parent.mkdir(parents=True, exist_ok=True)
    with open(out, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.writer(f)
        w.writerow(HEADER)
        for r in rows:
            w.writerow([r['location'], r['section'], r['english'], r['hindi'], '', ''])
    missing = [r['location'] for r in rows if not r['hindi']]
    print(f'{len(rows)} rows written to {out}')
    if missing:
        print('Rows with no Hindi yet:', ', '.join(missing))


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
