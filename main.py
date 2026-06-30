import pandas as pd
from pathlib import Path


def clean_mobile(mobile):
    """ Cleaning mobile number """
    if pd.isna(mobile):
        return ""
    s = str(mobile).strip()
    s = "".join(c for c in s if c.isdigit())
    if len(s) == 10 and s.startswith("9"):
        return "0" + s
    return s



file_path = Path("data/raw/raw_excel.xlsx")

print('file loading...')

df = pd.read_excel(file_path, sheet_name="Sheet1")

print(f"row: {len(df)}")
print(f"columns: {len(df.columns)}")
print(f"first five heads:\n {df.head()}")

print("File read successful!")

df_clean = df.copy()

df_clean['شماره موبایل'] = df_clean['موبایل'].apply(clean_mobile)
df_clean['نام'] = df_clean['مدیریت']
df_tehran = df_clean[df_clean['Province'] == 'تهران'].copy()

final_df = df_tehran[[ 'شماره موبایل','نام' , 'Province','شهر_استان' ]].copy()
final_df = final_df.rename(columns={
    "Province": "استان",
    'شهر': 'شهر_استان'
})

output_path = Path("data/processed/parademic_output.xls")
output_path.parent.mkdir(parents=True, exist_ok=True)

final_df.to_excel(output_path, index=False)

print(f'your output file saved: {output_path}')
print(f'Your records count {len(final_df)}')
print(f'your five row:\n {final_df.head()}')
