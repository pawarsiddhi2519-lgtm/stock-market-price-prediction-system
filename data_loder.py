"""
data_loader.py
-----------------------------
Downloads stock market data using Yahoo Finance.
"""

import yfinance as yf
import pandas as pd
import os
from config import Config


def load_stock_data(symbol, period="1y", interval="1d"):
    """
    Download stock data from Yahoo Finance.

    Parameters:
        symbol (str): Stock symbol (e.g., AAPL, TSLA, RELIANCE.NS)
        period (str): Time period (1mo, 3mo, 6mo, 1y, 2y, 5y)
        interval (str): Data interval (1d, 1wk, 1mo)

    Returns:
        pandas.DataFrame
    """

    try:
        data = yf.download(
            symbol,
            period=period,
            interval=interval,
            progress=False
        )

        if data.empty:
            raise ValueError(f"No data found for stock symbol '{symbol}'")

        # Keep only required columns
        data = data[['Open', 'High', 'Low', 'Close', 'Volume']]

        # Remove missing values
        data.dropna(inplace=True)

        return data

    except Exception as e:
        raise Exception(f"Error downloading stock data: {e}")


def save_stock_data(data):
    """
    Save downloaded stock data to dataset/stock_data.csv
    """

    try:
        os.makedirs(os.path.dirname(Config.DATASET_PATH), exist_ok=True)
        data.to_csv(Config.DATASET_PATH)
        print(f"Stock data saved to: {Config.DATASET_PATH}")

    except Exception as e:
        print("Error saving CSV:", e)


if __name__ == "__main__":

    symbol = input("Enter Stock Symbol: ").upper()

    stock_data = load_stock_data(symbol)

    print("\nFirst 5 Rows:\n")
    print(stock_data.head())

    save_stock_data(stock_data)