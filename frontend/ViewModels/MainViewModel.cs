using System.Collections.ObjectModel;
using System.ComponentModel;
using System.Runtime.CompilerServices;
using System.Windows.Input;
using System.Threading.Tasks;
using LiveChartsCore;
using LiveChartsCore.SkiaSharpView;
using LiveChartsCore.SkiaSharpView.Painting;
using SkiaSharp;
using NeuroCast.Services;
using NeuroCast.Models;

namespace NeuroCast.ViewModels
{
    public class MainViewModel : INotifyPropertyChanged
    {
        private string _symbol = "BTC-USD";
        private string _currentPrice = "$0.00";
        private string _predictedPrice = "$0.00";
        private string _percentage = "0.00%";
        private string _status = "Ready";
        private readonly ApiService _apiService;
        
        public ObservableCollection<ISeries> Series { get; set; } = new ObservableCollection<ISeries>();
        public Axis[] XAxes { get; set; } = 
        { 
            new Axis 
            { 
                Name = "Time",
                LabelsPaint = new SolidColorPaint(SKColors.Gray),
                TextSize = 12,
                SeparatorsPaint = new SolidColorPaint(SKColors.DarkSlateGray) { StrokeThickness = 1 } 
            } 
        };
        public Axis[] YAxes { get; set; } = 
        { 
            new Axis 
            { 
                Name = "Price",
                LabelsPaint = new SolidColorPaint(SKColors.Gray),
                TextSize = 12,
                SeparatorsPaint = new SolidColorPaint(SKColors.DarkSlateGray) { StrokeThickness = 1 } 
            } 
        };

        public ICommand AnalyzeCommand { get; }
        public ICommand DashboardCommand { get; }
        public ICommand MarketDataCommand { get; }
        public ICommand SettingsCommand { get; }

        private object _currentView;
        public object CurrentView
        {
            get => _currentView;
            set { _currentView = value; OnPropertyChanged(); }
        }

        public ObservableCollection<MarketDataModel> MarketDataList { get; set; } = new ObservableCollection<MarketDataModel>();
        public ObservableCollection<string> AvailableSymbols { get; set; } = new ObservableCollection<string>();

        public MainViewModel()
        {
            _apiService = new ApiService();
            AnalyzeCommand = new RelayCommand(async _ => await AnalyzeAsync(), _ => !string.IsNullOrEmpty(Symbol));

            // Populate Available Symbols
            var symbols = new[]
            {
                "BTC-USD", "ETH-USD", "SOL-USD", "DOGE-USD", // Crypto
                "AAPL", "MSFT", "TSLA", "NVDA", "GOOGL", "AMZN", // Stocks
                "EURUSD=X", "GBPUSD=X", "USDJPY=X", // Forex
                "GC=F", "CL=F", "^GSPC", "^IXIC" // Commodities & Indices
            };
            
            foreach (var sym in symbols)
            {
                AvailableSymbols.Add(sym);
            }

            // Navigation Commands
            DashboardCommand = new RelayCommand(_ => CurrentView = new Views.DashboardView { DataContext = this });
            MarketDataCommand = new RelayCommand(_ => CurrentView = new Views.MarketDataView { DataContext = this });
            SettingsCommand = new RelayCommand(_ => CurrentView = new Views.SettingsView());

            // Default View
            CurrentView = new Views.DashboardView { DataContext = this };
            
            // Init Chart
            Series.Add(new LineSeries<double>
            {
                Values = new double[] { 42000, 42500, 42100, 42800, 43000, 42900, 43500 },
                Fill = new SolidColorPaint(SKColors.BlueViolet.WithAlpha(50)), // Semi-transparent fill
                GeometrySize = 5,
                Stroke = new SolidColorPaint(SKColors.BlueViolet) { StrokeThickness = 3 },
                Name = "Price History"
            });

            // Init Dummy Market Data
            var today = DateTime.Today;
            for (int i = 0; i < 20; i++)
            {
                MarketDataList.Add(new MarketDataModel
                {
                    Date = today.AddDays(-i),
                    Open = 42000 + (i * 100),
                    High = 43000 + (i * 150),
                    Low = 41500 + (i * 50),
                    Close = 42500 + (i * 120),
                    Volume = 1000000 + (i * 5000)
                });
            }
        }

        private async Task AnalyzeAsync()
        {
            Status = "Analyzing...";
            var result = await _apiService.GetPredictionAsync(Symbol);
            
            if (result != null)
            {
                Status = "Analysis Complete";
                CurrentPrice = $"${result.CurrentPrice:N2}";
                PredictedPrice = $"${result.PredictedPrice:N2}";
                Percentage = $"{result.Percentage:N2}%";
                Confidence = $"{result.Confidence:N1}%";

                // Update Trend Visuals
                if (result.Percentage >= 0)
                {
                    TrendColorHex = "#10B981"; // Green
                    TrendIcon = "▲";
                }
                else
                {
                    TrendColorHex = "#EF4444"; // Red
                    TrendIcon = "▼";
                }

                // Update Chart
                Series.Clear();
                Series.Clear();
                Series.Add(new LineSeries<double>
                {
                    Values = new double[] { result.CurrentPrice * 0.95, result.CurrentPrice * 0.98, result.CurrentPrice, result.PredictedPrice },
                    Fill = null,
                    GeometrySize = 5,
                    Stroke = new SolidColorPaint(SKColors.BlueViolet) { StrokeThickness = 3 },
                    Name = $"{result.Symbol} Forecast"
                });
            }
            else
            {
                Status = "Error connecting to AI";
            }
        }

        public string Symbol
        {
            get => _symbol;
            set { _symbol = value; OnPropertyChanged(); }
        }

        public string CurrentPrice
        {
            get => _currentPrice;
            set { _currentPrice = value; OnPropertyChanged(); }
        }

        public string PredictedPrice
        {
            get => _predictedPrice;
            set { _predictedPrice = value; OnPropertyChanged(); }
        }

        public string Status
        {
            get => _status;
            set { _status = value; OnPropertyChanged(); }
        }
        
        public string Percentage
        {
            get => _percentage;
            set { _percentage = value; OnPropertyChanged(); }
        }

        private string _confidence = "0.0%";
        public string Confidence
        {
            get => _confidence;
            set { _confidence = value; OnPropertyChanged(); }
        }

        private SolidColorPaint _trendColor = new SolidColorPaint(SKColors.Green);
        public SolidColorPaint TrendColor
        {
            get => _trendColor;
            set { _trendColor = value; OnPropertyChanged(); }
        }

        private string _trendIcon = "▲";
        public string TrendIcon
        {
            get => _trendIcon;
            set { _trendIcon = value; OnPropertyChanged(); }
        }

        // Helper for XAML binding (Color string)
        private string _trendColorHex = "#10B981"; // Default Green
        public string TrendColorHex
        {
             get => _trendColorHex;
             set { _trendColorHex = value; OnPropertyChanged(); }
        }

        public event PropertyChangedEventHandler? PropertyChanged;
        protected void OnPropertyChanged([CallerMemberName] string? name = null)
        {
            PropertyChanged?.Invoke(this, new PropertyChangedEventArgs(name));
        }
    }
}
