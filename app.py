
import streamlit as st
import pandas as pd
from database import (
    sales_overview,
    category_performance,
    customer_patterns,
    monthly_performance
)

# Configure the dashboard
st.set_page_config(
    page_title="Retail Customer Analytics",
    page_icon="🛒",
    layout="wide"
)

st.title("Retail Customer Analytics")
st.write(
    "Exploring retail sales performance and customer "
    "purchasing patterns using MongoDB and Python."
)

# Retrieve analytical results from MongoDB
overview = sales_overview()[0]
category_data = pd.DataFrame(category_performance())
customer_data = pd.DataFrame(customer_patterns())
monthly_data = pd.DataFrame(monthly_performance())

# Display key retail performance indicators
st.header("Retail Performance Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Revenue", f"{overview['total_revenue']:,}")
col2.metric("Transactions", f"{overview['total_transactions']:,}")
col3.metric("Units Sold", f"{overview['units_sold']:,}")
col4.metric("Average Purchase", f"{overview['average_purchase']:,.2f}")

st.divider()

# Compare product category performance
st.header("Product Category Analysis")

category_data = category_data.rename(columns={
    "_id": "Category",
    "revenue": "Revenue",
    "units_sold": "Units Sold"
})

st.bar_chart(category_data.set_index("Category")["Revenue"])
st.dataframe(category_data, hide_index=True)

# Explore customer spending behavior
st.header("Customer Purchasing Patterns")

customer_data = customer_data.rename(columns={
    "_id": "Gender",
    "total_spending": "Total Spending",
    "average_spending": "Average Spending",
    "transactions": "Transactions"
})

customer_data["Average Spending"] = (
    customer_data["Average Spending"].round(2)
)

st.bar_chart(customer_data.set_index("Gender")["Total Spending"])
st.dataframe(customer_data, hide_index=True)

# Display monthly revenue with an interactive year filter
st.header("Monthly Sales Trends")

monthly_data = monthly_data.rename(columns={
    "_id": "Month",
    "revenue": "Revenue"
})

available_years = sorted(
    monthly_data["Month"].str[:4].unique()
)

selected_year = st.selectbox(
    "Select sales year",
    ["All Years"] + available_years
)

if selected_year == "All Years":
    filtered_sales = monthly_data
else:
    filtered_sales = monthly_data[
        monthly_data["Month"].str.startswith(selected_year)
    ]

st.line_chart(filtered_sales.set_index("Month")["Revenue"])
st.dataframe(filtered_sales, hide_index=True)

st.divider()

st.caption(
    "Advanced Database Systems and Design | Final Project"
)
st.caption(
    "Data source: Kaggle Retail Sales Dataset | "
    "MongoDB Atlas, Python and Streamlit"
)
