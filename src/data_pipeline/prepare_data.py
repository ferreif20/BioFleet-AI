# src/data_pipeline/prepare_data.py
import pandas as pd
from pathlib import Path

def prepare(input_csv, output_csv):
    df = pd.read_csv(input_csv)
    for col in ['Carga','Pressão','Temperatura','Velocidade','Consumo']:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    df = df.dropna()
    Path(output_csv).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_csv, index=False)
    print('Saved processed data to', output_csv)
