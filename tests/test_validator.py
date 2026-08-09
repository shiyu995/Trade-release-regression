
from trade_regression.config import BASELINE_PATH, CANDIDATE_PATH
from trade_regression.validator import find_duplicate_trade_ids, find_missing_values
from trade_regression.loader import load_trade_data


def test_baseline_has_no_duplicate_trade_ids():
    baseline=load_trade_data(BASELINE_PATH)
    dup_list=find_duplicate_trade_ids(baseline)
    assert dup_list == []

def test_candidate_has_duplicate_trade_id():
    candidate=load_trade_data(CANDIDATE_PATH)
    dup_list=find_duplicate_trade_ids(candidate)
    assert dup_list == ['T1007']

def test_baseline_has_no_missing_values():
    baseline = load_trade_data(BASELINE_PATH)
    result = find_missing_values(baseline)

    assert result == []


def test_candidate_has_missing_values():
    candidate = load_trade_data(CANDIDATE_PATH)
    result = find_missing_values(candidate)

    assert len(result) == 2
    assert {"trade_id": "T1008", "column": "portfolio"} in result
    assert {"trade_id": "T1018", "column": "cash_flow"} in result

