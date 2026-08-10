import pickle
import numpy as np
import os


# Model path
MODEL_PATH = "ml/stock_prediction_model.pkl"


# Load trained model
def load_model():

    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(
            "Model file not found. Please train the model first."
        )

    with open(MODEL_PATH, "rb") as file:
        model = pickle.load(file)

    return model



# Predict future stock price
def predict_price(open_price, high_price, low_price, volume):

    model = load_model()


    # Input data format
    input_data = np.array([
        [
            open_price,
            high_price,
            low_price,
            volume
        ]
    ])


    # Prediction
    prediction = model.predict(input_data)


    return round(float(prediction[0]), 2)



# Testing purpose
if __name__ == "__main__":

    print("Stock Price Prediction")

    open_price = float(input("Enter Open Price: "))
    high_price = float(input("Enter High Price: "))
    low_price = float(input("Enter Low Price: "))
    volume = float(input("Enter Volume: "))


    result = predict_price(
        open_price,
        high_price,
        low_price,
        volume
    )


    print("----------------------------")
    print("Predicted Closing Price : ₹", result)
    print("----------------------------")