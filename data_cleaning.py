
from pathlib import Path
import pandas as pd

RAW = Path("data/raw")
PROCESSED = Path("data/processed")

PROCESSED.mkdir(parents=True, exist_ok=True)


def find_file(pattern):
    matches = list(RAW.glob(pattern))

    if not matches:
        raise FileNotFoundError(f"File not found: {pattern}")

    return matches[0]


# ==================================
# 1. CLEAN NAV HISTORY
# ==================================

nav = pd.read_csv(find_file("*nav_history.csv"))

# Convert date into datetime
nav["date"] = pd.to_datetime(nav["date"], errors="coerce")

# Convert NAV into numeric
nav["nav"] = pd.to_numeric(nav["nav"], errors="coerce")

# Remove records with invalid essential values
nav = nav.dropna(subset=["amfi_code", "date", "nav"])

# Remove duplicate scheme-date combinations
nav = nav.drop_duplicates(
    subset=["amfi_code", "date"]
)

# Keep only positive NAV values
nav = nav[nav["nav"] > 0].copy()

# Sort by scheme and date
nav = nav.sort_values(
    by=["amfi_code", "date"]
)

nav.to_csv(PROCESSED / "nav_history_cleaned.csv", index=False)

print("NAV cleaning completed:", len(nav), "rows")


# ==================================
# 2. CLEAN INVESTOR TRANSACTIONS
# ==================================

transactions = pd.read_csv(
    find_file("*investor_transactions.csv")
)

# Standardise transaction types
transactions["transaction_type"] = (
    transactions["transaction_type"]
    .astype("string")
    .str.strip()
    .str.title()
)

valid_types = ["Sip", "Lumpsum", "Redemption"]

transactions = transactions[
    transactions["transaction_type"].isin(valid_types)
].copy()

# Convert transaction date
transactions["transaction_date"] = pd.to_datetime(
    transactions["transaction_date"],
    errors="coerce"
)

# Convert amount to numeric
transactions["amount_inr"] = pd.to_numeric(
    transactions["amount_inr"],
    errors="coerce"
)

# Remove invalid dates and amounts
transactions = transactions.dropna(
    subset=["transaction_date", "amount_inr"]
)

transactions = transactions[
    transactions["amount_inr"] > 0
].copy()

# Standardise KYC status
transactions["kyc_status"] = (
    transactions["kyc_status"]
    .astype("string")
    .str.strip()
    .str.title()
)

valid_kyc = ["Verified", "Pending"]

transactions = transactions[
    transactions["kyc_status"].isin(valid_kyc)
].copy()

# Remove complete duplicate rows
transactions = transactions.drop_duplicates()

transactions.to_csv(
    PROCESSED / "investor_transactions_cleaned.csv",
    index=False
)

print("Transaction cleaning completed:", len(transactions), "rows")


# ==================================
# 3. CLEAN SCHEME PERFORMANCE
# ==================================

performance = pd.read_csv(
    find_file("*scheme_performance.csv")
)

# Convert performance columns into numeric values
numeric_columns = [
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
    "morningstar_rating"
]

for column in numeric_columns:
    performance[column] = pd.to_numeric(
        performance[column],
        errors="coerce"
    )

# Flag invalid expense ratios
performance["expense_ratio_flag"] = (
    (performance["expense_ratio_pct"] < 0.1) |
    (performance["expense_ratio_pct"] > 2.5) |
    (performance["expense_ratio_pct"].isna())
)

# Save cleaned data
performance.to_csv(
    PROCESSED / "scheme_performance_cleaned.csv",
    index=False
)

print("Performance cleaning completed:", len(performance), "rows")

print("\nExpense ratio flags:")
print(performance["expense_ratio_flag"].value_counts())

print("\n FIRST THREE DATASETS CLEANED SUCCESSFULLY!")

# ==================================
# 4. CLEAN FUND MASTER
# ==================================

fund_master = pd.read_csv(
    find_file("*fund_master*.csv")
)

fund_master["launch_date"] = pd.to_datetime(
    fund_master["launch_date"],
    errors="coerce"
)

fund_master = fund_master.drop_duplicates(
    subset=["amfi_code"]
)

fund_master.to_csv(
    PROCESSED / "fund_master_cleaned.csv",
    index=False
)

print("Fund master cleaned:", len(fund_master))


# ==================================
# 5. CLEAN PORTFOLIO HOLDINGS
# ==================================

portfolio = pd.read_csv(
    find_file("*portfolio_holdings.csv")
)

