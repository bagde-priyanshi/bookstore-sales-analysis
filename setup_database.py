"""
setup_database.py
-----------------
Creates the PageTurner Bookstore SQLite database with three tables:
  - books      (20 books)
  - sales      (100 transactions)
  - customers  (30 customers)

Run this FIRST before any other script.
"""

import sqlite3
import pandas as pd
import numpy as np

# Create database
conn = sqlite3.connect('bookstore.db')

np.random.seed(42)

# ── Books table ──────────────────────────────────────────────────────────────
books_data = {
    'book_id': range(1, 21),
    'title': [
        'The Data Detective', 'Python Mastery', 'SQL for Beginners', 'Deep Learning',
        'The AI Revolution', 'Statistics 101', 'Clean Code', 'Algorithms Unleashed',
        'Machine Learning Basics', 'Data Viz Guide', 'The Analyst Mindset', 'Big Data',
        'Excel Secrets', 'Business Analytics', 'R Programming', 'Cloud Computing',
        'Cybersecurity Essentials', 'Blockchain Explained', 'IoT Guide', 'Quantum Computing'
    ],
    'author': [
        'Sarah Chen', 'Mike Johnson', 'Sarah Chen', 'David Lee',
        'Emma Wilson', 'Sarah Chen', 'Mike Johnson', 'David Lee',
        'Emma Wilson', 'Sarah Chen', 'Lisa Park', 'David Lee',
        'Mike Johnson', 'Lisa Park', 'Emma Wilson', 'David Lee',
        'Sarah Chen', 'Mike Johnson', 'Lisa Park', 'Emma Wilson'
    ],
    'genre': [
        'Analytics', 'Programming', 'Database', 'AI/ML',
        'AI/ML', 'Analytics', 'Programming', 'Programming',
        'AI/ML', 'Analytics', 'Analytics', 'Database',
        'Analytics', 'Business', 'Programming', 'Cloud',
        'Security', 'Blockchain', 'IoT', 'Quantum'
    ],
    'price': [
        29.99, 39.99, 24.99, 49.99, 44.99, 34.99, 42.99, 39.99,
        45.99, 29.99, 32.99, 41.99, 27.99, 36.99, 38.99, 43.99,
        40.99, 35.99, 33.99, 52.99
    ],
    'publication_year': [
        2023, 2022, 2023, 2021, 2022, 2023, 2021, 2022,
        2023, 2022, 2023, 2021, 2022, 2023, 2022, 2021,
        2023, 2022, 2023, 2021
    ]
}

# ── Sales table ───────────────────────────────────────────────────────────────
sales_data = {
    'sale_id': range(1, 101),
    'book_id': np.random.choice(range(1, 21), 100),
    'quantity': np.random.randint(1, 6, 100),
    'sale_date': pd.date_range('2024-01-01', periods=100, freq='D').strftime('%Y-%m-%d').tolist()[:100],
    'customer_id': np.random.randint(1, 31, 100),
    'store_location': np.random.choice(['Downtown', 'Mall', 'Airport', 'University'], 100)
}

# ── Customers table ───────────────────────────────────────────────────────────
customers_data = {
    'customer_id': range(1, 31),
    'customer_name': [f'Customer_{i}' for i in range(1, 31)],
    'membership_tier': np.random.choice(['Bronze', 'Silver', 'Gold', 'Platinum'], 30),
    'join_date': pd.date_range('2022-01-01', periods=30, freq='M').strftime('%Y-%m-%d').tolist()
}

# ── Save to database ──────────────────────────────────────────────────────────
books_df = pd.DataFrame(books_data)
sales_df = pd.DataFrame(sales_data)
customers_df = pd.DataFrame(customers_data)

books_df.to_sql('books', conn, if_exists='replace', index=False)
sales_df.to_sql('sales', conn, if_exists='replace', index=False)
customers_df.to_sql('customers', conn, if_exists='replace', index=False)

print("✅ BookStore database created: bookstore.db")
print("\nTables:")
print("  - books      (20 books)")
print("  - sales      (100 transactions)")
print("  - customers  (30 customers)")
print("\nDatabase ready for analysis!")

conn.close()
