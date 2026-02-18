import streamlit as st
import pandas as pd
import numpy as np
import random
import os
from sklearn.metrics.pairwise import cosine_similarity
from evaluation import evaluate_model

# -------------------- REPRODUCIBILITY --------------------
RANDOM_STATE = 42
np.random.seed(RANDOM_STATE)
random.seed(RANDOM_STATE)

# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="Smart Restaurant Recommender",
    layout="wide"
)

# -------------------- TITLE --------------------
st.title("🍽️ Swiggy’s Restaurant Recommendation System")


# -------------------- LOAD DATA --------------------
@st.cache_data
def load_data():
    try:
        return pd.read_csv("data/cleaned_data.csv")
    except:
        return pd.read_csv("cleaned_data.csv")

df = load_data()

# -------------------- SIDEBAR FILTERS --------------------
st.sidebar.header("🔎 Filter Your Preferences")

cities = sorted(df["city"].dropna().unique())
cuisines = sorted(df["cuisine"].dropna().unique())

selected_city = st.sidebar.selectbox("Select City", cities)
selected_cuisine = st.sidebar.selectbox("Select Cuisine", cuisines)

min_rating = st.sidebar.slider("Minimum Rating", 0.0, 5.0, 3.0, 0.1)
max_cost = st.sidebar.slider("Maximum Cost (₹)", 0, 2000, 800, 50)
top_n = st.sidebar.slider("Number of Recommendations", 1, 10, 3)

# -------------------- STRICT FILTERING --------------------
filtered_df = df[
    (df["city"] == selected_city) &
    (df["cuisine"].str.contains(selected_cuisine, case=False, na=False)) &
    (df["rating"] >= min_rating) &
    (df["cost"] <= max_cost)
].copy()

st.sidebar.write(f"📊 Filtered Restaurants: {len(filtered_df)}")

# -------------------- BUTTON --------------------
if st.button("🎯 Get Recommendations"):

    if len(filtered_df) == 0:
        st.error("❌ No restaurants found matching your filters.")
        st.stop()

    # Reset index
    filtered_df = filtered_df.reset_index(drop=True)

    # Feature matrix (numeric + simple encoding using pandas)
    feature_df = filtered_df.copy()
    feature_df = pd.get_dummies(feature_df[["city", "cuisine"]])
    feature_df["rating"] = filtered_df["rating"]
    feature_df["cost"] = filtered_df["cost"]

    feature_matrix = feature_df.values

    # Select reference restaurant (reproducible)
    reference_index = random.randint(0, len(filtered_df) - 1)
    reference_vector = feature_matrix[reference_index].reshape(1, -1)

    # Cosine Similarity (STRICT: only filtered data)
    similarity_scores = cosine_similarity(reference_vector, feature_matrix)[0]
    filtered_df["similarity"] = similarity_scores

    # Remove reference restaurant
    recommendations = filtered_df.drop(index=reference_index)
    recommendations = recommendations.sort_values(
        by="similarity", ascending=False
    ).head(top_n)

    # -------------------- OUTPUT --------------------
    st.subheader("🍴 Top Recommended Restaurants")
    st.success(f"Showing Top {len(recommendations)} Recommendations")

    display_cols = ["name", "city", "rating", "cost", "cuisine"]
    st.dataframe(recommendations[display_cols], use_container_width=True)

    # Reference Restaurant
    st.subheader("🎯 Reference Restaurant used for Similarity")
    reference_restaurant = filtered_df.iloc[[reference_index]][display_cols]
    st.dataframe(reference_restaurant, use_container_width=True)

    # -------------------- RECOMMENDATION METRICS --------------------
    st.subheader("🧪 Recommendation Metrics")
    avg_similarity = recommendations["similarity"].mean()
    st.write(f"Average Similarity Score (Filtered): {avg_similarity:.4f}")
    st.write(f"Dataset Size Used: {len(filtered_df)}")

    # -------------------- MODEL VALIDATION (PROJECT REQUIREMENT) --------------------
    st.subheader("📊 Model Evaluation Metrics (Global Validation)")
    metrics = evaluate_model(sample_size=30, top_n=top_n)

    st.write(f"Average City Match: {metrics['avg_city_match']:.2f}")
    st.write(f"Average Cuisine Match: {metrics['avg_cuisine_match']:.2f}")
    st.write(f"Average Similarity Score (Model): {metrics['avg_similarity_score']:.4f}")

# -------------------- FOOTER --------------------
st.markdown("---")