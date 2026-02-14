import pytest
from fastapi.testclient import TestClient
import sys
import os

# Agregar carpeta padre al path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from main import app

client = TestClient(app)

def test_api_running():
    response = client.get("/test")
    assert response.status_code == 200
    assert response.json() == {"message": "API is working"}

def test_predict_survival_female_second_class():
    body = {"edad": 29, "clase": "second", "sexo": "female"}
    response = client.post("/predict", json=body)
    assert response.status_code == 200
    assert "nivel de salades" in response.json()

def test_predict_survival_male_third_class():
    body = {"edad": 37, "clase": "third", "sexo": "male"}
    response = client.post("/predict", json=body)
    assert response.status_code == 200
    assert "nivel de salades" in response.json()

def test_predict_survival_child_first_class():
    body = {"edad": 9, "clase": "first", "sexo": "male"}
    response = client.post("/predict", json=body)
    assert response.status_code == 200
    assert "nivel de salades" in response.json()
