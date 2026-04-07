import streamlit as st
import numpy as np
import pickle

# load model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

st.title("🏦 Loan Approval Predictor")

st.sidebar.header("Enter Details")

income = st.sidebar.number_input("Income", 20000, 100000, 50000)
credit_score = st.sidebar.number_input("Credit Score", 300, 900, 650)
age = st.sidebar.slider("Age", 18, 60, 30)
loan_amount = st.sidebar.number_input("Loan Amount", 5000, 50000, 20000)
employment_status = st.sidebar.selectbox("Employment", [0, 1])

if st.sidebar.button("Predict"):
    input_data = np.array([[income, credit_score, age, loan_amount, employment_status]])

    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]

    if prediction == 1:
        st.success("✅ Loan Approved")
    else:
        st.error("❌ Loan Rejected")

    st.write(f"Approval Probability: {probability * 100:.2f}%")