import torch
import torch.nn as nn

class LSTMPredictor(nn.Module):
    def __init__(self, input_dim: int = 1, hidden_dim: int = 50, num_layers: int = 2, output_dim: int = 1):
        super(LSTMPredictor, self).__init__()
        
        self.hidden_dim = hidden_dim
        self.num_layers = num_layers
        
        # LSTM Katmanı
        # batch_first=True -> (batch, seq, feature) formatını bekler
        self.lstm = nn.LSTM(input_dim, hidden_dim, num_layers, batch_first=True, dropout=0.2)
        
        # Fully Connected Layer (Sonuç katmanı)
        self.fc = nn.Linear(hidden_dim, output_dim)

    def forward(self, x):
        # Hidden state ve Cell state başlatma (sıfır ile)
        h0 = torch.zeros(self.num_layers, x.size(0), self.hidden_dim).to(x.device)
        c0 = torch.zeros(self.num_layers, x.size(0), self.hidden_dim).to(x.device)
        
        # LSTM ileri yayılım
        # out shape: (batch_size, seq_length, hidden_dim)
        out, _ = self.lstm(x, (h0, c0))
        
        # Sadece son zaman adımının çıktısını alıyoruz (Many-to-One)
        # out[:, -1, :] -> Tüm batch'ler, son zaman adımı, tüm hidden featurelar
        out = self.fc(out[:, -1, :])
        
        return out
