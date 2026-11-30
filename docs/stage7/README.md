# Stage 7 — Inventory Planning, Forecast Risk & Scenario Analysis

## 1. Project Overview

This project develops a data-driven inventory planning and decision-support
framework using historical supply chain transaction data.

The analysis integrates demand segmentation, baseline forecast evaluation,
inventory parameter design, sensitivity analysis, portfolio-level scenario
assessment, forecast risk diagnostics, and management recommendations.

The project is designed to demonstrate applied capabilities in:

- Business Analytics
- Demand and forecast analysis
- Inventory planning
- Quantitative scenario analysis
- Sensitivity and stress testing
- Operations Research-oriented decision support
- Data validation and reproducible analytical workflows

## 2. Business Problem

Inventory decisions require balancing product availability against the
risk of holding excessive inventory.

However, historical transaction datasets do not always contain all the
operational and financial variables required for a fully cost-optimized
inventory model.

This project therefore separates:

1. What can be measured from historical data.
2. What must be represented through explicit planning assumptions.
3. What additional operational data would be required for implementation.

## 3. Dataset and Analysis Period

Input dataset:

- `DataCoSupplyChainDataset.csv`
- Original dataset dimensions: 180,519 records and 53 columns.

The raw source contains customer-related identifiers and contact/location
fields. It must remain outside the public release. Do not publish raw
records, row-level derivatives, credentials, or customer-level outputs.

Demand panel:

- Training period: January 2015 – December 2016.
- Forecast evaluation period: January 2017 – September 2017.
- Product coverage: 54 products.
- Training panel: 1,296 product-month observations.
- Evaluation panel: 486 product-month observations.

Monthly demand was aggregated at product level. Missing product-month
combinations within the analysis panel were represented as zero demand.

Observed sales are used as a demand proxy. They should not automatically
be interpreted as unconstrained customer demand because stock availability
and lost-sales information are unavailable.

## 4. Analytical Workflow

### 4.1 Demand preparation

- Build a monthly product-level demand panel.
- Complete missing product-month combinations with zero demand.
- Separate training and evaluation periods.
- Validate product-month uniqueness and data completeness.

### 4.2 ABC-XYZ segmentation

- ABC classification uses historical demand volume with prior cumulative demand-share thresholds: A below 80%, B below 95%, and C for the remaining products.
- XYZ classification uses monthly demand variability: X at CV <= 0.50, Y at 0.50 < CV <= 1.00, and Z above 1.00.
- The analysis identifies product concentration and variability patterns.

Important: ABC is not based on annual consumption value because unit
acquisition cost is unavailable.

### 4.3 Forecast evaluation

A historical-mean baseline forecast is evaluated against actual demand.

Evaluation metrics include:

- WAPE
- Bias
- MAE
- RMSE
- Absolute forecast error
- Segment-level error contribution

Portfolio WAPE is calculated over product-month evaluation
observations as total absolute error divided by total actual demand.
Mean SKU WAPE is an unweighted average across products; these metrics
are not interchangeable.

### 4.4 Inventory parameter design

The model estimates:

- Safety Stock (SS)
- Reorder Point (ROP)
- Order-up-to Level (S)

The analysis uses multiple service-level and procurement lead-time
scenarios rather than claiming that assumed values are observed facts.

### 4.5 Sensitivity and portfolio analysis

The project examines changes in inventory parameters under alternative:

- Service-level assumptions
- Lead-time assumptions
- Forecast demand scenarios
- Demand variability scenarios

Portfolio-level comparisons aggregate SKU-level modeled thresholds.
They do not represent physically measured on-hand inventory.

### 4.6 Forecast risk and management prioritization

SKU-level diagnostics identify forecast errors, positive or negative bias,
error contribution, and management review priorities.

### 4.7 Business insights

The final analysis consolidates quantitative findings into management
recommendations and identifies additional operational data required
before implementation.

## 5. Key Results

### Demand concentration

- ABC-A: 8 products, approximately 83.87% of training demand.
- ABC-B: 27 products, approximately 11.18%.
- ABC-C: 19 products, approximately 4.95%.

### Forecast evaluation

- Portfolio WAPE: approximately 13.63%.
- ABC-A mean SKU WAPE: approximately 4.65%.
- ABC-B mean SKU WAPE: approximately 183.98%.
- ABC-C mean SKU WAPE: approximately 168.01%.

Mean SKU WAPE is unweighted and should not be confused with portfolio WAPE.

### Forecast bias

ABC-B and ABC-C exhibit substantial positive forecast bias in the
evaluation period. This indicates over-forecasting relative to observed
sales in the evaluation data.

### Inventory planning

The base planning configuration uses:

- ABC-A service level: 98%.
- ABC-B service level: 95%.
- ABC-C service level: 90%.
- Assumed procurement lead time: 2 months.
- Review period: 1 month.

These are planning assumptions, not observed operational settings.

## 6. Limitations

The dataset does not provide all variables required for a fully
operational or cost-optimal inventory model.

Unavailable variables include:

- Actual on-hand inventory
- Stockout and lost-sales history
- Procurement lead-time observations
- Unit acquisition cost
- Holding cost
- Ordering cost
- Supplier minimum order quantities

Consequently, the project estimates scenario-based inventory thresholds.
It does not establish a financially optimal replenishment policy.

## 7. Validation Status

Validation results must be reported from the current project execution
and the current independent release audit.

Historical audit counts are not treated as current deployment approval.
The release candidate must pass artifact integrity, privacy,
documentation, and reproducibility checks before publication.

## 8. Technology

- Python
- Pandas
- NumPy
- Jupyter Notebook
- CSV-based analytical outputs

## 9. Reproducibility

The analytical outputs are stored under:

`data/processed/stage7_working/`

The notebook used for this workflow is:

`notebooks/13_inventory_optimization.ipynb`

Refer to the methodology, assumptions, data dictionary, and execution
guide in `docs/stage7/` before reproducing or extending the analysis.
