import streamlit as st
import pandas as pd
import pickle

st.title("💳 Credit Card Fraud Detection System")

st.write("Enter transaction details")

time = st.number_input("Transaction Time")
amount = st.number_input("Transaction Amount")

# Dummy features
features = [time] + [0]*28 + [amount]

if st.button("Check Transaction"):
    
    # Load model
    with open("model.pkl", "rb") as file:
        model = pickle.load(file)

    prediction = model.predict([features])

    if prediction[0] == 1:
        st.error("⚠ Fraud Transaction Detected")
    else:
        st.success("✅ Normal Transaction")