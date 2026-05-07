import pandas as pd

def fetch_data():
    data = {
        'crop': ['Rice', 'Wheat'],
        'region': ['East', 'North'],
        'rainfall': [780, 600],
        'temperature': [25, 18],
        'soil_type': ['Loamy', 'Clay']
    }
    df = pd.DataFrame(data)
    df.to_csv('/opt/airflow/data/processed.csv', index=False)
