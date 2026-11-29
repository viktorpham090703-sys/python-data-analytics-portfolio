# Python Data Analytics Portfolio — Supply Chain Demand & Inventory Analytics

A reproducible, notebook-based analytics portfolio built around the DataCo supply-chain dataset. The project follows an end-to-end workflow from data quality assessment and transaction-level preparation through exploratory analysis, demand forecasting, model diagnostics, and inventory optimization.

> **Data privacy:** Raw source data and row-level cleaned transaction files are intentionally excluded from this public repository. Download the dataset from its original source and keep local data under the ignored directories described in [`data/README.md`](data/README.md).

## Project workflow

| Stage | Notebook | Main purpose |
|---|---|---|
| Stage 1 | `01_data_quality_profile.ipynb` | Profile the source dataset, inspect schema, missingness, duplicates, and data consistency. |
| Stage 2 | `02_data_cleaning_and_model_tables.ipynb` | Clean source data and prepare local analytical model tables. |
| Stage 3 | `03_exploratory_data_analysis.ipynb` | Explore demand, product, market, delivery, and profitability patterns; export aggregate EDA tables locally. |
| Stage 4 | `04_demand_forecasting.ipynb` | Build market-level demand forecasting inputs, baseline forecasts, validation, and distribution diagnostics. |
| Stage 5 | `05_structural_break_investigation.ipynb` | Investigate structural changes and prepare product-level forecasting handoff tables. |
| Stage 6 | `06_forecasting_input_audit.ipynb` | Audit forecasting inputs and eligibility. |
| Stage 6 | `07_temporal_feature_engineering.ipynb` | Engineer temporal features and train statistical / machine-learning forecasting models. |
| Stage 6 | `08_recursive_fixed_origin_ml_forecasting.ipynb` | Generate recursive fixed-origin machine-learning forecasts. |
| Stage 6 | `09_ml_forecast_distribution_audit.ipynb` | Evaluate forecast distributions, coverage, and concentration. |
| Stage 6 | `10_ml_product_level_diagnostics.ipynb` | Diagnose product-level forecast behavior and demand profiles. |
| Stage 6 | `11_intermittent_demand_forecasting.ipynb` | Model and evaluate intermittent-demand products. |
| Stage 6 | `12_unified_model_benchmark.ipynb` | Consolidate forecasts and compare models using a unified benchmark. |
| Stage 7 | `13_inventory_optimization.ipynb` | Translate demand and forecast outputs into inventory policies, safety stock, reorder points, and scenario analysis. |

Run the notebooks in numerical order. Later notebooks depend on artifacts produced by earlier stages.

## Repository structure

```text
.
├── notebooks/                 # 13 ordered analysis notebooks
├── data/
│   ├── raw/                   # Local source data; ignored by Git
│   ├── local_only/            # Cleaned row-level data and backups; ignored by Git
│   └── processed/             # Generated analytical artifacts; ignored by Git
├── docs/                      # Project documentation
├── project_paths.py           # Shared, project-relative path definitions
├── requirements.txt           # Python dependencies
├── CITATION.cff               # Citation metadata
└── .gitignore                 # Excludes private/local data and generated artifacts
```

## Dataset setup

1. Obtain **DataCo SMART SUPPLY CHAIN FOR BIG DATA ANALYSIS** from Mendeley Data: <https://doi.org/10.17632/8gx2fvg2k6.5>.
2. Review the source record and its CC BY 4.0 terms. Provide attribution when using the dataset.
3. Place the source CSV files locally in `data/raw/` using the filenames expected by the notebooks:
   - `DataCoSupplyChainDataset.csv`
   - `DescriptionDataCoSupplyChain.csv`
4. Do not commit raw data, cleaned row-level datasets, credentials, or customer-level records. The project path configuration expects cleaned local tables under `data/local_only/processed/`.

See [`data/README.md`](data/README.md) for the data-handling boundary and expected local paths.

## Environment setup

The project was prepared and statically validated using Python 3.14 on macOS. Other Python versions may work, but have not been verified as part of this release preparation.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m ipykernel install --user \
  --name data-analytics-portfolio \
  --display-name "Python (Data Analytics Portfolio)"
```

Open Jupyter from the repository root, select the **Python (Data Analytics Portfolio)** kernel, and execute notebooks in numerical order. The notebooks use `project_paths.py` to resolve repository-relative locations; they should not depend on the maintainer's personal Downloads directory.

## Outputs and reproducibility

Notebooks create intermediate and final analytical files locally under `data/processed/`, and model files under `models/`. These generated files are excluded from this public source repository by `.gitignore`. Re-running the pipeline regenerates them from the locally supplied source data.

No raw or transaction-level cleaned dataset is distributed in this repository. Aggregate outputs should be reviewed for disclosure risk before any are intentionally added to a public release.

## Scope and interpretation

This is an analytical portfolio project, not a production inventory-management system. Forecasts and inventory recommendations are dependent on the source dataset, assumptions, training/test periods, and model configuration documented in the notebooks. Results should be interpreted in that context.

## Citation

If you use the original dataset, cite the Mendeley Data record and comply with its attribution terms. Citation metadata for this portfolio is provided in [`CITATION.cff`](CITATION.cff).

## Source-code license

No source-code reuse license has been selected in this release preparation. Unless a license is added, the public visibility of this repository does not by itself grant permission to reuse, redistribute, or modify its code. The dataset's CC BY 4.0 license does **not** apply automatically to this project's source code.
