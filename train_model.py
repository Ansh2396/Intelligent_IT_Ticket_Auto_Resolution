import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

from text_preprocessing import clean_text

DATA_PATH = "dataset/tickets.csv"
MODEL_PATH = "models/ticket_classifier.pkl"

df = pd.read_csv(DATA_PATH)

df["clean_ticket_text"] = df["ticket_text"].apply(clean_text)

X = df["clean_ticket_text"]
y = df["issue_type"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

model = Pipeline([
    ("tfidf", TfidfVectorizer(max_features=5000, ngram_range=(1, 2))),
    ("classifier", LogisticRegression(max_iter=1000))
])

model.fit(X_train, y_train)

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print("Model Training Completed")
print("Accuracy:", accuracy)

if accuracy >= 0.80:
    print("Accuracy requirement satisfied: >= 80%")
else:
    print("Accuracy requirement not satisfied")

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

os.makedirs("models", exist_ok=True)
joblib.dump(model, MODEL_PATH)

print("Model saved successfully at:", MODEL_PATH)
