# Growth Investment Lab

A bilingual, offline calculator and a reproducible Python marketing mix model for a fictional courier marketplace. All example data are synthetic. No network, API key or accounts needed.

## Five-minute case

Open index.html in your browser. The public edition starts in English. Use RU in the toolbar to switch languages. Select Avito and D90, then open Saturation curves. Compare the average cost of acquiring a courier with the cost of the next ₽10,000. Try reducing the channel cap in Unit economics. Once the cap binds, extra spend can add zero activations. A dash means no finite marginal cost. Use Budget optimizer to compare the resulting allocation with the current plan. Check demand limits and late activation warnings before treating any allocation as actionable.

Use Plan ↓ to export the current city's 35 input rows, and Results ↓ for the visible section. Upload edited inputs with Import CSV. Cohort Analytics has a separate template and import. Enter numeric fields with Enter. Reload resets the page. Section 10 includes the Python model results, separate from the planning assumptions.

## Reproduce the MMM

Python 3.10+ and NumPy. Run from this folder.

    python3 -m pip install -r requirements.txt
    python3 mmm.py
    python3 test_model.py

The seed is 42. The demo folder contains a balanced panel of 12 markets × 130 Mondays, holdout predictions, modeled contributions, and a JSON summary. The HTML embeds a snapshot and never executes Python. Re-running the model updates demo files only.

The outcome is total weekly activations. Inputs include four independent spend series in fictional rubles and an external demand index. The regression includes market intercepts, shared linear trend, annual sine/cosine, demand, geometric carryover and a Hill response with exponent one. Search across decay and half-response candidates uses weeks 105–117 after fitting weeks 1–104. Refit on 117 weeks and evaluate on 13 untouched weeks using known media and controls. WAPE is sum of absolute geo-week errors divided by total actual activations. Compare with the same regression excluding media.

Holdout WAPE was 1.94% vs 3.42% without media on this intentionally simple simulation. Effects are fitted components, including carryover from before the evaluation window. The underlying generator uses channel-specific decay, whereas the fit estimates one common decay. Good prediction does not validate causal lift or budget allocation. No interval estimates or experimental calibration. The seven-channel calculator uses separate assumed curves, not these four fitted coefficients. Real deployment requires aligned independent spending, stable outcome definitions, confounder checks, temporal backtesting and lift tests.

## Sharing

For static hosting use index.html. For a reproducible repository include all files in this folder. Never add employer data or personal exports. The dataset is illustrative and cannot support claims of business impact.
