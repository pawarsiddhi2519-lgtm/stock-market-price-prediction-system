# 📈 Stock Market Price Prediction System

## Project Overview

Stock Market Price Prediction System is a Machine Learning based web application that predicts future stock prices using historical stock market data.

The system uses **Python, Flask, Pandas, Scikit-Learn, and Linear Regression** to analyze stock data and generate price predictions.

---

# 🚀 Features

- User-friendly web interface
- Stock price prediction using Machine Learning
- Historical stock data analysis
- Linear Regression based prediction model
- Current price display
- Future price prediction
- Error handling
- Simple Flask architecture

---

# 🛠️ Technologies Used

## Frontend
- HTML5
- CSS3
- JavaScript

## Backend
- Python
- Flask Framework

## Machine Learning
- Scikit-Learn
- Linear Regression Algorithm

## Data Processing
- Pandas
- NumPy

## Data Storage
- CSV File

---

# 📂 Project Structure

```
Stock-Market-Price-Prediction-System/

│
├── app.py                    # Main Flask application
├── requirements.txt          # Required Python libraries
├── README.md                 # Project documentation
│
├── data/
│   └── stock_data.csv        # Historical stock data
│
├── ml/
│   └── model.py              # Machine Learning model
│
├── helper.py                 # Prediction helper functions
├── data_loader.py            # CSV data loading
├── preprocess.py             # Data preprocessing
│
├── templates/
│   ├── index.html            # Home page
│   ├── predict.html          # Prediction page
│   ├── result.html           # Prediction result
│   └── error.html            # Error page
│
└── static/
    ├── css/
    │   └── style.css
    │
    └── js/
        └── script.js
```

---

# ⚙️ Installation Steps

## 1. Clone the Repository

```bash
git clone <repository-url>
```

## 2. Open Project Folder

```bash
cd Stock-Market-Price-Prediction-System
```

## 3. Create Virtual Environment

```bash
python -m venv venv
```

Activate environment:

### Windows

```bash
venv\Scripts\activate
```

---

# 📦 Install Required Libraries

Run:

```bash
pip install -r requirements.txt
```

---

# ▶️ Run Application

Start Flask server:

```bash
python app.py
```

Application will run on:

```
http://127.0.0.1:5000
```

---

# 🧠 Machine Learning Model

## Algorithm Used:

**Linear Regression**

### Input Features:

- Date
- Open Price
- High Price
- Low Price
- Volume

### Output:

- Predicted Closing Price

---

# 📊 Working Flow

```
User
 |
 |
Enter Stock Details
 |
 |
Flask Application
 |
 |
Load Historical Data
 |
 |
Data Preprocessing
 |
 |
Machine Learning Model
 |
 |
Generate Prediction
 |
 |
Display Result
```

---

# 📋 Requirements

Python version:

```
Python 3.10+
```

Required packages:

```
Flask
Pandas
NumPy
Scikit-Learn
Matplotlib
Joblib
YFinance
Gunicorn
```

---

# 🔮 Future Enhancements

- Real-time stock market API integration
- Deep Learning models (LSTM)
- User authentication system
- Interactive stock charts
- Portfolio management
- Mobile application
- Cloud deployment

---

# 👩‍💻 Developer

**Siddhi Pawar**

Project:

**Stock Market Price Prediction System**

---

# 📅 Date

2026