import pandas as pd
import os

print("Starting data cleaning...")

RAW_DATA_PATH = "../data/raw/swiggy_data.csv"
CLEANED_DATA_PATH = "../data/processed/cleaned_data.csv"

df = pd.read_csv(RAW_DATA_PATH)

# Normalize column names
df.columns = df.columns.str.lower().str.strip()

# Drop rows only if restaurant name missing
df = df.dropna(subset=["name"])

# ---------------- CITY FIX ----------------
# If city column missing, extract from address
if "city" not in df.columns:
    df["city"] = df["address"].astype(str).str.split(",").str[-1].str.strip()

df["city"] = df["city"].astype(str).str.strip()
df.loc[df["city"].isin(["", "nan", "None"]), "city"] = "Unknown"

# ---------------- CUISINE FIX ----------------
df["cuisine"] = df["cuisine"].astype(str).str.strip()
df.loc[df["cuisine"].isin(["", "nan", "None"]), "cuisine"] = "Unknown"

# ---------------- NUMERIC FIX ----------------
for col in ["rating", "rating_count", "cost"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Fill numeric missing values
df["rating"] = df["rating"].fillna(df["rating"].median())
df["cost"] = df["cost"].fillna(df["cost"].median())
df["rating_count"] = df["rating_count"].fillna(0)

# Remove duplicates
df = df.drop_duplicates()

# Save cleaned data
os.makedirs("../data/processed", exist_ok=True)
df.to_csv(CLEANED_DATA_PATH, index=False)

print("✅ Cleaned data saved")
print("Rows:", len(df))
print("Unique cities:", df["city"].nunique())
print("Unique cuisines:", df["cuisine"].nunique())
