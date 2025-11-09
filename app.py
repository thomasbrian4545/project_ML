import os
import sqlite3
from fastapi import FastAPI
from pydantic import BaseModel
import pickle
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

app = FastAPI()

# Model untuk input data
class InputData(BaseModel):
    input: list[float]

# Melatih model Machine Learning (contoh dengan RandomForest)
def train_model():
    iris = load_iris()
    X_train, X_test, y_train, y_test = train_test_split(iris.data, iris.target, test_size=0.2)
    model = RandomForestClassifier()
    model.fit(X_train, y_train)

    # Simpan model ke file
    with open('model.pkl', 'wb') as f:
        pickle.dump(model, f)

# Mengambil model yang sudah dilatih
def load_model():
    if not os.path.exists('model.pkl'):
        train_model()
    with open('model.pkl', 'rb') as f:
        model = pickle.load(f)
    return model

# Fungsi untuk menyimpan hasil prediksi ke database SQLite
def save_to_db(input_data, prediction):
    conn = sqlite3.connect('predictions.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS predictions 
                 (input_data TEXT, prediction INTEGER)''')
    c.execute('INSERT INTO predictions (input_data, prediction) VALUES (?, ?)', 
              (str(input_data), prediction))
    conn.commit()
    conn.close()

# Endpoint untuk menerima input dan memberi hasil prediksi
@app.post("/predict")
async def predict(data: InputData):
    input_data = data.input
    
    # Muat model dan buat prediksi
    model = load_model()
    prediction = model.predict([input_data])[0]
    
    # Simpan ke database
    save_to_db(input_data, prediction)

    # Kembalikan hasil prediksi
    return {"prediction": prediction}

