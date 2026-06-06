import pandas as pd
import streamlit as st


st.set_page_config(
    page_title="Sales Dashboad",
    layout="wide"
)

st.title("📊 Sales Dashboard")

st.write("Interactive Business Dashboard")

upload_file = st.file_uploader("Upload CSV", type=["csv"])

if upload_file is not None:
    df: pd.DataFrame = pd.read_csv(upload_file)
else:
    df: pd.DataFrame = pd.read_csv("data/sales.csv")
    
df['date'] = pd.to_datetime(df['date'])


st.sidebar.header("Filters")

products = df['product'].unique()

selected_products = st.sidebar.multiselect(
    "Select Product",
    products,
    default=products
)

start_date = st.sidebar.date_input(
    "Start Date",
    df['date'].min()
)

end_date = st.sidebar.date_input(
    "End Date",
    df['date'].max()
)

filterd_df = df[
    (df['product'].isin(selected_products)) &
    (df['date'] >= pd.to_datetime(start_date)) &
    (df['date'] <= pd.to_datetime(end_date))
]

total_revenue = filterd_df['revenue'].sum()
total_sales = filterd_df['quantity'].sum()
best_product = filterd_df.groupby('product')['revenue'].sum().idxmax()

with st.container():
    st.header("📌 KPIs")
    
    col1, col2, col3 = st.columns(3)
    
    col1.metric("Total Revenue", f"${total_revenue:,.0f}")
    col2.metric("Total Sales", total_sales)
    col3.metric("Best Product", best_product)
    

st.write("")
st.write("")

    
with st.container():
    st.header("📈 Analytics")
    
    col1, col2 = st.columns(2)
    product_revenue = filterd_df.groupby('product')['revenue'].sum()
    daily_revenue = filterd_df.groupby('date')['revenue'].sum()
    
    with col1:
        st.subheader("Revenue by Product")
        st.bar_chart(product_revenue)
        
    with col2:
        st.subheader("Daily Revenue Trend")
        st.bar_chart(daily_revenue)
        
st.header("📄 Data Preview")
st.write(filterd_df)

csv = filterd_df.to_csv(index=False)
st.download_button(
    label="⬇ Downlaod Clean Data",
    data=csv,
    file_name="clean_sales.csv",
    mime="text/csv"
)
