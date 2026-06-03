# ============================================================
# PROJECT 3: SQL DATA ANALYSIS
# DecodeLabs Internship 2026
# Goal: Use SQL queries to extract insights from dataset
# Skills: SELECT, WHERE, ORDER BY, GROUP BY, COUNT, SUM, AVG
# ============================================================

import pandas as pd
import sqlite3

print("=" * 60)
print("PROJECT 3: SQL DATA ANALYSIS")
print("=" * 60)

# -------------------------------------------------------
# STEP 1: Load Dataset into SQLite Database (In-Memory)
# -------------------------------------------------------
print("\n" + "-" * 60)
print("STEP 1: LOADING DATASET INTO SQL DATABASE")
print("-" * 60)

# Load cleaned dataset
try:
    df = pd.read_excel("cleaned_dataset.xlsx")
    print("\n✅ Loaded: cleaned_dataset.xlsx")
except FileNotFoundError:
    df = pd.read_excel("Dataset for Data Analytics.xlsx")
    df["CouponCode"] = df["CouponCode"].fillna("NO_COUPON")
    df["Date"] = pd.to_datetime(df["Date"])
    print("\n✅ Loaded: Dataset for Data Analytics.xlsx")

# Create SQLite in-memory database
conn = sqlite3.connect(":memory:")
df.to_sql("orders", conn, index=False, if_exists="replace")

print(f"   Table 'orders' created with {len(df)} rows")
print(f"   Columns: {list(df.columns)}")

# Helper function to run and display queries
def run_query(title, query):
    print(f"\n{'='*60}")
    print(f"📌 {title}")
    print(f"{'='*60}")
    print(f"\nSQL:\n{query.strip()}\n")
    result = pd.read_sql_query(query, conn)
    print("Result:")
    print(result.to_string(index=False))
    return result

# -------------------------------------------------------
# STEP 2: Basic SELECT Queries
# -------------------------------------------------------
print("\n\n" + "=" * 60)
print("STEP 2: BASIC SELECT QUERIES")
print("=" * 60)

run_query(
    "Q1 — View first 10 orders",
    """
    SELECT OrderID, CustomerID, Date, Product, Quantity, UnitPrice, TotalPrice
    FROM orders
    LIMIT 10;
    """
)

run_query(
    "Q2 — View all unique products",
    """
    SELECT DISTINCT Product
    FROM orders
    ORDER BY Product;
    """
)

run_query(
    "Q3 — View all unique payment methods",
    """
    SELECT DISTINCT PaymentMethod
    FROM orders
    ORDER BY PaymentMethod;
    """
)

# -------------------------------------------------------
# STEP 3: WHERE Clause — Filtering Data
# -------------------------------------------------------
print("\n\n" + "=" * 60)
print("STEP 3: WHERE CLAUSE — FILTERING DATA")
print("=" * 60)

run_query(
    "Q4 — All orders where Product is 'Laptop'",
    """
    SELECT OrderID, CustomerID, Product, Quantity, TotalPrice, OrderStatus
    FROM orders
    WHERE Product = 'Laptop'
    LIMIT 10;
    """
)

run_query(
    "Q5 — Orders with TotalPrice greater than 2000",
    """
    SELECT OrderID, Product, Quantity, TotalPrice, OrderStatus
    FROM orders
    WHERE TotalPrice > 2000
    ORDER BY TotalPrice DESC;
    """
)

run_query(
    "Q6 — Cancelled orders only",
    """
    SELECT OrderID, Product, TotalPrice, PaymentMethod
    FROM orders
    WHERE OrderStatus = 'Cancelled'
    LIMIT 10;
    """
)

run_query(
    "Q7 — Orders from Instagram referral with TotalPrice > 1000",
    """
    SELECT OrderID, Product, TotalPrice, ReferralSource, OrderStatus
    FROM orders
    WHERE ReferralSource = 'Instagram'
      AND TotalPrice > 1000
    ORDER BY TotalPrice DESC
    LIMIT 10;
    """
)

# -------------------------------------------------------
# STEP 4: ORDER BY — Sorting Results
# -------------------------------------------------------
print("\n\n" + "=" * 60)
print("STEP 4: ORDER BY — SORTING RESULTS")
print("=" * 60)

run_query(
    "Q8 — Top 10 highest value orders",
    """
    SELECT OrderID, Product, Quantity, UnitPrice, TotalPrice
    FROM orders
    ORDER BY TotalPrice DESC
    LIMIT 10;
    """
)

run_query(
    "Q9 — Top 5 cheapest orders",
    """
    SELECT OrderID, Product, Quantity, UnitPrice, TotalPrice
    FROM orders
    ORDER BY TotalPrice ASC
    LIMIT 5;
    """
)

# -------------------------------------------------------
# STEP 5: GROUP BY + Aggregations (COUNT, SUM, AVG)
# -------------------------------------------------------
print("\n\n" + "=" * 60)
print("STEP 5: GROUP BY + AGGREGATIONS")
print("=" * 60)

