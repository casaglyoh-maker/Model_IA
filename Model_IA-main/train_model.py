import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import pickle

#Crear datos de entrenamiento simulados
data = {
    'edad': [22, 38, 26, 35, 27, 40, 18, 30, 45, 50],
    'clase': ['Third', 'First', 'Third', 'First', 'Second', 'First', 'Third', 'Second', 'First', 'Second'],
    'sexo': ['0', '1', '1', '1', '0', '0', '0', '0', '1', '1'],
    'sobrevivio': [0, 1, 1, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0]

}

df = pd.DataFrame(data)

# Separar características y objetivo
X = df[['edad', 'clase', 'sexo']]
y = df['sobrevivio']

# Dividir en entrenamiento y prueba
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Entrenamiento del modelo
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluar el modelo
accuracy = model.score(X_test, y_test)
print(f"Precisión del modelo: {accuracy * 100:.2f}%")

# Guardar el modelo entrenado
with open("titanic_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Modelo guardado como 'titanic_model.pkl'")
