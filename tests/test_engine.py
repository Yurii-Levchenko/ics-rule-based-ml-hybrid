import pytest

from ics.engine.engine import create_default_engine
from ics.engine.facts_schema import MarketFacts

def test_engine_undervalued_buy_recommendation():
    engine = create_default_engine()
    facts = MarketFacts(
        price_change_day=-6,
        price_change_2d=-8,
        volume_change=10,
        volatility_30d=0.2,
        fundamental_rating="високий",
        sentiment="нейтральний",
        investor_profile="помірний",
        portfolio_drawdown=0.03,
        equity_share=0.6,
        ml_growth_prob=0.8,
        ml_drop_prob=0.1,
    ).to_dict()

    res = engine.infer(facts)
    best = res["best_recommendation"]
    assert best is not None
    assert best["action"] == "купити"
