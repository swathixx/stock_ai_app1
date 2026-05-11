from models.arima_model import train_arima
from models.lstm_model import train_lstm
import pandas as pd


def train_hybrid(ticker="AAPL", weight_arima=0.4, weight_lstm=0.6):

    data_arima, forecast_arima = train_arima(ticker)
    data_lstm, forecast_lstm = train_lstm(ticker)

    # Ensure same length
    min_length = min(len(forecast_arima), len(forecast_lstm))

    forecast_arima = forecast_arima[:min_length]
    forecast_lstm = forecast_lstm[:min_length]

    hybrid_values = (weight_arima * forecast_arima.values) + \
                    (weight_lstm * forecast_lstm.values)

    hybrid_forecast = pd.Series(
        hybrid_values,
        index=forecast_arima.index
    )

    return data_arima, forecast_arima, forecast_lstm, hybrid_forecast
