# model.py
# Run this file once before starting the app
# It builds the recommendation model and saves it as recommendation.pkl

import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pickle

def load_data():
    df = pd.read_csv("data/products.csv")
    return df

def prepare_features(df):
    # Combine multiple columns into one text so TF-IDF captures more context
    df["combined"] = (
        df["category"] + " " +
        df["subcategory"] + " " +
        df["brand"] + " " +
        df["description"]
    )
    return df

def build_similarity(df):
    tfidf = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    matrix = tfidf.fit_transform(df["combined"])
    sim = cosine_similarity(matrix, matrix)
    return sim

def save_model(df, sim):
    data = {
        "df": df,
        "similarity": sim,
        "product_names": df["product_name"].tolist()
    }
    with open("recommendation.pkl", "wb") as f:
        pickle.dump(data, f)
    print("Saved: recommendation.pkl")

if __name__ == "__main__":
    print("Loading data...")
    df = load_data()
    print(f"Total products: {len(df)}")

    print("Building features...")
    df = prepare_features(df)

    print("Computing similarity matrix...")
    sim = build_similarity(df)

    print("Saving model...")
    save_model(df, sim)

    print("Done. Now run: streamlit run app.py")
