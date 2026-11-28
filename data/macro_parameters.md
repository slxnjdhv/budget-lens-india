# Macro parameters for the "economy-wide effects" panel (India)

Compiled 2026-11-28. These are published Indian estimates to use in a simple, transparent reduced-form calculation of GDP, employment and inflation effects. They do not come from a model, and the panel should present them as rough orders of magnitude.

**What "Verified" means:**
- **Yes:** the number was read in the primary source. The PDF or page was opened and the text or table checked.
- **Partly:** the number was read in a secondary report of the primary source, such as a press article quoting the report, or the primary source was only partly readable.
- **No:** the number was not checked against any source. It is either an assumption or a figure that could not be opened.

Derived values are calculations made here from verified inputs, and each is labelled "derived".

---

## 1. Parameter table

### 1A. Fiscal multipliers (change in GDP per ₹1 of fiscal change)

| Parameter | Value(s) | Horizon / notes | Source with URL | Verified |
|---|---|---|---|---|
| Capital expenditure multiplier, combined Centre + States (Bose & Bhanumurthy) | **2.45** impact; **4.80** cumulative | Impact is the end of the year of the shock. Cumulative covers 7 years. Structural macro-econometric model, shock in 2012-13, no fiscal-deficit constraint. Values are in **nominal** GDP. | Bose & Bhanumurthy (2013), NIPFP WP 125, Table 1: https://nipfp.org.in/media/documents/WP_2013_125.pdf ; NIPFP One Pager No. 002 (May 2014), which carries the cumulative values: https://www.nipfp.org.in/documents/2903/002-N_meFir4c.pdf ; journal version in *Margin* 9(4):379-401 (2015): https://econpapers.repec.org/RePEc:sae:mareco:v:9:y:2015:i:4:p:379-401 | Yes |
| Transfer payments multiplier (subsidies, pensions, other transfers) | **0.98** impact; **0.95** cumulative (7 yr) | Same model. Works through private consumption, with no crowding out found. | Same as above | Yes |
| Other revenue expenditure multiplier (government consumption net of transfers) | **0.99** impact; **0.96** cumulative (7 yr) | Same model | Same as above | Yes |
| GST (indirect tax) multiplier | **−1.08** impact | ΔY/ΔT_GST in nominal terms. Measured against total tax revenue the figure is −1.19, because other tax heads also fall. No deficit constraint. | Bose & Bhanumurthy (2013), Table 2 | Yes |
| Personal income tax multiplier | **−1.01** impact | Same | Same | Yes |
| Corporate tax multiplier | **−1.02** impact | Same | Same | Yes |
| Constrained case | Revenue expenditure multipliers can turn **negative** | Under an FRBM-type fiscal-deficit target, extra revenue spending crowds out capital spending. | Bose & Bhanumurthy (2013), pp. 23-25 | Yes (qualitative only) |
| Expenditure multipliers, combined government, SVAR (Jain & Kumar) | Aggregate expenditure 0.59 (impact = peak); revenue expenditure **0.37**; capital outlay **1.29** impact, **3.56** peak (year 4); non-defence capital outlay 1.81 impact, 5.88 peak (year 5) | Annual data, 1980-81 to 2011-12. "Peak" is the peak of the accumulated multiplier. | Jain & Kumar (2013), RBI WPS (DEPR) 07/2013: https://www.rbi.org.in/scripts/PublicationsView.aspx?id=15369 | Yes |
| Same, Centre vs States | Centre: revenue expenditure 0.19, capital outlay 0.39 impact / 0.85 peak. States: revenue expenditure **0.60**, capital outlay **2.13** impact / **7.61** peak (year 3) | State multipliers are larger than the Centre's. The "7.6" quoted in RBI Bulletins is this state capital-outlay peak. The Centre's revenue-expenditure peak (0.09) is printed below its impact value (0.19), which looks like a typo in the source. | Same | Yes |
| General government impact multipliers, SVAR, 1981-82 to 2019-20 | Total expenditure **0.72**; revenue expenditure **0.79**; revenue expenditure net of interest and subsidies **0.84**; capital expenditure **1.32** | Impact only, annual, Blanchard-Perotti identification | RBI *Report on Currency and Finance 2021-22*, Ch. II, Table II.1 (29 Apr 2022): https://www.rbi.org.in/scripts/PublicationsView.aspx?id=21036 | Yes |
| State-dependent multipliers, Centre, smooth-transition VAR (quarterly) | **Recession/slowdown:** capital expenditure 0.43 impact, **6.66** cumulative over 4 quarters, 3.41 peak; revenue expenditure 0.43 impact, 3.77 cumulative, 2.64 peak. **Expansion:** capital expenditure −0.13 impact, −0.44 cumulative; revenue expenditure −0.28 impact, −0.74 cumulative | Multipliers are large in slack and near zero or negative when the output gap is positive. | Same RCF 2021-22, Table II.2 | Yes |
| GIMF (DSGE) first-year real multipliers for India | Government investment **1.4**; government consumption **1.0**; transfers **0.2**; transfers to liquidity-constrained households 0.2; consumption tax **0.4** | Real GDP % response to a 1%-of-GDP shock. Over 10 years, investment rises to about 1.5, while consumption and transfers fall to about 0. Literature first-year averages cited: 0.7-0.9 for spending, 0.2-0.3 for revenue. | Tapsoba (2013), IMF WP/13/127, Table 2: https://www.imf.org/external/pubs/ft/wp/2013/wp13127.pdf | Yes |
| Social spending multiplier | **1.67** | Macro model linking human development, growth and distribution, 1990-2022. Impact or cumulative not stated in the abstract. | Bose & Banerjee (2025), NIPFP WP 436: https://econpapers.repec.org/RePEc:npf:wpaper:25/436 | Partly (abstract only) |
| SVAR expenditure multiplier ranges (recent) | Impact 0.23-1.85; cumulative 0.45-5.45 | Five expenditure categories | Mishra & Adiraju (2025), *Int. J. Economic Policy in Emerging Economies* 21(1):64-90: https://ideas.repec.org/a/ids/ijepee/v21y2025i1p64-90.html | Partly (search abstract; page not opened) |
| Public investment crowding (IMF) | ₹1 of public investment crowds out 0.60 / 0.31 / 0.17 of private investment after 1 / 2 / 3 years, with crowding-in at longer lags | | IMF WP/15/264: https://www.imf.org/external/pubs/ft/wp/2015/wp15264.pdf | No (search snippet only) |

