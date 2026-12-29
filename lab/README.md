# Growth Investment Lab

A bilingual, offline calculator and reproducible Python marketing mix model for a fictional courier marketplace. All example data are synthetic. No network, API key or accounts needed.

## Five-minute case

Open index.html in your browser. The public edition starts in English. Select Avito and D90, then open Saturation curves. Compare average acquisition cost with marginal cost. Try reducing the channel cap in Unit economics. Once the cap binds, extra spend can add zero activations. Use Budget optimizer to compare allocations. Check demand limits and late activation warnings.

## Reproduce the MMM

Python 3.10+ and NumPy. Run from this folder:

    python3 -m pip install -r requirements.txt
    python3 mmm.py
    python3 test_model.py

The seed is 42. The demo folder contains a balanced panel of 12 markets × 130 Mondays, holdout predictions, modeled contributions, and a JSON summary. The HTML embeds a snapshot and never executes Python. Holdout WAPE was 1.94% vs 3.42% without media on this intentionally simple simulation. Good prediction does not validate causal lift or budget allocation. Real deployment requires aligned independent spending, stable outcome definitions, confounder checks, temporal backtesting and lift tests.

The dataset is illustrative and cannot support claims of business impact. No employer datasets or confidential screenshots are included.
