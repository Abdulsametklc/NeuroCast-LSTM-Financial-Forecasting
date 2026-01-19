using System;
using System.Net.Http;
using System.Text;
using System.Threading.Tasks;
using Newtonsoft.Json;

namespace NeuroCast.Services
{
    public class PredictionResponse
    {
        [JsonProperty("symbol")]
        public string Symbol { get; set; } = "";

        [JsonProperty("current_price")]
        public double CurrentPrice { get; set; }

        [JsonProperty("predicted_price")]
        public double PredictedPrice { get; set; }

        [JsonProperty("direction")]
        public string Direction { get; set; } = ""; // UP or DOWN

        [JsonProperty("percentage")]
        public double Percentage { get; set; }

        [JsonProperty("confidence")]
        public double Confidence { get; set; }
    }

    public class ApiService
    {
        private readonly HttpClient _client;
        private const string BASE_URL = "http://127.0.0.1:8001"; // Port 8001

        public ApiService()
        {
            _client = new HttpClient();
            _client.Timeout = TimeSpan.FromSeconds(60); // Eğitim süresi için uzun timeout
        }

        public async Task<PredictionResponse?> GetPredictionAsync(string symbol)
        {
            try
            {
                var payload = new { symbol = symbol };
                var json = JsonConvert.SerializeObject(payload);
                var content = new StringContent(json, Encoding.UTF8, "application/json");

                var response = await _client.PostAsync($"{BASE_URL}/predict", content);
                
                if (response.IsSuccessStatusCode)
                {
                    var responseString = await response.Content.ReadAsStringAsync();
                    return JsonConvert.DeserializeObject<PredictionResponse>(responseString);
                }
                else
                {
                    // Log error
                    return null;
                }
            }
            catch (Exception)
            {
                return null;
            }
        }
    }
}
