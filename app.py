from flask import Flask, render_template, request
from datetime import datetime, timedelta
import os

import pandas as pd
from sklearn.linear_model import LinearRegression


app = Flask(__name__)


# ============================================================
# LOAD STOCK DATA
# ============================================================

def load_stock_data():

    data_path = os.path.join(
        os.path.dirname(__file__),
        "dataset",
        "stock_data.csv"
    )

    if not os.path.exists(data_path):
        raise FileNotFoundError(
            f"stock_data.csv was not found at: {data_path}"
        )

    data = pd.read_csv(data_path)

    if data.empty:
        raise ValueError("Stock data is empty.")

    required_columns = [
        "Date",
        "Symbol",
        "Open",
        "High",
        "Low",
        "Close",
        "Volume"
    ]

    missing_columns = [
        column
        for column in required_columns
        if column not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            "Missing columns: "
            + ", ".join(missing_columns)
        )

    return data


# ============================================================
# STOCK PRICE PREDICTION
# ============================================================

def predict_stock_price(data):

    data = data.copy()

    data["Date"] = pd.to_datetime(
        data["Date"],
        errors="coerce"
    )

    data["Close"] = pd.to_numeric(
        data["Close"],
        errors="coerce"
    )

    data = data.dropna(
        subset=["Date", "Close"]
    )

    if len(data) < 2:
        raise ValueError(
            "At least 2 valid stock records are required."
        )

    data = data.sort_values("Date")

    # Sequential day number
    data["Day"] = range(len(data))

    X = data[["Day"]]
    y = data["Close"]

    # Linear Regression
    model = LinearRegression()

    model.fit(X, y)

    # Predict 7 days after last available record
    future_day = [[len(data) + 6]]

    predicted_price = model.predict(
        future_day
    )[0]

    return float(predicted_price)


# ============================================================
# HOME PAGE
# ============================================================

@app.route("/")
def home():

    return render_template(
        "index.html"
    )


# ============================================================
# STOCK SYMBOL PREDICTION
# ============================================================

@app.route(
    "/predict",
    methods=["GET", "POST"]
)
def predict():

    # Open prediction page
    if request.method == "GET":

        return render_template(
            "predict.html"
        )

    try:

        # Get selected symbol
        stock_name = request.form.get(
            "stock_name",
            ""
        ).strip().upper()

        if not stock_name:

            return render_template(
                "error.html",
                message="Please select a stock symbol."
            )

        # Load dataset
        data = load_stock_data()

        # Clean Symbol column
        data["Symbol"] = (
            data["Symbol"]
            .astype(str)
            .str.strip()
            .str.upper()
        )

        # Available stocks
        available_symbols = sorted(
            data["Symbol"].unique()
        )

        # Check stock
        if stock_name not in available_symbols:

            return render_template(
                "error.html",
                message=(
                    f"Stock symbol '{stock_name}' "
                    f"was not found. Available symbols: "
                    f"{', '.join(available_symbols)}"
                )
            )

        # ----------------------------------------------------
        # FILTER SELECTED STOCK
        # ----------------------------------------------------

        stock_data = data[
            data["Symbol"] == stock_name
        ].copy()

        if stock_data.empty:

            raise ValueError(
                f"No data found for {stock_name}."
            )

        # Sort by date
        stock_data["Date"] = pd.to_datetime(
            stock_data["Date"],
            errors="coerce"
        )

        stock_data = stock_data.sort_values(
            "Date"
        )

        # Convert close price
        stock_data["Close"] = pd.to_numeric(
            stock_data["Close"],
            errors="coerce"
        )

        stock_data = stock_data.dropna(
            subset=["Close"]
        )

        if len(stock_data) < 2:

            raise ValueError(
                f"Not enough data for {stock_name}."
            )

        # Current/latest price
        current_price = float(
            stock_data["Close"].iloc[-1]
        )

        # Prediction
        predicted_price = predict_stock_price(
            stock_data
        )

        # Prediction date
        prediction_date = (
            datetime.now()
            + timedelta(days=7)
        ).strftime(
            "%d-%m-%Y"
        )

        # ----------------------------------------------------
        # RESULT
        # ----------------------------------------------------

        return render_template(
            "result.html",

            prediction_type="Stock Symbol Prediction",

            stock_name=stock_name,

            current_price=round(
                current_price,
                2
            ),

            predicted_price=round(
                predicted_price,
                2
            ),

            prediction_date=prediction_date
        )

    except FileNotFoundError as error:

        return render_template(
            "error.html",
            message=str(error)
        )

    except Exception as error:

        return render_template(
            "error.html",
            message=f"Prediction Error: {str(error)}"
        )


