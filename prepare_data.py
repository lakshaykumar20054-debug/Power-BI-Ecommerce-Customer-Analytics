from pathlib import Path
import urllib.request
import pandas as pd

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
DATA.mkdir(exist_ok=True)
xlsx = DATA / "Online Retail.xlsx"
url = "https://archive.ics.uci.edu/ml/machine-learning-databases/00352/Online%20Retail.xlsx"
if not xlsx.exists():
    print("Downloading official UCI Online Retail workbook...")
    urllib.request.urlretrieve(url, xlsx)
df = pd.read_excel(xlsx)
csv = DATA / "online_retail.csv"
df.to_csv(csv, index=False)
print(f"Official source rows: {len(df):,}")
print(f"CSV saved: {csv} ({csv.stat().st_size:,} bytes)")
