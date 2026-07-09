import streamlit as st
import joblib
import pandas as pd
import time

from text_preprocessing import clean_text

MODEL_PATH = "models/ticket_classifier.pkl"
DATA_PATH = "dataset/tickets.csv"

model = joblib.load(MODEL_PATH)
df = pd.read_csv(DATA_PATH)

solution_map = dict(zip(df["issue_type"], df["solution"]))

st.set_page_config(page_title="IT Ticket Auto-Resolution", layout="centered")

st.title("Intelligent IT Ticket Auto-Resolution System")

st.write("Enter an IT support ticket and get instant classification with solution.")

ticket_text = st.text_area(
    "Enter Ticket Text",
    placeholder="Example: My VPN is not connecting and remote access is not working"
)

if st.button("Classify Ticket"):
    if ticket_text.strip() == "":
        st.warning("Please enter ticket text.")
    else:
        cleaned_text = clean_text(ticket_text)

        start_time = time.time()

        issue_type = model.predict([cleaned_text])[0]
        confidence = model.predict_proba([cleaned_text])[0].max()
        solution = solution_map.get(issue_type, "No solution found.")

        response_time = time.time() - start_time

        st.success("Classification Completed")

        st.subheader("Result")

        st.write("**Predicted Issue Type:**", issue_type)
        st.write("**Confidence Score:**", f"{round(confidence * 100, 2)}%")
        st.write("**Suggested Solution:**", solution)
        st.write("**Response Time:**", f"{round(response_time, 4)} seconds")

        if response_time < 2:
            st.success("Response time constraint satisfied: < 2 seconds")
        else:
            st.error("Response time constraint failed")
