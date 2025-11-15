import streamlit as st
import math

st.set_page_config(page_title="SIP Calculator", page_icon="💰", layout="centered")

st.title("💰 SIP Calculator with Inflation Adjustment")

st.write("""
This calculator computes:

1. **Future value** of your SIP investment  
2. **Returns adjusted for inflation**  
3. **Total amount invested vs total returns**  
""")

# Input fields
monthly_invest = st.number_input("Monthly SIP Amount (₹)", min_value=100, value=5000, step=100)
annual_rate = st.number_input("Expected Annual Return (%)", min_value=1.0, value=12.0)
years = st.number_input("Investment Duration (Years)", min_value=1, value=10)
inflation_rate = st.number_input("Expected Inflation Rate (%)", min_value=0.0, value=6.0)

# Formulas
def sip_future_value(P, r, n):
    """Future value of monthly SIP:
    P = monthly amount
    r = annual rate (decimal)
    n = years
    """
    monthly_r = r / 12
    months = n * 12
    fv = P * (((1 + monthly_r) ** months - 1) / monthly_r) * (1 + monthly_r)
    return fv

def inflation_adjust(amount, inflation, years):
    """Adjust returns for inflation"""
    real_rate = ((1 + inflation) ** years)
    return amount / real_rate

if st.button("Calculate"):

    # Calculate future value
    fv = sip_future_value(monthly_invest, annual_rate / 100, years)
    total_invested = monthly_invest * years * 12

    # Inflation-adjusted returns
    inflation_adj_returns = inflation_adjust(fv, inflation_rate / 100, years)

    # Display results
    st.subheader("📘 Results")
    
    st.write(f"**Total Invested:** ₹{total_invested:,.2f}")
    st.write(f"**Future Value (without inflation):** ₹{fv:,.2f}")
    st.write(f"**Future Value After Inflation Adjustment:** ₹{inflation_adj_returns:,.2f}")

    growth = fv - total_invested
    real_growth = inflation_adj_returns - total_invested

    st.subheader("📈 Profit")
    st.write(f"**Profit Before Inflation:** ₹{growth:,.2f}")
    st.write(f"**Profit After Inflation:** ₹{real_growth:,.2f}")

    st.markdown("---")
    st.caption("Formula used: FV = P × [ ((1+r)^n − 1) / r ] × (1+r)")

