from trade_regression.comparator import match_outputs, compare_exact_fields
from trade_regression.config import RULES_PATH, BASELINE_PATH, CANDIDATE_PATH
from trade_regression.loader import load_trade_data, load_comparison_rules
from trade_regression.normalizer import normalize_output

def test_match_outputs():
    baseline=load_trade_data(BASELINE_PATH)
    candidate=load_trade_data(CANDIDATE_PATH)
    rules=load_comparison_rules(RULES_PATH)
    norm_baseline=normalize_output(baseline, rules)
    norm_candidate=normalize_output(candidate, rules)
    result=match_outputs(norm_baseline, norm_candidate, rules)
    assert result["duplicate_ids"] == ["T1007"]
    assert result["missing"]["trade_id"].tolist() == ["T1006"]
    assert result["extra"]["trade_id"].tolist() == ["T1999"]
    assert len(result["matched"]) == 22

    assert "T1007" not in result["matched"]["trade_id"].tolist()
    assert "T1007" not in result["missing"]["trade_id"].tolist()
    assert "T1007" not in result["extra"]["trade_id"].tolist()

def test_exact_comparator():
    baseline = load_trade_data(BASELINE_PATH)
    candidate = load_trade_data(CANDIDATE_PATH)
    rules = load_comparison_rules(RULES_PATH)

    norm_baseline = normalize_output(baseline, rules)
    norm_candidate = normalize_output(candidate, rules)

    match_result = match_outputs(
        norm_baseline,
        norm_candidate,
        rules
    )

    result = compare_exact_fields(
        match_result["matched"],
        rules
    )

    assert len(result) == 999

    target_rows = result.loc[
        (result["trade_id"] == "T1005")
        & (result["field"] == "trade_status")
    ]

    assert len(target_rows) == 1

    target_row = target_rows.iloc[0]

    assert target_row["baseline_value"] == "BOOKED"
    assert target_row["candidate_value"] == "REJECTED"