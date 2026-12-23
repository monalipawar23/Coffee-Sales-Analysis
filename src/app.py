
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Coffee Sales Analytics",
    page_icon="☕",
    layout="wide"
)

df = pd.read_csv("data/coffee_sales_features.csv")

st.title("☕ Coffee Sales Analytics Dashboard")
st.caption("Sales Trend and Time-Based Performance Analysis")

# Sidebar filters
st.sidebar.header("Dashboard Filters")

locations = ["All"] + sorted(df["store_location"].dropna().unique().tolist())
selected_location = st.sidebar.selectbox("Store Location", locations)

if selected_location != "All":
    df = df[df["store_location"] == selected_location]

# KPI calculations
total_revenue = df["revenue"].sum()
total_quantity = df["transaction_qty"].sum()
total_transactions = df["transaction_id"].nunique()
average_revenue = df["revenue"].mean()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Revenue", f"${total_revenue:,.2f}")
col2.metric("Items Sold", f"{total_quantity:,}")
col3.metric("Transactions", f"{total_transactions:,}")
col4.metric("Avg. Revenue", f"${average_revenue:,.2f}")

st.divider()

# Revenue by store
st.subheader("Revenue by Store Location")
store_sales = df.groupby("store_location", as_index=False)["revenue"].sum()
fig1 = px.bar(
    store_sales,
    x="store_location",
    y="revenue",
    color="store_location",
    title="Store-wise Revenue"
)
st.plotly_chart(fig1, use_container_width=True)

# Time period analysis
st.subheader("Sales by Time Period")
time_sales = df.groupby("time_period", as_index=False)["revenue"].sum()
fig2 = px.pie(
    time_sales,
    names="time_period",
    values="revenue",
    title="Revenue Distribution by Time Period"
)
st.plotly_chart(fig2, use_container_width=True)

# Product category analysis
st.subheader("Top Product Categories")
product_sales = (
    df.groupby("product_category", as_index=False)["transaction_qty"]
    .sum()
    .sort_values("transaction_qty", ascending=False)
    .head(10)
)

fig3 = px.bar(
    product_sales,
    x="transaction_qty",
    y="product_category",
    orientation="h",
    title="Top 10 Product Categories"
)
st.plotly_chart(fig3, use_container_width=True)

st.success("Coffee Sales Dashboard Loaded Successfully!")
