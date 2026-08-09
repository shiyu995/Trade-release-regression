import pandas as pd
import yaml

from trade_regression.config import REQUIRED_COLUMNS, RULES_PATH

def load_trade_data(file_path):
    df=pd.read_csv(file_path, dtype={'trade_id':str})
    columns=df.columns
    missing_columns=[]
    for col in REQUIRED_COLUMNS:
        if col not in columns:
            missing_columns.append(col)
    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")
    return df


def load_comparison_rules(file_path):
    with open(file_path, 'r') as file:
        data = yaml.safe_load(file)
        if not isinstance(data, dict):
            raise ValueError('Not a dictionary')
        # print(data)
        return data
# load_comparison_rules(RULES_PATH)
# baseline = load_trade_data(BASELINE_PATH)
# candidate = load_trade_data(CANDIDATE_PATH)

# print(baseline.shape)
# print(candidate.shape)
# print(baseline.columns)
# print(type(baseline.loc[0, "trade_id"]))