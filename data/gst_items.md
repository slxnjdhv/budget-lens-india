# GST items: how the model splits spending and which rates it uses

Model version 0.6 (30 Nov 2026). The code is `GST_ITEMS` in `budget-lens/index.html`.

## How it works

- **Categories split into items.** Each GST category (fresh food, packaged food, clothing, durables, services, tobacco) is split into items. Each item has a weight taken from the HCES 2023-24 item-group shares in section 1 below.
- **Two rates per item.** Each item has the rate now (`law`) and the rate before 22 September 2025 (`pre`), taken from the rate map in section 2 below.
- **What the GST control does.** A category's control sets the rate of its standard-rated items (`lever`). Every other item keeps its own rate.
- **Taxed items in otherwise untaxed spending.** Medicines, medical devices and stationery are taxed too.
- **The "GST before Sept 2025" preset** sets every item to its `pre` rate.

## Assumed splits

MoSPI publishes no finer split for these, so the shares are assumed:

| HCES group | Split used |
|---|---|
| Milk and milk products | 80% liquid milk (0%), 12% ghee, butter and cheese (12 → 5), 8% paneer and UHT milk (5 → 0) |
| Beverages and processed food | 45% cooked meals and served drinks (5), 15% tea and coffee (5), 15% biscuits, chocolate, ice cream (18 → 5), 15% namkeen, sauces, juices, pasta (12 → 5), 10% aerated drinks (40 effective, unchanged) |
| Clothing | 60% items up to ₹1,000 (5), 30% items ₹1,000–2,500 (12 → 5), 10% items above ₹2,500 (12 → 18) |
| Footwear | 90% up to ₹2,500 (12 → 5), 10% above (18) |
| Durables (all assumed) | 20% jewellery (3), 20% two-wheelers (28 → 18), 7% small cars (29 → 18), 3% large cars (48 → 40), 10% TV and AC (28 → 18), 12% phones (18), 8% fridges and washing machines (18), 13% furniture and other (18), 5% utensils (12 → 5), 2% bicycles (12 → 5) |
| Household consumables | 70% detergents and cleaners (18), 30% matches, candles and similar (12 → 5) |
| Consumer services | 30% domestic help and other untaxed services, 15% barber, beauty and gym (18 → 5), 55% phone, internet and repairs (18) |
| Medical (non-hospital) | 65% medicines (12 → 5), 5% devices and spectacles (12 → 5), the rest untaxed |
| Education | 10% notebooks, pencils and similar (12 → 0) |

## Rules applied

- **Tobacco and pan masala** are treated as unchanged by GST 2.0. The old 28% plus cess stayed until 1 February 2026, when it became 40% GST plus a separate excise.
- **Aerated drinks and large cars:** the old effective rate includes the compensation cess.

## GST coverage (κ = 0.547)

With every item at its statutory rate, the model puts the cost of the September 2025 changes at ₹1.66 lakh crore. That is 1.78 times the government's gross estimate of about ₹93,300 crore (Finance Minister, Lok Sabha written reply, 15 Dec 2025, per LiveLaw and JurisHour; the sansad.in PDF could not be opened).

The model therefore treats only 54.7% of survey-measured spending as effectively bearing GST. The rest of the gap has three likely causes:

- purchases from unregistered or composition-scheme sellers, which are taxed only on their inputs or at 1% of turnover;
- survey spending is valued at retail prices;
- the top-income correction raises the spending of the richest households.

κ is calibrated, so the GST 2.0 row in the validation table is a calibration target, not an independent check.

The government's figure also includes items the model leaves out:

- health and life insurance;
- cement and other goods bought for construction;
- purchases by businesses and government.

So κ is an upper estimate for household items. κ is the same for every household. In practice the poor buy more from informal sellers (Bachas, Gadenne & Jensen 2024), so a κ that rises with income would make GST more progressive. That needs data on where households shop.

The net ₹48,000 crore figure that is often quoted is gross loss minus about ₹45,570 crore gained by moving goods that carried the compensation cess into the 40% slab. That gain does not change what households pay.

---

The source notes below were compiled on 30 Nov 2026 from the pages listed.

# GST 2.0 (56th GST Council, 3 Sep 2025) and HCES 2023-24: item map for microsimulation

Compiled 2026-11-30. Every number below was read from the source cited next to it. Where a figure could not be found, the text says so.

---

