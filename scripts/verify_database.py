
import sqlite3
import pandas as pd

# Connect to database
connection = sqlite3.connect("bluestock_mf.db")

tables = [
    "dim_fund",
    "dim_fund_house",
    "dim_date",
    "fact_nav",
    "fact_transactions",
    "fact_performance",
    "fact_aum",
    "fact_portfolio_holdings",
    "fact_benchmark_indices",
    "fact_monthly_sip_inflows",
    "fact_category_inflows",
    "fact_industry_folio_count"
]

print("\n========== DATABASE VERIFICATION ==========\n")

total = 0

for table in tables:
    count = pd.read_sql_query(
        f"SELECT COUNT(*) AS total FROM {table}",
        connection
    )["total"].iloc[0]

    total += count
    print(f"{table}: {count} rows")

print("\nTotal records:", total)

# Check foreign key definitions
print("\n========== FOREIGN KEY CHECK ==========\n")

for table in tables:
    result = connection.execute(
        f"PRAGMA foreign_key_list({table})"
    ).fetchall()

    print(f"{table}: {len(result)} foreign key(s)")

connection.close()

print("\nDATABASE VERIFICATION COMPLETED!")


connection = sqlite3.connect("bluestock_mf.db")

# Enable foreign-key enforcement for this connection
connection.execute("PRAGMA foreign_keys = ON")

print("\n========== FOREIGN KEY INTEGRITY ==========\n")

tables = [
    "fact_nav",
    "fact_transactions",
    "fact_performance",
    "fact_aum",
    "fact_portfolio_holdings",
    "fact_benchmark_indices",
    "fact_monthly_sip_inflows",
    "fact_category_inflows",
    "fact_industry_folio_count"
]

for table in tables:
    errors = connection.execute(
        f"PRAGMA foreign_key_check({table})"
    ).fetchall()

    if len(errors) == 0:
        print(f"{table}: PASS")
    else:
        print(f"{table}: FAILED - {len(errors)} errors")
        print(errors[:5])

connection.close()