# ============================================================
# MANUAL DATA PREDICTION
# ============================================================

@app.route(
    "/manual_predict",
    methods=["POST"]
)
def manual_predict():

    try:

        open_value = request.form.get(
            "open_price",
            ""
        ).strip()

        high_value = request.form.get(
            "high_price",
            ""
        ).strip()

        low_value = request.form.get(
            "low_price",
            ""
        ).strip()

        volume_value = request.form.get(
            "volume",
            ""
        ).strip()

        # Validate empty fields
        if not open_value:
            raise ValueError(
                "Please enter Open Price."
            )

        if not high_value:
            raise ValueError(
                "Please enter High Price."
            )

        if not low_value:
            raise ValueError(
                "Please enter Low Price."
            )

        if not volume_value:
            raise ValueError(
                "Please enter Trading Volume."
            )

        # Convert values
        open_price = float(open_value)
        high_price = float(high_value)
        low_price = float(low_value)
        volume = float(volume_value)

        # Validate positive values
        if open_price <= 0:
            raise ValueError(
                "Open price must be greater than 0."
            )

        if high_price <= 0:
            raise ValueError(
                "High price must be greater than 0."
            )

        if low_price <= 0:
            raise ValueError(
                "Low price must be greater than 0."
            )

        if volume <= 0:
            raise ValueError(
                "Trading volume must be greater than 0."
            )

        # Validate price range
        if high_price < low_price:
            raise ValueError(
                "High price cannot be less than Low price."
            )

        if open_price > high_price:
            raise ValueError(
                "Open price cannot be greater than High price."
            )

        if open_price < low_price:
            raise ValueError(
                "Open price cannot be lower than Low price."
            )

        # ----------------------------------------------------
        # MANUAL PREDICTION
        # ----------------------------------------------------

        average_price = (
            open_price
            + high_price
            + low_price
        ) / 3

        predicted_price = (
            (open_price * 0.30)
            + (high_price * 0.30)
            + (low_price * 0.20)
            + (average_price * 0.20)
        )

        prediction_date = (
            datetime.now()
            + timedelta(days=7)
        ).strftime(
            "%d-%m-%Y"
        )

        return render_template(
            "result.html",

            prediction_type="Manual Data Prediction",

            stock_name="Manual Input",

            current_price=round(
                open_price,
                2
            ),

            predicted_price=round(
                predicted_price,
                2
            ),

            prediction_date=prediction_date
        )

    except ValueError as error:

        return render_template(
            "error.html",
            message=f"Invalid Input: {str(error)}"
        )

    except Exception as error:

        return render_template(
            "error.html",
            message=f"Prediction Error: {str(error)}"
        )


# ============================================================
# ABOUT PAGE
# ============================================================

@app.route("/about")
def about():

    return render_template(
        "index.html"
    )


# ============================================================
# 404 ERROR HANDLER
# ============================================================

@app.errorhandler(404)
def page_not_found(error):

    return render_template(
        "error.html",
        message="Page not found."
    ), 404


# ============================================================
# 500 ERROR HANDLER
# ============================================================

@app.errorhandler(500)
def internal_server_error(error):

    return render_template(
        "error.html",
        message="Internal server error."
    ), 500


# ============================================================
# RUN APPLICATION
# ============================================================

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
