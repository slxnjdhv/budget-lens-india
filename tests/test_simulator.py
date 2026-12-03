"""Regression tests for Budget Lens India (budget-lens/index.html).

They open the real page in headless Chromium and check the tax rules against hand-worked figures, the
model's invariants and calibration targets, and the page's behaviour (share links, keyboard use, phone
layout, both languages, downloads).

Run:  pip install -r tests/requirements.txt && python -m playwright install chromium && python -m pytest tests
"""
import pathlib

import pytest
from playwright.sync_api import sync_playwright

PAGE = (pathlib.Path(__file__).resolve().parents[1] / 'budget-lens' / 'index.html').as_uri()
L = 100_000


@pytest.fixture(scope='module')
def browser():
    with sync_playwright() as p:
        try:
            b = p.chromium.launch()
        except Exception:  # no bundled Chromium: fall back to an installed Chrome
            b = p.chromium.launch(channel='chrome')
        yield b
        b.close()


def open_page(browser, hash_='', width=1366, storage=None):
    ctx = browser.new_context(viewport={'width': width, 'height': 900}, accept_downloads=True)
    page = ctx.new_page()
    page.errors = []
    page.on('pageerror', lambda e: page.errors.append(str(e)))
    if storage:
        page.add_init_script('(' + storage + ')()')
    page.goto(PAGE + hash_)
    page.wait_for_function('typeof last !== "undefined" && last !== null')
    return page


@pytest.fixture
def page(browser):
    pg = open_page(browser)
    yield pg
    assert pg.errors == [], pg.errors
    pg.context.close()


def js(page, code):
    return page.evaluate(code)


# ---------- Tax rules against hand-worked figures (Budget 2025-26) ----------

NEW_REGIME = [  # gross salary income -> tax including cess
    (12.75 * L, 0),
    (13 * L, 26_000),            # 87A marginal relief: 25,000 + 4% cess
    (20.75 * L, 208_000),
    (50.75 * L, 1_123_200),
    (50.85 * L, 1_133_600),      # surcharge marginal relief at ₹50 lakh
    (100.75 * L, 2_951_520),     # 15% surcharge at ₹1 crore taxable
]


@pytest.mark.parametrize('gross,want', NEW_REGIME)
def test_new_regime(page, gross, want):
    assert round(js(page, f'MODEL.incomeTax({gross}, CURRENT_LAW.tax)')) == want


def test_no_standard_deduction_without_salary(page):
    # ₹13 lakh of business income: taxable 13 lakh, slab tax 75,000, marginal relief does not bind.
    assert round(js(page, f'MODEL.incomeTax({13 * L}, CURRENT_LAW.tax, {{ salaried: false }})')) == 78_000


@pytest.mark.parametrize('gross,ded,age,want', [
    (5.5 * L, 0, 'u60', 0),                 # taxable 5 lakh: 87A rebate
    (10 * L, 0, 'u60', 106_600),
    (10 * L, 2 * L, 'u60', 65_000),
    (10 * L, 0, 's60', 104_000),            # senior: exemption ₹3 lakh, (12,500 − 2,500 + 90,000) × 1.04
    (10 * L, 0, 's80', 93_600),             # super senior: exemption ₹5 lakh, 90,000 × 1.04
])
def test_old_regime(page, gross, ded, age, want):
    assert round(js(page, f'MODEL.incomeTaxOld({gross}, {ded}, true, {{ age: "{age}" }})')) == want


@pytest.mark.parametrize('gross,cg,want', [
    (10 * L, {'stcg': 1 * L}, 20_800),                 # total within ₹12 lakh, but no rebate against 111A tax
    (0, {'ltcgEq': 2 * L}, 0),                          # ₹1.25 lakh exempt, rest within unused basic exemption
    (20 * L, {'ltcgEq': 3.25 * L}, 218_400),           # slab tax 1,85,000 + 12.5% of ₹2 lakh, plus cess
    (0, {'stcg': 6 * L}, 41_600),                       # ₹4 lakh unused exemption, 20% of ₹2 lakh, plus cess
])
def test_capital_gains(page, gross, cg, want):
    o = '{ cg: ' + str({k: float(v) for k, v in cg.items()}).replace("'", '"') + ' }'
    assert round(js(page, f'MODEL.incomeTax({gross}, CURRENT_LAW.tax, {o})')) == want


def test_tax_never_falls_as_income_rises(page):
    worst = js(page, '''(() => { let w = 0;
      for (const o of [undefined, { salaried: false }]) { let prev = 0;
        for (let g = 0; g <= 6e7; g += 2500) { const v = MODEL.incomeTax(g, CURRENT_LAW.tax, o); w = Math.max(w, prev - v); prev = v; } }
      let prev = 0; for (let g = 0; g <= 6e7; g += 2500) { const v = MODEL.incomeTaxOld(g, 0, true); w = Math.max(w, prev - v); prev = v; }
      return w; })()''')
    assert worst < 1e-6


# ---------- Model invariants and calibration ----------

