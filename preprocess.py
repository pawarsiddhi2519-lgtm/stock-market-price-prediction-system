"""
preprocess.py
------------------------------------
This file prepares stock market data
for Machine Learning.
"""

import pandas as pd
from sklearn.model_selection import train_test_split


def preprocess_data(data):
    """
    Preprocess stock market data.

    Parameters:
        data (DataFrame): Stock data downloaded from Yahoo Finance.

    Returns:
        X_train, X_test, y_train, y_test
    """

    # -------------------------------
    # Keep only required columns
    # -------------------------------
    data = data[['Open', 'High', 'Low', 'Volume', 'Close']]

    # -------------------------------
    # Remove missing values
    # -------------------------------
    data = data.dropna()

    # -------------------------------
    # Feature Columns (Input)
    # -------------------------------
    X = data[['Open', 'High', 'Low', 'Volume']]

    # -------------------------------
    # Target Column (Output)
    # -------------------------------
    y = data['Close']

    # -------------------------------
    # Split Dataset
    # -------------------------------
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42
    )

    return X_train, X_test, y_train, y_test


# ---------------------------------------
# Test the preprocessing
# ---------------------------------------
if __name__ == "__main__":

    from data_loader import load_stock_data

    symbol = input("Enter Stock Symbol: ").upper()

    data = load_stock_data(symbol)

    X_train, X_test, y_train, y_test = preprocess_data(data)

    print("\nTraining Data Shape")
    print(X_train.shape)

    print("\nTesting Data Shape")
    print(X_test.shape)

    print("\nFirst Five Rows of Training Data")
    print(X_train.head())