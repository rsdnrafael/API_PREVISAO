import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PARENT_DIR = os.path.dirname(BASE_DIR)

MODEL_PATH = os.path.join(PARENT_DIR, "models", "model.joblib")

API_VERSION = "1.0.0"