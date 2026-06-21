import pandas as pd

def parse_date(value):
    return pd.to_datetime(value, errors="coerce")

def dedupe(df, key):
    return df.drop_duplicates(subset=key, keep="last")
