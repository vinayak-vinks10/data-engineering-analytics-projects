# app.py
# Run with: streamlit run app.py

import streamlit as st
import pandas as pd
import pickle
import os

st.set_page_config(
    page_title="Product Recommendation System",
    layout="wide"
)

# Load model
@st.cache_resource
def load_model():
    with open("recommendation.pkl", "rb") as f:
        return pickle.load(f)

def get_recommendations(product_name, model_data, n=5):
    names = model_data["product_names"]
    sim   = model_data["similarity"]
    df    = model_data["df"]
    if product_name not in names:
        return []
    idx    = names.index(product_name)
    scores = sorted(enumerate(sim[idx]), key=lambda x: x[1], reverse=True)
    scores = scores[1:n+1]
    results = []
    for i, score in scores:
        row = df.iloc[i]
        results.append({
            "name":        row["product_name"],
            "brand":       row["brand"] if "brand" in df.columns else "",
            "category":    row["category"],
            "subcategory": row["subcategory"] if "subcategory" in df.columns else row["category"],
            "description": row["description"],
            "price":       int(row["price"]),
            "rating":      float(row["rating"]),
            "reviews":     int(row["num_reviews"]) if "num_reviews" in df.columns else 0,
        })
    return results

def star_str(rating):
    r = int(round(rating))
    return "★" * r + "☆" * (5 - r)


# Check pkl file
if not os.path.exists("recommendation.pkl"):
    st.error("recommendation.pkl not found. Please run: python model.py")
    st.stop()

data = load_model()
df   = data["df"]


# --- Sidebar ---
with st.sidebar:
    st.title("ShopSmart")
    st.write("Content-based product recommendation using TF-IDF and Cosine Similarity.")
    st.divider()

    cats = ["All Categories"] + sorted(df["category"].unique().tolist())
    selected_cat = st.selectbox("Filter by Category", cats)

    st.write("**Number of Recommendations**")
    num_recs = st.slider("", 3, 10, 5)

    st.divider()
    st.write(f"**Products:** {len(df)}")
    st.write(f"**Categories:** {df['category'].nunique()}")
    if "brand" in df.columns:
        st.write(f"**Brands:** {df['brand'].nunique()}")
    st.divider()
    st.caption("Python · Scikit-learn · Streamlit")


# --- Header ---
st.title("Product Recommendation System")
st.write("Select any product to discover similar products based on category and description.")
st.divider()


# --- Stat row ---
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Products", len(df))
c2.metric("Categories", df["category"].nunique())
c3.metric("Brands", df["brand"].nunique() if "brand" in df.columns else "-")
c4.metric("Subcategories", df["subcategory"].nunique() if "subcategory" in df.columns else "-")

st.divider()


# --- Product selector ---
st.subheader("Select a Product")

if selected_cat == "All Categories":
    filtered_df = df
else:
    filtered_df = df[df["category"] == selected_cat]

product_list = filtered_df["product_name"].tolist()

col1, col2 = st.columns([4, 1])
with col1:
    selected = st.selectbox("Product", product_list, label_visibility="collapsed")
with col2:
    clicked = st.button("Get Recommendations", use_container_width=True)


# --- Selected product details ---
if selected:
    row     = df[df["product_name"] == selected].iloc[0]
    brand   = str(row["brand"]) if "brand" in df.columns else ""
    reviews = f"{int(row['num_reviews']):,}" if "num_reviews" in df.columns else "N/A"

    st.divider()
    st.subheader(row["product_name"])

    if brand:
        st.caption(f"Brand: {brand}")

    st.write(row["description"])

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Price", f"Rs. {int(row['price']):,}")
    m2.metric("Rating", f"{row['rating']} / 5  {star_str(row['rating'])}")
    m3.metric("Reviews", reviews)
    m4.metric("Category", row["category"])


# --- Recommendations ---
st.divider()

if clicked and selected:
    recs = get_recommendations(selected, data, n=num_recs)

    if recs:
        st.subheader(f"Top {len(recs)} Recommendations for '{selected}'")
        st.write("")

        for i, r in enumerate(recs, 1):
            reviews_str = f"{r['reviews']:,}" if r["reviews"] else "N/A"

            with st.container(border=True):
                st.markdown(f"**#{i} — {r['name']}**")
                st.caption(f"{r['brand']}  ·  {r['category']} › {r['subcategory']}")
                st.write(r["description"])

                a, b, c = st.columns(3)
                a.metric("Price", f"Rs. {r['price']:,}")
                b.metric("Rating", f"{r['rating']} / 5  {star_str(r['rating'])}")
                c.metric("Reviews", reviews_str)

    else:
        st.warning("No recommendations found.")

elif not clicked:
    st.info("Choose a product above and click Get Recommendations.")