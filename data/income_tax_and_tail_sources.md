# Validation targets (CBDT / Parliament) and India's top-income tail

Compiled 2026-11-30. Status codes used throughout:

- **P**: a primary document I opened myself.
- **C**: a verbatim copy of a primary government document hosted by a third party (A2Z Taxcorp), which I opened. Check it against sansad.in before you cite it.
- **S**: a secondary report (news site or PRS) that cites the primary data. I did not open the primary document.
- **D**: derived by me from numbers I opened. The formula is shown.

## Access problem (read first)

incometaxindia.gov.in returns HTTP 403 to every automated fetch I tried: curl, PowerShell and WebFetch. The old `/Documents/Direct Tax Data/...` paths now return 404 even in a browser. The new site serves the CBDT statistics at the URLs below. I could not extract them; in a browser the PDF opens but has no text layer I could reach. **Download them manually**:

| Document | URL (as indexed) | Status |
|---|---|---|
| Income Tax Department Time Series Data, FY 2000-01 to 2024-25 (released 21 Nov 2025) | https://www.incometaxindia.gov.in/documents/d/guest/final-time-series-data-pdf | Found; it returned a 986,796-byte PDF in a browser session, but I could not read the text. NOT VERIFIED |
| Same, alternative path | https://www.incometaxindia.gov.in/documents/20117/6715095/Final-time-series-data.pdf/99b3f1e8-592e-c841-ee96-b4c3d7c31c25 | 403 |
| Income Tax Return Statistics AY 2023-24 (latest ITR-statistics volume found; Version 1.0) | old path https://incometaxindia.gov.in/Documents/Direct%20Tax%20Data/Approved-version-Income-Tax-Return-Statistics-for-the-AY-2023-24.pdf (404 now). An archived copy exists at web.archive.org, snapshot 20251209162951 | Not opened |
| Income Tax Return Statistics AY 2024-25 or AY 2025-26 | **No such publication found** in any search | n/a |

So the range-wise distribution of individual returns by GTI or returned income for AY 2024-25 or 2025-26 (part 1b) is **NOT VERIFIED**. The only range-wise items I could source are listed in 1c and in the secondary table further down.

---

## Part 1: Validation targets

### 1a. Persons filing returns, and zero-liability returns

| Year | Measure | Value | Unit | Status | Source |
|---|---|---|---|---|---|
| FY 2021-22 | Persons filing ITR (return filers) | 6,96,35,446 | persons | C | Lok Sabha Unstarred Q 3502, 10 Aug 2026, answer (e), p.3: https://a2ztaxcorp.net/wp-content/uploads/2026/08/LS-Increase-in-Direct-and-Indirect-Tax-Collections-10.08.2026.pdf |
| FY 2022-23 | Persons filing ITR | 7,40,10,269 | persons | C | same, p.3 |
| FY 2023-24 | Persons filing ITR | 8,09,03,315 | persons | C | same, p.3 |
| FY 2024-25 | Persons filing ITR | 8,56,34,289 | persons | C | same, p.3 |
| FY 2025-26 | Persons filing ITR | 8,66,82,347 | persons | C | same, p.3 |
| FY 2024-25 | Total ITRs filed, incl. updated returns | 9.19 crore | returns | P | PIB backgrounder "Income Tax Day 2025", p.1 and "Income Tax Returns" section: https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/jul/doc2025724591301.pdf |
| FY 2024-25 | ITRs filed by individuals | 8.68 crore (8.13 crore in FY 2023-24) | returns | S | CAclubindia summary of the CBDT Time Series 2000-01 to 2024-25: https://www.caclubindia.com/news/cbdt-releases-time-series-data-for-fy-2000-01-to-fy-2024-25-direct-tax-collections-jump-to-rs-22-26-lakh-crore-25831.asp |
| AY 2024-25 | "Number of taxpayers" (filers plus persons with TDS/TCS but no return) | 12.13 crore; individuals more than 11.61 crore | persons | S | same CAclubindia page |
| FY 2024-25 (to 31 Dec 2024) | ITRs filed / ITRs with zero tax liability | 8,39,73,416 / 5,57,95,391 (66.4%) | returns | S | Lok Sabha reply, Feb 2025 (MoS Pankaj Chaudhary; question by Janardan Singh Sigriwal), via https://studycafe.in/83973416-filed-itr-out-of-which-55795391-filed-zero-tax-liability-itr-upto-december-2024-365622.html |
| FY 2024-25 (to 31 Dec) | Implied returns with positive tax liability | about 2.82 crore | returns | D | 8,39,73,416 − 5,57,95,391 = 2,81,78,025 |
| FY 2023-24 | ITRs with zero liability, as a share of ITRs | 5.50 crore of 8.09 crore (68.0%) | returns | S | same Lok Sabha reply as tabulated by https://www.capitalvia.com/explained/do-only-2-percent-indians-pay-income-tax-explained/ |
| AY 2023-24 (FY 2022-23 income) | Individuals filing; share with zero tax liability | 7.5 crore filed; 63% (4.7 crore) zero liability | persons | S | PRS Vital Stats "Direct Taxes in India", 23 Jul 2025, p.1, citing CBDT ITR Statistics AY 2023-24: https://prsindia.org/files/bills_acts/bills_parliament/2025/Vital_Stats-Direct_Taxes_in_India.pdf |
| FY 2025-26 | Taxpayers declaring NIL tax | 1,22,77,376 | persons | S | Taxscan, 24 Mar 2026, citing a Lok Sabha reply (question number not given): https://www.taxscan.in/top-stories/over-122-crore-taxpayers-in-nil-tax-bracket-in-fy-2025-26-govt-data-reveals-trends-1444185 |

