# Applied data science

**Study / Research Exploration** · Five studies by Filipe Lyrio, translated from Portuguese. Open a notebook to inspect the code, plots and interpretation together.

## California housing · How much does geography matter?

[Read the complete regression study](notebooks/california_housing_regression.ipynb) · 80 original cells and an eight-cell geographic validation extension

The historical workflow compares linear regression, nearest neighbours and random forests, then removes correlated features in three stages. A seeded rerun of the last configuration gave MAE of **$29,220** on a randomly split, filtered population. In the extension, a forest trained on numeric features achieved **$45,556** MAE on held-out geographic cells versus **$92,305** for the training median. The population and predictors also change. The difference between the two forests cannot be attributed solely to geography.

## Other studies

| Notebook | Question | Evidence |
| --- | --- | --- |
| [Lisbon · July 2021](notebooks/lisbon_airbnb_july.ipynb) | How do rates and listing counts vary across parishes? | All room types, two outlier filters and a geographic scatter plot |
| [Lisbon · October 2021](notebooks/lisbon_airbnb_analysis.ipynb) | How does the distribution change after restricting the sample to entire homes? | Four sequential filters, parish rankings and price-weighted density |
| [Credit card fraud](notebooks/credit_card_fraud_detection.ipynb) | Which errors are hidden by rounded accuracy? | Three classifiers, over- and undersampling, grid search and four confusion matrices |
| [Ibovespa](notebooks/ibovespa_market_analysis.ipynb) | Do weekday returns differ? | Ten years of prices, candlesticks, return distributions and pairwise tests |

These four notebooks retain historical results. The English code paths were exercised on synthetic input schemas, without substituting those test outputs for the historical evidence. The [independent extensions](extensions/) retain the shorter sensitivity analyses separately.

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
- [Inside Airbnb](https://insideairbnb.com/get-the-data/) · Lisbon summary listings dated 2021-07-10 and 2021-10-15. Local names are `lisbon_2021-07-10.csv` and `lisbon_2021-10-15.csv`.
- [ULB card transactions](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud) · `creditcard.csv` with Time, Amount, V1–V28 and Class.
- The original Ibovespa study used Yahoo Finance ^BVSP, 2012-02-17 through 2022-02-17 (exclusive). The local `ibovespa.csv` schema includes Date, Open, High, Low, Close, Adj Close and Volume.

Historical availability and reuse terms for the last three sources were not independently established. No new downloads of those datasets were made. Only supply matching releases with verified open terms. The repository licence covers code. Source data and model artefacts are excluded.

[Restoration record](RESTORATION.md) · [Original revision](https://github.com/filipelyrio/Data_Science/tree/1f31440ba72b6aca9485d789da57f3263f449f24)
