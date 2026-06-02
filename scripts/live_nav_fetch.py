import requests
import pandas as pd
from pathlib import Path

funds = {
    "HDFC_Top100": 125497,
    "SBI_Bluechip": 119551,
    "ICICI_Bluechip": 120503,
    "Nippon_LargeCap": 118632,
    "Axis_Bluechip": 119092,
    "Kotak_Bluechip": 120841
}

save_folder = Path("data/raw")

for fund_name, scheme_code in funds.items():

    url = f"https://api.mfapi.in/mf/{scheme_code}"

    response = requests.get(url)

    if response.status_code == 200:

        data = response.json()

        nav_df = pd.DataFrame(data["data"])

        nav_df.to_csv(
            save_folder / f"{fund_name}_NAV.csv",
            index=False
        )

        print(f"Saved {fund_name}")

    else:
        print(f"Failed {fund_name}")