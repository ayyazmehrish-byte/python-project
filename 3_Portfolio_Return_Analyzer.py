import streamlit as st
import pandas as pd
import numpy as np

st.title("📊 Portfolio Return Analyzer")

# Step 1: Upload historical price data
st.subheader("Upload your historical stock prices (CSV)")
st.write("CSV format: Date, Stock1, Stock2, ...")
uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

if uploaded_file:
    prices = pd.read_csv(uploaded_file, parse_dates=["Date"], index_col="Date")
    st.write("Preview of your data:")
    st.dataframe(prices.head())

    # Step 2: Input portfolio weights
    st.subheader("Enter Portfolio Weights")
    weights = {}
    for stock in prices.columns:
        weight = st.number_input(f"Weight for {stock} (%)", min_value=0.0, max_value=100.0, value=0.0)
        weights[stock] = weight / 100  # convert to decimal

    total_weight = sum(weights.values())
    if total_weight != 1:
        st.warning(f"⚠️ Total weights must sum to 100%. Currently: {total_weight*100:.2f}%")
    else:
        # Step 3: Calculate daily returns
        daily_returns = prices.pct_change().dropna()
        st.write("Daily Returns Preview:")
        st.dataframe(daily_returns.head())

        # Step 4: Portfolio returns
        weights_array = np.array(list(weights.values()))
        portfolio_returns = daily_returns.dot(weights_array)

        st.subheader("Portfolio Returns")
        st.line_chart(portfolio_returns)

        # Step 5: Summary statistics
        avg_return = portfolio_returns.mean() * 252  # annualized approx
        cum_return = (1 + portfolio_returns).prod() - 1
        st.write(f"**Average Annual Return:** {avg_return*100:.2f}%")
        st.write(f"**Cumulative Return:** {cum_return*100:.2f}%")