### 1B. Marginal propensity to consume (MPC)

| Parameter | Value(s) | Horizon / notes | Source with URL | Verified |
|---|---|---|---|---|
| MPC out of a monthly unconditional cash transfer to women (Maharashtra Ladki Bahin, ₹1,500/month) | **≈0.90** | DiD on account-level bank data. "Spending" is measured as account withdrawals, which overstates consumption to some extent. Odisha Subhadra (₹10,000/yr in two instalments) raised spending by 28% (₹1,920), and the paper reports no separate clean MPC for it. | Ghosh & Shagishna K (July 2026), EAC-PM WP/52/2026: https://eacpm.gov.in/wp-content/uploads/2026/07/CBT-Working-Paper.pdf | Yes |
| Additional PDS (food) subsidy | Treated "wholly as a source of cash". Marginal propensity to consume **cereals** out of the subsidy ≈ 0, and total food spending does not rise. | Uses NSS data. Implication: a food-grain subsidy acts like an income transfer to the poor. | Balasubramanian (2015), HKUST IEMS WP 2015-16: https://iems.ust.hk/assets/publications/working-papers-2015/iemswp2015-16.pdf | Yes (abstract) |
| Unconditional transfer to landowners (heterogeneity) | Small and marginal farmers raised both consumption and borrowing. Large landholders raised only borrowing. No effect on landless labourers. | Quasi-experiment, effects after disbursement. No MPC is reported on the abstract page. | Shaw, Rathi & Chakrabarti (2025), *J. Economic Inequality*, doi:10.1007/s10888-025-09691-8: https://iima.ac.in/publication/consumption-and-borrowing-land-holding-inequality-and-effects-cash-transfers | Partly (abstract) |
| MPC assumed for GST/income-tax cut stimulus | 0.7 | Used by SBI Research for GST 2.0. Implies consumption gains of ₹1.98 lakh crore from about ₹85,000 crore of GST revenue loss, and ₹3.33 lakh crore from about ₹1 lakh crore of income-tax cut. These are simple Keynesian multipliers, so treat them as upper bounds. | SBI Research via Asianet Newsable (20 Aug 2025): https://newsable.asianetnews.com/business/sbi-report-gst-2-0-rationalisation-to-drive-rs-1-98-lakh-crore-boost-in-spending-articleshow-1k24e2g | Partly (press report) |
| Aggregate MPC from macro time series | 0.498 (1990-2020); household micro estimates are lower | | Kasturi & Sivakumar, Hull repository: https://hull-repository.worktribe.com/OutputFile/4461280 | No (page returned 403; search snippet only) |
| MPC by income quintile for India | **No published Indian quintile-wise MPC was found** | The values in Section 2 for middle and top groups are assumptions. | n/a | No |

### 1C. Employment

