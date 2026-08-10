import os

# ==========================================
# Base Directory
# ==========================================
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# ==========================================
# Flask Configuration
# ==========================================
class Config:
    # Secret Key for Flask
    SECRET_KEY = "stock_market_prediction_secret_key"

    # Debug Mode
    DEBUG = True

    # Project Paths
    DATASET_PATH = os.path.join(BASE_DIR, "dataset", "stock_data.csv")
    MODEL_PATH = os.path.join(BASE_DIR, "ml", "model.pkl")

    # Static Folder
    STATIC_FOLDER = os.path.join(BASE_DIR, "static")

    # Template Folder
    TEMPLATE_FOLDER = os.path.join(BASE_DIR, "templates")

    # Upload Folder (optional, for future use)
    UPLOAD_FOLDER = os.path.join(BASE_DIR, "static", "uploads")

    # Allowed File Extensions
    ALLOWED_EXTENSIONS = {"csv"}