import streamlit as st

st.set_page_config(
    page_title = "Trading App",
    page_icon="Chart_with_downwards_trend:",
    layout="wide"
)

st.title("Trading Guide App :bar_chart:")

st.header("We provide the Greatest platform for you to collect all information prior to investing in stocks")

st.image("app.png", width=800)
 
st.markdown("#### :one: Stock Information")
st.write("Though this page, you can see all the information about stocks")

st.markdown("#### :two: Stock Predication")
st.write("You can explore prediction closing prices for the next 30 days based on historical stock data and advanced forecasting models")

st.markdown("#### :three: CAPM Return")
st.write("Discover how the Capital Asset Pricing Model (CAPM) calculates the expected return of different stocks asset based on its risk")

st.markdown("#### :four: CAPM Beta")
st.write("Calculates Beta and Expected Return for Individual Stocks.")