| Parameter | Value(s) | Horizon / notes | Source with URL | Verified |
|---|---|---|---|---|
| Aggregate employment elasticity of output | **0.18** arc and **0.20** point (1993-94 to 2011-12); **0.20** arc (1999-2000 to 2011-12); **0.06** arc (2004-05 to 2011-12) | NSSO EUS data. The Planning Commission's 12th Plan figure is 0.19 for 1999-2000 to 2009-10. | Misra & Suresh (2014), RBI WPS (DEPR) 06/2014, "Estimating Employment Elasticity of Growth for the Indian Economy": https://rbi.org.in/scripts/PublicationsView.aspx?id=15763 | Yes |
| Sectoral elasticities, 2004-05 to 2011-12 (Misra & Suresh, Table 5) | Agriculture **−0.41**; manufacturing **0.10**; construction **1.12**; trade/transport/hotels **0.13**; finance and real estate **−0.45**; other services **0.48** | Manufacturing point elasticity, 1993-94 to 2011-12, is 0.29. Organised manufacturing in the 2000s is 0.42-0.57. | Same | Yes |
| Sectoral elasticities, 1999-2000 to 2009-10 (Planning Commission, as cited) | Agriculture 0.04; manufacturing 0.09; construction 1.13; trade/transport 0.19; finance 0.66; other services 0.08 | | Same, Table 1 | Yes |
| Recent arc elasticity of employment to GVA (RBI-KLEMS) | 2011-12 to 2016-17: **0.008**; 2017-18 to 2023-24: **1.11** | The recent figure is pushed up by PLFS-measured growth in self-employment and unpaid family work after 2017-18, especially among women. It is not a reliable guide to the short-run response to a demand shock. | ORF Issue Brief (Apr 2025), Table 1: https://www.orfonline.org/research/growth-in-india-jobless-or-job-full-observations-from-empirical-data | Yes (ORF's table; KLEMS database itself not opened) |
| Total employment (RBI-KLEMS) | **64.33 crore** in 2023-24 (P); 59.67 crore in 2022-23; 47.50 crore in 2017-18 | | ORF Table 2, same URL. The same 64.33 crore figure appears in a March 2025 Lok Sabha reply, which could not be opened. | Yes (via ORF) |
| Nominal GVA / GDP | GVA ₹274.13 lakh crore (2023-24), ₹300.22 lakh crore (2024-25 PE). GDP ₹301.23 lakh crore (2023-24), ₹330.68 lakh crore (2024-25 PE) | Base 2011-12. A new 2022-23 base series is under way. | MoSPI Provisional Estimates press note (30 May 2025): https://www.mospi.gov.in/sites/default/files/press_release/NAD_PR_30may2025.pdf | Yes |
| Average workers per ₹ crore nominal GVA | **≈23.5** (2023-24) | **Derived:** 64.33 crore ÷ ₹274.13 lakh crore. The marginal figure is elasticity × average, so 0.2-0.4 × 23.5 ≈ 5-9 workers per extra ₹ crore of GVA. | Derived from the two rows above | Derived |
| MGNREGA general-equilibrium effects | Better NREGS implementation raised beneficiary household earnings by about 14% and cut poverty by 26%. 86% of the gain came from **non-programme** earnings, through higher private wages and employment. | Randomised reform in Andhra Pradesh. Supports a local multiplier above 1 for MGNREGA, but the paper reports no national multiplier. | Muralidharan, Niehaus & Sukhtankar (2023), *Econometrica* 91(4):1261-1295; NBER WP 23838: https://www.nber.org/papers/w23838 | Partly (abstract) |

### 1D. Inflation: CPI weights

| Parameter | Value(s) | Horizon / notes | Source with URL | Verified |
|---|---|---|---|---|
| CPI (Combined), base 2012: group weights (%) | Food & beverages **45.86**; pan, tobacco & intoxicants **2.38**; clothing & footwear **6.53**; housing **10.07**; fuel & light **6.84**; miscellaneous **28.32** | Weights from NSS 2011-12. The series was replaced in Feb 2026. | MoSPI CPI press release, 12 Feb 2026, p. 8 chart: https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/feb/doc2026212787501.pdf | Yes |
| CPI (Combined), **base 2024**: division weights (%) | Food & beverages **36.75**; paan, tobacco & intoxicants **2.99**; clothing & footwear **6.38**; housing, water, electricity, gas & other fuels **17.67**; furnishings & household maintenance **4.47**; health **6.10**; transport **8.80**; information & communication **3.61**; recreation, sport & culture **1.52**; education services **3.33**; restaurants & accommodation **3.35**; personal care, social protection & miscellaneous **5.04** | Released 12 Feb 2026. 12 COICOP-2018 divisions, 358 items, weights from HCES 2023-24, first index January 2026. Rural housing weight is 11.764. Item-level weights for petrol, diesel and LPG are published by MoSPI but were **not** retrieved. | Same press release, p. 8; FAQ Q24 | Yes |
| Treatment of free PDS grain in CPI 2024 | Free social transfers, such as free PDS grain and free electricity slabs, are **excluded** from CPI price compilation. Subsidised items enter at the price actually paid. | So expanding *free* grain does not lower measured CPI directly. A cut in a *positive* PDS price would. | MoSPI Expert Group Report on Comprehensive Updation of CPI (Jan 2026), paras 4.6.7.5-4.6.7.6: https://www.mospi.gov.in/uploads/Marquee/doc-3ee743c5-3e59-4e72-9955-9230961d8090.pdf | Yes |

