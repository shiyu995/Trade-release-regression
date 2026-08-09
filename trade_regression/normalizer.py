import pandas as pd
def normalize_output(df: pd.DataFrame, rules):
    result=df.copy()
    strip_fields=rules.get('strip_fields', [])
    uppercase_fields=rules.get('uppercase_fields', [])
    numeric_fields = rules.get("numeric_fields", {})
    #{
#     "position": {"atol": 0, "rtol": 0},
#     "price": {"atol": 0.01, "rtol": 0.000001},
#     ...
# }

    timestamp_fields = rules.get("timestamp_fields", [])

    for f in strip_fields:
        result[f]=result[f].astype('string').str.strip()

        result[f] = result[f].replace("", pd.NA)

    for f in uppercase_fields:
        result[f]=result[f].astype('string').str.upper()

    for field in numeric_fields:
        result[field] = pd.to_numeric(
            result[field],
            errors="coerce"
        )

    for field in timestamp_fields:
        result[field]=pd.to_datetime(result[field], utc=True, errors="coerce")
    return result
    