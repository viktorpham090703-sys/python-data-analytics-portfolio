# Stage 7 — Reproducibility Guide

## 1. Project Environment

The analysis was developed using Python and Jupyter Notebook.

Main analytical libraries:

- pandas
- NumPy
- Jupyter Notebook

The exact package versions should be recorded from the execution
environment when reproducing the project.

## 2. Required Inputs

### Raw source dataset

Expected raw dataset:

`data/raw/DataCoSupplyChainDataset.csv`

The raw dataset must remain unchanged and local. It is not included
in the public source repository.

### Additional upstream metadata input for Notebook 01

Notebook 01 also requires
`data/raw/DescriptionDataCoSupplyChain.csv` as its source metadata
dictionary when reproducing the complete notebooks 01–12 workflow.
This is an upstream dependency for Notebook 01, not a direct input
to Notebook 13 (Stage 7).

### Required upstream Stage 6 artifacts

Stage 7 requires the following eight files under
`data/processed/stage6_final/`:

1. `stage6_unified_forecasts.csv`
2. `stage6_unified_evaluation_detail.csv`
3. `stage6_unified_overall_metrics.csv`
4. `stage6_unified_monthly_metrics.csv`
5. `stage6_unified_segment_metrics.csv`
6. `stage6_model_selection_decision_matrix.csv`
7. `stage6_forecasting_limitations.csv`
8. `stage6_executive_interpretation.md`

Generate these upstream outputs by completing the preceding project
workflow (notebooks 01–12) before executing Stage 7. The Stage 7 notebook
checks these required files at startup.

The local Stage 6 directory may contain additional supporting artifacts;
the eight files above are the minimum dependencies explicitly checked
by the Stage 7 notebook.

## 3. Main Notebook

`notebooks/13_inventory_optimization.ipynb`

This notebook contains the Stage 7 inventory planning and scenario analysis.

## 4. Execution Sequence

Complete notebooks 01–12 first and verify all eight required Stage 6
final artifacts. Then execute `13_inventory_optimization.ipynb` from
top to bottom in its intended order.

The analytical sequence is:

1. Demand panel construction and validation.
2. ABC-XYZ product segmentation.
3. Historical-mean forecast evaluation.
4. Inventory assumptions and policy scenario design.
5. Inventory parameter calculations.
6. Service-level and lead-time sensitivity analysis.
7. Portfolio-level inventory scenario analysis.
8. SKU forecast risk diagnostics.
9. Forecast stress testing.
10. Management prioritization.
11. Integrated KPI consolidation.
12. Business insights and recommendations.
13. Final artifact validation.
14. Project documentation.

Do not execute downstream cells before their required upstream artifacts
have been generated.

## 5. Output Directories

Working outputs:

`data/processed/stage7_working/`

Final deliverables:

`data/processed/stage7_final/`

The working directory contains intermediate and analytical CSV artifacts.
The final directory is reserved for the curated deliverables selected
for publication.

## 6. Reproduction Procedure

1. Confirm the raw dataset exists at the expected input path.
2. Confirm the notebook exists.
3. Open the notebook in Jupyter.
4. Review the project path configuration cells.
5. Execute the notebook in order.
6. Confirm that the expected CSV outputs are generated.
7. Run the final validation section.
8. Compare validation results against the recorded audit expectations.

## 7. Validation Expectations

Validate the current run using the generated manifest, artifact
traceability checks, dataset reconciliations, and documentation audits.

Do not rely on historical audit counts as evidence that a new execution
has passed. Record the actual checks, results, and exceptions from the
current release candidate.

## 8. Reproducibility Considerations

- Use the same source dataset and analysis periods.
- Preserve the documented assumptions.
- Avoid modifying raw input data.
- Do not overwrite Stage 6 outputs.
- Check the notebook's configured paths before execution.
- Record Python and package versions for future comparison.
- Investigate any differences in row counts, metrics, or audit results.

## 9. Limitations

Reproducing the calculations does not eliminate the underlying data
limitations.

The model still depends on assumed procurement lead times, service
levels, monthly demand aggregation, and a normal-approximation framework.
It does not become a cost-optimal or operationally validated inventory
system merely because its calculations can be reproduced.
