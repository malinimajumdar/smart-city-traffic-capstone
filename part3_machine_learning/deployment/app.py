
# ============================================================
# TASK 6 - FASTAPI TRAFFIC PREDICTION SERVICE
# Objective: Load the selected model, validate input, and
#            predict hourly traffic volume.
# ============================================================

import json
import logging
from datetime import datetime
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, field_validator

logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).resolve().parents[1]
MODEL_DIR = BASE_DIR / "models"

MODEL_PATH = MODEL_DIR / "random_forest_v1.joblib"
METADATA_PATH = MODEL_DIR / "random_forest_v1_metadata.json"

app = FastAPI(
    title="Smart City Traffic Prediction API",
    description="Part 3 Task 6 MLOps deployment simulation",
    version="1.0.0"
)

model = None
metadata = None


class TrafficInput(BaseModel):
    date_time: datetime
    temp: float = Field(ge=0, le=350)
    rain_1h: float = Field(ge=0)
    snow_1h: float = Field(ge=0)
    clouds_all: float = Field(ge=0, le=100)
    weather_main: str
    is_holiday: bool = False

    @field_validator("weather_main")
    @classmethod
    def validate_weather(cls, value):
        value = value.strip()
        if not value:
            raise ValueError("Weather condition cannot be empty")
        return value


def load_model():
    global model, metadata

    if not MODEL_PATH.is_file():
        logger.error("Model file missing: %s", MODEL_PATH)
        raise FileNotFoundError(MODEL_PATH)

    if not METADATA_PATH.is_file():
        logger.error("Metadata missing: %s", METADATA_PATH)
        raise FileNotFoundError(METADATA_PATH)

    model = joblib.load(MODEL_PATH)

    with METADATA_PATH.open("r", encoding="utf-8") as f:
        metadata = json.load(f)

    if len(metadata["features"]) != 24:
        raise ValueError("Unexpected feature count")

    if list(model.feature_names_in_) != metadata["features"]:
        raise ValueError("Model and metadata feature mismatch")

    logger.info(
        "Loaded Random Forest %s with %d predictors",
        metadata["version"],
        len(metadata["features"])
    )


def prepare_features(data: TrafficInput):
    dt = data.date_time

    hour = dt.hour
    day_of_week = dt.weekday()
    month = dt.month

    features = {
        "hour": hour,
        "day_of_week": day_of_week,
        "month": month,
        "is_weekend": int(day_of_week >= 5),
        "hour_sin": np.sin(2 * np.pi * hour / 24),
        "hour_cos": np.cos(2 * np.pi * hour / 24),
        "dow_sin": np.sin(2 * np.pi * day_of_week / 7),
        "dow_cos": np.cos(2 * np.pi * day_of_week / 7),
        "is_holiday": int(data.is_holiday),
        "temp_c": data.temp - 273.15,
        "rain_1h": data.rain_1h,
        "snow_1h": data.snow_1h,
        "clouds_all": data.clouds_all
    }

    weather_features = [
        col for col in metadata["features"]
        if col.startswith("weather_")
    ]

    expected_weather = "weather_" + data.weather_main

    if expected_weather not in weather_features:
        raise ValueError(
            "Unsupported weather condition: "
            + data.weather_main
        )

    for col in weather_features:
        features[col] = int(col == expected_weather)

    X = pd.DataFrame(
        [features],
        columns=metadata["features"]
    )

    if X.isna().any().any():
        raise ValueError("Missing model input features")

    return X


@app.on_event("startup")
def startup():
    load_model()
    logger.info("Traffic prediction API started")


@app.get("/health")
def health():
    if model is None:
        raise HTTPException(
            status_code=503,
            detail="Model not loaded"
        )

    return {
        "status": "PASS",
        "model_version": metadata["version"],
        "feature_count": len(metadata["features"])
    }


@app.post("/predict")
def predict(data: TrafficInput):
    if model is None:
        raise HTTPException(
            status_code=503,
            detail="Model not loaded"
        )

    try:
        X = prepare_features(data)
        prediction = float(model.predict(X)[0])

        if not np.isfinite(prediction):
            raise ValueError("Non-finite model prediction")

        logger.info(
            "Prediction generated for %s",
            data.date_time
        )

        return {
            "predicted_traffic_volume": round(
                max(0.0, prediction), 2
            ),
            "unit": "vehicles per hour",
            "model_version": metadata["version"],
            "status": "PASS"
        }

    except ValueError as exc:
        logger.warning("Invalid prediction request: %s", exc)
        raise HTTPException(
            status_code=422,
            detail=str(exc)
        ) from exc
