import glob
import pandas as pd
from db import get_connection
from utils import parse_date
from pricing import apply_adjustment

def run():
    conn = get_connection()
    for path in glob.glob("/data/incoming/*.csv"):
        df = pd.read_csv(path)
        df["order_date"] = parse_date(df["order_date"])
        df["amount"] = df["amount"].apply(apply_adjustment)
        df.to_sql("orders", conn, if_exists="append", index=False)

if __name__ == "__main__":
    run()