### 1E. Inflation: GST pass-through

| Parameter | Value(s) | Horizon / notes | Source with URL | Verified |
|---|---|---|---|---|
| GST rate-cut pass-through to consumer prices (micro evidence) | **≈53%** (headline specification); 30% in an alternative specification | Karnataka GST returns, firm-product-month data. November 2017 cut from 28% to 18%, plus July 2018 cuts. Quantity elasticity −0.46 to −0.54. | Bachas, Bhering & Ghosh, "Equity vs Efficiency of Indirect Taxes: Evidence from a Large VAT Cut in India", NBER Public Economics meeting slides (16 Apr 2026): https://conference.nber.org/conf_papers/f232510/f232510.slides.pdf | Yes (slides) |
| GST 2.0 (22 Sep 2025): share of CPI basket affected | **≈11.4%** of the CPI-2012 basket | No bps estimate. RBI expected partial pass-through because of offsetting input-tax-credit and compensation-cess changes and price rigidity. FMCG items moved from 18% to 5% (CPI weight 3.5). | RBI Monetary Policy Report, Oct 2025, Table II.5: https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=23426 | Yes |
| GST 2.0: RBI FY26 CPI projection | Cut to **2.6%** from 3.1%, attributed to GST rationalisation and benign food prices | No separate GST bps figure | Same MPR / Oct 2025 MPC resolution | Partly |
| GST 2.0: SBI ex-ante estimate | **65-75 bps** (FY26-27): 25-30 bps from essentials assuming **60%** pass-through on food, plus 40-45 bps from services (Business Standard reports a 50% services pass-through assumption) | Ex ante | Onmanorama / Business Standard (4 Sep 2025): https://www.onmanorama.com/news/business/2025/09/04/gst-rate-rejig-inflation.html | Partly (press report) |
| GST 2.0: SBI realised estimate | **≈25 bps** over Sep-Nov 2025 (item by item; an earlier estimate was 85 bps); **≈35 bps** for full FY26 | Excludes extra e-commerce discounts | Tribune / ANI (13 Dec 2025): https://www.tribuneindia.com/news/business/gst-reforms-may-reduce-retail-inflation-by-35-basis-points-in-2025-26-sbi-report | Partly (press report) |
| GST 2.0: other ex-ante estimates | HSBC: about 100 bps at full pass-through, about 50 bps if partial. Bank of Baroda: 55-75 bps. Bernstein: about 25 bps | | Search-result summaries of Free Press Journal / Business Standard (Sep 2025) | No (articles not opened) |
| GST 2.0: actual CPI movement | CPI fell for durables (vehicles, ACs, tyres, appliances). Food, household and personal-care items saw *increases*, meaning incomplete pass-through for essentials. | Four months before vs four months after | Mukherjee & Badola (Mar 2026), NIPFP WP 444: https://econpapers.repec.org/RePEc:npf:wpaper:26/444 | Partly (abstract; no numbers) |
| GST introduction (July 2017): CPI effect | **≈+10 bps** (RBI item-level mapping). A dip-stick survey of 18 items (10.4% of CPI) found prices up about 0.8%. | Ex ante, direct effect | RBI Monetary Policy Report, Oct 2017, Box II.1: https://rbi.org.in/scripts/PublicationsView.aspx?id=18027 | Yes |
| GST introduction: IIMA ex-ante | Under the 5/12/18/28 slab structure, CPI impact was "very marginal". Range −0.29% to +1.74% for the 12/18 structure under minimum or maximum pre-GST rates. | Item-by-item, NSS 2011-12 weights | Morris, Pandey, Agarwalla & Agarwalla (2017), IIMA WP 2018-07-02: https://iima.ac.in/sites/default/files/rnpfiles/11139709152018-07-02.pdf | Yes |

### 1F. Inflation: fuel prices and fuel taxes

