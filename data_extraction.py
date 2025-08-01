
import pandas as pd

def extract_data(file):

    if file is None:
        raise ValueError("No file provided for data extraction.")

    # Load CSV
    df = pd.read_csv(file)

    # Clean column names
    df.columns = df.columns.str.strip().str.lower()  # lowercase helps consistency

    # Check for required columns
    if 'timestamp' not in df.columns:
        raise ValueError("Missing 'timestamp' column in dataset.")

    # Convert timestamp safely
    df['timestamp'] = pd.to_datetime(df['timestamp'], errors='coerce')
    df = df.dropna(subset=['timestamp'])  # remove bad rows

    # Extract datetime features
    df['date'] = df['timestamp'].dt.date
    df['hour'] = df['timestamp'].dt.hour
    df['day'] = df['timestamp'].dt.day_name()

    return df
