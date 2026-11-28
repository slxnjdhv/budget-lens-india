# India old income-tax regime: rules, deduction take-up and regime choice (evidence file)

Compiled 2026-11-28. Every number is tagged as one of:

- **[PUB]**: published by an official or primary source, which I opened.
- **[DER]**: my own arithmetic on published figures. The method is given.
- **[ASM]**: an assumption. The evidence it rests on is named. Recalibrate it before using results for policy.

Rupee amounts use Indian notation: L = lakh (1,00,000) and Cr = crore (1,00,00,000).

---

## 1. Old-regime rules for FY 2025-26 (AY 2026-27), individuals under 60

All of the rules you listed check out against sources.

| Item | Rule | Status / source |
|---|---|---|
| Slabs | 0–2.5L nil; 2.5–5L 5%; 5–10L 20% (₹12,500 + 20% above 5L); >10L 30% (₹1,12,500 + 30% above 10L) | [PUB] incometax.gov.in, "Individual/Business-Profession" help page [R1] |
| Senior / very senior exemption limit | ₹3L (60–79) / ₹5L (80+). The higher limit is costed in Receipt Budget Annex-7 as a tax expenditure. | [PUB] R5 (mentions ₹3L); ₹5L is the standard rule and was not re-opened |
| Rebate u/s 87A | Up to ₹12,500, or the tax due if lower, for a resident with total income ≤ ₹5,00,000 | [PUB] R1; BDO (Jun 2026) [R4] |
| Standard deduction (salary/pension), s.16(ia) | ₹50,000 in the old regime (₹75,000 in the new regime from FY 2024-25). Capped at salary. | [PUB] BDO [R4]; Business Today (Aug 2025) on the Taxation Laws (Amendment) Bill 2025 clarification [R13] |
| 80C (+80CCC+80CCD(1), aggregate cap u/s 80CCE) | ₹1,50,000 | [PUB] R1, R2 |
| 80CCD(1B) (own NPS contribution, over and above 80C) | ₹50,000 | [PUB] R1, R2 |
| 80D health insurance | ₹25,000 for self, spouse and children, plus ₹25,000 for parents. Each rises to ₹50,000 if a senior citizen is covered. Preventive check-up of ₹5,000 is inside the cap. Maximum ₹1,00,000 in total. | [PUB] R1, R2 |
| 24(b) interest, self-occupied property | ₹2,00,000. No cap on let-out property, but the house-property loss that can be set off against other heads is capped at ₹2L. | [PUB] R1, R2 (set-off cap is standard law, not re-opened) |
| 80TTA savings interest (non-senior) | ₹10,000 | [PUB] R1, R2 |
| 80TTB deposit interest (seniors, replaces 80TTA) | ₹50,000 | [PUB] R1 |
| HRA exemption, s.10(13A) / Rule 2A | Least of three: (a) HRA received; (b) rent paid − 10% of salary; (c) 50% of salary in Mumbai, Kolkata, Delhi or Chennai, 40% elsewhere. "Salary" = basic + DA (retirement-counting) + turnover commission. Old regime only. | [PUB] Taxmann [R3]. **From tax year 2026-27 (Income-tax Act 2025, Schedule III + rule 279), Hyderabad, Pune, Ahmedabad and Bengaluru also get 50%.** |
| 80GG (rent, no HRA) | Not costed in detail here; it is in Annex-7 | [PUB] R5 |
| Surcharge (old regime) | 10% >₹50L, 15% >₹1Cr, 25% >₹2Cr, 37% >₹5Cr (the new regime caps it at 25%). Health and education cess 4%. | Standard Finance Act rates. **Not re-opened in this session; verify before coding.** |

Legal-transition note: from 1 April 2026 the Income-tax Act, 2025 replaces the 1961 Act. The new regime moves from s.115BAC to s.202. The old regime stays available as an opt-out, and the CBDT says there is no "sunset" date for it [R9, R10]. FY 2025-26 returns (AY 2026-27) are still filed under the 1961 Act.

New-regime parameters for FY 2025-26, used for the choice calculation in §4 (Budget 2025):

