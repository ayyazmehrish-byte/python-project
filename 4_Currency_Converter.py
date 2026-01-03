import streamlit as st

st.title("💱 Currency Converter")

# Step 1: Define exchange rates (base: USD)
exchange_rates = {
    "USD": 1.0,
    "EUR": 0.93,
    "GBP": 0.82,
    "PKR": 283.50,
    "JPY": 148.0,
    "CAD": 1.36,
    "AUD": 1.53
}

currencies = list(exchange_rates.keys())

# Step 2: User input
st.subheader("Select currencies and amount")
from_currency = st.selectbox("From Currency", currencies)
to_currency = st.selectbox("To Currency", currencies)
amount = st.number_input("Amount", min_value=0.0, value=1.0)

# Step 3: Conversion
if st.button("Convert"):
    # Convert from source to USD first, then to target currency
    amount_in_usd = amount / exchange_rates[from_currency]
    converted_amount = amount_in_usd * exchange_rates[to_currency]
    
    st.success(f"{amount:.2f} {from_currency} = {converted_amount:.2f} {to_currency}")
