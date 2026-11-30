# Stage 7 — Assumptions, Evidence and Limitations Register

## 1. Purpose

This register distinguishes observed dataset facts from modeling
assumptions and identifies limitations that affect interpretation.

## 2. Data Availability

| Variable | Availability | Treatment |
|---|---|---|
| Historical sales quantity | Available | Used as observed demand proxy |
| Product identifier | Available | Product-level aggregation |
| Monthly demand | Derived | Aggregated from transaction records |
| On-hand inventory | Unavailable | Not modeled as observed inventory |
| Stockout history | Unavailable | Cannot estimate realized stockout frequency |
| Lost sales | Unavailable | Observed sales may be constrained by availability |
| Procurement lead time | Unavailable | Scenario assumptions used |
| Unit acquisition cost | Unavailable | ABC consumption-value analysis not possible |
| Holding cost | Unavailable | Cost optimization not possible |
| Ordering cost | Unavailable | Economic order quantity optimization not possible |
| Supplier MOQ | Unavailable | MOQ constraints not modeled |

## 3. Planning Assumptions

| Parameter | Assumption | Interpretation |
|---|---|---|
| Review period | 1 month | Planning assumption |
| Lead time | 1, 2, 3 months | Scenario assumptions |
| Base lead time | 2 months | Selected base scenario |
| A service level | 98% | Policy assumption |
| B service level | 95% | Policy assumption |
| C service level | 90% | Policy assumption |
| Service-level sensitivity | 90%, 95%, 98% | Alternative policy scenarios |
| Demand distribution | Normal approximation | Modeling assumption |
| Forecast baseline | Historical mean | Baseline forecasting method |

## 4. Interpretation Limitations

### 4.1 Observed sales versus true demand

Historical sales are used as a proxy for demand.

Without stock availability, stockout, and lost-sales records, observed
sales cannot be confirmed as unconstrained demand.

### 4.2 ABC classification

ABC classification is based on demand volume, not annual consumption
value. The operational thresholds are A when Prior_Cumulative_Share < 0.80,
B when 0.80 <= Prior_Cumulative_Share < 0.95, and C otherwise. The product
crossing a cumulative threshold remains in the class being completed.
Financial importance may differ if unit costs vary substantially between
products.

### 4.3 XYZ classification

The XYZ result reflects monthly demand variability over the training
period. X is defined as CV <= 0.50, Y as 0.50 < CV <= 1.00, and Z as CV > 1.00.
CV uses the sample standard deviation (ddof=1) divided by mean monthly
demand. It does not prove stability at daily or weekly frequencies.

### 4.4 Forecast performance

Forecast metrics describe performance during the selected evaluation
period. They do not guarantee future performance.

Mean SKU WAPE is unweighted and may be disproportionately affected by
products with small actual demand denominators.

### 4.5 Inventory parameter estimates

Safety stock, reorder point, and order-up-to level depend on assumed
lead times, service levels, monthly demand statistics, and the
normal-approximation framework.

They are scenario-based model outputs, not measured inventory positions.

### 4.6 Stress testing

Stress multipliers are hypothetical. They are used to understand
parameter sensitivity, not to predict the probability of future shocks.

### 4.7 Cost optimization

The analysis does not establish a cost-optimal inventory policy because
unit acquisition cost, holding cost, ordering cost, and other relevant
financial inputs are unavailable.

### 4.8 Operational implementation

Before implementation, the model should be recalibrated with actual
procurement lead-time distributions, inventory records, stockout
history, supplier constraints, and service-level definitions.

## 5. Recommended Additional Data

| Data required | Why it matters |
|---|---|
| On-hand inventory by SKU and date | Determine actual inventory position |
| Purchase order dates | Measure procurement lead time |
| Goods receipt dates | Measure actual supplier delivery time |
| Stockout records | Measure availability failures |
| Lost-sales estimates | Improve demand estimation |
| Unit acquisition cost | Enable consumption-value ABC |
| Holding cost | Estimate inventory carrying cost |
| Ordering cost | Support replenishment cost analysis |
| Supplier MOQ | Model purchasing constraints |
| Product lifecycle status | Identify discontinued or declining products |

## 6. Appropriate Claims

The project supports statements about:

- Historical demand concentration.
- Forecast evaluation-period performance.
- Differences in forecast bias across ABC segments.
- Sensitivity of modeled inventory parameters to assumptions.
- Scenario-based management priorities.

The project does not establish:

- Actual stockout reduction.
- Realized cost savings.
- A financially optimal replenishment policy.
- Actual supplier lead-time performance.
- Future demand certainty.
