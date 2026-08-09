import pandas as pd
from trade_regression.config import BASELINE_PATH, CANDIDATE_PATH, RULES_PATH
from trade_regression.loader import load_trade_data, load_comparison_rules
from trade_regression.normalizer import normalize_output

def test_normalize_output():
    candidate=load_trade_data(CANDIDATE_PATH)
    baseline=load_trade_data(BASELINE_PATH)
    rules=load_comparison_rules(RULES_PATH)
    result=normalize_output(candidate, rules)
    base_result=normalize_output(baseline, rules)
    row = result.loc[result["trade_id"] == "T1009"].iloc[0]

    assert row["book"] == "BOOK_FX_EM"
    assert row["portfolio"] == "PORT_FX_HEDGE"
    assert row["currency"] == "USD"
    assert row["product_type"] == "FX_FORWARD"
    assert row["trade_status"] == "BOOKED"
    assert row["regulatory_status"] == "REPORTED"
    assert row["eod_status"] == "COMPLETE"

    portfolio = result.loc[
        result["trade_id"] == "T1008",
        "portfolio"
    ].iloc[0]
    assert pd.isna(portfolio)

    cash_flow = result.loc[
        result['trade_id'] =='T1018',
        'cash_flow'
    ].iloc[0]
    assert pd.isna(cash_flow)

    time_row=result.loc[result['trade_id']=='T1010'].iloc[0]
    base_time_row=base_result.loc[base_result['trade_id']=='T1010'].iloc[0]
    assert time_row['as_of_time'] == base_time_row['as_of_time']
    time_1011=result.loc[result['trade_id']=='T1011'].iloc[0]
    base_time_1011=base_result.loc[base_result['trade_id']=='T1011'].iloc[0]
    assert time_1011['as_of_time'] != base_time_1011['as_of_time']

    for field in rules["numeric_fields"]:
        assert pd.api.types.is_numeric_dtype(result[field])
