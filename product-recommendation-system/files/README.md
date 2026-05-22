# Product Recommendation System

A content-based product recommendation system using Python and machine learning.
Recommends similar products based on category, brand and description using TF-IDF and Cosine Similarity.

## Technologies Used

- Python 3.10+
- Pandas, NumPy
- Scikit-learn (TF-IDF Vectorizer, Cosine Similarity)
- Streamlit

## Dataset

270 real Indian e-commerce products across 6 categories:
Electronics, Clothing, Home & Kitchen, Books & Stationery, Food & Beverages, Sports & Fitness

## How to Run

```bash
pip install -r requirements.txt
python model.py
streamlit run app.py
```

Open browser at `http://localhost:8501`

## Screenshots

(Add screenshots here)

## Features

- Filter products by category
- Select number of recommendations (3 to 10)
- Shows product price, rating and reviews
- Clean card-based UI
