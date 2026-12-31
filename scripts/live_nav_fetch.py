
import requests
import pandas as pd
from pathlib import Path

schemes = {
    "HDFC Top 100 Direct": 125497,
    "SBI Bluechip": 119551,
    "ICICI Bluechip": 120503,
    "Nippon Large Cap": 118632,
    "Axis Bluechip": 119092,
    "Kotak Bluechip": 120841
}

output_folder = Path("data/raw")
output_folder.mkdir(parents=True, exist_ok=True)

for scheme_name, code in schemes.items():

    url = f"https://api.mfapi.in/mf/{code}"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        result = response.json()

        records = pd.DataFrame(result["data"])

        records["amfi_code"] = code
        records["scheme_name"] = scheme_name

        records["date"] = pd.to_datetime(
            records["date"],
            format="%d-%m-%Y",
            errors="coerce"
        )

        records["nav"] = pd.to_numeric(
            records["nav"],
            errors="coerce"
        )

        records = records.dropna(subset=["date", "nav"])

        filename = output_folder / f"live_nav_{code}.csv"
        records.to_csv(filename, index=False)

        print(f"\n{scheme_name}: Success")
        print("Records:", len(records))
        print("Saved:", filename)

    except Exception as e:
        print(f"\n{scheme_name}: Failed - {e}")
