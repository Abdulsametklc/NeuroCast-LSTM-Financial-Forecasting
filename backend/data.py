import yfinance as yf
import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler
from typing import Tuple, Optional

class DataEngine:
    def __init__(self, sequence_length: int = 60):
        self.sequence_length = sequence_length
        self.scaler = MinMaxScaler(feature_range=(0, 1))

    def download_data(self, symbol: str, period: str = "2y", interval: str = "1d") -> Optional[pd.DataFrame]:
        """Yahoo Finance üzerinden veri indirir. Başarısız olursa dummy veri döner."""
        try:
            print(f"Downloading data for {symbol}...")
            ticker = yf.Ticker(symbol)
            df = ticker.history(period=period, interval=interval)
            
            if df.empty:
                print(f"No data found for {symbol}. Using dummy data.")
                return self.generate_dummy_data(symbol)
                
            # 'Close' sütununu kontrol et
            if 'Close' not in df.columns:
                print("Missing 'Close' column. Using dummy data.")
                return self.generate_dummy_data(symbol)
                
            return df[['Close']]
        except Exception as e:
            print(f"Error downloading data: {e}. Using dummy data.")
            return self.generate_dummy_data(symbol)

    def generate_dummy_data(self, symbol: str = "BTC-USD") -> pd.DataFrame:
        print(f"Generating dummy data for {symbol}...")
        
        # Sembole göre başlangıç fiyatı belirle
        start_price = 100.0
        if "BTC" in symbol: start_price = 50000.0
        elif "ETH" in symbol: start_price = 3000.0
        elif "SOL" in symbol: start_price = 100.0
        elif "AAPL" in symbol: start_price = 180.0
        elif "TSLA" in symbol: start_price = 200.0
        elif "AMZN" in symbol: start_price = 150.0
        elif "GOOGL" in symbol: start_price = 140.0
        elif "MSFT" in symbol: start_price = 400.0
        elif "NVDA" in symbol: start_price = 500.0
        elif "EURUSD" in symbol: start_price = 1.1
        elif "GBPUSD" in symbol: start_price = 1.27
        elif "USDJPY" in symbol: start_price = 145.0
        elif "GC=F" in symbol: start_price = 2000.0
        
        # Son 730 gün (2 yıl) için rastgele veri
        dates = pd.date_range(end=pd.Timestamp.now(), periods=730)
        prices = [start_price]
        
        # Random walk
        # Seed'i sembolün karakter kodlarının toplamı yaparak her sembol için unique olmasını sağlıyoruz
        unique_seed = sum(ord(c) for c in symbol) 
        np.random.seed(unique_seed) 
        
        # Volatiliteyi varlık türüne göre ayarla (Demo Gerçekçiliği)
        base_volatility = 0.02 # Varsayılan
        
        if any(x in symbol for x in ["BTC", "ETH", "SOL"]): 
            base_volatility = 0.04 # Kripto: Çok Oynak
        elif any(x in symbol for x in ["NVDA", "TSLA"]): 
            base_volatility = 0.03 # Teknoloji: Oynak
        elif any(x in symbol for x in ["AAPL", "MSFT", "GOOGL", "AMZN"]): 
            base_volatility = 0.015 # Big Tech: Stabil
        elif any(x in symbol for x in ["EUR", "GBP", "JPY"]): 
            base_volatility = 0.005 # Forex: Çok Stabil
            
        for _ in range(729):
            # Her gün için ufak rastgelelik ekle
            daily_vol = base_volatility * np.random.uniform(0.8, 1.2)
            change = np.random.uniform(-daily_vol, daily_vol)
            prices.append(prices[-1] * (1 + change))
            
        return pd.DataFrame(data={'Close': prices}, index=dates)

    def prepare_data(self, df: pd.DataFrame) -> Tuple[np.ndarray, np.ndarray, float]:
        """
        Veriyi LSTM için hazırlar (X, y split).
        Geriye (X, y, son_kapanis_fiyati) döner.
        """
        data = df.values
        scaled_data = self.scaler.fit_transform(data)

        X, y = [], []
        
        # Sequence oluşturma (geçmiş 60 gün -> gelecek 1 gün)
        for i in range(self.sequence_length, len(scaled_data)):
            X.append(scaled_data[i-self.sequence_length:i, 0])
            y.append(scaled_data[i, 0])

        X, y = np.array(X), np.array(y)
        
        # LSTM input shape: (samples, time_steps, features)
        X = np.reshape(X, (X.shape[0], X.shape[1], 1))
        
        last_price = float(data[-1].item())
        return X, y, last_price

    def get_last_sequence(self, df: pd.DataFrame) -> Optional[np.ndarray]:
        """Tahmin için son 60 günlük veriyi döner."""
        if len(df) < self.sequence_length:
            return None
            
        data = df.values
        # Scaler zaten eğitilmiş olmalı (fit_transform daha önce çağrılmış olmalı)
        # Ama burada sadece transform kullanıyoruz ki tutarlı olsun
        # Not: Gerçek senaryoda scaler'ı kaydetmek daha iyidir ama basitlik için anlık fit ediyoruz
        self.scaler.fit(data) 
        
        last_60_days = data[-self.sequence_length:]
        last_60_days_scaled = self.scaler.transform(last_60_days)
        
        X_pred = np.array([last_60_days_scaled])
        X_pred = np.reshape(X_pred, (X_pred.shape[0], X_pred.shape[1], 1))
        
        return X_pred

    def inverse_transform(self, scaled_value: float) -> float:
        """Normalize edilmiş değeri gerçek fiyata çevirir."""
        dummy = np.array([[scaled_value]])
        real_value = self.scaler.inverse_transform(dummy)
        return float(real_value[0][0])
