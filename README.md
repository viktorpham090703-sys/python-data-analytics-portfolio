# End-to-End Data Analytics for Demand Forecasting and Inventory Planning
**An Independent Learning Project in Data Analytics, Predictive Analytics, and Operations Research**

**Author:** Pham Hoang Anh  
**Project type:** Individual academic and technical portfolio  
**Primary language:** Python  
**Repository:** [python-data-analytics-portfolio](https://github.com/viktorpham090703-sys/python-data-analytics-portfolio)

## 1. Project Overview

In this repository, an end-to-end, Jupyter Notebook based project on the **DataCo SMART SUPPLY CHAIN FOR BIG DATA ANALYSIS** dataset is presented. This example shows how one can build a well-thought out analytics pipeline that includes raw data assessment and preparation, exploratory analysis, demand forecasting, evaluation of models, and inventory planning.

The key research question that defines this project is

> **How to convert historical transactional data into reliable demand information, forecast evaluation, and inventory planning decisions?**

The project was created independently with further focus on business analytics, predictive analytics and operations research as a learning portfolio project.

Instead of considering forecasting just a modeling task, the repository brings together the process of data quality assessment and validation, analytics pipeline development, time series validation, model diagnostics, and inventory policies assumptions.

### This project demonstrated:

- Assessment, profiling, and validation of data quality.
- Data preparation at the transactional stage and creating tables for analytics.
- Analysis of the processes of supply chains and e-commerce.
- Time series analysis and introduction to demand forecasting.
- Temporal feature engineering and using machine learning for forecasting.
- Distribution of forecast errors, per item, and intermittent demands diagnosis.
- Benchmarking and model assessment.
- ABC-XYZ demand classification and inventory management under uncertainty.
- Reproducible analytical processes with Python and Jupyter Notebooks.

This is a portfolio project and decision support system. It is **not** an inventory management system.

## 2. The project objectives:

- **Establish high-quality data:** Analyze the properties of the primary data in terms of its structure, consistency, integrity, and ability to be analyzed further.
- **Create an analytical dataset:** Create a tabular representation of the transactional data and monthly requirements for the products.
- **Demand behavior analysis:** Analyze the patterns and products properties and even the structural changes to improve the forecasting accuracy.
- **Analyze of different approaches to forecasting:** Develop of several methods, including baseline, statistical, and machine learning models.
- **Forecast transformation into planning data:**. Analyze the demand segmentation and forecast to estimate the required inventory.

## 3. Dataset and Data Governance

### 3.1 Dataset source

The project uses the **DataCo SMART SUPPLY CHAIN FOR BIG DATA ANALYSIS** dataset.

- **Download/discovery source:** [Kaggle – DataCo Smart Supply Chain for Big Data Analysis](https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis)
- **Original publication:** [Mendeley Data – DataCo SMART SUPPLY CHAIN FOR BIG DATA ANALYSIS, Version 5](https://data.mendeley.com/datasets/8gx2fvg2k6/5)
- **DOI:** [10.17632/8gx2fvg2k6.5](https://doi.org/10.17632/8gx2fvg2k6.5)
- **Original dataset license:** [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)

Kaggle is the source from which the dataset was retrieved for the current study. Original publication and citation of the dataset is linked to the Mendeley Data record. The original dataset should be cited separately from the portfolio repository.

### 3.2 Dataset characteristics

The source dataset has roughly 180,519 transactions and 53 features. Raw data spans from January 2015 to January 2018.

The current study leverages the transaction and product data in order to create analytics data sets of various granularity. For purposes of demand forecast and inventory planning, the transaction quantities are summarized by month and product.

The principal forecasting periods are:

| Component | Period |
|---|---|
| Raw dataset coverage | January 2015 – January 2018 |
| Forecasting training period | January 2015 – December 2016 |
| Forecast evaluation period | January 2017 – September 2017 |
| Forecast evaluation horizon | 9 months |
| Product cohort used in the core forecasting/inventory workflow | 54 products |

### 3.3 Definition of Demand and Treatment of Transactions

The `Monthly_Units` variable of the project is generated through the sum of the `Order Item Quantity` at the product-month level. This is understood as a transaction-sales quantity proxy and not as an unconstrained latent demand of customers.

The current approach includes records that have `CANCELED` and `SUSPECTED_FRAUD` order status instead of excluding them while creating the demand proxy. This is a deliberate choice of the project concerning data treatment and should be taken into account when analyzing the sales proxy created by it.

Missing product-month combination in the analytical panel is treated as zero observed sales. This does not mean that the product was available for purchase or there was no latent demand during the month.

### 3.4 Privacy and Repository Boundaries
The open repository does not distribute the raw dataset or clean transactions on the row level. Source data and other sensitive data must stay local.

Do not include:

- Unprocessed CSV source files.
- Processed row-level transaction data or customer-level extracts.
- Names of customers, their email addresses, passwords, street addresses, zip/postal codes, or customer IDs.
- Private backup files, authentication credentials, or local environment files.
- Output from notebooks with details about source-level or customer-level data.

Only properly vetted aggregate outputs should be included for publication. See the details of the local data organization and publication limits in the [`data/README.md`](data/README.md) file.

## 4. Analytical Workflow

The repository is structured into **seven stages in thirteen ordered Jupyter Notebooks**. The notebooks should be executed sequentially, as subsequent stages will rely on output data artifacts created in previous stages of the process.

| Stage | Notebook | Main purpose |
|---|---|---|
| Stage 1 | `01_data_quality_profile.ipynb` | Profiling of the source data dataset, schema inspection, missing values detection, duplication and data consistency. |
| Stage 2 | `02_data_cleaning_and_model_tables.ipynb` | Cleaning of the source data and creating local analytical model table. |
| Stage 3 | `03_exploratory_data_analysis.ipynb` | Analyzing demand, products, markets, delivery and profitability patterns; creation of aggregate EDA tables locally. |
| Stage 4 | `04_demand_forecasting.ipynb` | Creation of demand forecasting inputs, baselines, validation and diagnostics for markets. |
| Stage 5 | `05_structural_break_investigation.ipynb` | Structural analysis and preparation of product-level forecasting handoff tables. |
| Stage 6 | `06_forecasting_input_audit.ipynb` | Validation of forecasting inputs and eligibility. |
| Stage 6 | `07_temporal_feature_engineering.ipynb` | Temporal feature engineering and training of statistical and ML demand forecasting models. |
| Stage 6 | `08_recursive_fixed_origin_ml_forecasting.ipynb` | Creating recursive fixed-origin ML demand forecasts. |
| Stage 6 | `09_ml_forecast_distribution_audit.ipynb` | Analysis of forecast distributions, forecast coverage and forecast concentration. |
| Stage 6 | `10_ml_product_level_diagnostics.ipynb` | Diagnostics of product-level forecasts and demand patterns. |
| Stage 6 | `11_intermittent_demand_forecasting.ipynb` | Modeling of intermittent-demand products. |
| Stage 6 | `12_unified_model_benchmark.ipynb` | Aggregating forecasts and evaluation of models on a common benchmark. |
| Stage 7 | `13_inventory_optimization.ipynb` | Translation of demand and forecast into inventory policies, safety stock levels, reorder points and scenario analysis. |

### Stage 1 – Data Quality Assessment and Profiling

Stage 1 is all about assessing the data quality and profiling before transforming data into analyzable data. This is done by assessing schema, dimensions, missing data, duplicates, and the consistency of the data set. The reason for stage 1 is the need to identify any data quality issues that may affect future analysis.

### Stage 2 - Data Preparation and Analytical Data Modeling

Stage 2 includes the preparation of the data for analysis as well as creation of tables. The separation between data preparation and analytical data modeling has been made for consistency in future analytical notebooks.

### Stage 3 - Data Exploration

This stage covers exploration of the data set from various operations and business aspects like demand, products, markets, distribution, and profitability. Summaries in stage 3 are used for forecasting analysis.

### Stage 4 — Time-Series Demand Forecasting Foundations

The fourth stage develops demand-forecasting inputs and baseline analysis. It examines market-level demand behavior, validation considerations, and forecast distributions to establish a foundation for more granular modeling.

### Stage 5 — Structural Change and Demand-Pattern Investigation

The fifth stage investigates potential structural changes in the observed demand series and prepares product-level inputs for the next forecasting stage. The analysis is exploratory; it should not be interpreted as a formal causal explanation of demand changes.

### Stage 6 — Predictive Modeling and Forecast Evaluation

Stage 6 spans seven notebooks:

1. `06_forecasting_input_audit.ipynb`
2. `07_temporal_feature_engineering.ipynb`
3. `08_recursive_fixed_origin_ml_forecasting.ipynb`
4. `09_ml_forecast_distribution_audit.ipynb`
5. `10_ml_product_level_diagnostics.ipynb`
6. `11_intermittent_demand_forecasting.ipynb`
7. `12_unified_model_benchmark.ipynb`

These notebooks will assess forecasting eligibility and inputs, design temporal features, create recursive origin-fixed machine learning forecasts, analyze forecast distributions, diagnose individual product behavior, investigate intermittent demand products, and summarize modeling results.

The unified benchmark employs an evaluation framework that allows for comparison of different forecasting techniques. The project computes WAPE, among other error and bias measures, so that portfolio-level performance is not mixed up with an unweighted average of product-level performance.

### Stage 7 – Inventory Optimization and Quantitative Analysis

The last notebook, `13_inventory_optimization.ipynb`, uses the analytics developed in the previous notebooks to construct scenario-based inventory optimization framework. It includes:

- Product demand segmentation based on ABC and XYZ approaches.
- Baseline historical mean forecast performance evaluation.
- Lead time and service level assumptions.
- Safety stock, reorder point, and order-up-to-level calculation.
- Lead time and service level sensitivity analysis.
- Portfolio and individual product-level scenario comparison.
- Forecast risk analysis and prioritization of management actions.
- Stress test simulation and business analysis implications.

ABC classification is determined by the historical demand volume as a proxy since unit cost of acquisition is unknown. Inventory parameters are scenario-based estimates, not actual inventory levels.

## 5. Forecast evaluation

Performance of the forecasting model is evaluated for the held-out period from January to September 2017. There are several metrics used in the project for assessing the quality of forecasts as well as forecast error distribution.

### 5.1 Metrics

| Metric | Description |
|---|---|
| WAPE | Total forecast error (absolute) divided by total actual demand. |
| MAE | Average forecast error (absolute). |
| RMSE | Error metric which punishes large forecast deviations more. |
| Bias | Direction of forecast vs actual demand difference; positive value means over-forecasting. |
| Mean SKU WAPE | Unweighted average of product-level WAPE metrics. |

Metrics like portfolio WAPE and mean SKU WAPE cannot be used interchangeably. The former is weighted and considers proportion of actual demand for the products, while the latter is unweighted and is highly sensitive to the products having small denominators for the actual demand.

### 5.2 Stage 6 results confirmation

WAPE metrics confirmed during the Stage 6 analysis:

| Forecasting approach | WAPE |
|---|---:|
| Historical Mean | 13.633% |
| Random Forest | 15.316% |
| Gradient Boosting | 19.261% |

Under this assessment, the Historical Mean benchmark gave a lower WAPE value than the two listed machine learning models. This is an interesting outcome of the analysis: increasing model complexity does not mean improved performance of out-of-sample forecasting.

These values represent the specified period and the project setting. They cannot be treated as a guarantee of future performance nor as proof that one model will perform better on another dataset, another period, or different set of products.

## 6. Methodology of inventory planning

Stage 7 involves translation of the monthly sales volumes and forecasts into the inventory planning parameters based on certain assumptions.

### 6.1 Segmentation of the demand

- **ABC-classification**: grouping of the products by cumulative volume contribution to the demand.
- **XYZ-classification**: evaluation of the products by monthly variation in the demand including the coefficient of variation.

The ABC classification is the volume-based classification and, therefore, cannot be considered financial consumption-value classification since the unit cost of acquiring the product is unavailable in the source data.

### 6.2 Parameters of inventory model

Model assumes the following parameters:

- **Safety Stock (SS):** artificial buffer to compensate for demand variability.
- **Reorder point (ROP):** artificial level to initiate replenishment.
- **Order up to level (S):** artificial level in planning horizon (lead time + review interval).

They are calculated based on the monthly data of the demand and normal approximation approach. The calculations are made with certain assumptions on lead times of procurement, service levels, and review period.

### 6.3 Planning assumptions

The base planning configuration documented for Stage 7 uses:

| Parameter | Base assumption |
|---|---:|
| ABC-A service level | 98% |
| ABC-B service level | 95% |
| ABC-C service level | 90% |
| Procurement lead time | 2 months |
| Review period | 1 month |

Alternative service-level and lead-time scenarios are also examined. These values are **planning assumptions**, not observed supplier or company operating settings.

### 6.4 Interpretation

Aggregated reorder points and order-up-to points denote sums of product-level thresholds as per the model. These are not actual quantities of on-hand inventories and do not form an optimum replenishment strategy.

## 7. Technology Stack

The technology stack of the project includes:

| Area       | Tools          |
|------------|----------------|
| Programming | Python         |
| Data       | Pandas, NumPy  |
| Science    | SciPy          |
| Statistics | Statsmodels    |
| ML         | Scikit-learn   |
| Visual     | Matplotlib     |
| Utilities  | Joblib         |
| Interact   | JupyterLab, IPython, IPykernel |
| Workflow   | Git, GitHub, VS Code, Terminal |

The pinned dependencies are found in [`requirements.txt`](requirements.txt). The development environment used for documentation is Python 3.14.7 on macOS.

## 8. Repository Structure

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

The repository's notebooks and documentation are intended to be read together. Stage 7's supporting documentation provides more detail on formulas, assumptions, generated artifacts, and reproducibility.

## 9. Reproducibility and Setup

### 9.1 Clone the repository

```bash
git clone https://github.com/viktorpham090703-sys/python-data-analytics-portfolio.git
cd python-data-analytics-portfolio
```

### 9.2 Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m ipykernel install --user \
  --name data-analytics-portfolio \
  --display-name "Python (Data Analytics Portfolio)"
```

On Windows PowerShell, activate the environment with:

```powershell
.venv\Scripts\Activate.ps1
```

### 9.3 Prepare the dataset

Download the dataset from the [Kaggle dataset page](https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis), and review the original [Mendeley Data record](https://doi.org/10.17632/8gx2fvg2k6.5) for publication and attribution information.

Place the required CSV files in `data/raw/`:

```text
data/raw/
├── DataCoSupplyChainDataset.csv
└── DescriptionDataCoSupplyChain.csv
```

Do not add these files to Git. The repository's `.gitignore` is designed to keep raw, local-only, and generated data out of the public source release.

### 9.4 Execute the notebooks

Open JupyterLab from the repository root:

```bash
jupyter lab
```

### 
Select the **Python (Data Analytics Portfolio)** kernel and execute notebooks `01`-`13`, in order.

Notebook 7 requires some inputs that are created during Stage 6. Namely, notebook 7 will search for required outputs from Stage 6 located in `data/processed/stage6_final/`. In order to run the inventory planning notebook, finish the previous steps in the process.

The notebooks use the `project_paths.py` file to find relative paths inside the project. If you get some errors during execution, make sure you are in the root of the repository and have all required input files and other artifacts.

Find instructions on how to reproduce this particular stage of the notebook execution process in the following file: [`docs/stage7/reproducibility_guide.md`](docs/stage7/reproducibility_guide.md).

### 9.5 Reproducibility notes

Dependencies and environment snapshot is included in the repository. Reproducibility depends on the use of the same version of the dataset, input files, notebook execution sequence, assumptions made and software environment.

Generated files are not an alternative to the actual execution of the process. Execute the notebooks and check validation output.

## 10. Assumptions and Limitations

This project is set up in a way that clearly outlines the evidentiary boundaries of the project. In this respect, the project findings should be taken into account keeping the following limitations in mind.

### Data limitations

- Sales volumes are used as the indicator of demand.
- Data lacks the information regarding stock status and losses due to stockout to obtain an unrestricted demand.
- Currently existing aggregated demand has `CANCELED` and `SUSPECTED_FRAUD` states that can affect the use of sales volumes as the demand indicator.
- Raw and row level data are deliberately not provided in this repository.

### Forecasting limitations

- The measures of forecasting accuracy are calculated based on a particular historical period and set of products.
- Historical performance does not guarantee future performance.
- Product-level metrics, in particular WAPE for low volume products, are volatile.
- Exploratory structural changes analysis does not prove the causation by itself.

### Inventory model limitations

The provided information lacks the required input factors necessary to construct an optimal or operationally optimal inventory model, which are:

- Inventory levels per item and date.
- Procurement lead-time distribution.
- Record of stockouts and lost sales.
- Unit purchase price.
- Inventory and ordering costs.
- Supplier minimum order size and other procurement restrictions.

Thus, the inventory model uses the explicit lead-time and service level assumptions. It determines the inventory parameters of the scenario, not actual inventory levels or the optimal order quantity from the financial perspective.

### Appropriate interpretation

The project allows for analysis of historical trends, accuracy of forecasting, concentration of demand and the impact of assumptions used on the estimated inventory parameters.

It **does not** provide proof of actual stockout minimization, actual cost minimization, future demand predictability, supplier reliability or optimal inventory policy from financial perspective.

Refer to [docs/stage7/assumptions_and_limitations.md](docs/stage7/assumptions_and_limitations.md) for further assumptions and evidence list.

## 11. Possible Improvements in the Future

- **Development of the forecasting technique**: assessment of the quality of forecasts by means of different techniques and choice of proper forecast strategy via rolling origin method.
- **Probabilistic approach**: assessment of the range of confidence of forecast and the connection between it and the safety margin.
- **Demand calculation**: evaluation of possibility of calculation of the actual demand basing on stockouts and supplies.
- **Optimization**: taking into consideration such parameters as cost of acquisition, cost of storage, ordering, shortage, and service in the objective function of the problem of optimization.
- **Constraints**: considering the lead time of the supplier, minimal quantity of orders, capacity, and other limitations.
- **Monitoring**: creating the dashboard for monitoring errors, biases, changes in demand, and sensitivity of the inventory management system.
- **Verification**: verification of implementation of the project through the data.

## 12. Citation and Acknowledgements

If you use or refer to the underlying dataset, cite its original publication:

> Constante, F., Silva, F., & Pereira, A. (2019). *DataCo SMART SUPPLY CHAIN FOR BIG DATA ANALYSIS* (Version 5). Mendeley Data. https://doi.org/10.17632/8gx2fvg2k6.5

The dataset was accessed through [Kaggle](https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis). The original Mendeley Data publication is identified here for attribution and citation.

For this portfolio repository, citation metadata is provided in [`CITATION.cff`](CITATION.cff).

## 13. License

### Source code

The original source code and project materials developed for this repository are licensed under the **MIT License**.

Copyright (c) 2026 Pham Hoang Anh.

See [`LICENSE`](LICENSE) for the full license text.

### Third-party dataset

The DataCo SMART SUPPLY CHAIN dataset is a separate third-party resource and is licensed under the **Creative Commons Attribution 4.0 International (CC BY 4.0)** license as identified by its original Mendeley Data publication.

- [Kaggle dataset page](https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis)
- [Original Mendeley Data publication](https://doi.org/10.17632/8gx2fvg2k6.5)
- [CC BY 4.0 license terms](https://creativecommons.org/licenses/by/4.0/)

The MIT License applies only to the original source code and project materials developed for this repository. It does not replace or override the license governing the third-party dataset, nor does it apply to third-party dependencies. Any use or redistribution of the dataset must comply with its original license and attribution requirements.


**Project author:** Pham Hoang Anh  
**Repository:** [github.com/viktorpham090703-sys/python-data-analytics-portfolio](https://github.com/viktorpham090703-sys/python-data-analytics-portfolio)
