# Stage 7 — Project Structure

## 1. Main Project Components

| Path | Purpose |
|---|---|
| `notebooks/13_inventory_optimization.ipynb` | Stage 7 analytical workflow |
| `data/raw/` | Original source data |
| `data/processed/stage7_working/` | Intermediate and analytical outputs |
| `data/processed/stage7_final/` | Curated final deliverables |
| `docs/stage7/` | Documentation and reproducibility materials |

## 2. Stage 7 Working Output Inventory

| File | Rows | Columns |
|---|---:|---:|
| `stage7_abc_forecast_risk_summary.csv` | 3 | 12 |
| `stage7_abc_xyz_product_classification.csv` | 54 | 22 |
| `stage7_business_insights_audit.csv` | 10 | 3 |
| `stage7_dataset_validation.csv` | 19 | 2 |
| `stage7_forecast_evaluation_panel.csv` | 486 | 8 |
| `stage7_forecast_risk_diagnostics_audit.csv` | 10 | 3 |
| `stage7_forecast_risk_tier_summary.csv` | 2 | 8 |
| `stage7_forecast_stress_scenario_register.csv` | 10 | 5 |
| `stage7_forecast_stress_test_abc_summary.csv` | 30 | 6 |
| `stage7_forecast_stress_test_audit.csv` | 10 | 3 |
| `stage7_forecast_stress_test_portfolio.csv` | 10 | 14 |
| `stage7_forecast_stress_test_sku_level.csv` | 540 | 27 |
| `stage7_historical_mean_baseline_forecast.csv` | 486 | 6 |
| `stage7_integrated_abc_kpi_scorecard.csv` | 3 | 28 |
| `stage7_integrated_business_findings.csv` | 8 | 8 |
| `stage7_integrated_kpi_audit.csv` | 11 | 3 |
| `stage7_integrated_portfolio_kpis.csv` | 9 | 4 |
| `stage7_integrated_stress_scenario_comparison.csv` | 6 | 14 |
| `stage7_inventory_assumption_register.csv` | 8 | 6 |
| `stage7_inventory_base_scenario.csv` | 3 | 5 |
| `stage7_inventory_lead_time_sensitivity.csv` | 27 | 12 |
| `stage7_inventory_parameter_audit.csv` | 10 | 2 |
| `stage7_inventory_parameters_by_scenario.csv` | 486 | 28 |
| `stage7_inventory_sensitivity_audit.csv` | 10 | 2 |
| `stage7_inventory_sensitivity_summary.csv` | 27 | 14 |
| `stage7_inventory_sensitivity_vs_base.csv` | 486 | 39 |
| `stage7_inventory_service_level_sensitivity.csv` | 27 | 12 |
| `stage7_lead_time_scenarios.csv` | 3 | 4 |
| `stage7_management_prioritization_audit.csv` | 10 | 3 |
| `stage7_management_priority_abc_summary.csv` | 4 | 10 |
| `stage7_management_priority_summary.csv` | 2 | 8 |
| `stage7_management_recommendation_matrix.csv` | 5 | 7 |
| `stage7_policy_design_matrix.csv` | 27 | 11 |
| `stage7_portfolio_inventory_impact.csv` | 25 | 22 |
| `stage7_portfolio_inventory_impact_audit.csv` | 10 | 2 |
| `stage7_portfolio_inventory_products.csv` | 1350 | 31 |
| `stage7_portfolio_scenario_configurations.csv` | 25 | 6 |
| `stage7_portfolio_segment_impact.csv` | 75 | 14 |
| `stage7_scenario_audit.csv` | 8 | 2 |
| `stage7_service_level_scenarios.csv` | 9 | 4 |
| `stage7_sku_forecast_risk_diagnostics.csv` | 54 | 38 |
| `stage7_sku_management_prioritization.csv` | 54 | 50 |
| `stage7_training_demand_panel.csv` | 1296 | 9 |
| `stage7_training_zero_demand_profile.csv` | 24 | 5 |

## 3. Documentation Files

- `README.md`: project overview and key results.
- `methodology.md`: analytical methods and formulas.
- `assumptions_and_limitations.md`: evidence boundaries and assumptions.
- `data_dictionary.md`: actual CSV schemas and metric definitions.
- `reproducibility_guide.md`: execution instructions.
- `project_structure.md`: directory and artifact inventory.

## 4. Data Integrity Principle

Stage 7 outputs are stored separately from the original Stage 6 workflow.
The original raw dataset should remain unchanged. Intermediate and
final outputs should be clearly distinguished.
