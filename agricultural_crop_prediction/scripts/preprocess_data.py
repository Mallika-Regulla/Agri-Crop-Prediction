import pandas as pd

def preprocess_data():
    df = pd.read_csv('/opt/airflow/data/processed.csv')
    df['rainfall'] = df['rainfall'].fillna(df['rainfall'].mean())
    df['temperature'] = df['temperature'].fillna(df['temperature'].mean())
    df.to_csv('/opt/airflow/data/processed.csv', index=False)
