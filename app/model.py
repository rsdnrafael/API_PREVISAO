import joblib
import json
from pathlib import Path
from .config import MODEL_PATH

model = None
MODEL_VERSION = "unknown"

try:
    model = joblib.load(MODEL_PATH)
    meta_path = Path(MODEL_PATH).parent / "metadata.json"

    if meta_path.exists():
        with open(meta_path) as f:
            meta = json.load(f)
            MODEL_VERSION = meta.get("model_version", "unknown")
except Exception:
    model = None
    MODEL_VERSION = "dummy"

def predict(values: list) -> float:
    if model:
        return float(model.predict([values])[0])
    return sum(values) / len(values)
