import streamlit as st
import pandas as pd
import plotly.express as px

# Page Config
st.set_page_config(page_title="Sales KPI Dashboard", layout="wide")

st.title("📊 Sales KPI Dashboard")

# Upload CSV
uploaded_file = st.file_uploader(
    "Upload Sales Dataset",
    type=["csv"]
)

if uploaded_file is not None:

    # Load Data
    df = pd.read_csv(uploaded_file)

    st.success(f"Dataset Loaded Successfully! Rows: {len(df)}")

    # Show Full Dataset
    st.subheader("📋 Complete Dataset")
    st.dataframe(df, use_container_width=True)

    # Convert Date Column
    if 'Order Date' in df.columns:
        df['Order Date'] = pd.to_datetime(df['Order Date'])

    # KPIs
    total_sales = df['Sales'].sum()
    total_orders = len(df)
    avg_sales = df['Sales'].mean()

    total_profit = 0
    if 'Profit' in df.columns:
        total_profit = df['Profit'].sum()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("💰 Total Sales", f"₹{total_sales:,.0f}")
    col2.metric("🛒 Total Orders", total_orders)
    col3.metric("📈 Avg Sales", f"₹{avg_sales:,.0f}")
    col4.metric("🏆 Total Profit", f"₹{total_profit:,.0f}")

    st.divider()

    # Sales Trend
    if 'Order Date' in df.columns:

        st.subheader("📈 Sales Trend")

        trend_df = (
            df.groupby('Order Date')['Sales']
            .sum()
            .reset_index()
        )

        fig1 = px.line(
            trend_df,
            x='Order Date',
            y='Sales',
            markers=True,
            title="Sales Trend Over Time"
        )

        st.plotly_chart(fig1, use_container_width=True)

    # Top Products
    if 'Product' in df.columns:

        st.subheader("🔥 Top Products")

        top_products = (
            df.groupby('Product')['Sales']
            .sum()
            .sort_values(ascending=False)
            .reset_index()
        )

        fig2 = px.bar(
            top_products,
            x='Product',
            y='Sales',
            title="Product Wise Sales"
        )

        st.plotly_chart(fig2, use_container_width=True)

    # Monthly Sales
    if 'Order Date' in df.columns:

        df['Month'] = df['Order Date'].dt.strftime('%Y-%m')

        monthly_sales = (
            df.groupby('Month')['Sales']
            .sum()
            .reset_index()
        )

        st.subheader("📅 Monthly Sales")

        fig3 = px.bar(
            monthly_sales,
            x='Month',
            y='Sales',
            title="Monthly Sales Analysis"
        )

        st.plotly_chart(fig3, use_container_width=True)

    # Profit Analysis
    if 'Profit' in df.columns:

        st.subheader("💵 Profit Distribution")

        fig4 = px.histogram(
            df,
            x='Profit',
            nbins=20,
            title="Profit Distribution"
        )

        st.plotly_chart(fig4, use_container_width=True)

    # Statistics
    st.subheader("📊 Dataset Statistics")
    st.dataframe(df.describe())

else:
    st.info("⬆️ Upload a CSV file to begin analysis.")