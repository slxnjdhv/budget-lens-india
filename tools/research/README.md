# Research tests

`analysis.html` runs the simulator's own model code, read directly from `budget-lens/index.html` so the two cannot drift apart, through the tests used for the methods paper:

1. **Regression check** (optional, `?ref=<url of an earlier index.html>`): checks that default results are unchanged after a code change.
2. **Validation**: model against published figures. Each row is labelled as a calibration target, an input check, an upper bound or an independent check.
3. **The 2025 reforms**: the Budget 2025 income-tax change, GST 2.0, and both together, by decile, with Kakwani and redistributive-effect changes.
4. **Uncertainty**: an ensemble of random populations (default 100, `?n=`) drawn over the uncertain population assumptions (`ENSEMBLE_RANGES` in `index.html`). Reports the median and the 90% interval.
5. **Sensitivity**: one assumption at a time, covering the population parameters, pass-through and demand responses.
6. **Pass-through**: GST 2.0 when only part of each rate cut reaches prices (100%, 53%, 30%, 0%).
7. **Progressivity**: Kakwani indices, and indirect-tax burden on an income base and on a consumption base.

## Run

```
python -m http.server 8000          # from the repository root
```

Then open http://127.0.0.1:8000/tools/research/analysis.html. The full run takes about a minute. Use the buttons to download the results as Markdown or JSON.

No installation is needed beyond Python's built-in web server and a browser.
