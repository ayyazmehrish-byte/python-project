import streamlit as st
import math

st.title("🏦 Loan EMI Calculator")

loan = st.number_input("Loan Amount (Rs)", value=100000)
rate = st.number_input("Interest Rate (%)", value=10)
years = st.number_input("Duration (Years)", value=2)

if st.button("Calculate EMI"):
    r = rate / 12 / 100
    n = years * 12

    emi = loan * r * ((1+r)**n) / ((1+r)**n - 1)

    st.success(f"Your Monthly EMI = Rs {round(emi,2)}")
