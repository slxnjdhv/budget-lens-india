"""Make source-code PDFs for a copyright application (Form XIV, computer software).

Usage (from the project folder):
    python tools/source_code_pdf.py budget-lens/index.html docs/private/copyright

Writes two files:
  source_code_full.pdf              every page, numbered lines
  source_code_first10_last10.pdf    the first 10 and last 10 pages (the Copyright Office minimum)
Each page carries the title, version, author and page number.
"""
import pathlib
import subprocess
import sys
import textwrap

import pymupdf

TITLE = 'Budget Lens India - source code (budget-lens/index.html)'
AUTHOR = 'Author and copyright owner: Dr Sulaxan Jadhav'
FONT = 'C:/Windows/Fonts/Nirmala.ttf'  # covers Latin and Devanagari (Hindi strings in the code)
LINES_PER_PAGE = 62
WRAP = 112


def version():
    try:
        out = subprocess.run(['git', 'log', '-1', '--format=%h %ad', '--date=short'], capture_output=True, text=True, check=True)
        return out.stdout.strip()
    except Exception:
        return 'unversioned'


def page_lines(src):
    rows = []
    for n, line in enumerate(src.read_text(encoding='utf-8').splitlines(), 1):
        line = line.replace('\t', '    ')
        parts = textwrap.wrap(line, WRAP, drop_whitespace=False, replace_whitespace=False) or ['']
        rows.append(f'{n:>5}  {parts[0]}')
        rows += [f'{"":>5}  {p}' for p in parts[1:]]
    return [rows[i:i + LINES_PER_PAGE] for i in range(0, len(rows), LINES_PER_PAGE)]


def write(pages, numbers, total, out, ver):
    doc = pymupdf.open()
    for chunk, num in zip(pages, numbers):
        page = doc.new_page(width=595, height=842)  # A4 in points
        page.insert_font(fontname='nir', fontfile=FONT)
        page.insert_text((36, 30), TITLE, fontname='nir', fontsize=8.5)
        page.insert_text((36, 42), f'{AUTHOR}  |  Version {ver}  |  Page {num} of {total}', fontname='nir', fontsize=7.5)
        page.draw_line((36, 48), (559, 48), width=0.4)
        y = 62
        for row in chunk:
            page.insert_text((36, y), row, fontname='nir', fontsize=6.6)
            y += 12.3
    doc.set_metadata({'title': TITLE, 'author': 'Dr Sulaxan Jadhav'})
    doc.save(out, garbage=4, deflate=True)
    doc.close()


def main(src, out_dir):
    src, out_dir = pathlib.Path(src), pathlib.Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    pages, ver = page_lines(src), version()
    total = len(pages)
    write(pages, range(1, total + 1), total, out_dir / 'source_code_full.pdf', ver)
    if total > 20:
        sel = list(range(10)) + list(range(total - 10, total))
        write([pages[i] for i in sel], [i + 1 for i in sel], total, out_dir / 'source_code_first10_last10.pdf', ver)
    for f in sorted(out_dir.glob('source_code_*.pdf')):
        print(f'{f}  {f.stat().st_size / 1024:.0f} KB')
    print(f'{total} pages in full; version {ver}')


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
