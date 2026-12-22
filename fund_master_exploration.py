
import pandas as pd
from pathlib import Path

data_path = Path("data/raw")

# Locate the two datasets
fund_file = next(data_path.glob("*fund_master*.csv"))
nav_file = next(data_path.glob("*nav_history.csv"))

fund_master = pd.read_csv(fund_file)
nav_history = pd.read_csv(nav_file)

print("TOTAL FUNDS:", len(fund_master))

print("\nUNIQUE FUND HOUSES:")
print(fund_master["fund_house"].unique())

print("\nUNIQUE CATEGORIES:")
print(fund_master["category"].unique())

print("\nUNIQUE SUB-CATEGORIES:")
print(fund_master["sub_category"].unique())

print("\nUNIQUE RISK GRADES:")
print(fund_master["risk_category"].unique())

print("\nUNIQUE PLANS:")
print(fund_master["plan"].unique())

# AMFI code validation
master_codes = set(fund_master["amfi_code"].dropna())
nav_codes = set(nav_history["amfi_code"].dropna())

matched_codes = master_codes.intersection(nav_codes)
missing_codes = master_codes - nav_codes

print("\nAMFI CODE VALIDATION")
print("Codes in fund master:", len(master_codes))
print("Codes in NAV history:", len(nav_codes))
print("Matched codes:", len(matched_codes))
print("Missing codes:", missing_codes)

if len(missing_codes) == 0:
    print("SUCCESS: All fund master codes exist in NAV history.")
else:
    print("WARNING: Some codes are missing from NAV history.")

# Additional scheme information
print("\nFUND MASTER SUMMARY:")
print(fund_master.groupby("fund_house")["amfi_code"].count())
performance_file = next(data_path.glob("*scheme_performance.csv"))
performance = pd.read_csv(performance_file)

print("\nUNIQUE SCHEME PERFORMANCE RISK GRADES:")
print(performance["risk_grade"].unique())
