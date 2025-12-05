from __future__ import annotations
from typing import Optional

from fastapi import FastAPI
from pydantic import BaseModel

from .model_stub import simple_ml_model

app = FastAPI(title="ICS ML Service", version="0.1.0")

class MLInput(BaseModel):
    price_change_day: float
    price_change_2d: float
    volume_change: float
    volatility_30d: float
    fundamental_rating: str
    sentiment: str
    investor_profile: str
    portfolio_drawdown: float
    equity_share: float

@app.post("/ml/predict")
async def predict(input_data: MLInput):
    features = input_data.dict()
    result = simple_ml_model(features)
    return result

# Для запуску:
# uvicorn ml_service.main:app --reload
