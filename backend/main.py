from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import torch
import os
import numpy as np
from model import LSTMPredictor
from data import DataEngine
from train import train_model, MODEL_PATH

app = FastAPI()

class PredictionRequest(BaseModel):
    symbol: str

class PredictionResponse(BaseModel):
    symbol: str
    current_price: float
    predicted_price: float
    direction: str # UP or DOWN
    percentage: float
    confidence: float

# Global değişkenler
model = None
engine = DataEngine()

def load_model():
    global model
    if os.path.exists(MODEL_PATH):
        model = LSTMPredictor()
        try:
            model.load_state_dict(torch.load(MODEL_PATH))
            model.eval()
            print("Model loaded.")
        except:
            print("Model load failed.")
            model = None
    else:
        print("No model found.")

@app.on_event("startup")
async def startup_event():
    load_model()

@app.post("/predict", response_model=PredictionResponse)
async def predict(request: PredictionRequest):
    global model
    
    symbol = request.symbol
    print(f"Prediction requested for {symbol}")

    # Veriyi çek
    df = engine.download_data(symbol)
    if df is None:
        raise HTTPException(status_code=404, detail="Symbol not found or data error")
    
    # Eğer model yoksa veya başka sembolse (basitlik için) hızlı eğit
    # Not: Gerçekte her sembol için ayrı model gerekir.
    # Burada demo amaçlı anlık eğitim veya genel model kullanımı yapıyoruz.
    if model is None:
        print("Training new model...")
        model, _ = train_model(symbol, epochs=10) # Hızlı eğitim
    
    # 3. Tahmin Yap
    X_pred = engine.get_last_sequence(df)
    if X_pred is None:
         raise HTTPException(status_code=400, detail="Not enough data")

    X_tensor = torch.from_numpy(X_pred).float()
    
    with torch.no_grad():
        model.eval()
        prediction_scaled = model(X_tensor)
        
    predicted_price = engine.inverse_transform(prediction_scaled.item())
    current_price = df['Close'].iloc[-1]
    
    direction = "UP" if predicted_price > current_price else "DOWN"
    percentage = ((predicted_price - current_price) / current_price) * 100
    
    # Güven Skoru Hesaplama (Demo)
    # Volatiliteyi baz alarak basit bir skor üretelim.
    # Gerçek hayatta modelin "loss" değeri veya varyansı kullanılır.
    volatility = df['Close'].pct_change().std()
    
    if np.isnan(volatility):
        volatility = 0.02

    # Volatilite arttıkça güven düşer. Baz puan 95.
    confidence = max(60.0, min(99.9, 95.0 - (volatility * 100 * 5)))
    
    return {
        "symbol": symbol,
        "current_price": round(current_price, 2),
        "predicted_price": round(predicted_price, 2),
        "direction": direction,
        "percentage": round(percentage, 2),
        "confidence": round(confidence, 1)
    }

@app.get("/")
def read_root():
    return {"status": "NeuroCast AI is running"}