| Parameter | Value(s) | Horizon / notes | Source with URL | Verified |
|---|---|---|---|---|
| Crude oil → CPI headline | 10% rise in global crude → about **+20 bps** headline CPI (contemporaneous); coefficient 0.01 on the longer 2000-01 to 2023-24 sample. RBI QPM peak including second-round effects is about **30 bps**. | Excise and VAT changes on fuel have muted pass-through. Fuel & light weight is about 9% (CPI-2012 incl. petrol/diesel). | Kundu, Tewari & Bhattacharyya, "Revisiting the Oil Price and Inflation Nexus in India", RBI Bulletin (23 Jul 2025): https://www.rbi.org.in/scripts/bs_viewbulletin.aspx?Id=23516 | Yes |
| Pump price → CPI headline (direct effect) | ₹7.5/litre rise in petrol and diesel → about **36 bps** direct; ₹10/litre → about **48 bps** (Crisil, 2 Jun 2026). The RBI's June 2026 statement cites a 7.4% (petrol) and 8.4% (diesel) rise giving about 36 bps direct, with second-order effects to follow. | **Derived:** about 4.6 bps per 1% rise in pump prices, so the direct weight of petrol+diesel in CPI 2024 is about 4.5%. Treat as an approximation until MoSPI item weights are pulled. | Tribune (Crisil): https://www.tribuneindia.com/news/business/petrol-diesel-price-surge-may-lift-cpi-inflation-by-up-to-48-bps-rbi-likely-to-watch-spillover-risks-crisil/ | Partly (Crisil via press; the RBI June 2026 statement was not opened) |
| Fuel tax → pump price pass-through | **Not found** | Retail prices are effectively administered by oil marketing companies, and excise changes have historically passed through to pump prices almost one for one, sometimes absorbed by OMC margins. **Assumption: 1.0.** | n/a | No |

### 1G. CGE / input-output estimates of GST

| Parameter | Value(s) | Horizon / notes | Source with URL | Verified |
|---|---|---|---|---|
| Comprehensive GST, NCAER CGE (for the 13th Finance Commission) | GDP **+0.9 to +1.7%** (₹42,789 to ₹83,899 crore on 2008-09 GDP); exports **+3.2 to +6.3%**; imports **+2.4 to +4.7%**; real wages **+0.68 to +1.33%**; returns to land +0.42 to +0.82%; returns to capital +0.37 to +0.74%; overall price level **falls**; revenue-neutral GST rate 6.2-9.4% | Comparative-static NCAER/Michigan CGE with 2003-04 base data and fixed factor supplies. A one-time level effect, not a growth-rate effect. Earlier "2-2.5%" figures were preliminary. | NCAER (Dec 2009), "Moving to Goods and Services Tax in India: Impact on India's Growth and International Trade": https://fincomindia.nic.in/asset/doc/commission-reports/13th-FC/reports/report28.pdf | Yes |
| GST 2.0 consumption boost (top-down, not CGE) | SBI: ₹1.98 lakh crore (about 0.6% of consumption); about 1.6% of GDP when combined with the FY26 income-tax cut. Antique: ₹2.8 trillion (0.7% of GDP). Jefferies: about 0.6% of GDP (including income-tax and repo cuts). | MPC × multiplier arithmetic, not general equilibrium | SBI via Asianet (above); Antique/Jefferies via Business Standard search summaries | Partly / No |
| Product-level GST 2.0 analysis | Small, modest macro effects; luxury and demerit items see little relief | | Dun & Bradstreet GST Whitepaper 2025: https://www.dnb.co.in/files/reports/GST-Whitepaper-2025.pdf | No (not opened) |
| Recent peer-reviewed CGE of GST rate changes | **None found** | | n/a | n/a |

---

## 2. Recommended values for the panel

**How to use them:**
- **ΔGDP(₹) = Σ multiplier_i × Δinstrument_i(₹).** Present it as a share of nominal GDP (about ₹331 lakh crore in 2024-25; update yearly). Show year-1 ("impact") and "after 3-5 years" values separately.
- **Tax multipliers** are per ₹1 of revenue change, and their sign is negative: a tax cut raises GDP.
- The values below are **real-GDP multipliers**. They shade the nominal Bose & Bhanumurthy values toward the SVAR and DSGE estimates.
- **State of the economy:** add a "slack / normal / overheated" toggle. Multiply by about 1.3 in slack, 1.0 in normal times and 0.5 when overheated. The RBI STVAR estimates show near-zero or negative multipliers in expansion. The toggle scale factors are a judgement call, not an estimate.

