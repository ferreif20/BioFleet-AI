# src/api/app.py
from fastapi import FastAPI
import pandas as pd

app = FastAPI()

@app.get('/')
def home():
    return {'message': 'BioFleet AI API running'}

@app.get('/summary')
def summary():
    df = pd.read_csv('../../data/raw/planilha_navios.csv')
    return {'rows': len(df), 'columns': list(df.columns)}
