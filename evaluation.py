import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

# Reproducibility
np.random.seed(42)

# Load datasets
cleaned_df = pd.read_csv("data/cleaned_data.csv")
encoded_df = pd.read_csv("data/encoded_data.csv")

# Ensure numeric only (important for cosine similarity)
encoded_df = encoded_df.select_dtypes(include=['float64', 'int64'])
encoded_df = encoded_df.fillna(0)

def evaluate_model(sample_size=50, top_n=5):
    """
    Evaluate recommendation system using:
    - City Match Score
    - Cuisine Match Score
    - Average Cosine Similarity
    """
    
    # Safety check (VERY IMPORTANT for examiners)
    actual_sample_size = min(sample_size, len(encoded_df))
    
    # Random sampling (reproducible)
    sample_indices = np.random.choice(
        len(encoded_df), actual_sample_size, replace=False
    )
    
    same_city_scores = []
    same_cuisine_scores = []
    avg_similarity_scores = []
    
    for idx in sample_indices:
        # Compute cosine similarity
        similarity_scores = cosine_similarity(
            encoded_df.iloc[[idx]], encoded_df
        )[0]
        
        # Get top similar restaurants (exclude itself)
        similar_indices = similarity_scores.argsort()[::-1][1:top_n+1]
        recommended = cleaned_df.iloc[similar_indices]
        
        # Original restaurant details
        original_city = cleaned_df.iloc[idx]['city']
        original_cuisine = cleaned_df.iloc[idx]['cuisine']
        
        # Evaluation Metrics
        city_match = (recommended['city'] == original_city).mean()
        
        cuisine_match = recommended['cuisine'].str.contains(
            original_cuisine, case=False, na=False
        ).mean()
        
        avg_similarity = similarity_scores[similar_indices].mean()
        
        same_city_scores.append(city_match)
        same_cuisine_scores.append(cuisine_match)
        avg_similarity_scores.append(avg_similarity)
    
    # Final aggregated metrics
    results = {
        "avg_city_match": float(np.mean(same_city_scores)),
        "avg_cuisine_match": float(np.mean(same_cuisine_scores)),
        "avg_similarity_score": float(np.mean(avg_similarity_scores)),
        "evaluation_sample_size": int(actual_sample_size),
        "top_n_used": int(top_n)
    }
    
    return results