- Slabs: 0–4L nil, 4–8L 5%, 8–12L 10%, 12–16L 15%, 16–20L 20%, 20–24L 25%, >24L 30%.
- Standard deduction ₹75k.
- 87A rebate up to ₹60,000 for income ≤ ₹12L, with marginal relief. [PUB] BDO [R4] confirms the ₹60k / ₹12L rebate. The slabs are as per Finance Act 2025 and were not re-opened.

---

## 2. Published evidence on deductions

### 2a. CBDT Income Tax Return Statistics, AY 2023-24 (FY 2022-23). Latest edition found.

Source: [R6]. AY 2023-24 is the last year in which the **old regime was the default**, so it is the best available picture of old-regime claiming behaviour. **The publication does not tabulate Chapter VI-A deductions by section or by income range.** It gives counts and sums by range of Gross Total Income (GTI; before VI-A), Returned Income (after VI-A), salary, house property and so on. I searched for an AY 2024-25 edition of the ITR statistics and did not find one. The CBDT Time Series (to FY 2024-25) covers collections and taxpayer counts, not deductions [R18].

| Individuals, AY 2023-24 | Value | Tag |
|---|---|---|
| Individual returns analysed | 7,54,61,286 | [PUB] |
| Sum of GTI | ₹61,77,988.85 Cr | [PUB] Table 2.1 |
| Sum of returned income | ₹55,02,513.73 Cr | [PUB] Table 2.10 |
| **Implied total Chapter VI-A (+10A/10AA) deductions** | **₹6,75,475 Cr; ₹89,513 per return** | [DER] GTI − returned income (CBDT consistency Rule 5) |
| Returns with **negative house-property income** (mainly 24(b) self-occupied interest; captured for ITR-1/ITR-4 only) | 59,69,685 returns (7.9%), total −₹77,808.70 Cr, **average −₹1.30L** | [PUB] Table 2.3 |
| Returns with salary income > 0 | 3,79,64,804 (50.3%) | [DER] Table 2.2 (75.46M − 37.50M with zero salary) |
| Bunching: returned income in ₹4.5–5L | 2.42 Cr returns, against 1.25 Cr with GTI in that range | [PUB] Tables 2.1 and 2.10. This is strong evidence that deductions are used to reach the 87A ₹5L threshold. |

**Chapter VI-A by GTI band [DER].** I matched the GTI and returned-income distributions by rank, assuming people keep their rank after deductions and a uniform density within each bin. Script: `C:/Users/sulaxan/AppData/Local/Temp/claude/b15f09e42e5d5a86/1795b85f-1e9d-4676-8a76-f66daf15f65c/scratchpad/scripts/qm.py` (temporary location). These are averages over **all** filers in the band, claimants and non-claimants, and cover all VI-A sections including 80G and profit-linked deductions.

| GTI band | Returns | Avg GTI | Avg VI-A per return | VI-A % of GTI |
|---|---|---|---|---|
| ≤5L | 3.53 Cr | ₹3.64L | ₹25.7k | 7.1% |
| 5–10L | 2.75 Cr | ₹6.70L | ₹1.26L | 18.8% |
| 10–15L | 62.3 L | ₹12.05L | ₹1.88L | 15.6% |
| 15–25L | 36.2 L | ₹18.84L | ₹1.83L | 9.7% |
| 25–50L | 18.4 L | ₹33.87L | ₹1.74L | 5.1% |
| >50L | 7.4 L | ₹133.7L | ₹3.00L | 2.2% |

Caveats:

- The rank-preservation assumption is violated near the 5L threshold, so the ≤5L and 5–10L split is the least reliable.
- GTI ≈ gross salary − standard deduction − exempt allowances (HRA etc.) + other income. A GTI band is therefore lower than the same gross-salary band, by roughly the standard deduction plus HRA.
- In FY 2022-23 a minority used the optional new regime and claimed close to zero VI-A, so old-regime claimants' averages are slightly higher than shown.

### 2b. Receipt Budget, Annex-7 "Statement of Revenue Impact of Tax Incentives". Individuals/HUF, Table 7.

