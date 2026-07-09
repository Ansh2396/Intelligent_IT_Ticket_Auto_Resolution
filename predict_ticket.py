import joblib
import pandas as pd
import time

from text_preprocessing import clean_text

MODEL_PATH = "models/ticket_classifier.pkl"
DATA_PATH = "dataset/tickets.csv"

model = joblib.load(MODEL_PATH)
df = pd.read_csv(DATA_PATH)

solution_map = dict(zip(df["issue_type"], df["solution"]))

ticket_text = "My VPN is not connecting and remote access is not working urgent help"

cleaned_text = clean_text(ticket_text)

start_time = time.time()

issue_type = model.predict([cleaned_text])[0]
confidence = model.predict_proba([cleaned_text])[0].max()
solution = solution_map[issue_type]

response_time = time.time() - start_time

result = {
    "ticket_text": ticket_text,
    "predicted_issue_type": issue_type,
    "confidence": round(confidence, 2),
    "suggested_solution": solution,
    "response_time_seconds": round(response_time, 4)
}

print(result)

if response_time < 2:
    print("Response time constraint satisfied: < 2 seconds")
else:
    print("Response time constraint failed")
