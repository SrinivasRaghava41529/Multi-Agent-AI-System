import sqlite3
import pandas as pd
import os

def setup_database():
    db_path = "enterprise.db"
    
    # We will use a standard open-source dataset (Restaurant Sales/Tips) 
    # It contains columns: total_bill, tip, sex, smoker, day, time, size
    csv_url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv"
    
    print(f"Downloading open-source dataset from {csv_url}...")
    df = pd.read_csv(csv_url)
    
    print("Connecting to SQLite database...")
    # This creates the enterprise.db file if it doesn't exist
    conn = sqlite3.connect(db_path)
    
    # Load the dataframe into a SQL table named 'sales'
    # if_exists='replace' ensures we don't duplicate data if you run this twice
    df.to_sql("sales", conn, if_exists="replace", index=False)
    
    print("Database setup complete! The 'sales' table is ready.")
    
    # Let's run a quick test query to verify
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM sales;")
    row_count = cursor.fetchone()[0]
    print(f"Successfully loaded {row_count} rows into the 'sales' table.")
    
    conn.close()

if __name__ == "__main__":
    setup_database()