import pandas as pd
import numpy as np

# ── 1. Load data ──────────────────────────────────────────────
df = pd.read_csv(r'D:\DataCleaning\sample.csv')

# ── 2. Inspect ────────────────────────────────────────────────
print("Shape:", df.shape)
print("\nData types:\n", df.dtypes)
print("\nNull counts:\n", df.isnull().sum())
print("\nDuplicate rows:", df.duplicated().sum())

# ── 3. Remove duplicates ──────────────────────────────────────
df = df.drop_duplicates()
print("After removing duplicates:", df.shape)

# ── 4. Handle nulls ───────────────────────────────────────────
# Option A: Drop rows with any null
# df = df.dropna()

# Option B: Fill numeric columns with mean
num_cols = df.select_dtypes(include='number').columns
df[num_cols] = df[num_cols].fillna(df[num_cols].mean())

# Option C: Fill string/object columns with 'Unknown'
str_cols = df.select_dtypes(include='object').columns
df[str_cols] = df[str_cols].fillna('Unknown')

# ── 5. Strip whitespace from strings ─────────────────────────
df[str_cols] = df[str_cols].apply(lambda x: x.str.strip())

# ── 6. Lowercase all string columns ──────────────────────────
df[str_cols] = df[str_cols].apply(lambda x: x.str.lower())

# ── 7. Fix data types (adjust columns as needed) ─────────────
# df['date_col'] = pd.to_datetime(df['date_col'])
# df['int_col']  = df['int_col'].astype(int)

# ── 8. Reset index ────────────────────────────────────────────
df = df.reset_index(drop=True)

# ── 9. Final check ────────────────────────────────────────────
print("\nCleaned shape:", df.shape)
print("Remaining nulls:\n", df.isnull().sum())

# ── 10. Save cleaned file ─────────────────────────────────────
df.to_csv('cleaned_data.csv', index=False)
print("\nSaved as cleaned_data.csv")