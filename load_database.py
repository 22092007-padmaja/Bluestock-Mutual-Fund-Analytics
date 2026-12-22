
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, text

# ==========================================
# 1. CONFIGURATION
# ==========================================

PROCESSED = Path("data/processed")
engine = create_engine("sqlite:///bluestock_mf.db")


# ==========================================
# 2. HELPER FUNCTIONS
# ==========================================

def read_cleaned(pattern):
    files = list(PROCESSED.glob(pattern))

    if not files:
        raise FileNotFoundError(
            f"File not found: {pattern}"
        )

    return pd.read_csv(files[0])


def get_count(table):
    with engine.connect() as connection:
        return connection.execute(
            text(f"SELECT COUNT(*) FROM {table}")
        ).scalar()


def load_table(df, table):
    existing = get_count(table)

    if existing == 0:
        df.to_sql(
            table,
            engine,
            if_exists="append",
            index=False
        )
        print(f"{table} loaded: {len(df)} rows")

    else:
        print(
            f"{table} already contains {existing} rows. "
            "Skipping to prevent duplicates."
        )


# ==========================================
# 3. LOAD DIMENSION TABLES
# ==========================================

print("\n--- DIMENSION TABLES ---")

# DIM FUND
fund = read_cleaned("*fund_master_cleaned.csv")

load_table(fund, "dim_fund")


# DIM FUND HOUSE
fund_house = pd.DataFrame({
    "fund_house": sorted(
        fund["fund_house"].dropna().unique()
    )
})

load_table(fund_house, "dim_fund_house")


# DIM DATE
date_values = set()

date_sources = [
    ("*nav_history_cleaned.csv", "date"),
    ("*investor_transactions_cleaned.csv", "transaction_date"),
    ("*aum_by_fund_house_cleaned.csv", "date"),
    ("*benchmark_indices_cleaned.csv", "date"),
    ("*monthly_sip_inflows_cleaned.csv", "month"),
    ("*category_inflows_cleaned.csv", "month"),
    ("*industry_folio_count_cleaned.csv", "month")
]

for pattern, column in date_sources:

    df = read_cleaned(pattern)

    dates = pd.to_datetime(
        df[column],
        errors="coerce"
    ).dropna()

    date_values.update(
        dates.dt.strftime("%Y-%m-%d")
    )


dates = sorted(date_values)

date_dim = pd.DataFrame({
    "date": dates
})

date_dim["year"] = pd.to_datetime(
    date_dim["date"]
).dt.year

date_dim["month"] = pd.to_datetime(
    date_dim["date"]
).dt.month

date_dim["month_name"] = pd.to_datetime(
    date_dim["date"]
).dt.month_name()

date_dim["quarter"] = pd.to_datetime(
    date_dim["date"]
).dt.quarter

load_table(date_dim, "dim_date")


# ==========================================
# 4. LOAD NAV FACT TABLE
# ==========================================

print("\n--- FACT TABLES ---")

nav = read_cleaned("*nav_history_cleaned.csv")

nav["date"] = pd.to_datetime(
    nav["date"]
).dt.strftime("%Y-%m-%d")

nav = nav[
    ["amfi_code", "date", "nav"]
]

load_table(nav, "fact_nav")


# ==========================================
# 5. LOAD TRANSACTION FACT TABLE
# ==========================================

transactions = read_cleaned(
    "*investor_transactions_cleaned.csv"
)

transactions["transaction_date"] = pd.to_datetime(
    transactions["transaction_date"]
).dt.strftime("%Y-%m-%d")

load_table(
    transactions,
    "fact_transactions"
)


# ==========================================
# 6. LOAD PERFORMANCE FACT TABLE
# ==========================================

performance = read_cleaned(
    "*scheme_performance_cleaned.csv"
)

performance["expense_ratio_flag"] = (
    performance["expense_ratio_flag"].astype(int)
)

performance_columns = [
    "amfi_code",
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct",
    "alpha",
    "beta",
    "sharpe_ratio",
    "sortino_ratio",
    "std_dev_ann_pct",
    "max_drawdown_pct",
    "aum_crore",
    "expense_ratio_pct",
    "morningstar_rating",
    "risk_grade",
    "expense_ratio_flag"
]

performance = performance[
    performance_columns
]

load_table(
    performance,
    "fact_performance"
)


# ==========================================
# 7. LOAD AUM FACT TABLE
# ==========================================

