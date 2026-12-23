
import streamlit as st
import pandas as pd
import plotly.express as px
from io import BytesIO

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="Coffee Sales Intelligence",
    page_icon="☕",
    layout="wide"
)

# ---------- PROFESSIONAL DESIGN ----------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #17120f, #241812);
    color: #f5eee7;
}

[data-testid="stSidebar"] {
    background-color: #211711;
    border-right: 1px solid #65452f;
}

h1, h2, h3 {
    color: #e8b98b !important;
}

p, label {
    color: #eadfd4;
}

[data-testid="stMetric"] {
    background: #30221b;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #805a3c;
}

[data-testid="stMetricLabel"] {
    color: #d9b99c !important;
}

[data-testid="stMetricValue"] {
    color: #f4c28d !important;
    font-weight: bold;
}

.stDownloadButton button {
    background-color: #a66a3f;
    color: white;
    border-radius: 8px;
    border: none;
}

.stDownloadButton button:hover {
    background-color: #c48a5a;
    color: white;
}
</style>
""", unsafe_allow_html=True)


# ---------- LOAD DATA ----------
@st.cache_data
def load_data():
    data = pd.read_csv("data/coffee_sales_features.csv")

    data["revenue"] = pd.to_numeric(data["revenue"], errors="coerce")
    data["hour"] = pd.to_numeric(data["hour"], errors="coerce")

    data = data.dropna(
        subset=["revenue", "hour", "store_location",
                "product_category", "time_period"]
    )

    data["hour"] = data["hour"].astype(int)
    return data


df = load_data()


# ---------- HEADER ----------
st.title("☕ COFFEE SALES INTELLIGENCE")
st.caption("Advanced Business Intelligence & Sales Performance Dashboard")
st.divider()


# ---------- SIDEBAR ----------
st.sidebar.title("☕ COFFEE ANALYTICS")
st.sidebar.caption("Afficionado Coffee Roasters")
st.sidebar.divider()

st.sidebar.subheader("Dashboard Filters")

locations = ["All Stores"] + sorted(df["store_location"].unique())
selected_location = st.sidebar.selectbox("Store Location", locations)

categories = ["All Categories"] + sorted(df["product_category"].unique())
selected_category = st.sidebar.selectbox("Product Category", categories)

periods = ["All Periods"] + sorted(df["time_period"].unique())
selected_period = st.sidebar.selectbox("Time Period", periods)

min_hour = int(df["hour"].min())
max_hour = int(df["hour"].max())

hour_range = st.sidebar.slider(
    "Transaction Hour",
    min_hour,
    max_hour,
    (min_hour, max_hour)
)


# ---------- FILTER DATA ----------
filtered = df.copy()

if selected_location != "All Stores":
    filtered = filtered[
        filtered["store_location"] == selected_location
    ]

if selected_category != "All Categories":
    filtered = filtered[
        filtered["product_category"] == selected_category
    ]

if selected_period != "All Periods":
    filtered = filtered[
        filtered["time_period"] == selected_period
    ]

filtered = filtered[
    filtered["hour"].between(hour_range[0], hour_range[1])
]

if filtered.empty:
    st.warning("No transactions found. Please change your filters.")
    st.stop()


# ---------- KPI CARDS ----------
revenue = filtered["revenue"].sum()
quantity = filtered["transaction_qty"].sum()
transactions = filtered["transaction_id"].nunique()
avg_transaction = revenue / transactions if transactions else 0

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Revenue", f"${revenue:,.2f}")
c2.metric("Items Sold", f"{quantity:,}")
c3.metric("Transactions", f"{transactions:,}")
c4.metric("Average Order Value", f"${avg_transaction:,.2f}")

st.divider()


# ---------- HOURLY REVENUE ----------
st.subheader("📈 Hourly Revenue Trend")

hourly = filtered.groupby("hour", as_index=False).agg(
    revenue=("revenue", "sum"),
    transactions=("transaction_id", "nunique")
)

fig1 = px.line(
    hourly,
    x="hour",
    y="revenue",
    markers=True,
    title="Revenue by Transaction Hour",
    template="plotly_dark"
)

fig1.update_traces(
    line_color="#d99b65",
    marker_color="#f4c28d"
)

fig1.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)"
)

st.plotly_chart(fig1, use_container_width=True, theme=None)


# ---------- TIME PERIOD AND STORE ----------
left, right = st.columns(2)

with left:
    st.subheader("Sales by Time Period")

    period_data = filtered.groupby(
        "time_period", as_index=False
    )["revenue"].sum()

    fig2 = px.pie(
        period_data,
        names="time_period",
        values="revenue",
        hole=0.5,
        template="plotly_dark"
    )

    st.plotly_chart(fig2, use_container_width=True, theme=None)


with right:
    st.subheader("Store Performance")

    store_data = filtered.groupby(
        "store_location", as_index=False
    )["revenue"].sum()

    fig3 = px.bar(
        store_data,
        x="store_location",
        y="revenue",
        color="revenue",
        template="plotly_dark"
    )

    st.plotly_chart(fig3, use_container_width=True, theme=None)


# ---------- TOP PRODUCTS ----------
st.divider()
st.subheader("🏆 Top 10 Products")

products = (
    filtered.groupby("product_detail", as_index=False)
    .agg(
        revenue=("revenue", "sum"),
        quantity=("transaction_qty", "sum")
    )
    .sort_values("revenue", ascending=False)
    .head(10)
)

fig4 = px.bar(
    products.sort_values("revenue"),
    x="revenue",
    y="product_detail",
    orientation="h",
    color="revenue",
    template="plotly_dark"
)

st.plotly_chart(fig4, use_container_width=True, theme=None)


# ---------- CATEGORY PERFORMANCE ----------
st.subheader("Product Category Performance")

category_data = (
    filtered.groupby("product_category", as_index=False)
    .agg(
        revenue=("revenue", "sum"),
        quantity=("transaction_qty", "sum")
    )
    .sort_values("revenue", ascending=False)
)

st.dataframe(category_data, use_container_width=True)


# ---------- BUSINESS INSIGHTS ----------
st.divider()
st.subheader("💡 Business Insights")

best_hour = hourly.loc[hourly["revenue"].idxmax(), "hour"]
best_period = period_data.loc[
    period_data["revenue"].idxmax(), "time_period"
]
best_store = store_data.loc[
    store_data["revenue"].idxmax(), "store_location"
]
best_product = products.iloc[0]["product_detail"]

i1, i2 = st.columns(2)

i1.success(f"Peak Sales Hour: {int(best_hour)}:00")
i1.info(f"Best Performing Period: {best_period}")

i2.success(f"Top Store: {best_store}")
i2.info(f"Top Product: {best_product}")


# ---------- DOWNLOAD REPORTS ----------
st.divider()
st.subheader("📥 Download Reports")

csv_data = filtered.to_csv(index=False).encode("utf-8")

st.download_button(
    "Download CSV Report",
    data=csv_data,
    file_name="coffee_sales_report.csv",
    mime="text/csv"
)

excel_buffer = BytesIO()

with pd.ExcelWriter(excel_buffer, engine="xlsxwriter") as writer:
    filtered.to_excel(writer, index=False, sheet_name="Sales Report")
    category_data.to_excel(
        writer, index=False, sheet_name="Category Summary"
    )

st.download_button(
    "Download Excel Report",
    data=excel_buffer.getvalue(),
    file_name="coffee_sales_report.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
)

st.caption(f"Showing {len(filtered):,} filtered transactions.")
st.caption("Coffee Sales Intelligence System | Data Analytics Project")
