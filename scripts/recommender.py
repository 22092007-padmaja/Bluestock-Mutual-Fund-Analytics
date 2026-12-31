
import pandas as pd
import sqlite3
from pathlib import Path

# Connect to project database
db_path = Path(__file__).resolve().parent / "bluestock_mf.db"
connection = sqlite3.connect(db_path)

# Load fund and performance data
query = """
SELECT
    f.amfi_code,
    f.scheme_name,
    p.risk_grade,
    p.sharpe_ratio,
    p.return_1yr_pct,
    p.std_dev_ann_pct
FROM dim_fund f
JOIN fact_performance p
    ON f.amfi_code = p.amfi_code
"""

funds = pd.read_sql_query(query, connection)
connection.close()

# Map risk appetite to fund risk grades
risk_mapping = {
    "low": ["Low"],
    "moderate": ["Moderate"],
    "high": ["High", "Moderately High", "Very High"]
}

def recommend_funds(risk_appetite):

    risk_appetite = risk_appetite.strip().lower()

    if risk_appetite not in risk_mapping:
        print("Invalid choice! Choose Low, Moderate, or High.")
        return

    matching_grades = risk_mapping[risk_appetite]

    recommendations = funds[
        funds["risk_grade"].isin(matching_grades)
    ].copy()

    recommendations = recommendations.sort_values(
        "sharpe_ratio", ascending=False
    ).head(3)

    print("\nTop 3 Fund Recommendations")
    print("Risk appetite:", risk_appetite.title())

    print(
        recommendations[
            ["scheme_name", "risk_grade",
             "sharpe_ratio", "return_1yr_pct",
             "std_dev_ann_pct"]
        ].to_string(index=False)
    )

if __name__ == "__main__":

    print("MUTUAL FUND RECOMMENDER")
    print("1. Low")
    print("2. Moderate")
    print("3. High")

    choice = input("\nEnter your risk appetite: ")

    recommend_funds(choice)
