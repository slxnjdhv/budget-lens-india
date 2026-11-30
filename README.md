# Budget Lens India

An open-source simulator of Indian income tax, GST, fuel taxes and welfare schemes. Change a policy and see who gains, who loses, and what it costs the government, by income decile, with uncertainty ranges. Available in English and Hindi.

Created by Dr Sulaxan Jadhav.

## Run it

Open `budget-lens/index.html` in a browser. It needs no account or installation. To see the "Latest official numbers" panel, serve the folder over the web (GitHub Pages, or `python -m http.server` inside `budget-lens/`), because browsers block reading `data/live.json` from a file opened directly.

## How it works

- 6,000 model households calibrated to MoSPI's HCES 2023-24 published tables, scaled to 142 crore people, with a top-income correction calibrated to income-tax collections.
- Union Budget 2025-26 income-tax rules (new regime, and the old regime with deductions; each earner pays under the cheaper one), surcharge with marginal relief, and GST rates from 22 September 2025.
- Economy-wide effects (GDP, jobs, prices) from published Indian multipliers, and the latest official CPI, unemployment and industrial-output figures from MoSPI, refreshed monthly.
- Free grain (PDS), MGNREGA, PM-KISAN and new cash transfers.
- Optional behavioural responses (price elasticities) and partial pass-through of tax changes to prices.
- A validation panel compares model results with published figures.

The full method is listed inside the app (Economist view). A methods paper is in preparation.

## Repository layout

| Folder | Contents |
|---|---|
| `budget-lens/` | The simulator (single HTML file) |
| `data/` | Published figures used for calibration, and notes on data sources |
| `tools/` | Scripts, such as importing reviewed Hindi translations |

After editing the script in `budget-lens/index.html`, run `python tools/csp_hash.py` to update the page's security policy; otherwise the page will not run, and the Checks workflow will fail.

## Licence

Code: GNU AGPL-3.0 (see LICENSE). Name: see TRADEMARKS.md. Data credits: see NOTICE.

## Cite

Jadhav, Sulaxan (2026). *Budget Lens India: an open microsimulation model of Indian taxes and transfers*. Version 0.6. DOI to be added on first release.

Changes that move results are listed in [CHANGELOG.md](CHANGELOG.md).
