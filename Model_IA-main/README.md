🚢 **Model_IA**

**Predicción de Supervivencia del Titanic**

Este proyecto implementa una API REST con FastAPI que predice si un pasajero del Titanic sobrevivió o no, usando un modelo entrenado en Python (titanic_model.pkl).

Es ideal para demostrar machine learning en producción y cómo servir un modelo con FastAPI.
---

📂 **Estructura del Proyecto**

| Archivo / Carpeta        | Descripción                              |
|--------------------------|------------------------------------------|
| `main.py`                | Código de la API FastAPI                 |
| `titanic_model.pkl`      | Modelo entrenado                         |
| `requirements.txt`       | Librerías necesarias                     |
| `README.md`              | Este archivo                             |
| `.gitignore`             | Archivos ignorados por Git               |
---

**Clonar el repositorio**:

git clone https://github.com/jhois0027/Model_IA.git
cd Model_IA
---

⚙️ **Instalación de Dependencias**

#Instalar las librerías necesarias:

pip3 install -r requirements.txt

🚀 **Levantar la API**

Dentro de la carpeta del proyecto, ejecutar:

uvicorn main:app --host 0.0.0.0 --reload
---

🌐 **Abrir en el Navegador**

Abrir en tu navegador favorito:

http://127.0.0.1:8000/docs


Aquí podrás ver la documentación automática de Swagger y probar los endpoints de la API.

📥 **Probar el Endpoint /predict**

Hacer click en POST /predict → Try it out

Pegar un JSON de ejemplo:

{
  "edad": 45,
  "clase": "Second",
  "sexo": "female"
}


**Hacer click en Execute**

Resultado esperado:

{
  "nivel de salades": "Sobrevivió"
}