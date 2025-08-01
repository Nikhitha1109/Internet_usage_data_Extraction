import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from recommendation import generate_recommendations  # make sure recommendation.py is in same folder

st.set_page_config(page_title="Internet Usage Insights", layout="wide")
st.title("Internet Usage Dashboard")

uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df['hour'] = df['timestamp'].dt.hour

    st.subheader("Sample Data")
    st.dataframe(df.head())

   
    st.subheader("Heatmap of Anomalous Applications by Hour")

    app_hourly_usage = df.groupby(['application', 'hour'])['data_mb'].sum().reset_index()
    pivot_df = app_hourly_usage.pivot(index='application', columns='hour', values='data_mb').fillna(0)

    # Anomaly threshold = mean + 2 * std for each row
    anomaly_thresholds = pivot_df.mean(axis=1) + 2 * pivot_df.std(axis=1)
    anomalies = pivot_df[pivot_df.gt(anomaly_thresholds, axis=0).any(axis=1)]

    if not anomalies.empty:
        fig, ax = plt.subplots(figsize=(12, 6))
        sns.heatmap(anomalies, annot=True, fmt=".1f", cmap="YlOrRd", linewidths=0.5, ax=ax)
        st.pyplot(fig)
    else:
        st.info("No anomalies detected in application usage.")

    st.subheader(" Smart Recommendations")
    for rec in generate_recommendations(df):
        st.markdown(f"- {rec}")
else:
    st.warning("Please upload a CSV file to proceed.")
