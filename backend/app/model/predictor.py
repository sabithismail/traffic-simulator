"""
Loads the model trained by train.py and turns its raw speed prediction
into the congestion_level label the frontend uses to color the roads.
"""
import os
import joblib

MODEL_PATH = os.path.join(os.path.dirname(__file__), "congestion_model.joblib")
_model = None


def _load_model():
    global _model
    if _model is None:
        if not os.path.exists(MODEL_PATH):
            raise FileNotFoundError(
                "No trained model found. Run `python -m app.model.train` "
                "from the backend/ directory first (after adding data/traffic.csv)."
            )
        _model = joblib.load(MODEL_PATH)
    return _model


def congestion_level(speed: float) -> str:
    if speed >= 50:
        return "low"
    if speed >= 30:
        return "medium"
    return "high"


def predict_speed(hour: int, day_of_week: int, speed_lag1: float = 50.0) -> dict:
    model = _load_model()
    predicted = model.predict([[hour, day_of_week, speed_lag1]])[0]
    return {
        "hour": hour,
        "day_of_week": day_of_week,
        "predicted_speed": round(float(predicted), 2),
        "congestion_level": congestion_level(predicted),
    }
