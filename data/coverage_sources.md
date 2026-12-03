# Sources for model 0.7 additions

Figures used for the salaried-earner split, the poverty lines and the taxes that no control changes. Checked 30 November – 1 December 2026. "Assumption" marks a number that is not a published figure.

## Salaried earners (standard deduction)

The standard deduction applies only to salary and pension income. Each model earner is salaried with probability equal to the share of workers in regular wage/salaried employment, from PLFS 2023-24 (usual status, ps+ss, persons):

| | Rural | Urban | All-India |
|---|---|---|---|
| PLFS 2023-24 (used) | 12.7% | 47.5% | 21.7% |
| PLFS 2024 | 13.1% | 48.1% | 22.4% |
| PLFS 2025 | 14.1% | 47.6% | 23.6% |

Source: MoSPI eSankhyiki PLFS API, indicator 4 (`https://api.mospi.gov.in/api/plfs/getData?indicator_code=4&...`). The 2023-24 call returns several values per area; the first is taken as all industries (it gives 21.7% all-India, matching press reports). 2023-24 is used to match the HCES survey year.

Check: of 7.28 crore income-tax returns for AY 2024-25 filed by 31 July 2024, 45.8% were ITR-1 (PIB, 2 August 2024, https://pib.gov.in/PressReleasePage.aspx?PRID=2040669). ITR-1 is an imperfect proxy for salaried filers (it includes pensioners and some other income; some salaried people file ITR-2). No CBDT count of salaried taxpayers was found. The model applies no income gradient to the salaried share.

## Poverty lines

| Line | ₹ per person per month (survey-year prices) | Working |
|---|---|---|
| Illustrative | 2,000 | Used since version 0.5 |
| Relative | half the median | Median disposable income per person in the comparison scenario |
| World Bank $3.00 a day | 2,057 | 3.00 × 19.469 × 365/12 × 186.86/161.35 |
| World Bank $4.20 a day | 2,880 | 4.20 × 19.469 × 365/12 × 186.86/161.35 |

- World Bank lines (June 2025 update, 2021 PPP): https://www.worldbank.org/en/news/factsheet/2025/06/05/june-2025-update-to-global-poverty-lines
- India's 2021 PPP conversion factor for household consumption, 19.469 LCU per international dollar (WDI PA.NUS.PRVT.PP): https://api.worldbank.org/v2/country/IND/indicator/PA.NUS.PRVT.PP?format=json
- CPI-Combined, all-India, general index, 2012=100 (MoSPI API `cpi/getCPIIndex`): calendar 2021 average 161.35; August 2023 – July 2024 (the HCES 2023-24 survey period) average 186.86.

The World Bank lines are meant for consumption. The model applies every line to disposable income, which is higher than spending, so its rates are not comparable with official or World Bank poverty estimates.

## Taxes no control changes

| Item | ₹ crore | Year | Source | How the household part is shared out |
|---|---|---|---|---|
| Corporation tax | 11,09,000 | 2025-26 RE | Budget at a Glance 2026-27, https://www.indiabudget.gov.in/doc/Budget_at_Glance/bag5.pdf | 80% capital income (saving as proxy), 20% salaried earners' income |
| Taxes on petroleum products | 6,20,904 | 2024-25 | PPAC, Contribution of Petroleum Sector to Exchequer, https://ppac.gov.in/prices/contribution-to-central-and-state-exchequer | 50% fuel and travel spending, 50% all spending (assumption) |
| State excise | 3,00,183 | 2024-25 RE | RBI, State Finances: A Study of Budgets of 2025-26, Appendix I | Tobacco, pan and intoxicants spending |
| Taxes and duties on electricity | 66,917 | 2024-25 RE | Same RBI table | 25% fuel and electricity spending, 75% all spending (assumption) |

Notes:

- **Corporation tax.** The 80/20 split follows the Tax Policy Center (Gale & Thorpe 2024: 60% of the base is excess returns, borne by shareholders; normal returns split evenly between labour and capital). CBO (2018) and JCT (2013) use 75/25. An Indian study of manufacturing firms, 2005–2019, finds capital bears 96.3% (Sankarganesh & Shanmugam, Madras School of Economics WP 234, 2022). The model assigns the whole tax to resident households, which overstates it: part falls on foreign and public-sector owners. CBDT's provisional 2025-26 net collection, ₹10,99,166 crore, was seen only in a reproduction of the CBDT table, so the Budget RE is used.
- **Petroleum products.** Centre: excise duty 2,76,562.9, cess on crude 18,559.1, NCCD on crude 1,196.6, customs 15,488.9. States: sales tax/VAT 3,09,096.7. GST on petroleum products (IGST, CGST, SGST: about ₹41,100 crore) is left out because the GST model covers GST. The 50/50 split is an assumption. The PPAC/CRIS sectoral study (2020-21) finds 96% of retail petrol goes to two-wheelers, private cars and SUVs, but only about 23% of retail diesel to cars, buses, taxis and three-wheelers; trucks take 64%. What reaches households through freight and other prices is spread over all spending. Source: https://ppac.gov.in/uploads/rep_studies/1666932000_ExecutiveSummarySectoralConsumptionStudy.pdf
- **State excise** covers all state excise, mostly alcohol. The model's households report ₹1.76 lakh crore a year on tobacco, pan and intoxicants, less than the ₹3.00 lakh crore of excise, because alcohol is under-reported in surveys. Allocating excise by reported spending therefore puts it mostly on tobacco and pan buyers, who are poorer: 4.5% of income in the poorest decile and 0.8% in the richest. Allocated over all spending instead, it is 2.9% and 1.5%. Treat the excise burden by decile as a range between these two (the methods paper reports both).
- **Electricity duty.** The 25% household-bill share is an assumption.

Each total is shared out so the model's total equals the published figure. The same amounts apply under both scenarios, so they change burdens, Gini and poverty levels, not the effect of a policy.