| Incentive (₹ Cr revenue impact) | FY 2022-23 (old default) [R7] | FY 2023-24 (new default) [R5] | FY 2024-25 projected [R5] |
|---|---|---|---|
| 80C | 1,02,557.01 | 49,317.85 | 55,729.17 |
| 80CCC | 445.64 | 127.07 | 143.59 |
| 80CCD (all sub-sections, incl. employer 80CCD(2), which the new regime also allows) | 14,999.41 | 16,173.08 | 18,275.58 |
| 80D | 12,719.50 | 9,742.00 | 11,008.46 |
| 80DD | 1,517.93 | 372.13 | 420.51 |
| 80DDB | 2,300.76 | 2,126.48 | 2,402.92 |
| 80E (education-loan interest) | 1,831.47 | 2,123.96 | 2,400.07 |
| 80EE / 80EEA (home-loan interest, extra) | 466.91 / 1,202.78 | 447.41 / 1,579.91 | 505.57 / 1,785.30 |
| 80G | 1,819.67 | 1,522.83 | 1,720.80 |
| 80GG | 1,766.74 | 770.49 | 870.65 |
| 80TTA | 2,705.02 | 1,077.81 | 1,217.92 |
| 80TTB | 4,148.86 | 1,189.12 | 1,343.71 |
| 87A rebate | 41,237.43 | 58,950.95 | 66,614.57 |
| **Total, individuals/HUF** | **1,96,678.95** | **1,52,006.28** | **1,71,767.09** |

Notes:

- These are [PUB] figures.
- **HRA (10(13A)), 24(b) and the standard deduction are not costed** in Annex-7. It covers Chapter VI-A, 87A and the senior exemption limits only.
- FY 2023-24 rows are based on 8,19,98,000 individual e-returns filed by 30 Nov 2025, of which 6,28,44,891 (**76.64%**) were under s.115BAC [R5].
- The FY 2022-23 rows are based on 7,74,07,645 returns [R7].
- The FY 2024-25 figures for FY 2023-24 were projected with a 13% GDP-growth factor; they are not observed.
- The 52% fall in the 80C revenue impact between FY 2022-23 and FY 2023-24 is a direct measure of how much claiming moved to the new regime.
- [DER] At an effective marginal rate of about 20–25% including the 87A interaction, the FY 2022-23 80C cost implies roughly ₹4–5 lakh Cr of 80C deductions, most of the ₹6.75 lakh Cr VI-A total in §2a. This is a rough consistency check only.

### 2c. Other claim-share evidence

- **Clear (ClearTax) ITR trend report, FY 2022-23, about 5M platform users, as reported by Business Today, 7 Aug 2023 [R8]:**
  - 85% of the platform's filers were in the old regime.
  - Among old-regime filers, 55% claimed the full ₹1.5L under 80C, 10% claimed ₹1–1.5L, 17% claimed up to ₹50k, and 10% claimed nothing. These shares add to 92%.
  - 50% claimed 80D; 20% claimed 80CCD(1B).
  - This is [PUB] but comes from a self-selected, online, mostly salaried sample. It is not national.
- **Government sources via ANI / Business Standard, Feb 2020 [R14]:** in FY 2018-19, 5.3 Cr of 5.78 Cr filers claimed total deductions below ₹2L. That is over 90% below ₹2L. I could not open the page (HTTP 403); the figure comes from the search snippet. **Unverified.**
- **No official source found** for the number of HRA claimants or the HRA amount exempted. I found no claimant count by section in any Parliament reply I could open; the sansad.in PDFs were unreachable.

---

## 3. Share of taxpayers choosing the old regime

| Return year | Old regime share | Source / tag |
|---|---|---|
| AY 2023-24 (FY 2022-23; old default) | ~85% of Clear users in the old regime. No official figure found. | [PUB, platform] R8 |
| AY 2024-25 (FY 2023-24; new default) | 28% at 31 Jul 2024: 2.01 Cr of 7.28 Cr ITRs in the old regime | [PUB] PIB, 2 Aug 2024 [R11] |
| AY 2024-25, fuller count | 23.36%: 1.92 Cr of 8.20 Cr individual e-returns by 30 Nov 2025 | [PUB] R5 |
| AY 2024-25, CBDT chair | 24% (ITR-1 to 4) / 25% (all) | [PUB] Business Today, 4 Feb 2026 [R9] |
| AY 2025-26 (FY 2024-25) | **12%** of ITR-1 to 4 filers; 14% of all taxpayers | [PUB] CBDT Chairman Ravi Agrawal [R9, R10] |
| AY 2025-26, presumptive (ITR-4) | ~3% | [PUB] R10 |
| **AY 2026-27 (FY 2025-26; after Budget 2025)** | **<3% of ITR-1 and <5% of ITR-2** returns | [PUB] CBDT Member Pallavi Agarwal, Bengaluru, reported 8 Sep 2026 [R12] |
| Expectation after Budget 2025 | ">90%" new regime | [PUB] CBDT Chairman, 2 Feb 2025 [R15] |

