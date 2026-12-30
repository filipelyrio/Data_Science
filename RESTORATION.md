# Restoration record

The four published studies follow the author’s final selections. The preliminary July Lisbon notebook and the shorter experimental variants are preserved in [revision 5b07c53](https://github.com/filipelyrio/Data_Science/tree/5b07c538ef28237422fff472bfefcef23dd37f2d). The October study supersedes the July draft.

The baseline is commit `1f31440`. The IDs `source-000` onward follow the zero-based cell order in each original file. They provide a correspondence for review. The translations include editorial corrections, local loaders and interpretation notes. The original revision remains the reference for exact wording and outputs.

| Source at baseline | Original cells | English cells | Inline figures |
| --- | ---: | ---: | ---: |
| California_Housing_Prices.ipynb | 80 | 88 | 19 |
| Airbnb_Lisboa_final.ipynb | 70 | 70 | 9 |
| Detecção_de_Fraudes_em_Cartões_de_Crédito.ipynb | 60 | 60 | 6 |
| Projeto_IBOVESPA.ipynb | 57 | 57 | 8 |

## What changed

- The California study was run again with a fixed forest seed. The correlation code selects numeric fields explicitly. The spread of RMSE now uses the standard deviation of fold-level RMSE. The 2022 final figures are labelled separately. Section 6 compares random and geographic splits with training-only imputation. Its eight cells precede the original conclusions and references.
- Historical Lisbon and Ibovespa maps and charts include static views reconstructed from the original saved plot series for GitHub. Interactive plotting code remains available. The Lisbon density preview sums listing rates in hexagonal bins. Original neighbourhood spellings are retained. Some original raster labels remain in Portuguese. Listing identity previews, installation logs, remote decorative images and embedded notebook scripts are omitted.
- The historical fraud and market studies retain their original experimental design. Notes flag leakage, test reuse and the distinction between testing means and testing volatility. The returns summary now scales observations before aggregation. Run the corrected summary and decision table locally with a licensed source file.

Run `python scripts/check_notebooks.py` to validate the cell sequence, figure counts, syntax and output integrity. The check tracks the relative order of source cells while allowing new analysis between them.
