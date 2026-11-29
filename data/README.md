# Data Governance and Local Data Preparation

This document showcases the data provenance, local data
arrangement, privacy rules, and publication limits of this study.

For data quality check, exploratory data analysis, forecasting,
predictive modeling, and stock management, the repository employs
the dataset provided by DataCo SMART SUPPLY CHAIN FOR BIG DATA ANALYSIS.

The raw source file and derived data rows are purposefully not included
in the public repository.
## 1. Data Provenance

### 1.1 Source dataset

-   **Dataset:** DataCo SMART SUPPLY CHAIN FOR BIG DATA ANALYSIS
-   **Original publication platform:** Mendeley Data
-   **Version:** Version 5
-   **DOI:**
    [10.17632/8gx2fvg2k6.5](https://doi.org/10.17632/8gx2fvg2k6.5)
-   **Original record:** [Mendeley Data -- DataCo SMART SUPPLY CHAIN FOR
    BIG DATA ANALYSIS](https://data.mendeley.com/datasets/8gx2fvg2k6/5)
-   **Access source:** [Kaggle -- DataCo Smart Supply Chain for Big Data
    Analysis](https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis)
-   **Reported source license:** [Creative Commons Attribution 4.0
    International (CC BY
    4.0)](https://creativecommons.org/licenses/by/4.0/)

This document provides information on the provenance of the data, local data preparation, privacy considerations, and scope of publication for this research.

The repository employs the **DataCo SMART SUPPLY CHAIN FOR BIG DATA ANALYSIS** dataset for the data quality assessment, exploration, demand prediction, modeling, and inventory planning. The source raw files as well as row-level derivations are purposely omitted from the open repository.

The license agreement mentioned above should be verified against the current record of the original dataset before the redistribution of the dataset. The user is responsible for compliance with the relevant license and citation rules.

### 1.2 Citation of the dataset
For citing the original dataset in any publications:

> Constante, F., Silva, F., & Pereira, A. (2019). *DataCo SMART SUPPLY
> CHAIN FOR BIG DATA ANALYSIS* (Version 5). Mendeley Data.
> https://doi.org/10.17632/8gx2fvg2k6.5

The dataset is a third-party resource. Its license and attribution requirements are separate from the license governing this repository's original source code and documentation.

## 2. Local Data Organization

### 2.1 Expected directory structure

The following tree describes the local data layout used or anticipated by the project:

``` text
data/
├── raw/
│   ├── DataCoSupplyChainDataset.csv
│   └── DescriptionDataCoSupplyChain.csv
│
├── local_only/
│   └── processed/
│       ├── fact_orders_clean.csv
│       └── fact_order_items_clean.csv
│
└── processed/
    ├── stage5_final/
    ├── stage6_working/
    ├── stage6_final/
    ├── stage7_working/
    └── stage7_final/
```

An optional `data/interim/` directory may be used for temporary intermediate files. It is excluded by `.gitignore`, but it is not currently defined as a required directory in `project_paths.py`.

  -----------------------------------------------------------------------
  Directory               Purpose                 Publication status
  ----------------------- ----------------------- -----------------------
  `data/raw/`             Original source dataset Local only
                          and accompanying data   
                          dictionary              

  `data/local_only/`      Cleaned row-level order Local only
                          and order-item datasets 

  `data/processed/`       Generated analytical    Local only
                          datasets, forecasts,    
                          evaluation results, and 
                          stage-specific          
                          artifacts               

  `data/interim/`         Optional temporary      Local only
                          intermediate files      
  -----------------------------------------------------------------------

Some directories are created only when the relevant notebook stages are executed. Their presence is therefore not required immediately after cloning the repository.

### 2.2 Required source files

Obtain the source dataset and its accompanying data dictionary, then place both files in `data/raw/`:

``` text
data/raw/
├── DataCoSupplyChainDataset.csv
└── DescriptionDataCoSupplyChain.csv
```

Do not commit these files to Git.

### 2.3 Path Management for Project

In this project, the use of `project_paths.py` file in the root directory is implemented to control the project relative paths.

Paths for:

-   Raw data source.
-   Private transaction level data after being cleaned.
-   Stage 5 forecast preparation outputs.
-   Stage 6 forecast and benchmark modeling outputs.
-   Stage 7 inventory optimization outputs.
-   Project documents, models, and outputs directories.

The notebook should be controlled via paths listed above and not machine-specific absolute paths. Notebooks must be executed from the root folder of the repository.

## 3. Information Privacy and Security

### 3.1 Restricted data

The raw data set has customer-related, order-based, and transaction-based data. The following list includes items that should not be made available in the public repository:

-   Names and other personally identifiable data of customers.
-   Email addresses and passwords of customers.
-   Street addresses and ZIP Codes.
-   Identifiers or other customer level data.
-   Raw transaction level data.
-   Clean row-level order and order item level data.
-   Any local backups and extracts with source level data.
-   Access credentials and private environment configuration.

Processing or cleaning raw data set does not mean that row level data is now publically distributable.


### 3.2 Git exclusion policy

The root `.gitignore` excludes the following local data directories:

``` gitignore
/data/raw/
/data/local_only/
/data/interim/
/data/processed/
```

These rules are intended to prevent raw, private, intermediate, and generated data files from being included in ordinary Git commits.

**Important:** `.gitignore` does not remove files that have already been tracked or committed. Before publishing changes, inspect the repository's tracked data files:

``` bash
git status --short
git ls-files data/
```

If restricted files have previously been committed, adding ignore rules or deleting the local copies does not remove those files from Git history. The repository history must be reviewed and remediated separately.

### 3.3 Privacy of notebook outputs

Jupyter Notebook files may include saved outputs in addition to source code. Check the outputs of a notebook before committing it for:

-   Previews of raw data or transaction-level data.
-   Information at the customer level or other levels of identification.
-   Sensitive or restricted fields.
-   Private paths to local files which must remain private.
-   Credentials, tokens, or environment-specific secrets.
-   And any other content that crosses the publication boundary defined
    in this document.

A notebook may reveal restricted information without having its CSV files committed.

## 4. Publication Boundary

### 4.1 Materials that could possibly be included in publications

The following materials can be published upon verification through a review process to ensure that they do not include any classified or identifiable information:

-    Statistical aggregations.
-    Non-identifiable analysis at the product/market level.
-    Results of forecast assessment and model comparisons.
-    Aggregated demand trends and charts.
-    Information related to methods and reproducibility.
-    Inventory planning scenarios and sensitivity analyses.

### 4.2 Materials to stay local

The following materials should not be shared:

- Original source CSVs.
- Row level transaction files cleaned up.
- Customer level extract files.
- Intermediate files that have source records identifiable.
- Output from notebook that shows restricted records.
- Local backups having restricted formation.
- Credentials and tokens and API keys and private config files.

### 4.3 Aggregated Outputs Review

Aggregation does not in itself make information unidentifiable. Prior to publishing any aggregated table, graph, or measure, check if:

- There are very small numbers or infrequent categories that might reveal individual records.
- There are unique sets of characteristics that might identify either the customer or transaction.
- There is sensitive information that can be deduced from several aggregated measures published.
- There is additional unnecessary information that might increase disclosure without adding to the analytical justification.

Publish only those outputs that have been reviewed and are adequately aggregated for the portfolio.

## 5. Data Handling Principles

- **Source preservation:** Keep original source files unchanged and store them locally.
- **Separation of data layers:** Keep raw data, cleaned row-level data, intermediate files, and analytical outputs in distinct locations.
- **Centralized paths:** Manage project-relative data and output locations through `project_paths.py`.
- **Local-first processing:** Keep source records and row-level derivatives outside the public repository.
- **Controlled publication:** Publish only reviewed, non-identifiable analytical results.
- **Reproducibility:** Document the dataset version, processing assumptions, notebook execution order, and software dependencies.
- **Data minimization:** Load and retain only the data needed for each analytical task.

## 6. Documentation Ownership

This file is **manually maintained project documentation**. It defines data provenance, local data organization, privacy requirements, and publication boundaries. It is not generated by the analytical notebooks.

Update this file manually when:
-   The source dataset or its version changes.
-   Required local input files change.
-   The data directory structure or centralized path definitions change.
-   Data privacy or publication requirements change.

Data-derived documentation, analytical inventories, environment snapshots, and stage-specific methodology materials generated by the notebooks are maintained separately under `docs/stage7/`. Generated documents should be reviewed before publication; they do not replace the governance responsibilities of this file.

## 7. Pre-publication Checklist

Before committing or publishing project changes, verify that:

-   [ ] The original source dataset is not included in Git.
-   [ ] Cleaned row-level transaction files are not included in Git.
-   [ ] No customer-level or identifiable information is exposed.
-   [ ] Saved notebook outputs do not contain restricted records.
-   [ ] No credentials, tokens, or private environment files are
    committed.
-   [ ] Aggregate tables and charts have been reviewed for disclosure
    risks.
-   [ ] Data paths remain consistent with `project_paths.py`.
-   [ ] `.gitignore` excludes the local data directories.
-   [ ] Dataset attribution and version information are accurate.
-   [ ] Documentation reflects the actual data organization and
    processing workflow.

**Document ownership:** Manually maintained\
**Scope:** Data provenance, local data management, privacy, and
publication governance\
**Related files:** `project_paths.py`, `.gitignore`, `README.md`, and
`docs/stage7/`