| Parameter | Low | **Central** | High | Basis |
|---|---|---|---|---|
| Capital expenditure, year 1 | 0.4 | **1.3** | 2.5 | RBI RCF 1.32; Jain-Kumar 1.29; IMF 1.4; B&B 2.45 |
| Capital expenditure, cumulative 3-5 yr | 1.0 | **2.5** | 4.8 | Jain-Kumar peak 3.56; B&B 4.80; IMF about 1.5 |
| Revenue expenditure (government consumption), year 1 | 0.4 | **0.8** | 1.0 | RBI RCF 0.72-0.84; Jain-Kumar 0.37; B&B 0.99; IMF 1.0 |
| Revenue expenditure, cumulative | 0.0 | **0.6** | 1.0 | IMF decays to 0; B&B 0.96 |
| Cash transfers to poor (PM-KISAN, state cash transfers), year 1 | 0.3 | **0.9** | 1.2 | B&B 0.98; MPC about 0.9; IMF 0.2 is the floor |
| MGNREGA (wage spending) | 0.6 | **1.0** | 1.7 | Treated as a transfer to the poor plus local GE effects (MNS 2023); NIPFP social spending 1.67 is the high end |
| Food-grain subsidy (PDS) | 0.3 | **0.7** | 1.0 | Acts like cash (Balasubramanian); part leaks into procurement and storage costs, so set below cash transfers |
| Personal income tax, per ₹ of revenue | −0.2 | **−0.5** | −1.0 | B&B −1.01 (nominal); literature revenue average 0.2-0.3 (IMF); payers are the top decile with low MPC |
| Corporate tax | −0.2 | **−0.5** | −1.0 | B&B −1.02 |
| GST / indirect tax, per ₹ of revenue | −0.3 | **−0.7** | −1.1 | IMF consumption tax 0.4; B&B −1.08 |
| Fuel taxes, per ₹ of revenue | −0.3 | **−0.6** | −1.0 | Treated as an indirect tax; part of the burden falls on imports and firms |

**MPC by group.** This is only needed if transfer multipliers are scaled by the incidence of a measure, using multiplier ≈ transfer multiplier × MPC_group ÷ 0.9.

| Group | Low | **Central** | High | Basis |
|---|---|---|---|---|
| Bottom 40% / targeted transfer recipients | 0.75 | **0.9** | 1.0 | EAC-PM 2026 (0.90) |
| Middle 40% | 0.5 | **0.7** | 0.8 | SBI assumption 0.7. **Unverified assumption.** |
| Top 20% / income-tax payers | 0.2 | **0.4** | 0.6 | **Unverified assumption.** Below the aggregate macro MPC of about 0.5 (unverified). |

**Employment.**

| Parameter | Low | **Central** | High | Basis |
|---|---|---|---|---|
| Employment elasticity of GVA (aggregate) | 0.1 | **0.3** | 0.6 | Misra-Suresh 0.06-0.20; KLEMS 2017-24 value of 1.1 treated as an outlier |
| Sector elasticities (central values) | | Agriculture **0.0**; manufacturing **0.2**; construction **1.0**; trade, transport and hotels **0.2**; finance and real estate **0.2**; other services **0.5** | | Misra-Suresh / Planning Commission |
| Average workers per ₹ crore GVA | 21 | **23.5** | 24 | Derived; update with KLEMS each year |
| Jobs per extra ₹ crore GVA (elasticity × average) | 2.4 | **7** | 14 | Derived. Report as "job-years", not permanent jobs. |

**Inflation.** The CPI weight vector is base 2024: 36.75 / 2.99 / 6.38 / 17.67 / 4.47 / 6.10 / 8.80 / 3.61 / 1.52 / 3.33 / 3.35 / 5.04. Keep the base-2012 weights only for back-comparison.

| Parameter | Low | **Central** | High | Basis |
|---|---|---|---|---|
| GST *cut* pass-through to retail price | 0.3 | **0.5** | 0.8 | Bachas et al. 0.53 / 0.30; SBI 0.5-0.6; realised GST 2.0 effect of about 25-35 bps against 65-85 bps ex ante |
| GST *increase* pass-through | 0.6 | **0.8** | 1.0 | **Unverified assumption.** Pass-through of increases is usually higher; no Indian estimate found. |
| CPI effect of a GST change | | **Δp_item ≈ pass-through × Δt ÷ (1 + t_old)**, weighted by CPI item weight | | Mechanical. RBI 2017 and SBI 2025 used this method. |
| Fuel tax → pump price | 0.8 | **1.0** | 1.0 | **Unverified assumption** |
| Pump price → CPI, direct (bps per 1% rise in petrol+diesel price) | 3.5 | **4.5** | 5.0 | Derived from Crisil / RBI (36 bps for about 7.5-8%) |
| Indirect / second-round effect as a multiple of direct | 1.2 | **1.5** | 2.0 | RBI QPM peak 30 bps vs 20 bps contemporaneous for crude. **Rough.** |
| Free-grain expansion → measured CPI | 0 | **0** | 0 | MoSPI CPI-2024 excludes free transfers |
| Demand-pull (output gap → inflation) | | **Not researched**; set to 0 or flag | | No Indian Phillips-curve parameter was verified here |

