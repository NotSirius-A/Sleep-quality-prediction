import logging

import pandas as pd
import skops.io as sio
from flask import Blueprint, current_app, jsonify, request

from flask_app.api import api_bp

logger = logging.getLogger(__name__)

CATEGORICAL_FIELDS = ("primary_bedtime_app", "chronotype")
INT_FIELDS = (
    "bedtime_phone_minutes",
    "blue_light_filter_active",
    "caffeine_post_5pm_mg",
    "physical_activity_min",
)
ALLOWED_VALUES = {
    "primary_bedtime_app": {
        "Instagram / Reddit",
        "YouTube",
        "TikTok / Reels",
        "News / Reading",
        "Streaming (Netflix/Hulu)",
    },
    "chronotype": {"Intermediate", "Night Owl", "Morning Lark"},
}
INT_RANGES = {
    "bedtime_phone_minutes": (0, 1440),
    "blue_light_filter_active": (0, 1),
    "caffeine_post_5pm_mg": (0, 2000),
    "physical_activity_min": (0, 1440),
}

_pipeline = None


def get_pipeline():
    TRUSTED_TYPES = [
        "sklearn.pipeline.Pipeline",
        "sklearn.compose._column_transformer.ColumnTransformer",
        "sklearn.preprocessing._encoders.OneHotEncoder",
        "sklearn.preprocessing._data.StandardScaler",
        "xgboost.sklearn.XGBRegressor",
        "xgboost.core.Booster",
    ]

    global _pipeline
    if _pipeline is None:
        path = current_app.config["MODEL_PATH"]
        logger.info("Loading model from %s", path)
        _pipeline = sio.load(path, trusted=TRUSTED_TYPES)
    return _pipeline


def _error(message: str, status: int = 400):
    return jsonify({"error": message}), status


def _validate(payload):
    if not isinstance(payload, dict):
        return "Request body must be a JSON object"

    missing = [f for f in (*INT_FIELDS, *CATEGORICAL_FIELDS) if f not in payload]
    if missing:
        return f"Missing required fields: {', '.join(missing)}"

    for field in INT_FIELDS:
        value = payload[field]
        if isinstance(value, bool) or not isinstance(value, int):
            return f"Field '{field}' must be an integer"
        low, high = INT_RANGES[field]
        if not low <= value <= high:
            return f"Field '{field}' must be between {low} and {high}"

    for field in CATEGORICAL_FIELDS:
        value = payload[field]
        if not isinstance(value, str):
            return f"Field '{field}' must be a string"
        if value not in ALLOWED_VALUES[field]:
            allowed = ", ".join(sorted(ALLOWED_VALUES[field]))
            return f"Field '{field}' must be one of: {allowed}"

    return None


@api_bp.post("/predict")
def predict():
    payload = request.get_json(silent=True)
    if payload is None:
        return _error("Request body must be valid JSON")

    error = _validate(payload)
    if error:
        return _error(error)

    try:
        pipeline = get_pipeline()
        frame = pd.DataFrame([{f: payload[f] for f in (*INT_FIELDS, *CATEGORICAL_FIELDS)}])
        prediction = pipeline.predict(frame)[0]
    except Exception:
        logger.exception("Prediction failed")
        return _error("Prediction failed", 500)

    return jsonify({"next_day_fatigue_score": round(float(prediction), 2)})
