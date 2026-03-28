"""
visualizations.py
-----------------
Generates and saves 7 charts from the bookstore sales data:
  1. Top 5 Best-Selling Books by Revenue
  2. Top 5 Genres by Revenue
  3. Top 5 Authors by Revenue
  4. Store Location Rankings by Revenue
  5. Monthly Revenue Trend
  6. Monthly Orders Trend
  7. Average Order Value Trend

Charts are saved as PNG files in the current directory.
Run setup_database.py first to create bookstore.db.
"""

import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# ── Load & prepare data ───────────────────────────────────────────────────────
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

query_monthly = """
WITH monthly_sales AS (
    SELECT
        strftime('%Y-%m', s.sale_date) AS month,
        SUM(s.quantity * b.price) AS total_revenue,
        COUNT(*) AS total_orders
    FROM sales s
    JOIN books b ON s.book_id = b.book_id
    GROUP BY month
)
SELECT
    month,
    total_revenue,
    total_orders,
    CAST(total_revenue AS FLOAT) / total_orders AS avg_order_value
FROM monthly_sales
ORDER BY month
"""
time_analysis = pd.read_sql_query(query_monthly, conn)
conn.close()

df['revenue'] = df['price'] * df['quantity']
df['sale_date'] = pd.to_datetime(df['sale_date'])

# ── Chart 1: Top 5 Best-Selling Books by Revenue ──────────────────────────────
best_selling = df.groupby('title')['revenue'].sum().sort_values(ascending=False).head(5)

plt.figure(figsize=(10, 6))
plt.bar(range(len(best_selling)), best_selling.values, color='lightblue', edgecolor='black')
plt.xticks(range(len(best_selling)), best_selling.index, rotation=45, ha='right')
plt.xlabel('Book Title', fontsize=12, fontweight='bold')
plt.ylabel('Total Revenue ($)', fontsize=12, fontweight='bold')
plt.title('Top 5 Books by Revenue', fontsize=14, fontweight='bold')
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('top_books.png', dpi=300)
plt.show()
print("✅ Chart 1: Top 5 Best Selling Books saved")

# ── Chart 2: Top 5 Genres by Revenue ─────────────────────────────────────────
best_genres = df.groupby('genre')['revenue'].sum().sort_values(ascending=False).head(5)

plt.figure(figsize=(10, 6))
plt.barh(range(len(best_genres)), best_genres.values, color='coral', edgecolor='black')
plt.yticks(range(len(best_genres)), best_genres.index)
plt.xlabel('Total Revenue ($)', fontsize=12, fontweight='bold')
plt.ylabel('Genre', fontsize=12, fontweight='bold')
plt.title('Top 5 Genres by Revenue', fontsize=14, fontweight='bold')
plt.grid(axis='x', alpha=0.3)
plt.tight_layout()
plt.savefig('sales_by_genres.png', dpi=300)
plt.show()
print("✅ Chart 2: Sales by Genres saved")

# ── Chart 3: Top 5 Authors by Revenue ────────────────────────────────────────
best_selling_authors = df.groupby('author')['revenue'].sum().sort_values(ascending=False).head(5)

plt.figure(figsize=(10, 6))
plt.bar(range(len(best_selling_authors)), best_selling_authors.values, color='lightgreen', edgecolor='black')
plt.xticks(range(len(best_selling_authors)), best_selling_authors.index, rotation=45, ha='right')
plt.xlabel('Author', fontsize=12, fontweight='bold')
plt.ylabel('Total Revenue ($)', fontsize=12, fontweight='bold')
plt.title('Top 5 Authors by Revenue', fontsize=14, fontweight='bold')
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('top_authors.png', dpi=300)
plt.show()
print("✅ Chart 3: Top 5 Best Authors by Revenue saved")

# ── Chart 4: Store Location Rankings by Revenue ───────────────────────────────
top_location = df.groupby('store_location')['revenue'].sum().sort_values(ascending=False)

colors = ['gold', 'silver', '#CD7F32', 'gray']
plt.figure(figsize=(10, 6))
plt.barh(range(len(top_location)), top_location.values, color=colors, edgecolor='black')
plt.yticks(range(len(top_location)), top_location.index)
plt.xlabel('Total Revenue ($)', fontsize=12, fontweight='bold')
plt.ylabel('Location', fontsize=12, fontweight='bold')
plt.title('Location Ranking by Revenue', fontsize=14, fontweight='bold')
plt.grid(axis='x', alpha=0.3)
plt.tight_layout()
plt.savefig('location_rankings.png', dpi=300)
plt.show()
print("✅ Chart 4: Store Location Rankings saved")

# ── Chart 5: Monthly Revenue Trend ───────────────────────────────────────────
plt.figure(figsize=(10, 6))
plt.plot(time_analysis['month'], time_analysis['total_revenue'], marker='o')
plt.title('Monthly Revenue Trend', fontsize=14, fontweight='bold')
plt.xlabel('Month', fontsize=12)
plt.ylabel('Revenue ($)', fontsize=12)
plt.grid(alpha=0.3)
plt.xticks(rotation=45)
for i, value in enumerate(time_analysis['total_revenue']):
    plt.text(i, value, f'{value:.0f}', ha='center', va='bottom')
plt.tight_layout()
plt.savefig('monthly_revenue.png', dpi=300)
plt.show()
print("✅ Chart 5: Monthly Revenue Trend saved")

# ── Chart 6: Monthly Orders Trend ────────────────────────────────────────────
plt.figure(figsize=(10, 6))
plt.plot(time_analysis['month'], time_analysis['total_orders'], marker='o')
plt.title('Monthly Orders Trend', fontsize=14, fontweight='bold')
plt.xlabel('Month', fontsize=12)
plt.ylabel('Number of Orders', fontsize=12)
plt.grid(alpha=0.3)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('monthly_orders.png', dpi=300)
plt.show()
print("✅ Chart 6: Monthly Orders Trend saved")

# ── Chart 7: Average Order Value Trend ───────────────────────────────────────
plt.figure(figsize=(10, 6))
plt.plot(time_analysis['month'], time_analysis['avg_order_value'], marker='o')
plt.title('Average Order Value Trend', fontsize=14, fontweight='bold')
plt.xlabel('Month', fontsize=12)
plt.ylabel('Avg Order Value ($)', fontsize=12)
plt.grid(alpha=0.3)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('avg_order_value.png', dpi=300)
plt.show()
print("✅ Chart 7: Average Order Value Trend saved")
