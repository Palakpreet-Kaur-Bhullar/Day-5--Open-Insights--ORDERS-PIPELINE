import pandas as pd
from db import get_connection
from utils import parse_date, dedupe

def run():
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM orders", conn)
    df["order_date"] = parse_date(df["order_date"])
    df = dedupe(df, "order_id")
    df.to_sql("orders_clean", conn, if_exists="replace", index=False)

if __name__ == "__main__":
    run()