**Count of individuals with positive tax liability, by AY (official): NOT VERIFIED.** The closest figure is the derived count of about 2.82 crore *returns* with positive liability for FY 2024-25 up to 31 December. It covers all filer types, not just individuals.

### 1b. Distribution by income range: NOT VERIFIED for AY 2024-25 and AY 2025-26

What I could obtain:

| Year | Range | Value | Status | Source |
|---|---|---|---|---|
| FY 2024-25 (filing year) | Individuals with income > ₹1 cr: ₹1-5 cr | 2,97,086 | S | CAclubindia, 8 Apr 2025, citing e-filing portal data: https://www.caclubindia.com/news/over-3-24-lakh-individuals-filed-itr-for-income-above-rs-1-crore-in-fy-2024-25-24742.asp |
| FY 2024-25 | ₹5-10 cr | 16,797 | S | same |
| FY 2024-25 | > ₹10 cr | 10,184 | S | same |
| FY 2024-25 | Total > ₹1 cr (individuals) | 3,24,067 | S | same |
| FY 2024-25 | All filer types > ₹1 cr | 4.68 lakh (3.89 lakh at ₹1-5 cr; 36,000 at ₹5-10 cr; 43,000 above ₹10 cr) | S | same |
| AY 2021-22 | Individuals with GTI ≥ ₹100 cr | 142 | C | Lok Sabha Unstarred Q 1274, 27 Jul 2026, answer (a)-(b), p.2: https://a2ztaxcorp.net/wp-content/uploads/2026/07/LS-Increasing-Number-of-Billionaires-27.09.2026.pdf (the year column is offset by one line in the PDF text; the values are in AY order) |
| AY 2022-23 | Individuals with GTI ≥ ₹100 cr | 301 | C | same |
| AY 2023-24 | Individuals with GTI ≥ ₹100 cr | 284 | C | same |
| AY 2024-25 | Individuals with GTI ≥ ₹100 cr | 415 | C | same |
| AY 2025-26 | Individuals with GTI ≥ ₹100 cr | 576 | C | same |
| AY 2023-24 | Taxpayers with taxable income ≤ ₹10 lakh | about 83.6% of 7.97 crore | S | Mint, as cited by capitalvia.com (above). Mint itself not opened |
| AY 2023-24 | Share of tax payable by range (0, 0-1.5L, 1.5-5L, 5-10L, 10-20L, 20-50L, 50L-1Cr, 1-5Cr, >5Cr) | chart only; no numbers in the text layer | S | PRS Vital Stats p.1 (figure sourced to CBDT ITR Statistics AY 2023-24) |

The full range table (returns, income and tax payable by range) for AY 2023-24 is in the CBDT ITR Statistics AY 2023-24 volume. A range table by financial year of filing, through FY 2024-25, is in the Time Series PDF. **Both need a manual download** (see the access table).

