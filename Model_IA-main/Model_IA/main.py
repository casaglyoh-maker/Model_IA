from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import pickle
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "titanic_model.pkl")

with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

app = FastAPI()

class Prediccion(BaseModel):
    edad: int
    clase: str
    sexo: str

@app.post("/predict")
def predict_survival(data: Prediccion):
    input_data = pd.DataFrame([data.dict()])

    input_data["sexo"] = input_data["sexo"].map({"male": 0, "female": 1})
    input_data["clase"] = input_data["clase"].map({
        "First": 1,
        "Second": 2,
        "Third": 3
    })

    input_data = input_data.fillna(input_data.mean(numeric_only=True))
    features = input_data[["edad", "clase", "sexo"]]

    prediction = model.predict(features)[0]
    survival = "Sobrevivió" if prediction == 1 else "No sobrevivió"

    return {"resultado": survival}
