"""Keep the Content-Security-Policy in budget-lens/index.html in step with its inline script.

The page's CSP allows only the one inline <script> whose SHA-256 hash it lists, so any
script injected into the page (for example through a bug) will not run. Every edit to
that script changes the hash, so after editing index.html run:

    python tools/csp_hash.py          # rewrite the hash in the CSP meta tag
    python tools/csp_hash.py --check  # exit 1 if the hash is out of date (used in CI)
"""
import base64
import hashlib
import pathlib
import re
import sys

PAGE = pathlib.Path(__file__).resolve().parents[1] / 'budget-lens' / 'index.html'
SCRIPT_RE = re.compile(r'<script>(.*?)</script>', re.S)
HASH_RE = re.compile(r"script-src 'sha256-[A-Za-z0-9+/=]+'")


def script_hash(html):
    scripts = SCRIPT_RE.findall(html)
    if len(scripts) != 1:
        sys.exit(f'Expected exactly one inline <script>, found {len(scripts)}.')
    # Browsers normalise CRLF to LF before hashing, so do the same.
    body = scripts[0].replace('\r\n', '\n').replace('\r', '\n')
    return 'sha256-' + base64.b64encode(hashlib.sha256(body.encode('utf-8')).digest()).decode()


def main():
    html = PAGE.read_text(encoding='utf-8')
    want = f"script-src '{script_hash(html)}'"
    found = HASH_RE.findall(html)
    if len(found) != 1:
        sys.exit("No CSP meta tag with script-src 'sha256-...' found in index.html.")
    if found[0] == want:
        print('CSP hash is up to date.')
        return 0
    if '--check' in sys.argv:
        print('CSP hash is out of date: run python tools/csp_hash.py', file=sys.stderr)
        return 1
    PAGE.write_text(HASH_RE.sub(want, html), encoding='utf-8', newline='')
    print('CSP hash updated.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
