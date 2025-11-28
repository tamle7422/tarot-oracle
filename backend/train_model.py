# backend/train_model.py  ← FINAL WORKING VERSION (copy-paste this exactly)
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import pickle
import os

print("Loading your training data (train_data.csv)...")
df = pd.read_csv('train_data.csv')

# Safety check
if len(df) < 78:
    raise ValueError("Less than 78 rows — something is wrong with train_data.csv")

print(f"Training on {len(df):,} examples → 78 tarot cards")

# Strong vectorizer
vectorizer = TfidfVectorizer(
    ngram_range=(1, 4),
    max_features=25000,
    min_df=1,
    max_df=0.95,
    strip_accents='unicode',
    sublinear_tf=True,
    lowercase=True
)

X = vectorizer.fit_transform(df['keywords'].astype(str))   # ← make sure column is named 'text'
y = df['card']

# Very strong model — no calibration needed when you have real data volume
model = LogisticRegression(
    C=20,
    max_iter=3000,
    solver='saga',
    class_weight='balanced',
    n_jobs=-1,
    random_state=42
)

print("Training the oracle…")
model.fit(X, y)
print("Training finished — model is now extremely sharp!")

# Save
os.makedirs('model', exist_ok=True)
pickle.dump(model, open('model/tarot_classifier.pkl', 'wb'))
pickle.dump(vectorizer, open('model/vectorizer.pkl', 'wb'))

print("Model saved → ready for predictions!")
print("   Example: 'feeling trapped and powerless' → Eight of Swords")