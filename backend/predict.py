# backend/predict.py  ← PERFECT VERSION (just replace the whole file)
import pickle
import sys
import os
import re

# Paths to the saved model and vectorizer
model_path = os.path.join(os.path.dirname(__file__), 'model', 'tarot_classifier.pkl')
vec_path   = os.path.join(os.path.dirname(__file__), 'model', 'vectorizer.pkl')

# Load model and vectorizer
with open(model_path, 'rb') as f:
    model = pickle.load(f)

with open(vec_path, 'rb') as f:
    vectorizer = pickle.load(f)

# Get input text from command line
text = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else ""

if not text.strip():
    print("Unknown Card")
    sys.exit(0)

# Clean exactly like during training
clean_text = re.sub(r'[^a-z\s]', ' ', text.lower())

# Transform and predict
X = vectorizer.transform([clean_text])
probs = model.predict_proba(X)[0]
best_idx = probs.argmax()

predicted_card = model.classes_[best_idx]
confidence = probs[best_idx]

# Output only the card name (what your Node.js expects)
print(predicted_card)

# Optional: uncomment to see confidence in terminal
# print(f"→ {predicted_card} ({confidence:.1%} confidence)")