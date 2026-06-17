import streamlit as st
import pandas as pd

st.title("Superstore Sales Dashboard")

df = pd.read_csv('train.csv')
df['Order Date'] = pd.to_datetime(df['Order Date'], format='%d/%m/%Y')


col1, col2 = st.columns(2)
with col1:
    regions = ['All'] + list(df['Region'].unique())
    selected_region = st.selectbox('Select Region', regions)
with col2:
    categories = ['All'] + list(df['Category'].unique())
    selected_category = st.selectbox('Select Category', categories)

if selected_region != 'All':
    df = df[df['Region'] == selected_region]
if selected_category != 'All':
    df = df[df['Category'] == selected_category]


st.subheader("Key Metrics")
k1, k2 = st.columns(2)
k1.metric("Total Sales", f"${df['Sales'].sum():,.0f}")
k2.metric("Total Orders", f"{len(df):,}")

st.subheader("Sales by Category")
st.bar_chart(df.groupby('Category')['Sales'].sum().sort_values(ascending=False))

st.subheader("Sales by Region")
st.bar_chart(df.groupby('Region')['Sales'].sum().sort_values(ascending=False))

st.subheader("Monthly Sales Trend")
df['Order Month'] = df['Order Date'].dt.to_period('M').astype(str)
st.line_chart(df.groupby('Order Month')['Sales'].sum())