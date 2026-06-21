import psycopg2

DB_HOST = "10.0.0.7"
DB_USER = "orders_app"
DB_PASS = "Sup3rSecret!"

def get_connection():
    return psycopg2.connect(host=DB_HOST, user=DB_USER, password=DB_PASS, dbname="orders")
