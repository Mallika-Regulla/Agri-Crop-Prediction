from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
from scripts.fetch_data import fetch_data
from scripts.preprocess_data import preprocess_data
from scripts.train_model import train_model
from scripts.predict import predict

with DAG('crop_yield_pipeline', start_date=datetime(2025, 4, 1), schedule_interval='@monthly', catchup=False) as dag:
    t1 = PythonOperator(task_id='fetch_data', python_callable=fetch_data)
    t2 = PythonOperator(task_id='preprocess_data', python_callable=preprocess_data)
    t3 = PythonOperator(task_id='train_model', python_callable=train_model)
    t4 = PythonOperator(task_id='predict', python_callable=predict)

    t1 >> t2 >> t3 >> t4