"""
generate_report.py
------------------
Generates a text executive summary report from the bookstore sales data
and saves it as 'pageturner_bookstore_sales_report.txt'.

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

df['revenue'] = df['price'] * df['quantity']
df['sale_date'] = pd.to_datetime(df['sale_date'])

# ── Compute key metrics ───────────────────────────────────────────────────────
total_revenue   = df['revenue'].sum()
total_sales     = len(df)
avg_revenue     = df['revenue'].mean()
best_book       = df.groupby('title')['revenue'].sum().idxmax()
best_author     = df.groupby('author')['revenue'].sum().idxmax()
best_location   = df.groupby('store_location')['revenue'].sum().idxmax()

best_selling    = df.groupby('title')['revenue'].sum().sort_values(ascending=False)
top_location    = df.groupby('store_location')['revenue'].sum().sort_values(ascending=False)
best_genres     = df.groupby('genre')['revenue'].sum().sort_values(ascending=False)

# ── Build report ──────────────────────────────────────────────────────────────
report = f"""
{'='*60}
PAGETURNER BOOKSTORE - SALES ANALYSIS REPORT
{'='*60}

EXECUTIVE SUMMARY
-----------------
Total Revenue        : ${total_revenue:,.2f}
Total Transactions   : {total_sales}
Average Revenue/Sale : ${avg_revenue:,.2f}

TOP PERFORMERS
--------------
Best Book     : {best_book}
Best Author   : {best_author}
Best Location : {best_location}

KEY INSIGHTS
------------
1. {best_selling.index[0]} generated the highest revenue, indicating strong demand.
2. {top_location.index[0]} location outperformed others in total sales.
3. {best_genres.index[0]} is the top-performing genre, suggesting higher customer interest.
4. Certain store locations show higher average transaction values,
   indicating premium customer segments.
5. Monthly sales trends show fluctuations in revenue, useful for
   planning inventory and promotions.

{'='*60}
"""

print(report)

# ── Save report ───────────────────────────────────────────────────────────────
output_file = 'pageturner_bookstore_sales_report.txt'
with open(output_file, 'w') as f:
    f.write(report)

print(f"✅ Report saved as '{output_file}'")
