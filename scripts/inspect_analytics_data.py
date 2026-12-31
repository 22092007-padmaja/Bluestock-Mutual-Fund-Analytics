
import sqlite3
import pandas as pd

connection = sqlite3.connect("bluestock_mf.db")

print("\n========== NAV HISTORY ==========")

nav = pd.read_sql_query("""
    SELECT *
    FROM fact_nav
    ORDER BY date
""", connection)

print("Shape:", nav.shape)
print("\nDate range:")
print(nav["date"].min(), "to", nav["date"].max())

print("\nNumber of schemes:")
print(nav["amfi_code"].nunique())

print("\nRecords per scheme:")
print(nav.groupby("amfi_code").size().describe())


print("\n========== BENCHMARK INDICES ==========")

benchmark = pd.read_sql_query("""
    SELECT *
    FROM fact_benchmark_indices
""", connection)

print("Shape:", benchmark.shape)

print("\nAvailable benchmark names:")
print(benchmark["index_name"].unique())

print("\nBenchmark date ranges:")

print(
    benchmark.groupby("index_name")["date"]
    .agg(["min", "max", "count"])
)


print("\n========== FUND INFORMATION ==========")

fund = pd.read_sql_query("""
    SELECT amfi_code, scheme_name, fund_house
    FROM dim_fund
""", connection)

print(fund.head())
print("\nTotal funds:", len(fund))

connection.close()

print("\nDATA INSPECTION COMPLETED!")
