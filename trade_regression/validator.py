import pandas as pd
from trade_regression.config import REQUIRED_COLUMNS
def find_duplicate_trade_ids(df: pd.DataFrame):

    grouped=df["trade_id"].value_counts()
    duplicate_id=list(grouped[grouped>1].index)
    return duplicate_id

def find_missing_values(df: pd.DataFrame):
    missing=[]
    for col in REQUIRED_COLUMNS:
        condition = df[col].isna()
        missing_rows = df.loc[condition, "trade_id"]

        for trade_id in missing_rows:
            j={
                'trade_id': trade_id,
                'column': col
            }
            missing.append(j)
    return missing



# baseline=load_trade_data(BASELINE_PATH)
# candidate=load_trade_data(CANDIDATE_PATH)
# a=find_missing_values(candidate)
# print(a)
# baseline_duplicates = find_duplicate_trade_ids(baseline)
# candidate_duplicates = find_duplicate_trade_ids(candidate)

# print(baseline_duplicates)
# # []

# print(candidate_duplicates)
# # ["T1007"]