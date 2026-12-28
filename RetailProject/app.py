import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Retail Sales Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Retail Sales Analytics Dashboard")
st.write("Hadoop MapReduce Based Retail Sales Analysis")

# Read Hadoop output
data = []

with open("RetailProject/final_results.txt", "r") as file:
    for line in file:
        product, sales = line.split()
        data.append([product, int(sales)])

df = pd.DataFrame(data, columns=["Product", "Total Sales"])

# Statistics
total_sales = df["Total Sales"].sum()
highest_product = df.loc[df["Total Sales"].idxmax()]

col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"{total_sales:,}")
col2.metric("Products Analysed", len(df))
col3.metric("Top Selling Product", highest_product["Product"])

st.divider()

# Sales chart
st.subheader("Product-wise Sales Analysis")

fig = px.bar(
    df,
    x="Product",
    y="Total Sales",
    color="Product",
    text_auto=True,
    title="Total Sales by Product"
)

st.plotly_chart(fig, use_container_width=True)

# Results table
st.subheader("Final Hadoop MapReduce Results")

st.dataframe(df, use_container_width=True)

st.success("Dashboard loaded successfully using Hadoop MapReduce output!")