## 0. Government's ~₹48,000 crore net revenue estimate

| Item | Value | Who / where | Source |
|---|---|---|---|
| Net revenue implication | "around 48,000 crores" | Revenue Secretary **Arvind Shrivastava**, press briefing after the 56th Council meeting, **3 Sep 2025** | Informist (secondary report of the briefing): https://informistmedia.com/MoneyWire/35205/GST-Rejig-Govt-sees-net-revenue-impact-of-rate-restructuring-at-INR-480-bln |
| Base year | "on the consumption base of 2023-24" | same | same |
| Gross loss and 40%-slab offset | rate cuts cost "about Rs 93,000 crore"; the 40% slab brings in "an additional Rs 45,000 crore" | attributed to FM Nirmala Sitharaman | PIB *New India Samachar*, 1–15 Oct 2025, p.23: https://newindiasamachar.pib.gov.in/WriteReadData/flipbook/2025/Oct/1st/English/files/basic-html/page23.html |
| Later figure in Parliament | gross about ₹93,300 cr; additional revenue from goods moved 28%→40% about ₹45,570 cr; **net about ₹47,700 cr**; based on 2023-24 consumption and the whole value chain; called indicative | FM Sitharaman, Lok Sabha written reply, 15 Dec 2025 (reports say starred Q.216) | Secondary reports: LiveLaw https://www.livelaw.in/amp/tax-cases/centre-projects-47700-crore-revenue-loss-amid-gst-rate-rationalisation-513438 ; JurisHour https://www.jurishour.in/?p=1437761 . Primary (not reachable, connection refused): https://eparlib.sansad.in/bitstream/123456789/3017857/1/AS216_lSIhAU.pdf |

**What this means for the model:** ₹48,000 cr (≈ ₹93,000 cr − ₹45,000 cr) is **net of the 40% slab**. The 40% slab mostly absorbs compensation cess that was already being collected (PIB FAQ, below). Base year is 2023-24.

**Not verified:**
- No PIB transcript of the 3 Sep briefing was found, so the ₹48,000 cr quote rests on a secondary report.
- The sansad.in PDF of the 15 Dec 2025 reply could not be opened.
- It is unclear whether these figures cover Centre plus States or the Centre only, and whether they include cess.

---

## 1. HCES 2023-24: finest published breakdown of MPCE shares (% of MPCE, without imputation)

The finest *published* breakdown is the 30-item list in **NSS Report No. 592, Statement 4R/4U**. It splits sugar from salt and toilet articles from other household consumables. Factsheet Statements 5 and 6 give the same figures in a 26-row version.

MoSPI publishes **no** split of "beverages, processed food etc." into served processed food, packaged processed food and beverages, either in the factsheet or in the report. The survey schedule does collect these separately: Section 7.1 (served processed food, sub-total item code 289) and Section 7.2 (packaged processed food, sub-total item code 299), in Report Appendix (rep.txt lines 8418-8519). So that split needs the unit-level data.

The report also gives "with imputation" versions (free items valued; Statements 10/11) and has no further detail. Shares from purchases (without imputation) suit a GST model better.

| # | Item category | Rural % | Urban % |
|---|---|---|---|
| 1 | cereal | 4.97 | 3.74 |
| 2 | cereal substitutes | 0.02 | 0.02 |
| 3 | gram | 0.26 | 0.18 |
| 4 | pulses & pulse products (excl. gram) | 1.78 | 1.22 |
| 5 | sugar | 0.78 | 0.50 |
| 6 | salt | 0.11 | 0.07 |
| 7 | milk & milk products | 8.44 | 7.19 |
| 8 | vegetables | 6.03 | 4.12 |
| 9 | fruits (fresh) | 2.66 | 2.61 |
| 10 | fruits (dry) | 1.19 | 1.26 |
| 11 | egg, fish & meat | 4.92 | 3.56 |
| 12 | edible oil | 2.77 | 1.82 |
| 13 | spices | 3.27 | 2.30 |
| 14 | beverages, processed food etc. (incl. purchased cooked meals) | 9.84 | 11.09 |
| 15 | **food total** | **47.04** | **39.68** |
| 16 | pan, tobacco & intoxicants | 3.84 | 2.37 |
| 17 | fuel and light | 6.11 | 5.59 |
| 18 | toilet articles | 2.87 | 3.04 |
| 19 | other household consumables | 2.33 | 2.11 |
| 20 | education | 3.24 | 5.97 |
| 21 | medical (hospitalisation) | 2.25 | 1.96 |
| 22 | medical (non-hospitalisation) | 4.58 | 3.89 |
| 23 | conveyance | 7.59 | 8.46 |
| 24 | consumer services excl. conveyance (incl. tailoring) | 5.25 | 5.72 |
| 25 | entertainment | 1.02 | 1.77 |
| 26 | rent | 0.56 | 6.58 |
| 27 | other taxes & cesses | 0.21 | 0.33 |
| 28 | clothing & bedding (excl. tailoring) | 5.67 | 4.80 |
| 29 | footwear | 0.96 | 0.86 |
| 30 | durable goods | 6.48 | 6.87 |
| 31 | **non-food total** | **52.96** | **60.32** |
| | Average MPCE (₹) | 4,122 | 6,996 |

