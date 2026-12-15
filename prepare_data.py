from pathlib import Path
import urllib.request
import pandas as pd

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
DATA.mkdir(exist_ok=True)
xlsx = DATA / "Online Retail.xlsx"
csv = DATA / "online_retail.csv"
url = "https://archive.ics.uci.edu/ml/machine-learning-databases/00352/Online%20Retail.xlsx"

if not xlsx.exists():
    print("Downloading official UCI Online Retail workbook...")
    urllib.request.urlretrieve(url, xlsx)

df = pd.read_excel(xlsx, engine="openpyxl")
expected_columns = {
    "InvoiceNo", "StockCode", "Description", "Quantity",
    "InvoiceDate", "UnitPrice", "CustomerID", "Country"
}
missing = expected_columns.difference(df.columns)
if missing:
    raise ValueError(f"UCI source is missing required columns: {sorted(missing)}")
if len(df) != 541909:
    raise ValueError(
        f"Unexpected source row count: {len(df):,}; expected 541,909."
    )

df["InvoiceNo"] = df["InvoiceNo"].astype("string")
df["StockCode"] = df["StockCode"].astype("string")
df["CustomerID"] = df["CustomerID"].astype("string")
df.to_csv(csv, index=False, encoding="utf-8")

# Validate the written CSV independently before reporting success.
check = pd.read_csv(csv, dtype={"InvoiceNo": "string", "StockCode": "string", "CustomerID": "string"})
if len(check) != 541909 or set(check.columns) != expected_columns:
    raise RuntimeError("CSV validation failed after export.")

print(f"VALIDATION PASS: {len(check):,} source rows; {len(check.columns)} expected columns.")
print(f"CSV saved: {csv} ({csv.stat().st_size:,} bytes)")
