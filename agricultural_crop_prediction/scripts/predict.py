import pandas as pd
import joblib
import psycopg2

def predict():
    df = pd.read_csv('/opt/airflow/data/processed.csv')
    model = joblib.load('/opt/airflow/models/model.pkl')
    X = df[['rainfall', 'temperature']]
    df['predicted_yield'] = model.predict(X)

    conn = psycopg2.connect(
        dbname='agri_yield', user='postgres', password='admin', host='localhost', port='5432')
    cur = conn.cursor()

    for _, row in df.iterrows():
        cur.execute("""
            INSERT INTO yield_predictions (crop, region, rainfall, temperature, soil_type, predicted_yield)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (
            row['crop'], row['region'], row['rainfall'], row['temperature'],
            row['soil_type'], row['predicted_yield']
        ))

    conn.commit()
    cur.close()
    conn.close()
