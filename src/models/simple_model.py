# src/models/simple_model.py
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split

def train_simple_model(csv_path):
    df = pd.read_csv(csv_path)
    for col in ['Carga','Pressão','Temperatura','Velocidade','Consumo']:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    df = df.dropna()
    X = df[['Carga','Pressão','Temperatura','Velocidade']]
    # We don't have a real biofouling index; for demo we'll use Consumo as proxy
    y = df['Consumo']
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = RandomForestRegressor(n_estimators=50, random_state=42)
    model.fit(X_train, y_train)
    print('Score train:', model.score(X_train, y_train))
    print('Score test:', model.score(X_test, y_test))
    return model
