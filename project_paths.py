"""
Centralized project paths for the DataCo Supply Chain portfolio.

Privacy conventions:
- Raw source datasets belong in data/raw/.
- Transaction-level cleaned datasets belong in data/local_only/processed/.
- Analytical intermediate outputs belong in data/processed/.
- Models and generated outputs remain local and are gitignored.

Importing this module does not create directories or read/write data.
"""

from pathlib import Path


# ============================================================
# 1. PROJECT ROOT
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parent


# ============================================================
# 2. DATA DIRECTORIES
# ============================================================

DATA_DIR = PROJECT_ROOT / "data"

RAW_DIR = DATA_DIR / "raw"

LOCAL_ONLY_DIR = DATA_DIR / "local_only"
LOCAL_PROCESSED_DIR = LOCAL_ONLY_DIR / "processed"

PROCESSED_DIR = DATA_DIR / "processed"


# ============================================================
# 3. RAW INPUT FILES
# ============================================================

RAW_DATASET_FILE = RAW_DIR / "DataCoSupplyChainDataset.csv"

DATA_DICTIONARY_FILE = RAW_DIR / "DescriptionDataCoSupplyChain.csv"


# ============================================================
# 4. PRIVATE TRANSACTION-LEVEL DATASETS
# ============================================================

CLEAN_ORDERS_FILE = (
    LOCAL_PROCESSED_DIR / "fact_orders_clean.csv"
)

CLEAN_ORDER_ITEMS_FILE = (
    LOCAL_PROCESSED_DIR / "fact_order_items_clean.csv"
)


# ============================================================
# 5. STAGE 5 — FORECASTING PREPARATION
# ============================================================

STAGE5_FINAL_DIR = PROCESSED_DIR / "stage5_final"


# ============================================================
# 6. STAGE 6 — FORECASTING AND MODEL BENCHMARKING
# ============================================================

STAGE6_WORKING_DIR = PROCESSED_DIR / "stage6_working"

STAGE6_FINAL_DIR = PROCESSED_DIR / "stage6_final"


# ============================================================
# 7. STAGE 7 — INVENTORY OPTIMIZATION
# ============================================================

STAGE7_WORKING_DIR = PROCESSED_DIR / "stage7_working"

STAGE7_FINAL_DIR = PROCESSED_DIR / "stage7_final"


# ============================================================
# 8. MODELS AND GENERATED OUTPUTS
# ============================================================

MODELS_DIR = PROJECT_ROOT / "models"

STAGE6_MODELS_DIR = MODELS_DIR / "stage6"

OUTPUTS_DIR = PROJECT_ROOT / "outputs"


# ============================================================
# 9. DOCUMENTATION
# ============================================================

DOCS_DIR = PROJECT_ROOT / "docs"

STAGE7_DOCS_DIR = DOCS_DIR / "stage7"


# ============================================================
# 10. EXPLICIT PATH UTILITIES
# ============================================================

def ensure_directory(path: Path) -> Path:
    """Create a directory only when explicitly requested."""
    path = Path(path)
    path.mkdir(parents=True, exist_ok=True)
    return path


def require_file(path: Path, description: str = "Input file") -> Path:
    """Validate that a required input file exists."""
    path = Path(path)

    if not path.is_file():
        raise FileNotFoundError(
            f"{description} not found: {path}"
        )

    return path
