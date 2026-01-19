# 🧠 NeuroCast - AI Powered Financial Forecasting

[![Language: English](https://img.shields.io/badge/Language-English-blue)](#english) [![Language: Turkish](https://img.shields.io/badge/Language-Türkçe-red)](#türkçe)

<a name="english"></a>
## 🇬🇧 English

**NeuroCast** is a cutting-edge desktop application that uses Artificial Intelligence (LSTM Neural Networks) to predict financial market trends. Built with a modern **C# WPF** frontend and a **Python FastAPI** backend, it offers real-time analysis, interactive charts, and confidence metrics for cryptocurrency, stocks, and forex markets.

### 📸 Screenshots

| **Dashboard** | **Market Data** |
|:---:|:---:|
| ![Dashboard View](screenshots/dashboard.png) | ![Market Data View](screenshots/market_data.png) |
| *Real-time predictions with Confidence Score* | *Historical price data analysis* |

### ✨ Key Features

- **🚀 AI-Powered Forecasting:** Uses Long Short-Term Memory (LSTM) neural networks to predict future price trends based on historical data.
- **📊 Interactive Charts:** Powered by **LiveCharts2**, offering zoomable, dynamic candlestick charts.
- **🎯 Dynamic Symbol Selection:** Support for major financial instruments including:
  - **Crypto:** BTC, ETH, SOL
  - **Stocks:** AAPL, MSFT, TSLA, NVDA
  - **Forex:** EURUSD, GBPUSD
- **🛡️ Confidence Score & Dynamic Volatility:** Real-time reliability metric calculated based on market volatility regularities (Crypto is volatile, Forex is stable).
- **🎨 Glassmorphism UI:** Modern, dark-themed user interface with translucent elements and smooth transitions.

### 🛠️ Technologies Used

- **Frontend:** C# .NET 8, WPF, LiveCharts2, MVVM
- **Backend:** Python 3.10+, FastAPI, PyTorch (LSTM), Pandas, NumPy, yfinance

### 🚀 Getting Started

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/yourusername/NeuroCast.git
    cd NeuroCast
    ```

2.  **Setup Backend (Python)**
    ```bash
    cd backend
    python -m venv .venv
    # Windows:
    .venv\Scripts\activate
    # Mac/Linux:
    # source .venv/bin/activate
    pip install -r requirements.txt
    ```

3.  **Run Backend**
    ```bash
    uvicorn main:app --reload --port 8001
    ```

4.  **Run Frontend (C#)**
    ```bash
    cd frontend
    dotnet run
    ```

---

<a name="türkçe"></a>
## 🇹🇷 Türkçe

**NeuroCast**, finansal piyasa trendlerini tahmin etmek için Yapay Zeka (LSTM Sinir Ağları) kullanan yeni nesil bir masaüstü uygulamasıdır. Modern **C# WPF** arayüzü ve **Python FastAPI** altyapısı ile kripto para, hisse senedi ve forex piyasaları için gerçek zamanlı analiz, etkileşimli grafikler ve güven metrikleri sunar.

### 📸 Ekran Görüntüleri

| **Kontrol Paneli (Dashboard)** | **Piyasa Verileri (Market Data)** |
|:---:|:---:|
| ![Dashboard Görünümü](screenshots/dashboard.png) | ![Market Data Görünümü](screenshots/market_data.png) |
| *Güven Skoru ile gerçek zamanlı tahminler* | *Geçmiş fiyat verilerinin analizi* |

### ✨ Temel Özellikler

- **🚀 Yapay Zeka Destekli Tahmin:** Geçmiş verilere dayanarak gelecek fiyat trendlerini tahmin etmek için LSTM (Long Short-Term Memory) sinir ağlarını kullanır.
- **📊 Etkileşimli Grafikler:** **LiveCharts2** ile güçlendirilmiş, yakınlaştırılabilir dinamik mum grafikler.
- **🎯 Dinamik Sembol Seçimi:** Başlıca finansal araçlar için destek:
  - **Kripto:** BTC, ETH, SOL
  - **Hisse Senetleri:** AAPL, MSFT, TSLA, NVDA
  - **Döviz/Forex:** EURUSD, GBPUSD
- **🛡️ Güven Skoru ve Dinamik Volatilite:** Piyasa oynaklığına göre hesaplanan gerçek zamanlı güvenilirlik metriği (Kripto daha oynak, Forex daha stabil).
- **🎨 Glassmorphism Arayüz:** Yarı saydam elementler ve akıcı geçişlerle modern, koyu temalı kullanıcı arayüzü.

### 🛠️ Kullanılan Teknolojiler

- **Arayüz (Frontend):** C# .NET 8, WPF, LiveCharts2, MVVM Mimarisi
- **Sunucu (Backend):** Python 3.10+, FastAPI, PyTorch (LSTM), Pandas, NumPy, yfinance

### 🚀 Kurulum ve Başlangıç

1.  **Projeyi İndirin (Clone)**
    ```bash
    git clone https://github.com/kullaniciadiniz/NeuroCast.git
    cd NeuroCast
    ```

2.  **Backend Kurulumu (Python)**
    ```bash
    cd backend
    python -m venv .venv
    # Windows için:
    .venv\Scripts\activate
    # Mac/Linux için:
    # source .venv/bin/activate
    pip install -r requirements.txt
    ```

3.  **Backend'i Başlatın**
    ```bash
    uvicorn main:app --reload --port 8001
    ```

4.  **Frontend'i Başlatın (C#)**
    ```bash
    cd frontend
    dotnet run
    ```

---
*Developed by Abdulsamet Kılıç*
