import pandas as pd

def generate_recommendations(df):
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df['hour'] = df['timestamp'].dt.hour

    recs = []

    if df['data_mb'].mean() > 500:
        recs.append("High average data usage. Consider limiting video streaming or app auto-updates.")

    if 'devices' in df.columns:
        top_device = df.groupby('devices')['data_mb'].sum().idxmax()
        recs.append(f"Most data used by: **{top_device}**.")

    if 'application' in df.columns:
        top_app = df.groupby('application')['data_mb'].sum().idxmax()
        recs.append(f"Most data consumed by app: **{top_app}**.")

    peak_hour = df.groupby('hour')['data_mb'].sum().idxmax()
    recs.append(f"Peak usage observed at **{peak_hour}:00 hrs**.")

    return recs
