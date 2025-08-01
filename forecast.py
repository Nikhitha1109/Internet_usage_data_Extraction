# forecast.py

import pandas as pd
import numpy as np

def loaddata(file):
    if file is None:
        raise ValueError("No file was uploaded or path is None.")

    df = pd.read_csv(file)

    # Clean column names
    df.columns = df.columns.str.strip()

    # Ensure timestamp is valid
    if 'timestamp' in df.columns:
        df['timestamp'] = pd.to_datetime(df['timestamp'], errors='coerce')
        df = df.dropna(subset=['timestamp'])

        # Feature extraction
        df['hour'] = df['timestamp'].dt.hour
        df['day'] = df['timestamp'].dt.day_name()
        df['date'] = df['timestamp'].dt.date

    return df


def detect_anomalies(df, group_col='hour', threshold=2.0):
   
    if 'data_mb' not in df.columns or group_col not in df.columns:
        raise ValueError("Missing required columns for anomaly detection.")

    group_stats = df.groupby(group_col)['data_mb'].agg(['mean', 'std']).reset_index()
    df = df.merge(group_stats, on=group_col, how='left')

    # Calculate Z-score
    df['z_score'] = (df['data_mb'] - df['mean']) / df['std']
    df['is_anomaly'] = df['z_score'].abs() > threshold

    # Optional cleanup
    df.drop(columns=['mean', 'std'], inplace=True)

    return df


def prepare_forecast_data(df, time_col='timestamp'):
    
    df = df.copy()
    df = df.set_index(time_col)
    ts = df['data_mb'].resample('H').sum().fillna(0)  # resample hourly
    return ts
