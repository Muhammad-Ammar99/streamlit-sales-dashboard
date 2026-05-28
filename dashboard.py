import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import time
import sqlite3

st.title("Dashboard Application")
st.write("This is a simple dashboard application using Streamlit.")

@st.cache_data
def load_data(path: str):
    data = pd.read_csv(path)
    return data

st.set_page_config(page_title="Dashboard Application", layout="wide")

with st.sidebar:
    uploaded_file = st.file_uploader("Upload your file")
    if uploaded_file is None:
        st.info("Please upload a file of type: " + ", ".join(["csv"]))
        st.stop()
    with st.spinner("Loading..."):
        time.sleep(3)
    st.success("sucessfully uploaded!")

df=load_data(uploaded_file) 

with st.expander("Data Preview"):    
    st.dataframe(df)


col_1, col_2,col_3= st.columns(3)

with col_1:
    def bar_chart(data, x_col, y_col):
        fig=px.bar(data, x=x_col, y=y_col, title=f"Total  Revenue Per Catergory")
        st.plotly_chart(fig, use_container_width=True)

    bar_chart(df, 'Product Category', 'Total Revenue')

with col_2:
    def  line_chart(data, x_col, y_col):
        fig=px.line(data, x=x_col, y=y_col, title=f"Total  Revenue Over Time")
        st.plotly_chart(fig, use_container_width=True)

    line_chart(df, 'Date', 'Total Revenue')

with col_3:
    def pie_chart(data, names_col, values_col):
        fig=px.pie(data, names=names_col, values=values_col, title=f"Total  Revenue Per Region")
        st.plotly_chart(fig, use_container_width=True)

    pie_chart(df, 'Region', 'Total Revenue')   

with st.expander("Detailed Analysis"):
    def scatter_plot(data, x_col, y_col, color_col):
        fig=px.scatter(data, x=x_col, y=y_col, color=color_col, title=f"Sales vs Revenue")
        st.plotly_chart(fig, use_container_width=True)

    scatter_plot(df, 'Units Sold', 'Total Revenue', 'Product Category')

    def histogram(data, x_col):
        fig=px.histogram(data, x=x_col, title=f"Distribution of Total Revenue")
        st.plotly_chart(fig, use_container_width=True)

    histogram(df, 'Total Revenue')

    def box_plot(data, x_col, y_col):
        fig=px.box(data, x=x_col, y=y_col, title=f"Box Plot of Total Revenue by Region")
        st.plotly_chart(fig, use_container_width=True)

    box_plot(df, 'Region', 'Total Revenue') 


def line_chart2(data,x,y):
    sales_electronics = df[df['Product Category'] == 'Electronics']
    fig=px.line(sales_electronics,x="Date", y="Total Revenue", title="Revenue Over Time for Electronics",markers=True)
    st.plotly_chart(fig, use_container_width=True)
line_chart2(df,'Date','Total Revenue')


# -------------------------  Now instead of pandas using sql to filter down the data and visualize it

st.header("Data Filtering and Visualization using SQL")
# connect (creates db file if it doesn’t exist)
conn=sqlite3.connect('campaigns.db')

# load CSV into Pandas
df = pd.read_csv("sales_data.csv")


# push dataframe into SQLite (table name = campaigns)
df.to_sql("campaigns", conn, if_exists="replace", index=False)


region = st.sidebar.selectbox("Select Region", df['Region'].unique())

query = f"""
SELECT * 
FROM campaigns 
WHERE "Product Category" = 'Home Appliances'   
AND Region = '{region}'
"""

filtered_df = pd.read_sql_query(query, conn)


def line_chart2(data,x,y):
    fig=px.line(filtered_df,x="Date", y="Total Revenue", title="Revenue Over Time for Home Appliances",markers=True)
    st.plotly_chart(fig, use_container_width=True)
line_chart2(df,'Date','Total Revenue')