from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"

RULES_PATH = PROJECT_ROOT / "config" / "comparison_rules.yaml"
BASELINE_PATH=DATA_DIR / 'baseline_production.csv'
CANDIDATE_PATH=DATA_DIR / 'candidate_v25.csv'
REQUIRED_COLUMNS = [
    "trade_id",
    "book",
    "portfolio",
    "currency",
    "product_type",
    "trade_status",
    "position",
    "price",
    "cash_flow",
    "pnl",
    "delta",
    "var_95",
    "regulatory_status",
    "eod_status",
    "as_of_time",
]