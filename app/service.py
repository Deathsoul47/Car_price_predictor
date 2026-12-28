import json
from pathlib import Path

import joblib
import pandas as pd
from fastapi import HTTPException

from ml import config
from app.schemas import NewCar, UsedCar


def load_models():
    """Load both trained models and their metadata."""
    models = {}
    for kind in ("used", "new"):
        model_path = Path(config.MODELS_DIR) / f"{kind}_model.joblib"
        info_path = Path(config.MODELS_DIR) / f"{kind}_info.json"
        if not model_path.exists() or not info_path.exists():
            raise FileNotFoundError("Run training first")

        with info_path.open(encoding="utf-8") as file:
            info = json.load(file)
        models[kind] = {"model": joblib.load(model_path), "info": info}

    return models


def _normalize_and_check_text(values, fields, allowed_values):
    for field in fields:
        values[field] = values[field].strip().lower()
        allowed = allowed_values.get(field, [])
        if values[field] not in allowed:
            raise HTTPException(
                status_code=422,
                detail={"field": field, "allowed_values": allowed},
            )
    return values


def _price_range(model, features, mae):
    price = float(model.predict(features)[0])
    mae = float(mae)
    return {"price": price, "low": max(0.0, price - mae), "high": price + mae}


def predict_used(car: UsedCar, models):
    """Validate and predict the price of a used car."""
    model_bundle = models["used"]
    info = model_bundle["info"]
    reference_year = info["reference_year"]
    values = _normalize_and_check_text(
        car.model_dump(), config.USED_TEXTS, info["allowed_values"]
    )

    if values["year"] > reference_year:
        raise HTTPException(
            status_code=422,
            detail={"field": "year", "reference_year": reference_year},
        )

    row = {
        "vehicle_age": reference_year - values["year"],
        "km": values["km"],
        **{field: values[field] for field in config.USED_TEXTS},
    }
    features = pd.DataFrame([row], columns=config.USED_NUMBERS + config.USED_TEXTS)
    return _price_range(model_bundle["model"], features, info["mae"])


def predict_new(car: NewCar, models):
    """Validate and predict the price of a new car."""
    model_bundle = models["new"]
    info = model_bundle["info"]
    values = _normalize_and_check_text(
        car.model_dump(), config.NEW_TEXTS, info["allowed_values"]
    )
    features = pd.DataFrame(
        [values], columns=config.NEW_NUMBERS + config.NEW_TEXTS
    )
    return _price_range(model_bundle["model"], features, info["mae"])
