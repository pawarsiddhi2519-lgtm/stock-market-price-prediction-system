import os
import pickle
import pandas as pd
import numpy as np


# Load trained machine learning model
def load_model(model_path):
    """
    Load saved ML model from file
    """

    if os.path.exists(model_path):
        with open(model_path, "rb") as file:
            model = pickle.load(file)
        return model

    return None



# Convert dataframe into required format
def prepare_data(data):
    """
    Prepare stock data before prediction
    """

    df = data.copy()

    # Remove unnecessary columns
    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"])

    # Sort data by date
    df = df.sort_values(by="Date")

    return df



# Calculate percentage change
def calculate_change(current_price, predicted_price):
    """
    Calculate stock price percentage change
    """

    if current_price == 0:
        return 0

    change = ((predicted_price - current_price) / current_price) * 100

    return round(change, 2)



# Generate prediction message
def prediction_message(change):
    """
    Return market prediction result
    """

    if change > 0:
        return "Stock price may increase 📈"

    elif change < 0:
        return "Stock price may decrease 📉"

    else:
        return "Stock price may remain stable"



# Convert numpy values into normal Python values
def clean_prediction(value):
    """
    Convert numpy data type to JSON compatible value
    """

    if isinstance(value, (np.integer, np.floating)):
        return float(value)

    return value



# Validate stock symbol
def validate_symbol(symbol):
    """
    Check stock symbol input
    """

    if symbol is None:
        return False

    symbol = symbol.strip()

    if symbol == "":
        return False

    return True