portfolio["portfolio_date"] = pd.to_datetime(
    portfolio["portfolio_date"],
    errors="coerce"
)

portfolio = portfolio.drop_duplicates()

portfolio.to_csv(
    PROCESSED / "portfolio_holdings_cleaned.csv",
    index=False
)

print("Portfolio holdings cleaned:", len(portfolio))


# ==================================
# 6. CLEAN BENCHMARK INDICES
# ==================================

benchmark = pd.read_csv(
    find_file("*benchmark_indices.csv")
)

benchmark["date"] = pd.to_datetime(
    benchmark["date"],
    errors="coerce"
)

benchmark["close_value"] = pd.to_numeric(
    benchmark["close_value"],
    errors="coerce"
)

benchmark = benchmark.drop_duplicates(
    subset=["date", "index_name"]
)

benchmark = benchmark.dropna(
    subset=["date", "close_value"]
)

benchmark = benchmark[
    benchmark["close_value"] > 0
].copy()

benchmark.to_csv(
    PROCESSED / "benchmark_indices_cleaned.csv",
    index=False
)

print("Benchmark indices cleaned:", len(benchmark))


# ==================================
# 7. CLEAN AUM BY FUND HOUSE
# ==================================

aum = pd.read_csv(
    find_file("*aum_by_fund_house.csv")
)

aum["date"] = pd.to_datetime(
    aum["date"],
    errors="coerce"
)

aum_columns = [
    "aum_lakh_crore",
    "aum_crore",
    "num_schemes"
]

for column in aum_columns:
    aum[column] = pd.to_numeric(
        aum[column],
        errors="coerce"
    )

aum = aum.dropna(
    subset=["date", "fund_house", "aum_crore"]
)

aum = aum[aum["aum_crore"] > 0].copy()

aum = aum.drop_duplicates(
    subset=["date", "fund_house"]
)

aum.to_csv(
    PROCESSED / "aum_by_fund_house_cleaned.csv",
    index=False
)

print("AUM data cleaned:", len(aum))


# ==================================
# 8. CLEAN MONTHLY SIP INFLOWS
# ==================================

sip = pd.read_csv(
    find_file("*monthly_sip_inflows.csv")
)

sip["month"] = pd.to_datetime(
    sip["month"],
    errors="coerce"
)

sip_columns = [
    "sip_inflow_crore",
    "active_sip_accounts_crore",
    "new_sip_accounts_lakh",
    "sip_aum_lakh_crore",
    "yoy_growth_pct"
]

for column in sip_columns:
    sip[column] = pd.to_numeric(
        sip[column],
        errors="coerce"
    )

# Keep missing YoY values; do not invent growth rates
sip = sip.dropna(subset=["month"])

sip = sip.drop_duplicates(subset=["month"])

sip.to_csv(
    PROCESSED / "monthly_sip_inflows_cleaned.csv",
    index=False
)

print("Monthly SIP data cleaned:", len(sip))
print("Missing SIP YoY values:", sip["yoy_growth_pct"].isna().sum())


# ==================================
# 9. CLEAN CATEGORY INFLOWS
# ==================================

category = pd.read_csv(
    find_file("*category_inflows.csv")
)

category["month"] = pd.to_datetime(
    category["month"],
    errors="coerce"
)

category["net_inflow_crore"] = pd.to_numeric(
    category["net_inflow_crore"],
    errors="coerce"
)

category = category.dropna(
    subset=["month", "category", "net_inflow_crore"]
)

category = category.drop_duplicates(
    subset=["month", "category"]
)

category.to_csv(
    PROCESSED / "category_inflows_cleaned.csv",
    index=False
)

print("Category inflows cleaned:", len(category))


# ==================================
# 10. CLEAN INDUSTRY FOLIO COUNT
# ==================================

folio = pd.read_csv(
    find_file("*industry_folio_count.csv")
)

folio["month"] = pd.to_datetime(
    folio["month"],
    errors="coerce"
)

folio_columns = [
    "total_folios_crore",
    "equity_folios_crore",
    "debt_folios_crore",
    "hybrid_folios_crore",
    "others_folios_crore"
]

for column in folio_columns:
    folio[column] = pd.to_numeric(
        folio[column],
        errors="coerce"
    )

folio = folio.dropna(subset=["month"])

folio = folio.drop_duplicates(subset=["month"])

folio.to_csv(
    PROCESSED / "industry_folio_count_cleaned.csv",
    index=False
)

print("Industry folio data cleaned:", len(folio))


print("\nALL 10 DATASETS CLEANING COMPLETED!")

