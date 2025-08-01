import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from data_extraction import extract_data

st.set_page_config(page_title="Internet Usage")
st.title("Internet Usage Dashboard")

tab1, tab2 = st.tabs(["Dashboard", "Bot Assistant"])

with tab1:
    st.subheader("Dashboard for Analysis")

    uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        df['timestamp'] = pd.to_datetime(df['timestamp'])  # ensure datetime
        st.success("File loaded successfully.")
        st.write(df.head())
        
        st.subheader("Bar Chart: Data Usage by Application")
        app_data = df.groupby('application')['data_mb'].sum().sort_values(ascending=False)

        fig2, ax2 = plt.subplots(figsize=(8, 5))
        sns.barplot(x=app_data.index, y=app_data.values, ax=ax2)
        ax2.set_xlabel("Total Data Usage (MB)")
        ax2.set_ylabel("Application")
        ax2.set_title("Data Usage by Application")
        st.pyplot(fig2)
        