import torch
import torch.nn as nn
import torch.optim as optim
import os
from data import DataEngine
from model import LSTMPredictor

MODEL_PATH = "lstm_model.pth"

def train_model(symbol: str, epochs: int = 50):
    # 1. Veri Hazırlama
    engine = DataEngine()
    df = engine.download_data(symbol)
    
    if df is None:
        print("Data download failed.")
        return None
        
    X, y, last_price = engine.prepare_data(df)
    
    # Tensor dönüşümü
    X_train = torch.from_numpy(X).float()
    y_train = torch.from_numpy(y).float()
    
    # 2. Model Kurulumu
    model = LSTMPredictor()
    criterion = nn.MSELoss()
    optimizer = optim.Adam(model.parameters(), lr=0.001)
    
    print(f"Training started for {symbol}...")
    
    # 3. Eğitim Döngüsü
    model.train()
    for epoch in range(epochs):
        optimizer.zero_grad()
        outputs = model(X_train)
        
        # y_train shape ayarlaması gerekebilir
        # outputs: (batch, 1), y_train: (batch,)
        loss = criterion(outputs, y_train.view(-1, 1))
        
        loss.backward()
        optimizer.step()
        
        if (epoch+1) % 10 == 0:
            print(f'Epoch [{epoch+1}/{epochs}], Loss: {loss.item():.4f}')
            
    # 4. Kaydetme
    torch.save(model.state_dict(), MODEL_PATH)
    print("Model saved successfully.")
    
    return model, engine

if __name__ == "__main__":
    train_model("BTC-USD", epochs=20)