run_query(
    "Q10 — Total revenue by Product (SUM + GROUP BY)",
    """
    SELECT Product,
           COUNT(OrderID)          AS Total_Orders,
           SUM(TotalPrice)         AS Total_Revenue,
           AVG(TotalPrice)         AS Avg_Order_Value
    FROM orders
    GROUP BY Product
    ORDER BY Total_Revenue DESC;
    """
)

run_query(
    "Q11 — Order count by OrderStatus (COUNT + GROUP BY)",
    """
    SELECT OrderStatus,
           COUNT(OrderID) AS Total_Orders
    FROM orders
    GROUP BY OrderStatus
    ORDER BY Total_Orders DESC;
    """
)

run_query(
    "Q12 — Revenue by PaymentMethod",
    """
    SELECT PaymentMethod,
           COUNT(OrderID)  AS Total_Orders,
           SUM(TotalPrice) AS Total_Revenue,
           AVG(TotalPrice) AS Avg_Order_Value
    FROM orders
    GROUP BY PaymentMethod
    ORDER BY Total_Revenue DESC;
    """
)

run_query(
    "Q13 — Revenue by ReferralSource",
    """
    SELECT ReferralSource,
           COUNT(OrderID)  AS Total_Orders,
           SUM(TotalPrice) AS Total_Revenue,
           AVG(TotalPrice) AS Avg_Order_Value
    FROM orders
    GROUP BY ReferralSource
    ORDER BY Total_Revenue DESC;
    """
)

# -------------------------------------------------------
# STEP 6: HAVING Clause — Filter After Grouping
# -------------------------------------------------------
print("\n\n" + "=" * 60)
print("STEP 6: HAVING CLAUSE (Advanced Filtering)")
print("=" * 60)

run_query(
    "Q14 — Products with more than 170 orders (HAVING)",
    """
    SELECT Product,
           COUNT(OrderID) AS Total_Orders,
           SUM(TotalPrice) AS Total_Revenue
    FROM orders
    GROUP BY Product
    HAVING Total_Orders > 170
    ORDER BY Total_Orders DESC;
    """
)

run_query(
    "Q15 — Payment methods with avg order > Rs 1050",
    """
    SELECT PaymentMethod,
           COUNT(OrderID)  AS Total_Orders,
           AVG(TotalPrice) AS Avg_Order_Value
    FROM orders
    GROUP BY PaymentMethod
    HAVING Avg_Order_Value > 1050
    ORDER BY Avg_Order_Value DESC;
    """
)

# -------------------------------------------------------
# STEP 7: Business Intelligence Queries
# -------------------------------------------------------
print("\n\n" + "=" * 60)
print("STEP 7: BUSINESS INTELLIGENCE QUERIES")
print("=" * 60)

run_query(
    "Q16 — Cancellation rate by Product",
    """
    SELECT Product,
           COUNT(OrderID) AS Total_Orders,
           SUM(CASE WHEN OrderStatus = 'Cancelled' THEN 1 ELSE 0 END) AS Cancelled,
           ROUND(SUM(CASE WHEN OrderStatus = 'Cancelled' THEN 1 ELSE 0 END) * 100.0
                 / COUNT(OrderID), 2) AS Cancellation_Rate_Pct
    FROM orders
    GROUP BY Product
    ORDER BY Cancellation_Rate_Pct DESC;
    """
)

run_query(
    "Q17 — Monthly revenue trend",
    """
    SELECT SUBSTR(Date, 1, 7)  AS Month,
           COUNT(OrderID)      AS Total_Orders,
           SUM(TotalPrice)     AS Monthly_Revenue
    FROM orders
    GROUP BY Month
    ORDER BY Month ASC;
    """
)

run_query(
    "Q18 — Top 5 customers by total spending",
    """
    SELECT CustomerID,
           COUNT(OrderID)  AS Total_Orders,
           SUM(TotalPrice) AS Total_Spent
    FROM orders
    GROUP BY CustomerID
    ORDER BY Total_Spent DESC
    LIMIT 5;
    """
)

run_query(
    "Q19 — Revenue from Delivered orders only",
    """
    SELECT Product,
           COUNT(OrderID)  AS Delivered_Orders,
           SUM(TotalPrice) AS Delivered_Revenue
    FROM orders
    WHERE OrderStatus = 'Delivered'
    GROUP BY Product
    ORDER BY Delivered_Revenue DESC;
    """
)

run_query(
    "Q20 — Overall business summary",
    """
    SELECT
        COUNT(OrderID)          AS Total_Orders,
        COUNT(DISTINCT CustomerID) AS Unique_Customers,
        SUM(TotalPrice)         AS Total_Revenue,
        AVG(TotalPrice)         AS Avg_Order_Value,
        MAX(TotalPrice)         AS Highest_Order,
        MIN(TotalPrice)         AS Lowest_Order
    FROM orders;
    """
)

# -------------------------------------------------------
# Close Connection
# -------------------------------------------------------
conn.close()

print("\n" + "=" * 60)
print("PROJECT 3 COMPLETE ✅")
print("Total Queries Written : 20")
print("Concepts Used         : SELECT, WHERE, ORDER BY,")
print("                        GROUP BY, HAVING, COUNT,")
print("                        SUM, AVG, CASE WHEN, DISTINCT")
print("=" * 60)