### 1c. Individuals declaring income above ₹1 crore (latest)

- **FY 2024-25 (filing year, mostly AY 2024-25 returns): 3,24,067 individuals** [S]. This is a CAclubindia report of department data; Business Today (25 Feb 2025) carries the same story. The official volume is not verified.
- Individuals with GTI ≥ ₹100 crore: **415 for AY 2024-25 and 576 for AY 2025-26** [C, LS Q 1274].

### 1d. Personal income tax attributable to individuals

There is **no official split of individuals versus HUFs, firms and others** in anything I could open. The official aggregate is "Non-Corporate Tax". The footnote in LS Q 3502 says it "includes taxes paid by individuals, HUFs, Firms, AoPs, BoIs, Local Authorities, Artificial [Juridical Persons]".

| FY | Corporate tax (₹ cr) | Non-corporate tax (₹ cr) | Others (₹ cr) | Net direct tax (₹ cr) | Status | Source |
|---|---|---|---|---|---|---|
| 2021-22 | 7,12,037 | 6,96,604 | 3,781 | 14,12,422 | C | LS Q 3502, Annex A |
| 2022-23 | 8,25,834 | 8,33,307 | 4,545 | 16,63,686 | C | same |
| 2023-24 | 9,11,055 | 10,44,726 | 4,385 | 19,60,166 | C | same |
| 2024-25 | 9,86,767 | 12,35,161 | 4,447 | 22,26,375 | C | same |
| 2025-26 (provisional) | 10,99,130 | 12,40,920 | 323 | 23,40,373 | C | same |

The rows were realigned from the PDF text layer, which scrambles the year column. The totals check: for 2021-22, 7,12,037 + 6,96,604 + 3,781 = 14,12,422.

The CBDT ITR Statistics volumes report "tax payable" by status (individual, HUF, firm, and so on), which gives an assessment-based individual share. That is not verified here because of the 403.

---

## Part 2: Top-income tail

### 2a. Inverted Pareto coefficients b and α = b/(b−1)

None of the three papers I opened prints a table of b or α for incomes. Chancel and Piketty (2017) mention "inverted Pareto beta coefficients curves", but only in figures. I computed **b(p) = (mean income above p) / (threshold at p)** from the papers' own threshold and average tables, then α = b/(b−1). All values below are **D**, built on **P** inputs.

**Bharti, Chancel, Piketty and Somanchi (2024)**, WIL Working Paper 2024/09, Table 2 "Income inequality in India, 2022-23" (PDF p.40). Basis: per-adult pre-tax national income, current 2022 INR; average ₹2,34,551. URL: https://wid.world/document/income-and-wealth-inequality-in-india-1922-2023-the-rise-of-the-billionaire-raj-world-inequality-lab-working-paper-2024-09/

| Group | Share (%) | Threshold (₹) | Average (₹) | b | α |
|---|---|---|---|---|---|
| Top 10% | 57.7 | 2,90,848 | 13,52,985 | 4.65 | 1.27 |
| Top 1% | 22.6 | 20,73,846 | 53,00,549 | 2.56 | 1.64 |
| Top 0.1% | 9.6 | 82,20,379 | 2,24,58,442 | 2.73 | 1.58 |
| Top 0.01% | 4.3 | 3,46,06,044 | 10,18,14,669 | 2.94 | 1.52 |
| Top 0.001% | 2.1 | 20,01,98,548 | 48,51,96,875 | 2.42 | 1.70 |

The PDF text layer shifts the columns. I aligned them using the "ratio to average" column: for example, 53,00,549 / 2,34,551 = 22.6. Top-1% shares by year from 1951 to 2022 are in Table B.1 (PDF p.71). Merge points for the tax tabulations are in Table B.2.

**Banerjee and Piketty**, "Top Indian Incomes, 1922-2000" (book-chapter version; the shorter version is WBER 2005, 19(1): 1-20), Table 1.1 "Top Indian incomes in 1999-2000" (PDF p.5). Basis: tax units, with average income set to 70% of national income per tax unit (₹25,670). URL: https://wid.world/www-site/uploads/2016/06/Banerjee_Piketty_Chapter1_2010.pdf

