import pandas as pd
import numpy as np
import pickle
from sklearn.metrics.pairwise import cosine_similarity

print("Starting recommendation engine...")

# Paths
CLEANED_DATA_PATH = "../data/processed/cleaned_data.csv"
ENCODED_DATA_PATH = "../data/processed/encoded_data.csv"
ENCODER_PATH = "../models/encoder.pkl"

# Load cleaned data
cleaned_df = pd.read_csv(CLEANED_DATA_PATH)

# Ensure numeric columns
for col in ["rating", "rating_count", "cost"]:
    cleaned_df[col] = pd.to_numeric(cleaned_df[col], errors="coerce")

cleaned_df = cleaned_df.dropna(subset=["rating", "cost"])

# Load encoded data
encoded_df = pd.read_csv(ENCODED_DATA_PATH)
encoded_df = encoded_df.apply(pd.to_numeric, errors="coerce")
encoded_df = encoded_df.fillna(0)

# Load encoder
with open(ENCODER_PATH, "rb") as f:
    encoder = pickle.load(f)
