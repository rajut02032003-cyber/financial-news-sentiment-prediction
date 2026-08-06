import streamlit as st
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch

# Load model
tokenizer = AutoTokenizer.from_pretrained("./")
model = AutoModelForSequenceClassification.from_pretrained("./")

st.title("Financial News Sentiment Prediction")

news = st.text_area("Enter financial news")

if st.button("Predict"):
    inputs = tokenizer(news, return_tensors="pt", truncation=True, padding=True)
    outputs = model(**inputs)
    prediction = torch.argmax(outputs.logits, dim=1).item()

    labels = {
        0: "Bearish",
        1: "Bullish",
        2: "Neutral"
    }

    st.success(f"Prediction: {labels[prediction]}")