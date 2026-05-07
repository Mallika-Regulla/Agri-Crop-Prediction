import streamlit as st
import pandas as pd
import psycopg2

def fetch_predictions():
    conn = psycopg2.connect(
        dbname='agri_yield', user='postgres', password='admin', host='localhost', port='5432')
    df = pd.read_sql("SELECT * FROM yield_predictions", conn)
    conn.close()
    return df

st.title("🌾 Crop Yield Prediction Dashboard")
data = fetch_predictions()
st.dataframe(data)