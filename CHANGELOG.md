# Changelog

Changes that move the simulator's results for the same settings. Share codes record the model version they were made with (from version 0.6). A link made with an older version still opens, with a notice that its numbers may differ.

## 0.7 (1 December 2026)

Income tax changes slightly for every scenario. Other results change only when you choose the new options.

- **Standard deduction for salaried earners only.** Each earner is salaried with the PLFS 2023-24 share of regular wage/salaried workers (47.5% urban, 12.7% rural); others get no standard deduction. Income tax under current law is ₹11.1 lakh crore (0.6: 11.0) and the Budget 2025 slab change costs about ₹1.08 lakh crore (0.6: 0.99). Under current law: Gini 0.435, poverty 1.8% (₹2,000 line).
- **Rural challenge.** The suggested solution no longer met its target (decile 3 gained +1.42%, target +1.5%). It now sets 100 days of work at ₹320 a day with PM-KISAN at zero (at least +1.79% on every population).
- **Wider uncertainty.** Each of the 16 alternative runs also takes its own pass-through (half to all of your setting) and, in about half the runs, price responses. The decile chart shows the range as whiskers.
- **New options (off by default, so default results are unchanged):**
  - Poverty line: illustrative ₹2,000 (default), half the median, or World Bank $3.00 or $4.20 a day (₹2,057 and ₹2,880 a month at survey-year prices). Under current law: 2.1% and 10.4%.
  - Taxes no control changes: corporation tax, taxes on petroleum products, state excise and electricity duty, ₹20.97 lakh crore in total. With them, the Gini of disposable income under current law is 0.416.
- **Sellers' share.** The Budget card shows how much of a GST or fuel-tax change is borne or kept by sellers when pass-through is below 100%.
- **My household.** Senior-citizen basic exemptions (old regime), capital gains (Sections 111A, 112A and 112), the old regime for earner 2, and a salaried or not choice for each earner. Capital gains and age are not in the country view.
- **Share codes (b5)** record the poverty line, the other-taxes option and the comparison scenario.

Sources: `data/coverage_sources.md`.

## 0.6 (30 November 2026)

Results change for every scenario. The main reasons are below.

- **Saving rates.** Saving now rises more steeply with spending, capped at 80% (was 50%). That gives an overall saving rate of about 33%, about 52% for the top 10% and 66% for the top 1%, close to survey estimates. Incomes of better-off households rise for the same spending.
- **Top-income correction.** The top 4% of households now follow a Pareto tail (α = 1.625), drawn at evenly spaced quantiles and oversampled 10 times. Previously the top 3% got random Pareto multipliers (α = 1.5). With the old method, income-tax revenue varied by about 40% between random seeds, so the calibration held for one seed only; it now varies by about 7%. α is calibrated so that individuals pay about ₹11 lakh crore of income tax (non-corporate tax was ₹12.41 lakh crore in 2025-26, including firms and HUFs). The 4% share is set so the Budget 2025 slab change costs about ₹1 lakh crore. α = 1.625 is close to published estimates for India's top 1% (about 1.6).
- **GST by item.** Each GST category is split into items using HCES 2023-24 item-group shares, and each item has its own rate now and before 22 September 2025. Medicines and stationery are now taxed. Tobacco is treated as unchanged by the September 2025 reform. A GST coverage factor is calibrated to the government's gross estimate of the reform's cost, about ₹93,300 crore: 54.7% of survey spending is treated as effectively bearing GST. Household GST falls from about ₹5.6 to ₹2.5 lakh crore, and the gains from GST 2.0 are about half as large as before. Details: `data/gst_items.md`.
- **"GST before Sept 2025" preset.** It now uses each item's old rate. Tobacco no longer rises from 28% to 40%.
- **Validation table.** It shows the gap and the type of each check. New independent checks:
  - individuals above ₹1 crore and ₹5 crore;
  - taxpayers under the 2024-25 rules;
  - the top 1% income share.
- **Uncertainty ranges.** Ranges come from 16 alternative populations, up from 4.
- **Pass-through and progressivity.** The model accepts separate pass-through for tax cuts and rises, and reports progressivity indices. The defaults are unchanged.

Headline effects under current law (main population):

| Measure | 0.5 | 0.6 |
|---|---|---|
| Income tax, ₹ lakh crore | 12.0 | 11.0 |
| Gini of disposable income | 0.434 | 0.435 |
| Household GST, ₹ lakh crore | 5.6 | 2.5 |
| GST 2.0, gain for the poorest decile | +1.19% | +0.68% |

## 0.5 (28 November 2026)

First public version.
