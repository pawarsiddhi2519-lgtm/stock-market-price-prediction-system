import os
import pandas as pd
import pickle

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

from preprocess import preprocess_data


# Paths
DATA_PATH = "data/stock_data.csv"
MODEL_PATH = "ml/stock_prediction_model.pkl"


def train_model():

    print("Loading stock data...")

    # Load dataset
    df = pd.read_csv(DATA_PATH)

    print("Preprocessing data...")

    # Prepare features and target
    X, y = preprocess_data(df)


    # Split dataset
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )


    print("Training model...")

    # Create Linear Regression model
    model = LinearRegression()


    # Train model
    model.fit(X_train, y_train)


    # Model prediction
    predictions = model.predict(X_test)


    # Model evaluation
    mse = mean_squared_error(y_test, predictions)
    accuracy = r2_score(y_test, predictions)


    print("--------------------------------")
    print("Model Training Completed")
    print("--------------------------------")

    print("Mean Squared Error :", mse)
    print("Model Accuracy    :", accuracy)


    # Save trained model

    os.makedirs("ml", exist_ok=True)

    with open(MODEL_PATH, "wb") as file:
        pickle.dump(model, file)


    print("--------------------------------")
    print("Model saved successfully")
    print("Location:", MODEL_PATH)
    print("--------------------------------")


if __name__ == "__main__":
    train_model()