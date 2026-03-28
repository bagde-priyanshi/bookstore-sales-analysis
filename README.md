# 📚 PageTurner Bookstore — SQL Sales Analysis

A data analysis project simulating a real-world scenario where a bookstore owner needs insights for an investor meeting. This project covers SQL querying, data cleaning with pandas, and data visualisation with matplotlib.

---

## 🗂 Project Structure

```
pageturner-bookstore-sql/
│
├── README.md               ← You are here
├── requirements.txt        ← Python dependencies
├── .gitignore              ← Files excluded from Git
│
├── setup_database.py       ← Step 1: Creates bookstore.db with 3 tables
├── sql_queries.py          ← Step 2: 8 SQL queries answering business questions
├── data_cleaning.py        ← Step 3: Data cleaning & additional analysis (pandas)
├── visualizations.py       ← Step 4: 7 charts saved as PNG
└── generate_report.py      ← Step 5: Exports a text executive summary report
```

---

## 🧩 The Scenario

> *"Hey! I need to understand our sales better. Can you analyze it and tell me: which books are bestsellers, which authors generate the most revenue, any patterns in customer purchases, what genres should we stock more of, and any other insights that could help us grow? I need this in a format I can show the investors!"*
> — PageTurner Bookstore Owner

---

## ❓ Business Questions Answered

| # | Question |
|---|----------|
| 1 | Which books are bestsellers by quantity sold? |
| 2 | Which authors generate the most revenue? |
| 3 | What are the top-selling genres? |
| 4 | Which store location performs best? |
| 5 | What is the average sale value per book? |
| 6 | How are customers segmented by spending? |
| 7 | What do monthly revenue trends look like? |

---

## 🛠 Tech Stack

- **Python 3**
- **SQLite3** — database creation and SQL queries
- **Pandas** — data manipulation and cleaning
- **NumPy** — random data generation
- **Matplotlib** — data visualisation

---

## 🚀 How to Run

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/pageturner-bookstore-sql.git
cd pageturner-bookstore-sql
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run scripts in order
```bash
python setup_database.py    # Creates bookstore.db
python sql_queries.py       # Runs all 8 SQL queries
python data_cleaning.py     # Cleans data & extra analysis
python visualizations.py    # Generates 7 charts as PNG
python generate_report.py   # Exports executive summary report
```

---

## 📊 Database Schema

**books** (20 rows)
| Column | Type |
|--------|------|
| book_id | INTEGER |
| title | TEXT |
| author | TEXT |
| genre | TEXT |
| price | REAL |
| publication_year | INTEGER |

**sales** (100 rows)
| Column | Type |
|--------|------|
| sale_id | INTEGER |
| book_id | INTEGER |
| quantity | INTEGER |
| sale_date | TEXT |
| customer_id | INTEGER |
| store_location | TEXT |

**customers** (30 rows)
| Column | Type |
|--------|------|
| customer_id | INTEGER |
| customer_name | TEXT |
| membership_tier | TEXT |
| join_date | TEXT |

---

## 📁 Output Files

After running all scripts, the following files will be generated locally (excluded from Git via `.gitignore`):

- `bookstore.db` — SQLite database
- `top_books.png` — Chart 1
- `sales_by_genres.png` — Chart 2
- `top_authors.png` — Chart 3
- `location_rankings.png` — Chart 4
- `monthly_revenue.png` — Chart 5
- `monthly_orders.png` — Chart 6
- `avg_order_value.png` — Chart 7
- `pageturner_bookstore_sales_report.txt` — Executive summary

---

## 👤 Author

Built as an independent SQL & data analysis project.