**Sources:**
- Rows 1–31: NSS Report No. 592 *Survey on Household Consumption Expenditure: 2023-24*, Statement 4R, All-India column, report p. S21 (PDF p.100) for rural; Statement 4U, report p. S27 (PDF p.106) for urban. https://mospi.gov.in/sites/default/files/publication_reports/Final_Report_HCES_2023-24L.pdf
- Cross-check: HCES Factsheet 2023-24, Statement 5 (rural, p.9 of 21) and Statement 6 (urban, p.10 of 21). These give sugar & salt combined (0.89 / 0.57) and toilet articles & other household consumables combined (5.20 / 5.15).
- Average MPCE and the broader groups (milk 8.44/7.19, misc. goods & entertainment 6.22/6.92, etc.): Factsheet Statement 4, p.7–8. https://mospi.gov.in/sites/default/files/publication_reports/HCES%20FactSheet%202023-24.pdf
- Press note (27 Dec 2024): https://www.mospi.gov.in/sites/default/files/press_release/HCES_Press_Note_2023-24_27122024_rev.pdf

The 2022-23 shares are also in factsheet Statements 5 and 6. Examples: rural "beverages, processed food" 9.62, urban 10.64.

---

## 2. GST rate map: old → new (effective 22 Sep 2025 unless stated)

**Primary sources:**
- **[PR]** PIB, "Recommendations of the 56th Meeting of the GST Council", 3 Sep 2025, Annexure-I (goods, HSN-wise From/To) and Annexure-III (services). https://www.pib.gov.in/PressReleasePage.aspx?PRID=2163555 . PDF mirror: https://gstcouncil.gov.in/sites/default/files/2025-09/press_release_press_information_bureau.pdf
- **[FAQ]** PIB FAQs on the 56th Council decisions, 3 Sep 2025. https://www.pib.gov.in/PressReleasePage.aspx?PRID=2163560
- **[CESS]** Notification 1/2017-Compensation Cess (Rate), ICAI consolidated text with footnotes giving the pre-22-Sep-2025 rates replaced by Notif. 2/2025-CC(R) (17-9-2025) and Notif. 3/2025-CC(R) (31-12-2025, w.e.f. 1-2-2026). https://d23z1tp9il9etb.cloudfront.net/download/gstlaw/NOTIFICATION%20NO.%201_2017-COMPENSATION%20CESS%20(RATE)1767611499.pdf
- **[GOA]** GST Compensation Cess rates as discussed at the GST Council, 18 May 2017 (Goa CTD). https://statetax.goa.gov.in/PDF/gst_rates/goods/GST_Compensation_Cess_rates_GST_Concl_Meet_18_05_2017.pdf
- **[TEX]** PIB backgrounder "Threads of Reform: GST Reforms in Textiles, Apparel, and Logistics", Sep 2025. https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/sep/doc2025917639401.pdf
- **[AIR]** All India Radio News, 1 Jan 2026: tobacco and pan masala transition from 1 Feb 2026. https://www.newsonair.gov.in/govt-notifies-february-1st-as-date-from-which-additional-excise-duty-to-be-levied-on-tobacco-products

"Not in change list" means the item does not appear in Annexure I or III of [PR], so its rate did not change. Its existing rate level was **not** verified in this pass.

