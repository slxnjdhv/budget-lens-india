# Data for Budget Lens India

## What the prototype uses now

`hces_2023_24_published.csv` holds the published HCES 2023-24 figures the model is calibrated to. They come from MoSPI's press note of 27 December 2024 (https://www.mospi.gov.in/sites/default/files/press_release/HCES_Press_Note_2023-24_27122024_rev.pdf):

- average monthly spending per person (MPCE) by 12 fractile classes, rural and urban
- spending shares by item group
- consumption Gini

Assumptions the prototype adds on top, all listed in the app's Economist view:

- household size of 4.4 (rural) and 3.9 (urban)
- Engel-curve slopes for spending shares
- a saving rate that rises with spending (overall about 33%; about 52% for the top 10% and 66% for the top 1%, close to survey estimates)
- a top-income correction: the top 4% follows a Pareto tail with α = 1.625, drawn at evenly spaced quantiles and oversampled 10 times. α is calibrated so individuals pay about ₹11 lakh crore of income tax; the 4% share so the Budget 2025 slab change costs about ₹1 lakh crore. (Before 30 Nov 2026 the correction was random Pareto multipliers, α = 1.5, on the top 3%, and results depended strongly on the random seed.)
- GST item splits and a GST coverage factor: see `gst_items.md`
- salaried shares (standard deduction), World Bank poverty lines in rupees, and the taxes no control changes: see `coverage_sources.md`

## Next step: household-level microdata (needs you)

1. **Register.** Create a free account at https://microdata.gov.in (MoSPI National Data Archive). Read the terms of use, and confirm that publishing aggregated results in a commercial product is allowed.
2. **Download HCES 2023-24** (catalog 237). It has 15 level-wise fixed-width text files, the layout Excel file (`Layout_HCES 2023-24.xlsx`) and the rider document. Note that the multiplier sits in the last 15 bytes of each record.
3. **Download PLFS** (catalog 292 and the 2025 monthly and quarterly files), for earnings by person.
4. **Put the files in `data/raw/`.** Keep them out of git and never publish unit-level records.
5. **Build the pipeline** (next build step):
    1. Parse the HCES level files using the layout.
    2. Map item codes to GST categories.
    3. Attach household weights.
    4. Impute income from PLFS by statistical matching on state, sector, household size, education and MPCE.
    5. Calibrate totals to CBDT income-tax statistics and Budget receipts.
    6. Export a compact household file of about 50,000 rows for the app.
