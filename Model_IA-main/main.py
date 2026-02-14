from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import pickle
import os

# Ruta absoluta del modelo
model_path = os.path.join(os.path.dirname(__file__), "titanic_model.pkl")

# Cargar modelo
with open(model_path, "rb") as f:
    model = pickle.load(f)

app = FastAPI()

class Prediccion(BaseModel):
    edad: int
    clase: str
    sexo: str

# Endpoint para verificar que la API está corriendo
@app.get("/test")
def test_api():
    return {"message": "API is working"}

# Endpoint de predicción
@app.post("/predict")
def predict_survival(data: Prediccion):
    # Convertir datos de entrada a DataFrame
    input_data = pd.DataFrame([data.model_dump()])  # evita warning de Pydantic

    # Preprocesamiento
    input_data['sexo'] = input_data['sexo'].map({'male': 0, 'female': 1})
    input_data['clase'] = input_data['clase'].map({'First': 1, 'Second': 2, 'Third': 3})
    input_data = input_data.fillna(input_data.mean())

    # Selección de features
    features = input_data[['edad', 'clase', 'sexo']]
    
    # Predicción
    prediction = model.predict(features)
    survival = "Sobrevivió" if prediction[0] == 1 else "No sobrevivió"
    
    return {"nivel de salades": survival}
