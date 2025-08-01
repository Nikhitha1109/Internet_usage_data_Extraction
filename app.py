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

        # ---------- Pie Chart: Device-wise usage ----------
        st.subheader("Pie Chart: Data Usage by Device")
        device_data = df.groupby('device')['data_mb'].sum()
        
        fig1, ax1 = plt.subplots()
        ax1.pie(device_data, labels=device_data.index, autopct='%1.1f%%', startangle=140)
        ax1.axis('equal')  # Equal aspect ratio makes pie chart circular
        st.pyplot(fig1)

        

    else:
        st.info("Please upload a CSV file to view analysis.")
