import pandas as pd

def match_outputs(baseline: pd.DataFrame, candidate: pd.DataFrame, rules):
    key_fields = rules["key_fields"]

    baseline_duplicate_rows = baseline.loc[
        baseline.duplicated(
            subset=key_fields,
            keep=False
        )
    ]

    candidate_duplicate_rows = candidate.loc[
        candidate.duplicated(
            subset=key_fields,
            keep=False
        )
    ]

    duplicate_ids = []

    for trade_id in baseline_duplicate_rows["trade_id"]:
        if trade_id not in duplicate_ids:
            duplicate_ids.append(trade_id)

    for trade_id in candidate_duplicate_rows["trade_id"]:
        if trade_id not in duplicate_ids:
            duplicate_ids.append(trade_id)

    duplicate_ids.sort()

    baseline_for_comparison = baseline.loc[
        ~baseline["trade_id"].isin(duplicate_ids)
    ]

    candidate_for_comparison = candidate.loc[
        ~candidate["trade_id"].isin(duplicate_ids)
    ]
    merged=pd.merge(
        baseline_for_comparison,
        candidate_for_comparison,
        on=key_fields,
        how="outer",
        suffixes=("_baseline", "_candidate"),
        indicator=True,
        validate="one_to_one"
    )
    missing = merged[merged["_merge"] == "left_only"]
    extra = merged[merged["_merge"] == "right_only"]
    matched = merged[merged["_merge"] == "both"]

    return {
        "duplicate_ids": duplicate_ids,
        "missing": missing,
        "extra": extra,
        "matched": matched
    }

def compare_exact_fields(matched, rules):
    failures=[]
    for field in rules['exact_fields']:
        baseline_column=field+'_baseline'
        candidate_column=field+'_candidate'

        baseline_values=matched[baseline_column]
        candidate_values=matched[candidate_column]
        baseline_not_null = baseline_values.notna()
        candidate_not_null = candidate_values.notna()
        different = baseline_values.ne(candidate_values)
        
        condition = (
            baseline_not_null
            & candidate_not_null
            & different
        ).fillna(False)
        different_rows = matched.loc[
            condition,
            [
                "trade_id",
                baseline_column,
                candidate_column
            ]
        ]
        for _, row in different_rows.iterrows():
            failure = {
                "trade_id": row["trade_id"],
                "field": field,
                "baseline_value": row[baseline_column],
                "candidate_value": row[candidate_column]
            }

            failures.append(failure)
    columns=[
        "trade_id",
        "field",
        "baseline_value",
        "candidate_value"
    ]
    return pd.DataFrame(failures, columns=columns)
    