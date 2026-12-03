import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Sales Dashboard", page_icon="📊", layout="wide")

data = {
    "City": ["Chennai", "Trichy", "Coimbatore", "Madurai", "Salem",
             "Chennai", "Trichy", "Madurai", "Coimbatore", "Salem"],
    "Product": ["Laptop", "Mobile", "Tablet", "Laptop", "Mobile",
                "Tablet", "Laptop", "Mobile", "Laptop", "Tablet"],
    "Sales": [50000, 25000, 15000, 60000, 30000,
              20000, 55000, 28000, 65000, 18000],
    "Customers": [10, 15, 8, 12, 14, 9, 11, 13, 16, 7]
}

df = pd.DataFrame(data)

st.title("📊 Interactive Sales Dashboard")
st.write("Sales Performance and Business Insights")

st.sidebar.header("Filters")
cities = st.sidebar.multiselect("Select City", df["City"].unique(), default=list(df["City"].unique()))
products = st.sidebar.multiselect("Select Product", df["Product"].unique(), default=list(df["Product"].unique()))

filtered = df[df["City"].isin(cities) & df["Product"].isin(products)]

if not filtered.empty:
    c1, c2, c3 = st.columns(3)
    c1.metric("Total Sales", f"₹{filtered['Sales'].sum():,}")
    c2.metric("Total Customers", int(filtered["Customers"].sum()))
    c3.metric("Average Sales", f"₹{filtered['Sales'].mean():,.0f}")

    st.subheader("City-wise Sales")
    city_data = filtered.groupby("City", as_index=False)["Sales"].sum()
    fig1 = px.bar(city_data, x="City", y="Sales", color="City")
    st.plotly_chart(fig1, width="stretch")

    st.subheader("Product-wise Sales")
    product_data = filtered.groupby("Product", as_index=False)["Sales"].sum()
    fig2 = px.pie(product_data, names="Product", values="Sales")
    st.plotly_chart(fig2, width="stretch")

    st.subheader("Sales Details")
    st.dataframe(filtered, width="stretch")

    st.subheader("Business Insights")
    st.success(f"Top City: {city_data.loc[city_data['Sales'].idxmax(), 'City']}")
    st.info(f"Top Product: {product_data.loc[product_data['Sales'].idxmax(), 'Product']}")
else:
    st.warning("No data available. Select a city and product.")