**No official breakdown by income band was found** in any source. The by-band numbers in §4 are [ASM].

---

## 4. Parameter table to code

**Concept.** These rows describe claiming behaviour conditional on **filing under the old regime**. They were calibrated mainly on FY 2022-23 behaviour, when nearly everyone was in the old regime: §2a totals, §2b mix, §2c shares. Shares are the fraction of filers in the band who claim. Average amounts are means **among claimants**. Bands are **gross salary**.

Recommended use:

1. Draw deductions for every person from this table.
2. Compute tax under both regimes.
3. Let people choose the cheaper one, with an inertia or friction term.
4. Calibrate that term to §3.

| Gross salary band | 80C share / avg | 80D share / avg | 80CCD(1B) share / avg | 24(b) self-occ. share / avg | 80TTA share / avg | HRA exemption share / avg | Other VI-A (80G, 80E, 80EEA, 80DDB…) avg per filer |
|---|---|---|---|---|---|---|---|
| <5L | 45% / ₹60k | 15% / ₹18k | 3% / ₹40k | 4% / ₹1.0L | 50% / ₹3k | 10% / ₹50k | ₹2k |
| 5–10L | 80% / ₹1.20L | 35% / ₹22k | 8% / ₹45k | 9% / ₹1.3L | 60% / ₹4k | 25% / ₹1.0L | ₹10k |
| 10–15L | 90% / ₹1.45L | 55% / ₹30k | 18% / ₹48k | 14% / ₹1.5L | 60% / ₹5k | 35% / ₹1.8L | ₹25k |
| 15–25L | 93% / ₹1.48L | 60% / ₹32k | 25% / ₹49k | 18% / ₹1.7L | 65% / ₹6k | 40% / ₹2.6L | ₹30k |
| 25–50L | 92% / ₹1.48L | 60% / ₹35k | 28% / ₹50k | 20% / ₹1.8L | 65% / ₹7k | 40% / ₹4.0L | ₹40k |
| >50L | 90% / ₹1.48L | 60% / ₹38k | 25% / ₹50k | 18% / ₹1.9L | 65% / ₹8k | 30% / ₹6.0L | ₹1.5L+ (80G, profit-linked) |

How each column was set (all cells are [ASM] unless noted):

- **80C.**
  - Overall level: Clear [R8] shows about 65% of old-regime filers claiming ≥₹1L and 55% claiming the full ₹1.5L.
  - Gradient by income: the 87A bunching in [R6], and the fact that the cap binds above about ₹10L.
  - Band totals (80C + 80D + 80CCD(1B) + 80TTA + other) were checked against the [DER] per-return VI-A in §2a:
    - 5–10L: ₹1.15L modelled against ₹1.26L derived.
    - 10–15L: ₹1.59L + other against ₹1.88L.
    - 15–25L: ₹1.76L against ₹1.83L.
    - 25–50L: ₹1.80L against ₹1.74L.
- **80D.** Clear reports 50% overall [R8]. Annex-7 shows 80D at about 6.5% of the individual tax expenditure total [R7]. The averages assume most claimants cover self and family only (≤₹25k), with a growing share also covering parents.
- **80CCD(1B).** Clear reports 20% [R8]. Claimants mostly sit at the ₹50k cap.
- **24(b).** The CBDT [PUB] figures are 7.9% of individual returns with house-property loss, averaging ₹1.30L [R6]. I spread these over the bands. The weighted average of the table is about 7.9% when weighted by AY 2023-24 band counts. The ITR-1/4-only capture of house-property losses means ITR-2/3 claimants are under-counted, so the shares in the higher bands may be low.
- **80TTA.** The FY 2022-23 cost of ₹2,705 Cr [R7] implies roughly ₹11–14k Cr of deductions at a 20–25% marginal rate. Most interest-earning filers claim small amounts, well below the ₹10k cap.
- **HRA.** **Pure assumption. There is no official claimant or amount data.** It is based on the Rule 2A formula (§1), typical salary structures (basic about 40–50% of gross, HRA about 40–50% of basic) and an assumed urban-renter share. This is the weakest column and the most decisive one for regime choice. Treat it as a calibration parameter.
- **Correlations to impose.** HRA and 24(b) are rarely both claimed for the same city. 80D, 80CCD(1B) and HRA are positively correlated with income and with each other.

