import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'

import yfinance as yf
import pandas as pd
import numpy as np
from datetime import timedelta
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense


def train_lstm(ticker="AAPL"):

    # Download stock data
    data = yf.download(ticker, period="1y")
    data = data.ffill()

    close_prices = data[['Close']]

    scaler = MinMaxScaler()
    scaled_data = scaler.fit_transform(close_prices)

    X = []
    y = []

    for i in range(60, len(scaled_data)):
        X.append(scaled_data[i-60:i])
        y.append(scaled_data[i])

    X, y = np.array(X), np.array(y)

    model = Sequential()
    model.add(LSTM(50, return_sequences=True, input_shape=(X.shape[1], 1)))
    model.add(LSTM(50))
    model.add(Dense(1))

    model.compile(optimizer='adam', loss='mean_squared_error')
    model.fit(X, y, epochs=1, batch_size=32, verbose=0)

    # Forecast next 7 days
    forecast_steps = 7
    last_60_days = scaled_data[-60:]
    forecast = []

    current_input = last_60_days

    for _ in range(forecast_steps):
        current_input_reshaped = current_input.reshape(1, 60, 1)
        predicted = model.predict(current_input_reshaped, verbose=0)
        forecast.append(predicted[0][0])
        current_input = np.append(current_input[1:], predicted, axis=0)

    forecast = scaler.inverse_transform(
        np.array(forecast).reshape(-1, 1)
    )

    # Create proper future dates
    last_date = close_prices.index[-1]
    future_dates = [
        last_date + timedelta(days=i)
        for i in range(1, forecast_steps + 1)
    ]

    forecast_series = pd.Series(
        forecast.flatten(),
        index=future_dates
    )

    return data, forecast_series
