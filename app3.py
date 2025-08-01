import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(page_title="Application Usage by Date", layout="wide")
st.title("Application Usage Heatmap by Date")

uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df['date'] = df['timestamp'].dt.date  # extract date only

    st.subheader("Uploaded Data Preview")
    st.dataframe(df.head())

    # Group data by application and date
    usage = df.groupby(['application', 'date'])['data_mb'].sum().reset_index()

    # Create pivot table
    pivot_df = usage.pivot(index='application', columns='date', values='data_mb').fillna(0)

    st.subheader("Heatmap of Application Usage by Date")
    fig, ax = plt.subplots(figsize=(15, 6))
    sns.heatmap(pivot_df, annot=True, fmt=".1f", cmap="Blues", linewidths=0.5, ax=ax)
    st.pyplot(fig)

else:
    st.warning("Please upload a CSV file to view the heatmap.")
