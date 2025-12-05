from ics.utils.logging_conf import setup_logging
from ics.engine.uncertain_engine import create_default_uncertain_engine

setup_logging()

facts = {
    "price_change_day": -6,
    "price_change_2d": -8,
    "volume_change": 15,
    "volatility_30d": 0.22,
    "fundamental_rating": "високий",
    "sentiment": "нейтральний",
    "investor_profile": "помірний",
    "portfolio_drawdown": 0.04,
    "equity_share": 0.65,
    "ml_growth_prob": 0.8,
    "ml_drop_prob": 0.2,
}

engine = create_default_uncertain_engine()
engine.infer(facts, fact_confidence={"sentiment": 0.7, "ml_growth_prob": 0.9})
