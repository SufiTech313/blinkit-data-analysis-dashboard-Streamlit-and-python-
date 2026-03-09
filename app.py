import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


st.sidebar.title("Blinkit")
st.sidebar.header("India's Last Minute App")
st.sidebar.subheader("Product Filters")

st.markdown("""
    <style>
        [data-testid="stSidebar"] {
            background-color: #C2AD4F;
        }
        [data-testid="stSidebar"] * {
            color: black;
        }
    </style>
""", unsafe_allow_html=True)

df = pd.read_csv("blinkit.csv")

total_orders = df["Orders"].sum()
avg_price = int(df["Price"].mean())
avg_rating = round(df["Rating"].mean(), 2)

st.subheader("Key Metrics")    
col1, col2, col3 = st.columns(3)
col1.metric("Total Orders", total_orders)
col2.metric("Average Price", avg_price)
col3.metric("Average Rating", avg_rating)


category = st.sidebar.selectbox("Select Category", ["All"] + sorted(df["Category"].unique().tolist()))
city = st.sidebar.selectbox("Select City", ["All"] + sorted(df["City"].unique().tolist()))
Rating = st.sidebar.selectbox("Select Rating",["All"] + sorted(df["Rating"].unique().tolist()))

filtered_df = df

if category != "All":
    filtered_df = filtered_df[filtered_df["Category"] == category]

if city != "All":
    filtered_df = filtered_df[filtered_df["City"] == city]

if Rating != "All":
    filtered_df = filtered_df[filtered_df["Rating"] == Rating]    

st.subheader("Orders by Product")
chart_df = filtered_df.set_index("Product")[["Orders"]]
st.bar_chart(chart_df)