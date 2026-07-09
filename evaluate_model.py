import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, classification_report, accuracy_score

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

model = joblib.load(MODEL_PATH)

y_pred = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, y_pred))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))
