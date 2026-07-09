# Intelligent IT Ticket Auto-Resolution System

## Problem Statement

This project automatically classifies IT support tickets and suggests instant solutions.

## Objectives

1. Automatically classify support tickets
2. Suggest solutions instantly
3. Handle noisy or poorly written tickets
4. Handle screenshot-based tickets using OCR
5. Respond in less than 2 seconds
6. Achieve classification accuracy of at least 80%

## Technology Used

- Python
- Pandas
- NumPy
- Scikit-learn
- TF-IDF
- Logistic Regression
- Joblib
- Pytesseract OCR
- Streamlit

## Project Flow

Ticket Text / Screenshot
↓
Text Cleaning
↓
TF-IDF Vectorization
↓
Logistic Regression Classification
↓
Issue Type Prediction
↓
Solution Suggestion

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```
