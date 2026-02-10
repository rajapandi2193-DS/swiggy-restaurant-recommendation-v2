import streamlit as st
import pandas as pd
import os

# ---------------- PAGE ----------------
st.set_page_config(layout="wide")
st.title("🍽️ Swiggy Restaurant Recommendation System")

# ---------------- LOAD DATA ----------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "data", "processed", "cleaned_data.csv")

df = pd.read_csv(CSV_PATH)

# ---------------- CLEAN ----------------
df["city"] = df["city"].astype(str).str.strip()
df["cuisine"] = df["cuisine"].astype(str).str.lower().str.strip()
df["rating"] = pd.to_numeric(df["rating"], errors="coerce")

# REMOVE rows without rating
df = df.dropna(subset=["rating"])

# SPLIT MULTI-CUISINE
df["cuisine"] = df["cuisine"].str.split(",")
df = df.explode("cuisine")
df["cuisine"] = df["cuisine"].str.strip()

st.success(f"Dataset loaded ✅ Rows available: {len(df)}")

# ---------------- SIDEBAR ----------------
st.sidebar.header("User Preferences")

cuisine_input = st.sidebar.text_input(
    "Enter Cuisine (example: biryani, indian, chinese)"
)

min_rating = st.sidebar.slider("Minimum Rating", 1.0, 5.0, 3.0, 0.1)
top_n = st.sidebar.slider("Number of Recommendations", 1, 20, 5)

# ---------------- RECOMMEND ----------------
if st.sidebar.button("Recommend Restaurants"):

    if cuisine_input.strip() == "":
        st.warning("Please enter a cuisine")
    else:
        key = cuisine_input.lower().strip()
        key = key.replace("briyani", "biryani")

        filtered = df[
            (df["cuisine"].str.contains(key, na=False)) &
            (df["rating"] >= min_rating)
        ]

        st.write("🔎 Matching restaurants found:", len(filtered))

        if filtered.empty:
            st.error("No restaurants found ❌")
            st.info("Try: biryani | indian | north | south | chinese")
        else:
            results = filtered.sort_values(
                by=["rating", "rating_count"],
                ascending=False
            ).head(top_n)

            st.success("Recommended Restaurants ✅")
            st.dataframe(
                results[["name", "city", "cuisine", "rating"]],
                use_container_width=True
            )
