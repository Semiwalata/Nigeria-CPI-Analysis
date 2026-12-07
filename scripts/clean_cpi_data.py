from pathlib import Path
import pandas as pd

raw_path = Path("data/processed/Nigeria_CPI_2026_Analysis.xlsx")
out_path = Path("data/processed/Nigeria_CPI_2026_Cleaned.xlsx")

xls = pd.ExcelFile(raw_path)
cleaned_sheets = {}

for sheet in xls.sheet_names:
    df = pd.read_excel(xls, sheet_name=sheet)
    df["Date"] = pd.to_datetime(df["Date"])

    if sheet == "State_CPI_Extract":
        # Fix the 2026-01-07 locale swap so all 37 state snapshots align to July 1, 2026
        df["Date"] = df["Date"].replace({
            pd.Timestamp("2026-01-07"): pd.Timestamp("2026-07-01")
        })

    if sheet == "National_CPI_Extract" and "Month" in df.columns:
        # Standardize month labels to 3-letter abbreviations
        month_map = {
            "January": "Jan", "February": "Feb", "March": "Mar",
            "April": "Apr", "May": "May", "June": "Jun", "July": "Jul",
            "August": "Aug", "September": "Sep", "October": "Oct",
            "November": "Nov", "December": "Dec"
        }
        df["Month"] = df["Month"].astype(str).str.strip().replace(month_map)

    cleaned_sheets[sheet] = df

with pd.ExcelWriter(out_path, engine="openpyxl") as writer:
    for sheet, df in cleaned_sheets.items():
        df.to_excel(writer, sheet_name=sheet, index=False)

print("Saved cleaned workbook to:", out_path)