**Breakeven deductions for the old regime to beat the new regime, FY 2025-26 [DER].**

- Measured beyond the ₹50k old-regime standard deduction.
- Cess and surcharge are ignored. Script: `C:/Users/sulaxan/AppData/Local/Temp/claude/b15f09e42e5d5a86/1795b85f-1e9d-4676-8a76-f66daf15f65c/scratchpad/scripts/be.py` (temporary location).

| Gross salary | Breakeven deductions |
|---|---|
| ₹7.5L | ₹2.0L |
| ₹10L | ₹4.5L |
| ₹12.75L | ₹7.25L |
| ₹15L | ₹5.44L |
| ₹20L | ₹7.09L |
| ≥₹25L | about ₹8.0L |

Above ₹50L, the old regime's higher surcharge (37% against 25%) pushes the breakeven higher still. Without HRA, the maximum deductions are 80C 1.5L + 80CCD(1B) 0.5L + 80D 0.25–1.0L + 24(b) 2.0L + 80TTA 0.1L ≈ ₹4.4–5.1L. That is why the old regime survives mainly among high-HRA renters and heavy home-loan payers.

**Old-regime share by band [ASM], for FY 2025-26 / AY 2026-27, to use as calibration targets:**

| Band | <5L | 5–10L | 10–15L | 15–25L | 25–50L | >50L | Overall target |
|---|---|---|---|---|---|---|---|
| Old regime share | 2% | 2% | 3% | 6% | 10% | 8% | ~3–5% |

Basis for these shares:

- The overall target is anchored on [PUB] figures: <3% of ITR-1 and <5% of ITR-2 [R12], and 12% for ITR-1 to 4 in AY 2025-26 [R9].
- Below about ₹12.75L, both regimes often give zero tax, so the choice is indifferent or driven by inertia. Above that, the breakeven deductions shown above are rarely reached.
- For FY 2023-24 and FY 2024-25 simulations, use a 23–25% and a 12–14% overall old-regime share respectively [PUB], with the band gradient scaled up.

---

## 5. References

