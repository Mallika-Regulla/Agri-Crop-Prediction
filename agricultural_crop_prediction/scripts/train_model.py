import pandas as pd
import joblib
from sklearn.ensemble import RandomForestRegressor

def train_model():
    df = pd.read_csv('/opt/airflow/data/processed.csv')
    df['yield'] = [3.5, 2.8]  # Mock target
    X = df[['rainfall', 'temperature']]
    y = df['yield']
    model = RandomForestRegressor()
    model.fit(X, y)
    joblib.dump(model, '/opt/airflow/models/model.pkl')