import pandas as pd
from pathlib import Path

file_path = Path("data/raw/raw_excel.xlsx")

print('file loading...')

df = pd.read_excel(file_path, sheet_name="Sheet1")

print(f"row: {len(df)}")
print(f"columns: {len(df.columns)}")
print(f"first five heads:\n {df.head()}")

print("File read successful!")
