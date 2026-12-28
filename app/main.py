from contextlib import asynccontextmanager
from typing import Literal

from fastapi import FastAPI, HTTPException, Query, Request, Response

from app.database import (
    create_tables,
    delete_prediction,
    get_prediction,
    list_predictions,
    save_prediction,
)
from app.schemas import NewCar, UsedCar
from app.service import load_models, predict_new, predict_used


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_tables()
    app.state.models = load_models()
    app.state.models_loaded = True
    yield


app = FastAPI(
    lifespan=lifespan,
    docs_url=None,
    redoc_url=None,
    openapi_url=None,
)


@app.get("/health")
def health(request: Request):
    loaded = getattr(request.app.state, "models_loaded", False)
    return {"ready": loaded, "models_loaded": loaded}


@app.get("/models/info")
def models_info(request: Request):
    return {
        kind: loaded["info"]
        for kind, loaded in request.app.state.models.items()
    }


@app.post("/predictions/used")
def prediction_used(car: UsedCar, request: Request):
    result = predict_used(car, request.app.state.models)
    try:
        result["id"] = save_prediction("used", car.model_dump(), result["price"])
    except Exception:
        raise HTTPException(
            status_code=500, detail="Could not save prediction."
        ) from None
    return result


@app.post("/predictions/new")
def prediction_new(car: NewCar, request: Request):
    result = predict_new(car, request.app.state.models)
    try:
        result["id"] = save_prediction("new", car.model_dump(), result["price"])
    except Exception:
        raise HTTPException(
            status_code=500, detail="Could not save prediction."
        ) from None
    return result


@app.get("/predictions")
def predictions(
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    condition: Literal["new", "used"] | None = None,
):
    return list_predictions(page, size, condition)


@app.get("/predictions/{id}")
def prediction_detail(id: int):
    prediction = get_prediction(id)
    if prediction is None:
        raise HTTPException(status_code=404, detail="Not found")
    return prediction


@app.delete("/predictions/{id}", status_code=204, response_class=Response)
def prediction_delete(id: int):
    if not delete_prediction(id):
        raise HTTPException(status_code=404, detail="Not found")
    return Response(status_code=204)
