import pytest
import pandas as pd
from trade_regression.loader import load_trade_data, load_comparison_rules
from trade_regression.config import BASELINE_PATH, RULES_PATH

def test_correct_load():
    df=load_trade_data(BASELINE_PATH)
    assert df.shape==(24,15)
    assert isinstance(df.loc[0,'trade_id'], str)

def test_load_valueError(tmp_path):
    df = pd.read_csv(BASELINE_PATH)
    df = df.drop(columns=["trade_id"])
    invalid_file = tmp_path / "missing_trade_id.csv"
    df.to_csv(invalid_file, index=False)

    with pytest.raises(ValueError) as error:
        load_trade_data(invalid_file)

    assert "trade_id" in str(error.value)

def test_load_comparison_rules():
    rules=load_comparison_rules(RULES_PATH)
    assert isinstance(rules, dict)
    assert rules["key_fields"] == ["trade_id"]
    assert rules["numeric_fields"]["pnl"]["atol"] == 1.0
    assert "trade_status" in rules["exact_fields"]