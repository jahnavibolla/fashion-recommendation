import pandas as pd
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from preprocessing import preprocess

# Load dataset safely
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
file_path = os.path.join(BASE_DIR, "data", "dataset.csv")

df = pd.read_csv(file_path)

# Combine features
df["combined"] = (
    df["gender"] + " " +
    df["occasion"] + " " +
    df["style"] + " " +
    df["color"] + " " +
    df["description"]
)

# TF-IDF
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(df["combined"])


def recommend(user_input, selected_style="both", top_n=3):
    processed = preprocess(user_input)
    user_vec = vectorizer.transform([processed])

    similarity = cosine_similarity(user_vec, tfidf_matrix)[0]

    # Rank all outfits
    sorted_indices = similarity.argsort()[::-1]

    results = []

    for idx in sorted_indices:
        row = df.iloc[idx]

        # Apply style filter
        if selected_style != "both" and row["style"] != selected_style:
            continue

        results.append({
            "description": row["description"],
            "image": row["image"],
            "style": row["style"],
            "score": float(similarity[idx])
        })

        if len(results) == top_n:
            break

    return results