- **R1.** Income Tax Department. "Individual / Business-Profession: tax slabs, rebate, deductions (AY 2026-27)." incometax.gov.in, accessed 2026-11-28. https://www.incometax.gov.in/iec/foportal/help/individual-business-profession
- **R2.** Income Tax Department. "Salaried Individuals for AY 2026-27." incometax.gov.in, accessed 2026-11-28. https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1
- **R3.** Taxmann. "HRA Exemption Calculation under Income-tax Act 2025." 2026. https://www.taxmann.com/post/blog/hra-exemption-calculation-income-tax-act-2025
- **R4.** BDO India (from Financial Express). "Income tax guide: How deductions, exemptions, and rebates work under old and new tax regimes." 19 Jun 2026. https://www.bdo.in/en-gb/news/2026/income-tax-guide-how-deductions,-exemptions,-and-rebates-work-under-old-and-new-tax-regimes
- **R5.** Ministry of Finance. Receipt Budget 2026-27, Annexure-7: "Statement of Revenue Impact of Tax Incentives under the Central Tax System: FY 2023-24 and 2024-25" (Table 7). 2026. https://www.indiabudget.gov.in/doc/rec/annex7.pdf
- **R6.** CBDT, Income Tax Department. "Income Tax Return Statistics, Assessment Year 2023-24 (Version 1.0)." Jun 2024. https://incometaxindia.gov.in/Documents/Direct%20Tax%20Data/Approved-version-Income-Tax-Return-Statistics-for-the-AY-2023-24.pdf. The site returns 403 to scripts; I used the Wayback Machine copy.
- **R7.** Ministry of Finance. Receipt Budget 2025-26, Annexure-7 (FY 2022-23 and 2023-24), Table 7. 2025. https://www.indiabudget.gov.in/budget2025-26/doc/rec/annex7.pdf
- **R8.** Dubey, N. "Old income tax regime with higher deductions remains more attractive for taxpayers than the new one" (Clear ITR trend report). Business Today, 7 Aug 2023. https://www.businesstoday.in/personal-finance/tax/story/old-income-tax-regime-with-higher-deductions-remains-more-attractive-for-taxpayers-than-the-new-one-393091-2023-08-07
- **R9.** Surabhi. "Taxpayers to get simplified income tax regime from April 1…" (interview with the CBDT Chairman). Business Today, 4 Feb 2026. https://www.businesstoday.in/personal-finance/tax/story/taxpayers-to-get-simplified-income-tax-regime-from-april-1-as-budget-proposals-new-i-t-act-come-into-play-514641-2026-02-04
- **R10.** The Pioneer (PTI). "88% of individual taxpayers have opted for new tax regime." 5 Feb 2026. https://dailypioneer.com/news/88-of-individual-taxpayers-have-opted-for-new-tax-regime
- **R11.** PIB, Ministry of Finance. "Record 7.28 crore ITRs filed for AY 2024-25…; 72% opted for new regime." 2 Aug 2024. https://pib.gov.in/PressReleasePage.aspx?PRID=2040669. Figures were confirmed through multiple reports of the release, not by opening the page itself.
- **R12.** A2Z Taxcorp (reporting a CBDT Member's speech). "Tax reforms drive 1.32 crore updated returns, Rs 16,083 crore additional tax: CBDT member." 8 Sep 2026. https://a2ztaxcorp.net/tax-reforms-drive-1-32-crore-updated-returns-rs-16083-crore-additional-tax-cbdt-member/
- **R13.** Business Today. "Government clarifies Rs 75,000 standard deduction in New Tax Regime for salaried employees." 13 Aug 2025. https://www.businesstoday.in/personal-finance/tax/story/government-clarifies-rs-75000-standard-deduction-in-new-tax-regime-for-salaried-employees-489253-2025-08-13. Known from search results only; not opened.
- **R14.** ANI / Business Standard. "Less than 10 pc of taxpayers claimed deduction over Rs 2 lakh in FY 2018-19." 2 Feb 2020. https://www.business-standard.com/article/news-ani/less-than-10-pc-of-taxpayers-claimed-deduction-over-rs-2-lakh-in-fy-2018-19-120020200828_1.html. Returned 403; the figure comes from the search snippet.
- **R15.** News On AIR. "Over 90% taxpayers may embrace new regime with new slabs: CBDT Chairman." 2 Feb 2025. https://www.newsonair.gov.in/over-90-taxpayers-may-embrace-new-regime-with-new-slabs-cbdt-chairman
- **R16.** ThePrint (PTI). "66 pc taxpayers opted for new ITR filing regime in current season: CBDT chairman." 24 Jul 2024. https://theprint.in/india/66-pc-taxpayers-opted-for-new-itr-filing-regime-in-current-season-cbdt-chairman/2189600
- **R17.** Factly. "Data: Deductions under section 80C and rebate under 87A accounted for more than 70% of the revenue foregone for individual taxpayers in 2022-23." https://factly.in/data-deductions-under-section-80c-and-rebate-under-87a-accounted-for-more-than-70-of-the-revenue-foregone-for-individual-taxpayers-in-2022-23. Known from search results only.
- **R18.** CA Club India. "CBDT releases Time Series Data for FY 2000-01 to FY 2024-25." https://www.caclubindia.com/news/cbdt-releases-time-series-data-for-fy-2000-01-to-fy-2024-25-direct-tax-collections-jump-to-rs-22-26-lakh-crore-25831.asp. Known from search results only.
- **R19.** "Break-even analysis for determining the most beneficial tax regime (old vs new) for salaried individuals in India: evidence from FY 2025-26 onwards." ResearchGate, 2025/26. https://www.researchgate.net/publication/402937248. Not opened.

**Gaps.**

- No NIPFP, ICRIER, RBI or World Bank paper with deduction claims by income band, or with a model of old-versus-new regime choice, turned up in my searches.
- The CBDT has never published HRA or 24(b) claims by section, as far as I found.
- The best route to better data is an RTI request, or a request to the CBDT for anonymised ITR micro-data covering Schedule VI-A by GTI range.