| HCES category | Item (HSN) | Old | New | Src |
|---|---|---|---|---|
| Milk & milk products | UHT milk (0401) | 5% | Nil | PR |
| | Chena/paneer, pre-packaged & labelled (0406) | 5% | Nil | PR |
| | Butter, ghee, butter oil, dairy spreads (0405) | 12% | 5% | PR |
| | Cheese (0406) | 12% | 5% | PR |
| | Condensed milk (0402 91 10, 0402 99 20) | 12% | 5% | PR |
| | Beverages containing milk (2202 99 30) | 12% | 5% | PR |
| | Fresh milk, loose paneer | already exempt | — | FAQ |
| Cereals | Pizza bread; khakhra, chapati, roti (1905/2106) | 5% | Nil | PR |
| | Paratha, parotta, other Indian breads (2106) | 18% | Nil | PR |
| | Corn flakes, cereal-flake foods (1904) | 18% | 5% | PR |
| | Pasta, noodles (1902) | 12% | 5% | PR |
| | Packaged atta/rice | not in change list | — | PR |
| Pulses | Bari of pulses, mungodi, TVP/soya bari (2106) | 12% | 5% | PR |
| Sugar & salt | Sugar with added flavour/colour, sugar cubes (1701 91/99) | 12% | 5% | PR |
| | Other sugars, glucose, artificial honey (1702) | 18% | 5% | PR |
| | Sugar boiled confectionery (1704) | 12% | 5% | PR |
| | Sugar confectionery (1704) | 18% | 5% | PR |
| Edible oil | Animal/microbial fats (1501-1506, 1516-1518) | 12% | 5% | PR |
| | Margarine (1517 10) | 18% | 5% | PR |
| | Vegetable edible oils (1507-1515) | not in change list | — | PR |
| Egg, fish, meat | Sausages, prepared/preserved meat and fish (1601-1605) | 12% | 5% | PR |
| Vegetables / fruits | Preserved vegetables and fruit, jams, pickles in vinegar (2001-2008) | 12% | 5% | PR |
| Dry fruits | Almonds, pistachios, other nuts (0801/0802), dates/figs (0804), dried citrus (0805), dried fruit and mixes (0813) | 12% | 5% | PR |
| Spices / condiments | Sauces, mixed condiments and seasonings (2103) | 12% | 5% | PR |
| Beverages & processed food | Chocolates, cocoa preparations (1806); cocoa butter and powder (1804/1805) | 18% | 5% | PR |
| | Biscuits, pastry, cakes (1905) | 18% | 5% | PR |
| | Extruded/expanded savoury products (1905 90 30) | 12% | 5% | PR |
| | Namkeen, bhujia, mixture (2106 90) | 12% | 5% | PR |
| | Malt extract and flour/milk preparations n.e.s. (1901) | 18% | 5% | PR |
| | Soups (2104); food preparations n.e.s. (2106) | 18% | 5% | PR |
| | Diabetic foods (2106 90 91) | 12% | 5% | PR |
| | Ice cream (2105) | 18% | 5% | PR |
| | Instant coffee extracts (2101 11/12); tea extracts (2101 20) | 18% | 5% | PR |
| | Chicory, coffee substitutes (2101 30) | 12% | 5% | PR |
| | Fruit and vegetable juices (2009); tender coconut water, packed (2009 89 90) | 12% | 5% | PR |
| | Fruit-pulp/juice-based drinks, non-carbonated (2202 99 20); soya milk drinks | 12% | 5% | PR |
| | Plant-based milk drinks (2202 99) | 18% | 5% | PR |
| | 20-litre packaged drinking water (2201) | 12% | 5% | PR |
| | Other waters, unsweetened (2201) | 18% | 5% | PR |
| | Aerated/sweetened/flavoured waters (2202 10) | 28% + 12% cess | 40% (cess nil) | PR; CESS fn 5-7 |
| | Caffeinated beverages (2202 99 90) | 28% + 12% cess | 40% | PR; CESS fn 9 |
| | Carbonated fruit drinks (2202) | 28% + 12% cess | 40% | PR; CESS fn 11; FAQ |
| | Other non-alcoholic beverages (2202 91 00, 2202 99 90) | 18% | 40% | PR; FAQ |
| | Restaurant services (served food) | not in change list; standalone restaurants cannot claim 'specified premises' and the 18%-with-ITC option | — | PR §A.ii.2 |
| Pan, tobacco & intoxicants | Pan masala (2106 90 20) | 28% + cess (0.32 × RSP per unit for declared-RSP packs; 60% for others) | 40% | PR; CESS fn 2, 4 |
| | Cigarettes (2402); unmanufactured tobacco (2401); other manufactured tobacco, zarda (2403); heat-not-burn (2404) | 28% + cess | 40% | PR |
| | Bidis (2403) | 28% | 18% | PR |
| | **Timing for tobacco and pan masala:** old GST plus cess stayed in force after 22 Sep 2025, until the compensation cess loan was repaid. Cess was set to Nil w.e.f. **1 Feb 2026**, when the new GST rates (40%; bidi 18%) took effect, plus additional central excise on tobacco and a Health & National Security Cess on pan masala, both outside GST. | | | PR §III(c); FAQ; CESS fn 2, 4; AIR |
| Fuel & light | Kerosene stoves/burners (7321), brass kerosene pressure stove, hurricane lanterns and kerosene lamps (9405), solar cookers and heaters | 12% | 5% | PR |
| | Safety matches (3605 00 10); candles (3406) | 12% | 5% | PR |
| | Coal (2701) | 5% + ₹400/t cess | 18% | PR; FAQ |
| Toilet articles | Hair oil, shampoo (3305) | 18% | 5% | PR |
| | Toothpaste, dental floss (3306); toothbrushes (9603 21) | 18% | 5% | PR |
| | Tooth powder (3306 10 10) | 12% | 5% | PR |
| | Toilet soap bars (3401) | 18% | 5% | PR; FAQ (liquid soap not reduced) |
| | Talcum and face powder (3304) | 18% | 5% | PR |
| | Shaving cream/lotion, aftershave (3307) | 18% | 5% | PR |
| | Combs, hairpins (9615) | 12% | 5% | PR |
| | Baby napkins/diapers, clinical diapers (9619) | 12% | 5% | PR |
| Other household consumables / kitchenware | Tableware and kitchenware of steel, copper, aluminium, wood, ceramic (7323/7418/7615/4419/6911/6912) | 12% | 5% | PR |
| | Feeding bottles (3926); milk cans; sewing needles; umbrellas (6601) | 12% | 5% | PR |
| | Paper bags (48) | 18% | 5% | PR |
| | Rubber bands | 12% | 5% | PR |
| | Agarbatti-type burnables (33074100, other than agarbatti/dhoop) | 12% | 18% | PR |
| | Detergents, liquid soap | not in change list | — | PR; FAQ |
| Clothing & bedding | Apparel and made-ups ≤ ₹2,500/piece (61/62/63) | 5% up to ₹1,000; 12% above | 5% up to ₹2,500 | PR ("change in value, no change in rate 5%"); TEX ("earlier limit was 1,000") |
| | Apparel > ₹2,500/piece | 12% | 18% | PR |
| | Quilted products/cotton quilts ≤ ₹2,500 | 12% | 5% | PR |
| | Quilted products/cotton quilts > ₹2,500 | 12% | 18% | PR |
| | Carpets, floor coverings (5701-5705) | 12% | 5% | PR |
| | Sewing machines (8452) | 12% | 5% | PR |
| | Textile caps, hats | 12% | 5% | PR |
| Footwear | Footwear ≤ ₹2,500/pair (64) | 12% | 5% | PR |
| | Footwear > ₹2,500/pair | 18% | 18% ("change in value, no change in rate") | PR |
| Durables | Air conditioners (8415) | 28% | 18% | PR |
| | TVs incl. LCD/LED, monitors, projectors (8528); "all TVs now at 18%" | 28% | 18% | PR |
| | Dishwashers (8422) | 28% | 18% | PR |
| | Small cars: petrol/LPG/CNG ≤1200cc and diesel ≤1500cc, both ≤4000mm (8703) | 28% + 1% (petrol) / 3% (diesel) cess | 18% | PR; FAQ; GOA |
| | Mid and large cars, SUVs | 28% + 17-22% cess ("overall 45-50%") | 40% | PR; FAQ; CESS fn 136/140/143 |
| | Three-wheelers (8703) | 28% | 18% | PR |
| | Motorcycles ≤350cc incl. mopeds (8711) | 28% | 18% | PR; FAQ |
| | Motorcycles > 350cc | 28% + 3% cess | 40% | PR; CESS fn 144 |
| | Two-wheeler parts (8714) | 28% | 18% | PR |
| | Bicycles (8712) and parts (8714) | 12% | 5% | PR |
| | Tyres (4011) | 28% | 18% | PR |
| | Bamboo/cane/rattan furniture (9403) | 12% | 5% | PR |
| | Other furniture; mobile phones; refrigerators; washing machines | not in change list | — | PR |
| | Toys, tricycles (9503); playing cards, board games (9504); sports goods (9506) | 12% | 5% | PR |
| | Spectacles, lenses, frames (9001/9003/9004) | 12% | 5% | PR |
| Medical (non-hospitalisation) | All other drugs and medicines (30, 3003, 3004) | 12% | 5% | PR; FAQ |
| | 33 life-saving drugs | 12% | Nil | PR |
| | 3 cancer/rare-disease drugs | 5% | Nil | PR |
| | Medical devices and instruments (9018-9022) | 12% | 5% | PR |
| | Medical thermometers (9025); analysis instruments (9027) | 18% | 5% | PR |
| | Glucometers and strips; diagnostic kits/reagents (3822); bandages, gauze (3005); surgical gloves; medical oxygen | 12% | 5% | PR |
| Insurance (consumer services / medical) | Individual health insurance incl. floater and senior-citizen policies (9971) | 18% | Exempt | PR Annex-III |
| | Individual life insurance: term, ULIP, endowment (9971) | 18% | Exempt | PR Annex-III |
| Consumer services | Hotel accommodation ≤ ₹7,500/unit/day (9963) | 12% with ITC | 5% without ITC | PR Annex-III |
| | Beauty and physical well-being: gyms, salons, barbers, yoga (99972) | 18% with ITC | 5% without ITC | PR Annex-III |
| Conveyance | Air travel, other than economy | 12% | 18% | PR Annex-III |
| | Passenger transport by motor vehicle incl. fuel (with-ITC option) | 12% | 18%; 5% option unchanged | PR Annex-III |
| Entertainment | Cinema tickets ≤ ₹100 (9996) | 12% | 5% | PR Annex-III |
| | Cinema tickets > ₹100 | not in change list | — | PR |
| | Casinos, race clubs, IPL-type events; betting, lottery, online money gaming | 28% | 40% | PR Annex-III |
| Education | Exercise books, notebooks, graph books (4820); paper for them (4802) | 12% | Nil | PR |
| | Pencils, crayons, chalks (9608/9609); sharpeners (8214); maps and atlases (4905) | 12% | Nil | PR |
| | Erasers (4016) | 5% | Nil | PR |
| | Geometry, mathematical and colour boxes (7310/7326) | 12% | 5% | PR |

