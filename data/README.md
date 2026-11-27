# Data handling and local setup

This repository intentionally does not distribute source records or row-level cleaned transaction data.

## Source dataset

- **Dataset:** DataCo SMART SUPPLY CHAIN FOR BIG DATA ANALYSIS
- **Provider:** Mendeley Data
- **DOI:** <https://doi.org/10.17632/8gx2fvg2k6.5>
- **Source-record license:** CC BY 4.0 (verify the current record and follow its attribution conditions when downloading and using the data).

The original source contains customer-related and transaction-level fields. Keep downloaded source files and any row-level derivatives private and local. Do not add customer names, email addresses, passwords, street addresses, postal codes, customer identifiers, or transaction-level records to this repository.

## Expected local layout

```text
data/
├── raw/
│   ├── DataCoSupplyChainDataset.csv
│   └── DescriptionDataCoSupplyChain.csv
├── local_only/
│   └── processed/
│       ├── fact_orders_clean.csv
│       └── fact_order_items_clean.csv
└── processed/                 # Generated project outputs; local only
```

All three data locations are excluded from Git by the project `.gitignore`. `project_paths.py` centralizes these locations and the notebooks use it to locate the files.

## Safe publication boundary

Only publish carefully reviewed aggregate tables or charts when there is a clear portfolio purpose and disclosure risk has been checked. Do not publish row-level or customer-level data, even if it has been cleaned. Do not publish notebook outputs containing source records.
