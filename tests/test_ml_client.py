from fastapi.testclient import TestClient

from ml_service.main import app
from ics.ml_client.client import MLClient

def test_ml_client_predict():
    client = TestClient(app)

    # локальний клієнт, що використовує тестовий клієнт FastAPI замість HTTP
    class LocalMLClient(MLClient):
        def __init__(self, test_client):
            self._test_client = test_client

        def predict(self, features):
            resp = self._test_client.post("/ml/predict", json=features)
            data = resp.json()
            return {
                "ml_growth_prob": float(data["ml_growth_prob"]),
                "ml_drop_prob": float(data["ml_drop_prob"]),
            }

    ml_client = LocalMLClient(client)
    features = {
        "price_change_day": -7.0,
        "price_change_2d": -10.0,
        "volume_change": 15.0,
        "volatility_30d": 0.25,
        "fundamental_rating": "високий",
        "sentiment": "нейтральний",
        "investor_profile": "помірний",
        "portfolio_drawdown": 0.03,
        "equity_share": 0.6,
    }

    res = ml_client.predict(features)
    assert 0.0 <= res["ml_growth_prob"] <= 1.0
    assert 0.0 <= res["ml_drop_prob"] <= 1.0
    assert abs(res["ml_growth_prob"] + res["ml_drop_prob"] - 1.0) < 1e-6