def test_invariants(page):
    r = js(page, '''(() => {
      const run = (b, n) => MODEL.run(POP, b, n, CURRENT_LAW.gst, DEFAULT_ASSUME);
      const same = run(CURRENT_LAW, CURRENT_LAW), ab = run(PRESETS[1].make(), CURRENT_LAW), ba = run(CURRENT_LAW, PRESETS[1].make());
      return { net: same.revenue.net, gain: same.gainShare, lose: same.loseShare, dg: same.gini.next - same.gini.base,
        ab: ab.revenue.net, ba: ba.revenue.net, sellers: same.sellers }; })()''')
    assert r['net'] == 0 and r['gain'] == 0 and r['lose'] == 0 and r['dg'] == 0 and r['sellers'] == 0
    assert abs(r['ab'] + r['ba']) < 1e-6


def test_calibration_targets(page):
    r = js(page, '''(() => {
      const run = (b, n) => MODEL.run(POP, b, n, CURRENT_LAW.gst, DEFAULT_ASSUME);
      const cl = run(CURRENT_LAW, CURRENT_LAW);
      return { it: cl.revenue.base.it, slab: -run(PRESETS[1].make(), CURRENT_LAW).revenue.net,
        gcut: -run(PRESETS[2].make(), CURRENT_LAW).revenue.net }; })()''')
    assert 10.0e5 <= r['it'] <= 12.5e5, r          # individuals' income tax about ₹11 lakh crore
    assert 0.85e5 <= r['slab'] <= 1.2e5, r          # Budget 2025 slab change about ₹1 lakh crore
    assert abs(r['gcut'] / 93_300 - 1) < 0.05, r    # September 2025 GST cuts about ₹93,300 crore


def test_simple_costs(page):
    r = js(page, '''(() => {
      const run = n => MODEL.run(POP, CURRENT_LAW, n, CURRENT_LAW.gst, DEFAULT_ASSUME);
      return { ubi: run(PRESETS.find(p => p.id === 'ubi').make()).revenue.delta.cash,
               kisan: run(PRESETS.find(p => p.id === 'kisan12').make()).revenue.delta.kisan }; })()''')
    assert abs(r['ubi'] / (0.5 * 1.42e9 * 6000 / 1e7) - 1) < 0.05   # ₹500 a month to half of 142 crore people
    assert 50_000 < r['kisan'] < 70_000                              # one more ₹6,000 to about 10 crore households


def test_sellers_share(page):
    r = js(page, '''(() => {
      const p = clone(CURRENT_LAW); p.gst.services = 28;
      const run = A => MODEL.run(POP, CURRENT_LAW, p, CURRENT_LAW.gst, Object.assign(clone(DEFAULT_ASSUME), A));
      const none = run({ pass: 0 }), full = run({ pass: 100 });
      return { noneNet: none.revenue.net, noneSellers: none.sellers, noneWorse: none.loseShare, fullSellers: full.sellers }; })()''')
    assert abs(r['noneSellers'] - r['noneNet']) < 1          # nothing reaches prices: sellers bear all of it
    assert r['noneWorse'] == 0
    assert abs(r['fullSellers']) < 1


def test_poverty_lines_and_other_taxes(page):
    r = js(page, '''(() => {
      const out = {};
      for (const k of Object.keys(MODEL.POVERTY_LINES)) {
        const x = MODEL.run(POP, CURRENT_LAW, CURRENT_LAW, CURRENT_LAW.gst, Object.assign(clone(DEFAULT_ASSUME), { pov: k }));
        out[k] = [x.povertyLine, x.poverty.base];
      }
      const o = MODEL.run(POP, CURRENT_LAW, CURRENT_LAW, CURRENT_LAW.gst, Object.assign(clone(DEFAULT_ASSUME), { other: true }));
      const want = MODEL.OTHER_TAXES.items.reduce((s, it) => s + it.crore * it.household, 0);
      return { lines: out, other: o.otherTaxes ? o.otherTaxes.total : 0, want, net: o.revenue.net, gini: o.gini.base }; })()''')
    for k, (line, share) in r['lines'].items():
        assert line > 0 and 0 <= share < 1, (k, line, share)
    assert r['lines']['ill'][0] == 2000
    assert abs(r['other'] - r['want']) <= max(1, 1e-6 * r['want'])   # allocations add up to the published totals
    assert r['net'] == 0 and 0 < r['gini'] < 1


def test_every_challenge_has_a_working_solution(page):
    page.click('#view-learn')
    for cid in ['pov', 'prog', 'raise', 'gini', 'rural']:
        page.click(f'#solve-{cid}')
        assert page.inner_text(f'#ch-{cid} .badge') == 'Done', cid


# ---------- Page behaviour ----------

def test_no_raw_markup_or_bad_numbers(browser):
    pg = open_page(browser)
    for lang in ['en', 'hi']:
        pg.click(f'#lang-{lang}')
        pg.click('#mode-economist')
        for v in ['country', 'me', 'learn', 'report']:
            pg.click(f'#view-{v}')
            text = pg.inner_text('body')
            assert '[[' not in text, (lang, v)
            for bad in ['NaN', 'undefined', 'Infinity']:
                assert bad not in text, (lang, v, bad)
    assert pg.errors == []


