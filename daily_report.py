import pandas as pd
from db import get_connection

def run():
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM orders_clean", conn)
    total = df["amount"].sum()
    print("Total orders:", len(df), "Revenue:", total)

if __name__ == "__main__":
    run()
