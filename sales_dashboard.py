
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Enterprise Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

# Dashboard title
st.title("Enterprise Sales Analytics Dashboard")
st.write("Interactive analysis of monthly sales performance")


# Load sales data
st.subheader("Sales Data Source")

uploaded_file = st.file_uploader(
    "Upload your sales CSV file",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.success(f"Uploaded file: {uploaded_file.name}")
else:
    data_file = Path("data/sales_data.csv")

    if not data_file.exists():
        st.warning("Please upload a sales CSV file.")
        st.stop()

    df = pd.read_csv(data_file)
    st.info("Currently analysing the default sample dataset.")



# Validate required columns
required_columns = ["Month", "Revenue", "Cost", "Orders"]

if not all(column in df.columns for column in required_columns):
    st.error("The CSV is missing one or more required columns.")
    st.stop()

# Calculate metrics
df["Profit"] = df["Revenue"] - df["Cost"]
df["Profit Margin"] = (df["Profit"] / df["Revenue"]) * 100
df["Revenue per Order"] = df["Revenue"] / df["Orders"]
df["Cost per Order"] = df["Cost"] / df["Orders"]

total_revenue = df["Revenue"].sum()
total_cost = df["Cost"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Orders"].sum()
profit_margin = (total_profit / total_revenue) * 100

# KPI section
st.subheader("Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Revenue", f"{total_revenue:,.0f}")
col2.metric("Total Cost", f"{total_cost:,.0f}")
col3.metric("Total Profit", f"{total_profit:,.0f}")
col4.metric("Profit Margin", f"{profit_margin:.2f}%")

st.divider()

# Revenue and cost chart
st.subheader("Monthly Revenue vs Cost")

fig1 = px.bar(
    df,
    x="Month",
    y=["Revenue", "Cost"],
    barmode="group",
    title="Monthly Revenue and Cost"
)

st.plotly_chart(fig1, use_container_width=True)

# Profit chart
st.subheader("Monthly Profit")

fig2 = px.line(
    df,
    x="Month",
    y="Profit",
    markers=True,
    title="Monthly Profit Trend"
)

st.plotly_chart(fig2, use_container_width=True)

# Profit margin chart
st.subheader("Monthly Profit Margin")

fig3 = px.line(
    df,
    x="Month",
    y="Profit Margin",
    markers=True,
    title="Profit Margin Trend (%)"
)

st.plotly_chart(fig3, use_container_width=True)

# Orders chart
st.subheader("Monthly Orders")

fig4 = px.bar(
    df,
    x="Month",
    y="Orders",
    title="Monthly Order Volume"
)

st.plotly_chart(fig4, use_container_width=True)

# Detailed data table
st.subheader("Detailed Sales Data")
st.dataframe(df, use_container_width=True)

st.caption(
    "Note: This dashboard uses illustrative sample data, "
    "not verified company performance."
)