def test_hindi_challenge_status(browser):
    pg = open_page(browser)
    pg.click('#lang-hi'); pg.click('#view-learn')
    status = pg.inner_text('#challenges')
    for word in ['Poverty', 'budget', 'Decile', 'worst']:
        assert word not in status


def test_share_link_round_trip_with_comparison(browser):
    pg = open_page(browser)
    code = js(pg, '''(() => { loadScenario({ params: PRESETS.find(p => p.id === 'rich').make(), assume: Object.assign(clone(DEFAULT_ASSUME), { pass: 60, pov: 'rel' }) });
      cmpId = 'fy25'; recompute(); return shareCode(); })()''')
    assert code.endswith('.fy25')
    p2 = open_page(browser, '#' + code)
    assert js(p2, '[activePreset, cmpId, assume.pass, assume.pov]') == ['rich', 'fy25', 60, 'rel']
    # a pinned comparison travels as its own code
    code2 = js(pg, '''(() => { const c = clone(CURRENT_LAW); c.kisan = 9000; pinned = { name: 'x', params: c }; cmpId = 'pinned'; recompute(); return shareCode(); })()''')
    p3 = open_page(browser, '#' + code2)
    assert js(p3, '[cmpId, pinned && pinned.params.kisan]') == ['pinned', 9000]
    for p in (pg, p2, p3):
        assert p.errors == []


def test_every_preset_code_round_trips(page):
    bad = js(page, '''PRESETS.filter(p => { const c = encodeScenario(p.make(), DEFAULT_ASSUME), d = decodeScenario(c);
      return !d || encodeScenario(d.params, d.assume) !== c; }).map(p => p.id)''')
    assert bad == []


def test_old_and_bad_links(browser):
    old = 'b4-75000-1200000-7-400000-0-800000-50-1200000-100-1600000-150-2000000-200-2400000-250-300-0-50-50-180-180-400-500-5-1-1000-50-6-285-50-6000-100-0-1-150000-m-6'
    pg = open_page(browser, '#' + old)
    assert js(pg, 'activePreset') == 'ubi'
    bad = open_page(browser, '#b5-garbage')
    assert bad.is_visible('#link-note')


def test_tab_out_of_slab_box_keeps_focus(page):
    page.click('#preset-current')
    page.focus('#slab-rate-2'); page.keyboard.press('Control+A'); page.keyboard.type('12'); page.keyboard.press('Tab')
    # focus moves on to the next control in the slab list (the row's remove button), not back to the page
    assert js(page, '!!document.activeElement.closest("#slabs") && document.activeElement.dataset.del === "2"')
    assert js(page, 'params.tax.slabs[2].rate') == 12
    page.focus('#slab-upto-1'); page.keyboard.press('Control+A'); page.keyboard.type('9'); page.keyboard.press('Tab')
    assert js(page, 'document.activeElement.id') == 'slab-rate-1'
    assert js(page, 'params.tax.slabs[1].upto') == 9 * L


def test_add_slab_changes_nothing_until_edited(page):
    page.click('#preset-current')
    for _ in range(3):
        page.click('#add-slab')
    assert js(page, 'params.tax.slabs[params.tax.slabs.length - 1].rate') == 30
    assert abs(js(page, 'last.revenue.net')) < 1


def test_clearing_a_box_does_not_apply_zero(page):
    page.click('#preset-current')
    page.fill('#std', '')
    assert js(page, 'params.tax.stdDeduction') == 75000
    page.locator('#std').blur()
    assert page.input_value('#std') == '75000'


def test_phone_chart_text_is_readable(browser):
    pg = open_page(browser, width=375)
    size = js(pg, '''(() => { const svg = document.querySelector('#dec-chart svg'), vb = svg.viewBox.baseVal.width;
      const fs = Math.min(...[...svg.querySelectorAll('text')].map(t => Number(t.getAttribute('font-size'))));
      return fs * svg.getBoundingClientRect().width / vb; })()''')
    assert size >= 9
    assert js(pg, 'document.documentElement.scrollWidth - window.innerWidth') <= 0


def test_my_household_second_earner_old_regime(browser):
    pg = open_page(browser)
    pg.click('#view-me')
    js(pg, '''(() => { me.earners = [0, 1500000]; me.p[1].c80 = 150000; me.p[1].other = 400000; saveMe(); renderMeInputs(); renderMe(); })()''')
    # earner 2: taxable 15 − 0.5 − 5.5 = ₹9 lakh under the old regime: (12,500 + 80,000) × 1.04 = 96,200
    assert '96,200' in pg.inner_text('#me-kpis')


def test_downloads(browser):
    pg = open_page(browser)
    pg.click('#mode-economist')
    with pg.expect_download() as d:
        pg.click('#dl-csv')
    path = d.value.path()
    text = pathlib.Path(path).read_text(encoding='utf-8')
    assert text.startswith('decile,') and '# scenario_code,b5-' in text
    pg.click('#view-report')
    with pg.expect_download() as d2:
        pg.click('#dl-report')
    assert d2.value.suggested_filename.endswith('.md')
