import yfinance as yf
import pandas as pd
from statsmodels.tsa.arima.model import ARIMA
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import mean_squared_error
import numpy as np

def get_data(ticker):
    data = yf.download(ticker, period='5y')
    return data['Close']

def get_rolling_mean(close_price):
    return close_price.rolling(window=20).mean().dropna()

def get_differencing_order(rolling_price):
    # Simple check for stationarity, assume 1 for now
    return 1

def scaling(rolling_price):
    scaler = MinMaxScaler()
    scaled = scaler.fit_transform(rolling_price.values.reshape(-1, 1))
    return scaled, scaler

def evaluate_model(scaled_data, differencing_order):
    # Simple train-test split
    train_size = int(len(scaled_data) * 0.8)
    train, test = scaled_data[:train_size], scaled_data[train_size:]
    model = ARIMA(train, order=(5, differencing_order, 0))
    model_fit = model.fit()
    predictions = model_fit.forecast(steps=len(test))
    rmse = np.sqrt(mean_squared_error(test, predictions))
    return rmse

def get_forecast(scaled_data, differencing_order):
    model = ARIMA(scaled_data, order=(5, differencing_order, 0))
    model_fit = model.fit()
    forecast = model_fit.forecast(steps=30)
    forecast_df = pd.DataFrame(forecast, columns=['Close'])
    forecast_df.index = pd.date_range(start=pd.Timestamp.today(), periods=30, freq='D')
    return forecast_df

def inverse_scaling(scaler, data):
    return scaler.inverse_transform(data.values.reshape(-1, 1)).flatten()