---

## 3. Could not verify

1. **₹48,000 cr wording:** found only in a secondary report of the Revenue Secretary's 3 Sep 2025 briefing (Informist). No PIB transcript was found. The ₹93,000 / ₹45,000 cr split is confirmed in a PIB publication (New India Samachar), but without a base year.
2. **Lok Sabha reply of 15 Dec 2025** (₹93,300 / ₹45,570 / ₹47,700 cr): the sansad.in PDF was unreachable, so this rests on LiveLaw and JurisHour. The question number (216) comes from a search snippet only.
3. **Centre-only or Centre plus States:** coverage of the revenue figures is not stated in any source opened.
4. **Pre-reform small-car cess:** 1% petrol / 3% diesel comes from the May 2017 Council cess sheet (GOA), whose PDF columns are scrambled; values were read by row order. The 2025 ICAI consolidated footnotes give 1%, 17%, 20% and 22% but their mapping to entries is ambiguous in the extracted text.
5. **Cigarette and other tobacco compensation cess rates** before Feb 2026 (specific plus ad valorem) were not extracted. Neither were the post-Feb-2026 additional excise and Health & National Security Cess rates.
6. **Existing rates for unchanged items** (restaurants, vegetable oils, packaged atta, tea, roasted coffee, detergents, mobile phones, refrigerators, washing machines, other furniture, cinema > ₹100) were not verified. They are only confirmed absent from the 56th-meeting change list.
7. **Footwear ₹1,000–2,500 band:** PR gives only "≤ ₹2,500: 12% → 5%" and "> ₹2,500: 18%, change in value". The pre-reform split at ₹1,000 for footwear is not stated in any source opened.
8. **HCES sub-split** of "beverages, processed food etc." into served food, packaged processed food and beverages is not published for 2023-24 or 2022-23. It needs the unit-level data (schedule sections 7.1 and 7.2, codes 289 and 299).
