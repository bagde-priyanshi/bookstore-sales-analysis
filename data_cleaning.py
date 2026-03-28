"""
data_cleaning.py
----------------
Loads the full sales dataset from bookstore.db, performs data cleaning
with pandas, and runs additional analysis:
  - Revenue calculation
  - Date conversion
  - Data quality check (nulls, dtypes)
  - Average revenue per transaction by location
  - Monthly revenue trend

Run setup_database.py first to create bookstore.db.
"""

import sqlite3
import pandas as pd

# ── Load data ─────────────────────────────────────────────────────────────────
conn = sqlite3.connect('bookstore.db')

query_all = """
SELECT
    s.book_id,
    s.sale_date,
    s.quantity,
    b.title,
    b.genre,
    b.author,
    b.price,
    s.store_location
FROM sales s
JOIN books b ON s.book_id = b.book_id
"""

df = pd.read_sql_query(query_all, conn)
conn.close()

# ── Clean & engineer features ─────────────────────────────────────────────────
df['revenue'] = df['price'] * df['quantity']
df['sale_date'] = pd.to_datetime(df['sale_date'])

# ── Data quality check ────────────────────────────────────────────────────────
print("── Data Quality Check ──")
print(f"Total rows    : {len(df)}")
print(f"\nMissing values:\n{df.isnull().sum()}")
print(f"\nData types:\n{df.dtypes}")
print()
print("✅ Data cleaned and ready!")

# ── Additional analysis ───────────────────────────────────────────────────────
print("\n── Additional Analysis ──")

customer_pattern = (
    df.groupby('store_location')['revenue']
    .mean()
    .sort_values(ascending=False)
)
print("\nAverage Revenue per Transaction by Location:")
print(customer_pattern)

monthly_sales = df.groupby(df['sale_date'].dt.month)['revenue'].sum()
print("\nMonthly Revenue Trend:")
print(monthly_sales)