aum = read_cleaned(
    "*aum_by_fund_house_cleaned.csv"
)

aum["date"] = pd.to_datetime(
    aum["date"]
).dt.strftime("%Y-%m-%d")


fund_house_lookup = pd.read_sql(
    "SELECT fund_house_id, fund_house FROM dim_fund_house",
    engine
)

aum = aum.merge(
    fund_house_lookup,
    on="fund_house",
    how="left",
    validate="many_to_one"
)

if aum["fund_house_id"].isna().any():
    raise ValueError(
        "Some AUM records have no matching fund house."
    )

aum_fact = aum[
    [
        "date",
        "fund_house_id",
        "aum_lakh_crore",
        "aum_crore",
        "num_schemes"
    ]
]

load_table(aum_fact, "fact_aum")


# ==========================================
# 8. VERIFY DATABASE
# ==========================================

print("\n--- DATABASE ROW COUNT VERIFICATION ---")

tables = [
    "dim_fund",
    "dim_fund_house",
    "dim_date",
    "fact_nav",
    "fact_transactions",
    "fact_performance",
    "fact_aum"
]

for table in tables:
    print(
        f"{table}: {get_count(table)} rows"
    )


print("\nDATABASE LOADING PROCESS COMPLETED!")

# ==========================================
# 9. LOAD PORTFOLIO HOLDINGS
# ==========================================

print("\n--- ADDITIONAL FACT TABLES ---")

portfolio = read_cleaned(
    "*portfolio_holdings_cleaned.csv"
)

portfolio["portfolio_date"] = pd.to_datetime(
    portfolio["portfolio_date"]
).dt.strftime("%Y-%m-%d")

portfolio = portfolio[
    [
        "amfi_code",
        "stock_symbol",
        "stock_name",
        "sector",
        "weight_pct",
        "market_value_cr",
        "current_price_inr",
        "portfolio_date"
    ]
]

load_table(
    portfolio,
    "fact_portfolio_holdings"
)


# ==========================================
# 10. LOAD BENCHMARK INDICES
# ==========================================

benchmark = read_cleaned(
    "*benchmark_indices_cleaned.csv"
)

benchmark["date"] = pd.to_datetime(
    benchmark["date"]
).dt.strftime("%Y-%m-%d")

benchmark = benchmark[
    ["date", "index_name", "close_value"]
]

load_table(
    benchmark,
    "fact_benchmark_indices"
)


# ==========================================
# 11. LOAD MONTHLY SIP INFLOWS
# ==========================================

sip = read_cleaned(
    "*monthly_sip_inflows_cleaned.csv"
)

sip["month"] = pd.to_datetime(
    sip["month"]
).dt.strftime("%Y-%m-%d")

sip = sip[
    [
        "month",
        "sip_inflow_crore",
        "active_sip_accounts_crore",
        "new_sip_accounts_lakh",
        "sip_aum_lakh_crore",
        "yoy_growth_pct"
    ]
]

load_table(
    sip,
    "fact_monthly_sip_inflows"
)


# ==========================================
# 12. LOAD CATEGORY INFLOWS
# ==========================================

category = read_cleaned(
    "*category_inflows_cleaned.csv"
)

category["month"] = pd.to_datetime(
    category["month"]
).dt.strftime("%Y-%m-%d")

category = category[
    ["month", "category", "net_inflow_crore"]
]

load_table(
    category,
    "fact_category_inflows"
)


# ==========================================
# 13. LOAD INDUSTRY FOLIO COUNT
# ==========================================

folio = read_cleaned(
    "*industry_folio_count_cleaned.csv"
)

folio["month"] = pd.to_datetime(
    folio["month"]
).dt.strftime("%Y-%m-%d")

folio = folio[
    [
        "month",
        "total_folios_crore",
        "equity_folios_crore",
        "debt_folios_crore",
        "hybrid_folios_crore",
        "others_folios_crore"
    ]
]

load_table(
    folio,
    "fact_industry_folio_count"
)


# ==========================================
# 14. FINAL DATABASE VERIFICATION
# ==========================================

print("\n--- FINAL DATABASE VERIFICATION ---")

all_tables = [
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

total_records = 0

for table in all_tables:
    count = get_count(table)
    total_records += count
    print(f"{table}: {count} rows")

print("\nTOTAL DATABASE RECORDS:", total_records)
print("\nALL DATASETS LOADED!")
