import pandas as pd
import os
import pickle
from sklearn.preprocessing import OneHotEncoder

print("Starting preprocessing...")

# Paths (script runs from src folder)
CLEANED_DATA_PATH = "../data/processed/cleaned_data.csv"
ENCODED_DATA_PATH = "../data/processed/encoded_data.csv"
ENCODER_PATH = "../models/encoder.pkl"

# Load cleaned data
df = pd.read_csv(CLEANED_DATA_PATH)

# Features
categorical_features = ["city", "cuisine"]
numerical_features = ["rating", "rating_count", "cost"]

# One-Hot Encoding
encoder = OneHotEncoder(sparse_output=False, handle_unknown="ignore")
encoded_cat = encoder.fit_transform(df[categorical_features])

encoded_cat_df = pd.DataFrame(
    encoded_cat,
    columns=encoder.get_feature_names_out(categorical_features)
)

# Combine numerical + encoded categorical
encoded_df = pd.concat(
    [
        df[numerical_features].reset_index(drop=True),
        encoded_cat_df.reset_index(drop=True)
    ],
    axis=1
)

# Save outputs
os.makedirs("../models", exist_ok=True)
encoded_df.to_csv(ENCODED_DATA_PATH, index=False)

with open(ENCODER_PATH, "wb") as f:
    pickle.dump(encoder, f)

print("✅ Encoding complete")
print("encoded_data.csv and encoder.pkl saved successfully")