**GST structural (CGE) effect.** This is for a comprehensive reform only, not small rate tweaks. Use GDP +0.9% (low) to +1.7% (high) as a one-time level effect (NCAER 2009). Do not apply it to marginal rate changes.

---

## 3. Caveats

1. Bose & Bhanumurthy multipliers are in **nominal** terms and are estimated without a deficit constraint. Under a binding FRBM target, revenue-spending multipliers can turn negative.
2. Most Indian multiplier estimates use data that end in 2011-12 or 2019-20. The RBI STVAR shows strong state dependence.
3. No Indian MPC by income quintile was found. The group MPCs for the middle and top are assumptions.
4. The EAC-PM MPC measures bank withdrawals, not consumption itself.
5. The KLEMS employment series for 2017-18 to 2023-24 reflects a structural shift in PLFS-measured self-employment. It is not a cyclical elasticity.
6. Petrol, diesel and LPG item weights in CPI 2024 were not retrieved. The 4.5% direct weight is derived from Crisil's and RBI's bps estimates.
7. GST 2.0 inflation estimates are mostly from bank research, reported in the press. No peer-reviewed pass-through estimate for 2025 was found.

---

## 4. References

1. Bose, S. & Bhanumurthy, N.R. (2013). *Fiscal Multipliers for India*. NIPFP Working Paper No. 125. https://nipfp.org.in/media/documents/WP_2013_125.pdf (verified)
2. Bose, S. & Bhanumurthy, N.R. (2014). *Fiscal Multipliers for India*. NIPFP One Pager No. 002, May 2014. https://www.nipfp.org.in/documents/2903/002-N_meFir4c.pdf (verified)
3. Bose, S. & Bhanumurthy, N.R. (2015). Fiscal Multipliers for India. *Margin: The Journal of Applied Economic Research* 9(4):379-401. doi:10.1177/0973801015598585. https://econpapers.repec.org/RePEc:sae:mareco:v:9:y:2015:i:4:p:379-401 (abstract verified)
4. Bose, S. & Banerjee, S. (2025). *Fiscal multipliers in India: A macro-model linking human development, growth and distribution*. NIPFP WP 436. https://econpapers.repec.org/RePEc:npf:wpaper:25/436 (abstract only)
5. Jain, R. & Kumar, P. (2013). *Size of Government Expenditure Multipliers in India: A Structural VAR Analysis*. RBI WPS (DEPR) 07/2013. https://www.rbi.org.in/scripts/PublicationsView.aspx?id=15369 (verified)
6. Reserve Bank of India (2022). *Report on Currency and Finance 2021-22*, Ch. II "Rebalancing Monetary and Fiscal Policies Post-Pandemic". https://www.rbi.org.in/scripts/PublicationsView.aspx?id=21036 (verified)
7. Tapsoba, S.J.-A. (2013). *Options and Strategies for Fiscal Consolidation in India*. IMF WP/13/127. https://www.imf.org/external/pubs/ft/wp/2013/wp13127.pdf (verified)
8. IMF (2015). *Crowding-Out or Crowding-In? Public and Private Investment in India*. WP/15/264. https://www.imf.org/external/pubs/ft/wp/2015/wp15264.pdf (not opened)
9. Mishra & Adiraju (2025). *Int. J. Economic Policy in Emerging Economies* 21(1):64-90. https://ideas.repec.org/a/ids/ijepee/v21y2025i1p64-90.html (not opened)
10. Ghosh, S.K. & Shagishna K (2026). *Unconditional Women Cash Transfer Programmes in India: Evidence from Maharashtra and Odisha*. EAC-PM WP/52/2026. https://eacpm.gov.in/wp-content/uploads/2026/07/CBT-Working-Paper.pdf (verified)
11. Balasubramanian, S. (2015). *Is the PDS Already a Cash Transfer? Rethinking India's Food Subsidy Policies*. HKUST IEMS WP 2015-16. https://iems.ust.hk/assets/publications/working-papers-2015/iemswp2015-16.pdf (abstract verified)
12. Shaw, A., Rathi, S. & Chakrabarti, A.S. (2025). Consumption and borrowing: Land-holding inequality and the effects of cash transfers. *J. Economic Inequality*. https://iima.ac.in/publication/consumption-and-borrowing-land-holding-inequality-and-effects-cash-transfers (abstract)
13. Kasturi & Sivakumar, MPC in India (Hull repository). https://hull-repository.worktribe.com/OutputFile/4461280 (not opened, 403)
14. Muralidharan, K., Niehaus, P. & Sukhtankar, S. (2023). General Equilibrium Effects of (Improving) Public Employment Programs: Experimental Evidence from India. *Econometrica* 91(4):1261-1295. https://www.nber.org/papers/w23838 (abstract)
15. Misra, S. & Suresh, A.K. (2014). *Estimating Employment Elasticity of Growth for the Indian Economy*. RBI WPS (DEPR) 06/2014. https://rbi.org.in/scripts/PublicationsView.aspx?id=15763 (verified)
16. Observer Research Foundation (2025). *Growth in India: Jobless or Job-full? Observations from Empirical Data*. Issue Brief, Apr 2025. https://www.orfonline.org/research/growth-in-india-jobless-or-job-full-observations-from-empirical-data (verified; uses RBI-KLEMS)
17. RBI. India KLEMS Database. https://www.rbi.org.in/Scripts/PublicationReportDetails.aspx?ID=1275 (not opened)
18. MoSPI (2025). Press Note on Provisional Estimates of Annual GDP 2024-25, 30 May 2025. https://www.mospi.gov.in/sites/default/files/press_release/NAD_PR_30may2025.pdf (verified)
19. MoSPI (2026). CPI (Base 2024=100) press release for January 2026, 12 Feb 2026. https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/feb/doc2026212787501.pdf (verified)
20. MoSPI (2026). *Expert Group Report on Comprehensive Updation of Consumer Price Index*, Jan 2026. https://www.mospi.gov.in/uploads/Marquee/doc-3ee743c5-3e59-4e72-9955-9230961d8090.pdf (verified)
21. Bachas, P., Bhering, D. & Ghosh, P. (2026). *Equity vs Efficiency of Indirect Taxes: Evidence from a Large VAT Cut in India*. NBER Public Economics meeting slides, 16 Apr 2026. https://conference.nber.org/conf_papers/f232510/f232510.slides.pdf (verified)
22. RBI (2025). *Monetary Policy Report*, October 2025. https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=23426 (verified, Table II.5)
23. RBI (2017). *Monetary Policy Report*, October 2017, Box II.1 "Impact of GST on CPI Inflation". https://rbi.org.in/scripts/PublicationsView.aspx?id=18027 (verified)
24. Mukherjee, S. & Badola, S. (2026). *GST 2.0: Do Lower Tax Rates Translate into Lower Consumer Prices?* NIPFP WP 444. https://econpapers.repec.org/RePEc:npf:wpaper:26/444 (abstract)
25. Morris, S., Pandey, A., Agarwalla, S. & Agarwalla, A. (2017). *Impact of the Proposed GST on the Consumer Price Index in India*. IIMA WP 2018-07-02. https://iima.ac.in/sites/default/files/rnpfiles/11139709152018-07-02.pdf (verified)
26. SBI Research, GST and CPI notes (Sep 2025, Dec 2025), as reported by Onmanorama (https://www.onmanorama.com/news/business/2025/09/04/gst-rate-rejig-inflation.html), Tribune (https://www.tribuneindia.com/news/business/gst-reforms-may-reduce-retail-inflation-by-35-basis-points-in-2025-26-sbi-report) and Asianet Newsable (https://newsable.asianetnews.com/business/sbi-report-gst-2-0-rationalisation-to-drive-rs-1-98-lakh-crore-boost-in-spending-articleshow-1k24e2g) (press reports; original SBI Ecowrap not opened)
27. Kundu, S., Tewari, S. & Bhattacharyya, I. (2025). Revisiting the Oil Price and Inflation Nexus in India. *RBI Bulletin*, July 2025. https://www.rbi.org.in/scripts/bs_viewbulletin.aspx?Id=23516 (verified)
28. Crisil (2026). *From pumps to prices* (June 2026), as reported by Tribune. https://www.tribuneindia.com/news/business/petrol-diesel-price-surge-may-lift-cpi-inflation-by-up-to-48-bps-rbi-likely-to-watch-spillover-risks-crisil/ ; report PDF: https://coalitiongreenwichuat.crisil.com/content/dam/crisil-intelligence/what-we-think/reports/2026/06/from-pumps-to-prices.pdf (press verified; PDF not opened)
29. NCAER (2009). *Moving to Goods and Services Tax in India: Impact on India's Growth and International Trade*. Report for the Thirteenth Finance Commission. https://fincomindia.nic.in/asset/doc/commission-reports/13th-FC/reports/report28.pdf (verified)
30. Dun & Bradstreet (2025). GST Whitepaper 2025. https://www.dnb.co.in/files/reports/GST-Whitepaper-2025.pdf (not opened)