| Threshold | Threshold (₹) | Mean above (₹, D, weighted from the fractile rows) | b | α |
|---|---|---|---|---|
| P99 | 87,633 | 2,29,679 | 2.62 | 1.62 |
| P99.5 | 1,47,546 | 3,60,517 | 2.44 | 1.69 |
| P99.9 | 2,95,103 | 9,34,868 | 3.17 | 1.46 |
| P99.99 | 13,83,930 | 40,34,289 | 2.92 | 1.52 |

Check: the implied top-1% share is 2,29,679 / 25,670 × 1% = 8.95%. That matches the 8.95% stated in the text (footnote 13). The chapter also states "Pareto coefficients are locally very stable in India" (footnote 11).

**Chancel and Piketty (2017/2019)**, WID.world WP 2017/11, published as RoIW 65(S1): S33-S62 (2019). URL: https://wid.world/document/chancelpiketty2017widworld/. Table 3 (income levels and thresholds, 2014-15) is an image that does not render in the text layer. The text says the top 1% earns on average ₹2.9 million, 21 times the national average, in 2014-15 (p.22). The P99 threshold is not in the text, so **b cannot be computed. NOT VERIFIED.**

**WID.world series (variable `bptinc992j`, inverted Pareto-Lorenz coefficient, pre-tax national income, equal-split adults): NOT RETRIEVED.** The only machine-readable source is the bulk file https://wid.world/bulk_download/wid_all_data.zip, which is 819,884,358 bytes and was last modified 24 Nov 2026. I did not download it. The India file inside it, WID_data_IN.csv, would give b(p) for every percentile and year.

Summary for modelling, from the table-derived values above: α at the top 1% is about 1.6 (1.64 for 2022-23 and 1.62 for 1999-2000). Above the top 0.1%, α is about 1.5-1.6. b is roughly 2.4-3.2 across the top tail. The top-10% value (α ≈ 1.27, b ≈ 4.65) is not a Pareto-tail estimate: the distribution is far from Pareto at P90.

### 2b. Saving rates of top-income Indian households

| Source | Measure | Value | Status |
|---|---|---|---|
| PRICE ICE 360° survey 2016, reported in Mint, 5 Dec 2016 (P. Bhattacharya), p.1: https://www.price360.in/assets/img/uploads/2021/05/how-much-the-richest-1-earn-and-spend.pdf | Top 10% of households: share of disposable income / share of household savings | 29% / 44% | S (survey report) |
| same | Top 1%: share of income / share of savings | 6% / 12% | S |
| same | Aggregate household saving rate in the survey (surplus income, part of it used for non-financial investment) | 34% | S |
| derived | Implied saving rate of the top 10% | 34% × 44/29 ≈ **52%** of disposable income | D |
| derived | Implied saving rate of the top 1% | 34% × 12/6 ≈ **68%** | D |
| Chancel and Piketty (2017), §2.2.2, pp.14-15 | Survey-implied aggregate saving under income/consumption strategies A1 / A0 / A2 | ≈0% / ≈5% / ≈10%, versus about 30% in the national accounts. Adding tax-based top incomes under A0 gives an aggregate rate of "the same order of magnitude" (Appendix 5, chart only) | P |

Caveat: ICE 360° income is self-reported, and its top-1% average (₹66,627 per month) is far below the tax-based estimates. The derived rates should therefore be read as survey-based and indicative only. I found no peer-reviewed saving-rate-by-percentile estimate for India.

---

## Not verified / gaps

1. The CBDT range-wise distribution of individual returns (returns, income, tax payable) for any AY after 2023-24. Even the AY 2023-24 table was not opened, because of the 403.
2. The official count of individuals (not returns) with positive tax liability for AY 2024-25 or AY 2025-26.
3. An official individual-only share of personal income tax. Only the "non-corporate" aggregate is official.
4. The WID b(p) time series for India.
5. Chancel and Piketty 2014-15 thresholds (in an image table).
6. Lok Sabha/Rajya Sabha copies marked C should be checked against sansad.in. sansad.in was reachable for one answer (LS AU166, 20 Jul 2026, LTCG: ₹72,249 cr for AY 2024-25 and ₹1,29,158 cr for AY 2025-26; https://sansad.in/getFile/lsapps/loksabhaquestions/annex/188/AU166_d5hsBP.pdf [P]).
