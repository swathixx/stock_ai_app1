import yfinance as yf
import pandas as pd
from statsmodels.tsa.arima.model import ARIMA
from datetime import timedelta


def train_arima(ticker="AAPL"):

    # Download stock data
    data = yf.download(ticker, period="1y")

    data = data.ffill()

    close_prices = data['Close']

    # Build ARIMA model
    model = ARIMA(close_prices, order=(5, 1, 0))
    model_fit = model.fit()

    # Forecast next 7 days
    forecast_steps = 7
    forecast = model_fit.forecast(steps=forecast_steps)

    # Create proper future dates
    last_date = close_prices.index[-1]
    future_dates = [
        last_date + timedelta(days=i)
        for i in range(1, forecast_steps + 1)
    ]

    forecast = pd.Series(forecast.values, index=future_dates)

    return data, forecast
