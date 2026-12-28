import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Retail Big Data Analytics",
    page_icon="📊",
    layout="wide"
)

BASE_DIR = Path(__file__).parent

st.title("📊 Retail Big Data Analytics Dashboard")
st.caption("Retail Dataset | Hadoop HDFS | MapReduce Aggregation")

# ---------------- LOAD DATA ----------------

@st.cache_data
def load_data():
    file_path = BASE_DIR / "retail_sales.csv"

    df = pd.read_csv(file_path)

    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    for col in ["Quantity", "Price", "TotalSales"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna(
        subset=["Date", "Product", "Category", "City", "TotalSales"]
    )

    return df


df = load_data()

# ---------------- SIDEBAR FILTERS ----------------

st.sidebar.title("🔍 Dashboard Filters")

cities = ["All"] + sorted(df["City"].dropna().unique().tolist())
categories = ["All"] + sorted(df["Category"].dropna().unique().tolist())

selected_city = st.sidebar.selectbox("Select City", cities)
selected_category = st.sidebar.selectbox("Select Category", categories)

min_date = df["Date"].min().date()
max_date = df["Date"].max().date()

date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

filtered_df = df.copy()

if selected_city != "All":
    filtered_df = filtered_df[filtered_df["City"] == selected_city]

if selected_category != "All":
    filtered_df = filtered_df[
        filtered_df["Category"] == selected_category
    ]

if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start_date, end_date = date_range

    filtered_df = filtered_df[
        (filtered_df["Date"].dt.date >= start_date) &
        (filtered_df["Date"].dt.date <= end_date)
    ]

if filtered_df.empty:
    st.warning("No records found for the selected filters.")
    st.stop()

# ---------------- KEY PERFORMANCE INDICATORS ----------------

st.header("Key Performance Indicators")

total_revenue = filtered_df["TotalSales"].sum()
total_orders = filtered_df["OrderID"].nunique()
total_cities = filtered_df["City"].nunique()
total_products = filtered_df["Product"].nunique()

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Revenue", f"{total_revenue:,.0f}")
c2.metric("Total Orders", f"{total_orders:,}")
c3.metric("Cities Analysed", total_cities)
c4.metric("Products Analysed", total_products)

st.divider()

# ---------------- BUSINESS HIGHLIGHTS ----------------

st.header("Business Highlights")

city_sales = filtered_df.groupby("City")["TotalSales"].sum()
product_quantity = filtered_df.groupby("Product")["Quantity"].sum()

daily_sales = (
    filtered_df.groupby(filtered_df["Date"].dt.date)["TotalSales"]
    .sum()
)

highest_city = city_sales.idxmax()
top_product = product_quantity.idxmax()
best_day = daily_sales.idxmax()

b1, b2, b3 = st.columns(3)

b1.metric(
    "Highest Revenue City",
    highest_city,
    f"{city_sales.max():,.0f}"
)

b2.metric(
    "Top Selling Product",
    top_product,
    f"{product_quantity.max():,.0f} units"
)

b3.metric(
    "Best Sales Day",
    str(best_day),
    f"{daily_sales.max():,.0f}"
)

st.divider()

# ---------------- PRODUCT AND CITY ANALYSIS ----------------

st.header("Sales Performance Analysis")

left, right = st.columns(2)

# Top 10 cities by revenue

city_revenue = (
    filtered_df.groupby("City")["TotalSales"]
    .sum()
    .nlargest(10)
    .reset_index()
)

with left:
    st.subheader("Top 10 Cities by Revenue")

    fig1 = px.bar(
        city_revenue,
        x="City",
        y="TotalSales",
        text_auto=".2s",
        title="Revenue by City"
    )

    fig1.update_layout(template="plotly_dark")
    st.plotly_chart(fig1, use_container_width=True)

# Top 10 products by quantity

top_quantity = (
    filtered_df.groupby("Product")["Quantity"]
    .sum()
    .nlargest(10)
    .reset_index()
)

with right:
    st.subheader("Top 10 Products by Quantity Sold")

    fig2 = px.bar(
        top_quantity,
        x="Product",
        y="Quantity",
        text_auto=True,
        title="Product Quantity"
    )

    fig2.update_layout(template="plotly_dark")
    st.plotly_chart(fig2, use_container_width=True)

# ---------------- PRODUCT REVENUE AND MONTHLY SALES ----------------

left, right = st.columns(2)

product_revenue = (
    filtered_df.groupby("Product")["TotalSales"]
    .sum()
    .nlargest(10)
    .reset_index()
)

with left:
    st.subheader("Top 10 Products by Revenue")

    fig3 = px.bar(
        product_revenue,
        x="Product",
        y="TotalSales",
        title="Product Revenue"
    )

    fig3.update_layout(template="plotly_dark")
    st.plotly_chart(fig3, use_container_width=True)

monthly_sales = filtered_df.copy()

monthly_sales["Month"] = (
    monthly_sales["Date"].dt.to_period("M").astype(str)
)

monthly_sales = (
    monthly_sales.groupby("Month")["TotalSales"]
    .sum()
    .reset_index()
)

with right:
    st.subheader("Monthly Sales Revenue")

    fig4 = px.line(
        monthly_sales,
        x="Month",
        y="TotalSales",
        markers=True,
        title="Monthly Revenue Trend"
    )

    fig4.update_layout(template="plotly_dark")
    st.plotly_chart(fig4, use_container_width=True)

# ---------------- DAILY SALES AND CATEGORY ANALYSIS ----------------

left, right = st.columns(2)

daily_data = (
    filtered_df.groupby(filtered_df["Date"].dt.date)["TotalSales"]
    .sum()
    .reset_index()
)

daily_data.columns = ["Date", "TotalSales"]

with left:
    st.subheader("Daily Sales Revenue")

    fig5 = px.line(
        daily_data,
        x="Date",
        y="TotalSales",
        markers=True,
        title="Daily Revenue Trend"
    )

    fig5.update_layout(template="plotly_dark")
    st.plotly_chart(fig5, use_container_width=True)

category_sales = (
    filtered_df.groupby("Category")["TotalSales"]
    .sum()
    .reset_index()
)

with right:
    st.subheader("Category-wise Sales")

    fig6 = px.pie(
        category_sales,
        names="Category",
        values="TotalSales",
        hole=0.4,
        title="Revenue by Category"
    )

    fig6.update_layout(template="plotly_dark")
    st.plotly_chart(fig6, use_container_width=True)

# ---------------- HADOOP MAPREDUCE RESULTS ----------------

st.divider()

st.header("Hadoop MapReduce Results")

st.write(
    "Product-wise total sales calculated using "
    "the Hadoop MapReduce processing output."
)

result_file = BASE_DIR / "final_results.txt"

if result_file.exists():

    results = []

    with open(result_file, "r") as file:
        for line in file:
            values = line.strip().split()

            if len(values) == 2:
                results.append([
                    values[0],
                    int(values[1])
                ])

    mapreduce_df = pd.DataFrame(
        results,
        columns=["Product", "Total Sales"]
    )

    st.dataframe(mapreduce_df, use_container_width=True)

    st.success("Hadoop MapReduce results loaded successfully.")

else:
    st.error("Hadoop result file not found.")

# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "Retail Big Data Analytics | "
    "Python | Streamlit | Hadoop HDFS | MapReduce"
)
