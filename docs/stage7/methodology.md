# Stage 7 — Analytical Methodology

## 1. Analytical Objective

The objective is to transform historical product-level sales observations
into a structured inventory planning and decision-support framework.

The workflow combines descriptive analytics, forecast evaluation,
inventory parameter calculations, scenario analysis, and management
prioritization.

## 2. Demand Panel Construction

Let:

- \(i\) denote a product.
- \(t\) denote a calendar month.
- \(D_{i,t}\) denote observed monthly sales quantity.

Transactions are aggregated by product and month:

\[
D_{i,t} = \sum_{j \in (i,t)} Quantity_j
\]

The product-month panel is completed for the analysis period. Missing
product-month combinations are assigned zero observed sales.

Training period:

January 2015 – December 2016.

Evaluation period:

January 2017 – September 2017.

The evaluation period is kept separate from the historical training
statistics used in the inventory parameter calculations.

## 3. ABC-XYZ Segmentation

### 3.1 ABC classification

Products are ranked by total training-period demand volume.

Cumulative demand share is calculated as:

\[
C_i =
\frac{\sum_{j=1}^{i} V_j}
{\sum_{j=1}^{n} V_j}
\]

where \(V_i\) is the training-period demand volume of product \(i\).

ABC classes are assigned using prior cumulative demand share:

- Class A: Prior_Cumulative_Share < 0.80.
- Class B: 0.80 <= Prior_Cumulative_Share < 0.95.
- Class C: Prior_Cumulative_Share >= 0.95.

Products are ranked by total training-period demand in descending order.
Product Card Id in ascending order is used as a deterministic tie-breaker.

The prior cumulative share is measured before adding the current product.
Therefore, the product that crosses the 80% or 95% threshold remains in
the class whose threshold it crosses.

This is a volume-based ABC proxy, not a consumption-value classification.

### 3.2 XYZ classification

Monthly demand variability is measured using the coefficient of variation:

\[
CV_i = \frac{\sigma_i}{\mu_i}
\]

where:

- \(\sigma_i\) is the standard deviation of monthly demand.
- \(\mu_i\) is the mean monthly demand.

XYZ classification uses the following coefficient-of-variation rules:

- Class X: CV <= 0.50.
- Class Y: 0.50 < CV <= 1.00.
- Class Z: CV > 1.00.

The standard deviation is the sample standard deviation (ddof=1) of
monthly demand during the training period. CV is calculated as sample
standard deviation divided by mean monthly demand.

All 54 products were classified as X under the stated monthly
variability thresholds. This result is specific to the training period
and the monthly aggregation used in this analysis.

This does not establish that demand is stable at daily or weekly
frequencies.

## 4. Forecast Evaluation

The historical-mean baseline forecast is calculated from the training
period and evaluated over January–September 2017.

For each evaluated product-month record \(k=(i,t)\), let actual
demand be \(A_k\) and forecast demand be \(F_k\).

### 4.1 Absolute error

\[
AE_k = |F_k-A_k|
\]

### 4.2 Signed error and bias

\[
SE_k = F_k-A_k
\]

\[
Bias_k = \frac{F_k-A_k}{A_k}
\]

A positive bias indicates over-forecasting relative to observed sales.

### 4.3 WAPE

\[
WAPE =
\frac{\sum_{k=1}^{n}|F_k-A_k|}
{\sum_{k=1}^{n}A_k}
\]

### 4.4 MAE and RMSE

\[
MAE = \frac{1}{n}\sum_{k=1}^{n}|F_k-A_k|
\]

\[
RMSE =
\sqrt{
\frac{1}{n}\sum_{k=1}^{n}(F_k-A_k)^2
}
\]

Portfolio WAPE is calculated across product-month observations. For this
evaluation, the expected panel contains 486 observations across
54 products and 9 months. Mean SKU WAPE is a separate, unweighted
average of product-level WAPE values.

## 5. Inventory Parameter Design

The model uses:

- \(P\): review period.
- \(L\): assumed procurement lead time.
- \(z\): service-level z-score.
- \(\sigma_i\): historical monthly demand standard deviation.
- \(\bar{F}_i\): mean monthly baseline forecast.

### 5.1 Safety Stock

\[
SS_i = z \times \sigma_i \times \sqrt{L}
\]

### 5.2 Reorder Point

\[
ROP_i = \bar{F}_i \times L + SS_i
\]

### 5.3 Order-up-to Level

\[
S_i =
\bar{F}_i \times (L+P)
+
z \times \sigma_i \times \sqrt{L+P}
\]

These formulas use monthly aggregation and a normal-approximation
framework. They are planning estimates under the stated assumptions.

## 6. Scenario Design

The policy design evaluates combinations of:

- Three ABC segments.
- Three service-level scenarios.
- Three procurement lead-time scenarios.

This produces 27 product-policy scenarios for each product set.

The base configuration is:

| Segment | Service level | Lead time |
|---|---:|---:|
| A | 98% | 2 months |
| B | 95% | 2 months |
| C | 90% | 2 months |

The review period is assumed to be one month.

## 7. Sensitivity Analysis

Sensitivity analysis changes one planning dimension at a time while
holding other base assumptions constant.

The analysis examines:

- Lead-time sensitivity.
- Service-level sensitivity.
- Product-level changes against the base scenario.
- Portfolio-level effects.

Percentage changes are interpreted relative to the relevant base
configuration.

## 8. Portfolio-Level Analysis

SKU-level safety stock, reorder points, and order-up-to levels are
aggregated to compare alternative portfolio configurations.

These sums represent aggregate modeled thresholds, not actual physical
inventory quantities or verified inventory positions.

The analysis uses one-factor-at-a-time scenario comparisons.

## 9. Forecast Risk Diagnostics

Product-level diagnostics combine:

- WAPE
- Signed bias
- Absolute error
- Error contribution
- Inventory parameter exposure
- Management review priority

Risk and priority categories are screening mechanisms for analytical
review. They are not proof of realized stockout risk or financial loss.

## 10. Stress Testing

Stress tests apply hypothetical changes to forecast demand and demand
variability.

Examples include:

- Forecast demand increase or decrease.
- Demand variability increase.
- Combined forecast and variability shocks.

These are deterministic hypothetical scenarios, not probability-based
forecasts of future events.

## 11. Management Recommendations

Recommendations are derived from observed demand concentration,
forecast evaluation, modeled inventory exposure, and stress-test results.

Implementation requires additional operational data, particularly
actual inventory positions, procurement lead times, stockout history,
and inventory cost information.
