"""Fetch the latest official numbers for Budget Lens and save them to budget-lens/data/live.json.

Run by hand:   python tools/refresh_live.py
On a schedule: .github/workflows/refresh-data.yml (GitHub Actions)

Source: MoSPI public API (api.mospi.gov.in), no key needed; parameters documented in
github.com/nso-india/esankhyiki-mcp/swagger. Attribution: MoSPI / National Statistics Office.
Fails soft: if a source cannot be fetched, the last good copy in live.json is kept.
"""
import datetime as dt
import json
import pathlib
import sys
import time
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / 'budget-lens' / 'data' / 'live.json'
API = 'https://api.mospi.gov.in/api/'
UA = 'Mozilla/5.0 (compatible; BudgetLensDataRefresh/1.0; open-source policy simulator)'
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']


def get(path):
    req = urllib.request.Request(API + path, headers={'User-Agent': UA, 'Accept': 'application/json'})
    with urllib.request.urlopen(req, timeout=40) as resp:
        data = json.loads(resp.read().decode('utf-8'))
    time.sleep(1.0)  # keep the request rate low
    return data.get('data', []) if isinstance(data, dict) else []


def recent_months(n):
    """(year, month_number) pairs for the last n months, newest first."""
    today = dt.date.today()
    y, m = today.year, today.month
    out = []
    for _ in range(n):
        out.append((y, m))
        m -= 1
        if m == 0:
            y, m = y - 1, 12
    return out


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def fetch_cpi():
    series, latest = [], None
    for y, m in recent_months(15):
        rows = get(f'cpi/getCPIData?base_year=2024&series=Current&year={y}&month_code={m}&limit=40&Format=JSON')
        gen = {r['sector'].lower(): {'index': num(r['index']), 'inflation': num(r['inflation'])}
               for r in rows if r.get('division') == 'CPI (General)'}
        if not gen:
            continue
        series.append({'year': y, 'month': MONTHS[m - 1], 'inflation': gen.get('combined', {}).get('inflation')})
        if latest is None:
            divisions = [{'division': r['division'], 'index': num(r['index']), 'inflation': num(r['inflation'])}
                         for r in rows if r.get('sector') == 'Combined' and r.get('code') and r.get('group') is None]
            latest = {'year': y, 'month': MONTHS[m - 1], 'general': gen, 'divisions': divisions}
        if len(series) >= 12:
            break
    if not latest:
        raise RuntimeError('no CPI data')
    return {'label': 'Consumer price inflation, CPI (base 2024), All India', 'latest': latest, 'series': list(reversed(series))}


def fetch_unemployment():
    pts = []
    for y in sorted({y for y, _ in recent_months(15)}):
        rows = get(f'plfs/getData?indicator_code=3&frequency_code=3&year={y}&state_code=99&sector_code=3&gender_code=3&age_code=1&limit=50&Format=JSON')
        for r in rows:
            if r.get('month') in MONTHS:
                pts.append({'year': int(r['year']), 'month': r['month'], 'value': num(r['value'])})
    pts.sort(key=lambda p: (p['year'], MONTHS.index(p['month'])))
    if not pts:
        raise RuntimeError('no PLFS data')
    return {'label': 'Unemployment rate, current weekly status, age 15+, All India (PLFS monthly), %', 'latest': pts[-1], 'series': pts[-12:]}


def fetch_iip():
    pts = []
    for y in sorted({y for y, _ in recent_months(15)}):
        rows = get(f'iip/getIipData?base_year=2022-23&frequency=Monthly&type=General&year={y}&limit=50&Format=JSON')
        for r in rows:
            if r.get('month') in MONTHS:
                pts.append({'year': int(r['year']), 'month': r['month'], 'index': num(r['index']), 'growth': num(r['growth_rate'])})
    pts.sort(key=lambda p: (p['year'], MONTHS.index(p['month'])))
    if not pts:
        raise RuntimeError('no IIP data')
    return {'label': 'Index of Industrial Production, general (base 2022-23), growth %', 'latest': pts[-1], 'series': pts[-12:]}


def load_existing():
    """Last good copy, or an empty structure if the file is missing or damaged."""
    try:
        live = json.loads(OUT.read_text(encoding='utf-8'))
        if isinstance(live, dict) and isinstance(live.get('sources'), dict):
            return live
    except (OSError, ValueError):
        pass
    return {'sources': {}}


def main():
    live = load_existing()
    live['sources'] = {k: v for k, v in live['sources'].items() if k in ('cpi', 'unemployment', 'iip')}
    now = dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')
    ok, changed, failed = 0, False, []
    for key, fn in (('cpi', fetch_cpi), ('unemployment', fetch_unemployment), ('iip', fetch_iip)):
        try:
            res = fn()
            ok += 1
            old = live['sources'].get(key, {})
            old_data = {k: v for k, v in old.items() if k != 'fetched_at'}
            if old_data != res:
                # Dates move only when the figures change, so "last refreshed" stays truthful
                # and the scheduled job makes no commit when nothing is new.
                res['fetched_at'] = now
                live['sources'][key] = res
                changed = True
                print(f'[{key}] new data: {res["latest"].get("month")} {res["latest"].get("year")}')
            else:
                print(f'[{key}] unchanged: {res["latest"].get("month")} {res["latest"].get("year")}')
        except Exception as exc:
            failed.append(key)
            print(f'[{key}] failed, keeping last good copy: {exc}', file=sys.stderr)
    if changed or not OUT.exists():
        live['updated_at'] = now
        live['attribution'] = 'Ministry of Statistics and Programme Implementation (MoSPI) / National Statistics Office, Government of India. Fetched from api.mospi.gov.in.'
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(live, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    if failed:
        print('WARNING: could not refresh: ' + ', '.join(failed), file=sys.stderr)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
