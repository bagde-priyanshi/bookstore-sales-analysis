"""
sql_queries.py
--------------
Runs 8 SQL queries against bookstore.db to answer the business questions:
  1. Best-selling books by revenue
  2. Authors with most revenue
  3. Top-selling genres
  4. Best performing location by revenue
  5. Best performing location by quantity
  6. Average sale value per book
  7. Customer segmentation
  8. Monthly time-based analysis

Run setup_database.py first to create bookstore.db.
"""

import sqlite3
import pandas as pd

conn = sqlite3.connect('bookstore.db')

# ── Query 1: Best-selling books by revenue ────────────────────────────────────
query1 = """
SELECT
    b.title,
    SUM(s.quantity) AS total_units,
    SUM(s.quantity * b.price) AS total_revenue,
    RANK() OVER (ORDER BY SUM(s.quantity * b.price) DESC) AS rank
FROM sales s
JOIN books b ON s.book_id = b.book_id
GROUP BY b.title
ORDER BY rank
"""
best_seller_books = pd.read_sql_query(query1, conn)
print("── Query 1: Best Selling Books by Revenue ──")
print(best_seller_books)
print()

# ── Query 2: Authors with most revenue ───────────────────────────────────────
query2 = """
SELECT
    b.author,
    COUNT(s.sale_id) AS num_sales,
    SUM(s.quantity) AS total_units,
    SUM(s.quantity * b.price) AS total_revenue,
    RANK() OVER (ORDER BY SUM(s.quantity * b.price) DESC) AS rank
FROM sales s
JOIN books b ON s.book_id = b.book_id
GROUP BY b.author
ORDER BY total_revenue DESC
"""
sales_by_author = pd.read_sql_query(query2, conn)
print("── Query 2: Most Revenue by Author ──")
print(sales_by_author)
print()

# ── Query 3: Top-selling genres ───────────────────────────────────────────────
query3 = """
SELECT
    b.genre,
    SUM(s.quantity) AS total_units,
    SUM(s.quantity * b.price) AS total_revenue,
    RANK() OVER (ORDER BY SUM(s.quantity * b.price) DESC) AS rank
FROM sales s
JOIN books b ON s.book_id = b.book_id
GROUP BY b.genre
ORDER BY total_revenue DESC
"""
top_genres = pd.read_sql_query(query3, conn)
print("── Query 3: Top Selling Genres ──")
print(top_genres)
print()

# ── Query 4: Best performing location by revenue ──────────────────────────────
query4 = """
SELECT
    s.store_location,
    SUM(s.quantity) AS total_units,
    SUM(s.quantity * b.price) AS total_revenue,
    RANK() OVER (ORDER BY SUM(s.quantity * b.price) DESC) AS rank
FROM sales s
JOIN books b ON s.book_id = b.book_id
GROUP BY s.store_location
ORDER BY total_revenue DESC
"""
best_location_by_revenue = pd.read_sql_query(query4, conn)
print("── Query 4: Best Location by Revenue ──")
print(best_location_by_revenue)
print()

# ── Query 5: Best performing location by quantity ─────────────────────────────
query5 = """
SELECT
    s.store_location,
    SUM(s.quantity) AS total_units,
    RANK() OVER (ORDER BY SUM(s.quantity) DESC) AS rank
FROM sales s
GROUP BY store_location
ORDER BY total_units DESC
"""
best_location_by_quantity = pd.read_sql_query(query5, conn)
print("── Query 5: Best Location by Quantity ──")
print(best_location_by_quantity)
print()

# ── Query 6: Average sale value per book ──────────────────────────────────────
query6 = """
SELECT
    b.title,
    SUM(s.quantity * b.price) AS total_revenue,
    AVG(s.quantity * b.price) AS avg_sale_value
FROM sales s
JOIN books b ON s.book_id = b.book_id
GROUP BY b.title
ORDER BY avg_sale_value DESC
"""
avg_sales_book = pd.read_sql_query(query6, conn)
print("── Query 6: Average Sale Value per Book ──")
print(avg_sales_book)
print()

# ── Query 7: Customer segmentation ───────────────────────────────────────────
query7 = """
WITH customer_spending AS (
    SELECT
        s.customer_id,
        SUM(s.quantity * b.price) AS total_spent
    FROM sales s
    JOIN books b ON s.book_id = b.book_id
    GROUP BY s.customer_id
),
segmented AS (
    SELECT
        CASE
            WHEN total_spent > 500 THEN 'High Value'
            WHEN total_spent > 200 THEN 'Medium Value'
            ELSE 'Low Value'
        END AS segment
    FROM customer_spending
)
SELECT
    segment,
    COUNT(*) AS num_customers
FROM segmented
GROUP BY segment
ORDER BY num_customers DESC
"""
customer_analysis = pd.read_sql_query(query7, conn)
print("── Query 7: Customer Segmentation by Total Spent ──")
print(customer_analysis)
print()

# ── Query 8: Monthly time-based analysis ──────────────────────────────────────
query8 = """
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
time_analysis = pd.read_sql_query(query8, conn)
print("── Query 8: Monthly Time-Based Analysis ──")
print(time_analysis)
print()

conn.close()
