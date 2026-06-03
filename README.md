# 🗄️ Project 3 — SQL Data Analysis

> **Intern:** Data Analytics Track  
> **Organization:** [DecodeLabs.tech](https://www.decodelabs.tech)  
> **Batch:** 2026  
> **Dataset:** Cleaned E-Commerce Orders — 1,200 rows

---

## 🎯 Goal

Use SQL queries to extract structured business insights from the dataset. Master the art of querying for truth — filtering, grouping, and aggregating raw data into actionable intelligence.

---

## 📁 Repository Structure

```
decodelabs-p3-sql-analysis/
│
├── 📄 project3_sql_analysis.py     # Main SQL analysis script
└── 📊 cleaned_dataset.xlsx         # Input dataset (from Project 1)
```

---

## 🔍 What This Project Does

The dataset is loaded into an **SQLite in-memory database** and analyzed using 20 real SQL queries — no separate database software needed.

---

## 📋 All 20 SQL Queries

### 🔵 Basic SELECT (Q1–Q3)

| Query | Description |
|-------|-------------|
| Q1 | View first 10 orders |
| Q2 | All unique products |
| Q3 | All unique payment methods |

### 🟢 WHERE Filtering (Q4–Q7)

| Query | Description |
|-------|-------------|
| Q4 | All Laptop orders |
| Q5 | Orders with TotalPrice > Rs 2,000 |
| Q6 | Cancelled orders only |
| Q7 | Instagram referrals with TotalPrice > Rs 1,000 |

### 🟡 ORDER BY Sorting (Q8–Q9)

| Query | Description |
|-------|-------------|
| Q8 | Top 10 highest value orders |
| Q9 | Top 5 cheapest orders |

### 🟠 GROUP BY + Aggregations (Q10–Q13)

| Query | Description |
|-------|-------------|
| Q10 | Total revenue by Product (SUM, AVG, COUNT) |
| Q11 | Order count by OrderStatus |
| Q12 | Revenue by PaymentMethod |
| Q13 | Revenue by ReferralSource |

### 🔴 HAVING Clause (Q14–Q15)

| Query | Description |
|-------|-------------|
| Q14 | Products with more than 170 orders |
| Q15 | Payment methods with avg order > Rs 1,050 |

### ⭐ Business Intelligence (Q16–Q20)

| Query | Description |
|-------|-------------|
| Q16 | Cancellation rate by Product |
| Q17 | Monthly revenue trend |
| Q18 | Top 5 customers by total spending |
| Q19 | Revenue from Delivered orders only |
| Q20 | Overall business summary |

---

## 💡 Sample Query

```sql
-- Q10: Total revenue by Product
SELECT Product,
       COUNT(OrderID)  AS Total_Orders,
       SUM(TotalPrice) AS Total_Revenue,
       AVG(TotalPrice) AS Avg_Order_Value
FROM orders
GROUP BY Product
ORDER BY Total_Revenue DESC;
```

**Output:**
```
Product   Total_Orders  Total_Revenue  Avg_Order_Value
Chair          178        195620.11        1099.0
Printer        181        195612.61        1080.7
Laptop         173        192126.56        1110.6
...
```

---

## 🧠 SQL Concepts Covered

| Concept | Used In |
|---------|---------|
| `SELECT` | All queries |
| `DISTINCT` | Q2, Q3 |
| `WHERE` | Q4 – Q7, Q19 |
| `ORDER BY ASC/DESC` | Q8, Q9 |
| `GROUP BY` | Q10 – Q20 |
| `COUNT()` | Q10 – Q16 |
| `SUM()` | Q10 – Q20 |
| `AVG()` | Q10 – Q15 |
| `HAVING` | Q14, Q15 |
| `CASE WHEN` | Q16 |
| `LIMIT` | Q1, Q6, Q8, Q9, Q18 |

---

## ⚙️ How to Run

```bash
# Step 1 — Install required libraries
pip install pandas openpyxl

# Step 2 — Run the script
python project3_sql_analysis.py
```

> ✅ No separate SQL software needed — SQLite is built into Python!

**Output:** All 20 query results printed in the terminal.

---

## 🛠️ Tech Stack

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![SQLite](https://img.shields.io/badge/SQLite-In--Memory%20DB-lightblue?logo=sqlite)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Loading-green?logo=pandas)

---

## 🏢 About DecodeLabs

**DecodeLabs.tech** — Industrial Training Program for aspiring developers and data analysts.  
📍 Greater Lucknow, India  
🌐 [www.decodelabs.tech](https://www.decodelabs.tech)

---

*Part of DecodeLabs Industrial Training — Batch 2026*
