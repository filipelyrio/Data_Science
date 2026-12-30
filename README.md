# Applied data science

**Study / Research Exploration** · English revisions of four early analyses. Each notebook asks one question, defines an input schema and identifies a limitation. The [original work](https://github.com/filipelyrio/Data_Science/commit/1f31440ba72b6aca9485d789da57f3263f449f24) remains in Git history.

| Notebook | Question | Input under data/ |
| --- | --- | --- |
| [Lisbon listings](notebooks/lisbon_airbnb_analysis.ipynb) | How sensitive are asking prices to extreme values? | lisbon_2021-07-10.csv and lisbon_2021-10-15.csv |
| [Housing](notebooks/california_housing_regression.ipynb) | Does a random forest improve on a median baseline in held-out areas? | housing.csv |
| [Card fraud](notebooks/credit_card_fraud_detection.ipynb) | How does class weighting affect precision and recall over time? | creditcard.csv |
| [Ibovespa](notebooks/ibovespa_market_analysis.ipynb) | How variable are daily returns across weekdays? | ibovespa.csv |

## Data provenance and limits

The Lisbon study combines the two [Inside Airbnb](https://insideairbnb.com/get-the-data/) snapshots as separate cohorts. Verify the archived releases and their terms before use. The housing exercise follows the [California housing CSV](https://www.kaggle.com/datasets/camnugent/california-housing-prices). The fraud exercise references the [ULB card transactions](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud). The market exercise originally used Yahoo Finance adjusted closes for ^BVSP from February 2012 to February 2022.

Historical access and redistribution rights have not been established for every source. These are code studies only. No source data, external downloads or historical scores are included. Only use verified open releases with matching schemas. The repository license covers code only.

## Local use

In a Python 3.12 environment, install the requirements and start Jupyter from the repository root. Open a notebook and run its cells in order. Without a local input the notebook reports which file is missing.

```sh
python -m pip install -r requirements.txt
jupyter lab
```

Outputs are intentionally cleared. The revised workflows have been checked on synthetic schema fixtures only. Results on verified source data remain **[TBD after running eval]**.
