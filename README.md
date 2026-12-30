# Applied data science

**Study / Research Exploration** · Four studies by Filipe Lyrio, translated from Portuguese. Open a notebook to inspect the code, plots and interpretation together.

## California housing · How much does geography matter?

[Read the complete regression study](notebooks/california_housing_regression.ipynb) · 80 original cells and integrated geographic validation

The study compares linear regression, nearest neighbours and random forests, then removes correlated predictors in three stages. The final section asks what happens when the forest must predict values in areas absent from training.

| Validation design | Test rows | Median baseline MAE (USD) | Forest MAE (USD) |
| --- | ---: | ---: | ---: |
| Random rows | 6,230 | 87,864 | 32,719 |
| 11 held-out geographic cells | 6,230 | 92,305 | 45,556 |

The forest’s mean absolute error rose **39.2%** on the geographic split. Both runs used the same numeric predictors, training-only imputation and untrimmed population. The test rows differ, so the size of the gap may vary with the selected areas.

## Other studies

| Notebook | Question | Evidence |
| --- | --- | --- |
| [Lisbon · Airbnb listings](notebooks/lisbon_airbnb_analysis.ipynb) | How do nightly rates for entire homes vary across Lisbon’s civil parishes? | Four sequential filters, parish rankings and price-weighted density |
| [Credit card fraud](notebooks/credit_card_fraud_detection.ipynb) | Which errors are hidden by rounded accuracy? | Three classifiers, over- and undersampling, grid search and four confusion matrices |
| [Ibovespa](notebooks/ibovespa_market_analysis.ipynb) | Do weekday returns differ? | Ten years of prices, candlesticks, return distributions and pairwise tests |

These three notebooks retain historical results. The English code paths were exercised on synthetic input schemas, without substituting those test outputs for the historical evidence.

## CS & DSA foundations for ML

[`notebooks/foundations/`](notebooks/foundations/) contains tested Python implementations and empirical Big-O scaling benchmarks for algorithms used directly in ML systems: binary search for confidence-threshold calibration, bounded min-heap Top-K retrieval (`heapq`), BFS connected components for duplicate-image leakage prevention, iterative DFS, and Dijkstra shortest-path routing.

## Reproduce the California study

From the repository root, use a Python 3.12 virtual environment. The downloader checks the exact Kaggle CSV before saving it under the ignored data directory.

```sh
python -m pip install -r requirements.txt
python scripts/fetch_housing.py
jupyter lab notebooks/california_housing_regression.ipynb
```

Run all cells in order. The default plots render offline. For interactive map tiles set `INTERACTIVE_MAPS=1` before starting Jupyter. The five-fold comparison and repeated forest fits can take several minutes on CPU.

## Sources and preservation

- [California Housing Prices](https://www.kaggle.com/datasets/camnugent/california-housing-prices) · CC0. The 1990 census sample describes block groups.
- [Inside Airbnb](https://insideairbnb.com/get-the-data/) · Lisbon summary listings dated 15 October 2021. The local filename is `lisbon_2021-10-15.csv`.
- [ULB card transactions](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud) · `creditcard.csv` with Time, Amount, V1–V28 and Class.
- The original Ibovespa study used Yahoo Finance ^BVSP, 2012-02-17 through 2022-02-17 (exclusive). The local `ibovespa.csv` schema includes Date, Open, High, Low, Close, Adj Close and Volume.

Historical availability and reuse terms for the last three sources were not independently established. No new downloads of those datasets were made. Only supply matching releases with verified open terms. The repository licence covers code. Source data and model artefacts are excluded.

[Restoration record](RESTORATION.md) · [Original revision](https://github.com/filipelyrio/Data_Science/tree/1f31440ba72b6aca9485d789da57f3263f449f24)
