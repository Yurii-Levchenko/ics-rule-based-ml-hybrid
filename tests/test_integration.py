from fastapi.testclient import TestClient

from ml_service.main import app
from ics.engine.engine import create_default_engine
from ics.engine.facts_schema import MarketFacts

def test_integration_engine_with_ml_service():
    test_client = TestClient(app)

    features = {
        "price_change_day": -6.0,
        "price_change_2d": -8.0,
        "volume_change": 10.0,
        "volatility_30d": 0.2,
        "fundamental_rating": "високий",
        "sentiment": "нейтральний",
        "investor_profile": "помірний",
        "portfolio_drawdown": 0.03,
        "equity_share": 0.6,
    }

    resp = test_client.post("/ml/predict", json=features)
    data = resp.json()

    facts = MarketFacts(**features, ml_growth_prob=data["ml_growth_prob"], ml_drop_prob=data["ml_drop_prob"]).to_dict()

    engine = create_default_engine()
    res = engine.infer(facts)
    best = res["best_recommendation"]

    assert best is not None
    assert best["action"] in ("купити", "актив у списку докупівлі")
