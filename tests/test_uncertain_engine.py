from ics.engine.uncertain_engine import create_default_uncertain_engine
from ics.engine.facts_schema import MarketFacts

def test_uncertain_engine_confidence_decreases_with_low_fact_conf():
    engine = create_default_uncertain_engine()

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
    ).to_dict()

    res_high = engine.infer(facts, fact_confidence={"sentiment": 1.0, "ml_growth_prob": 0.9})
    res_low = engine.infer(facts, fact_confidence={"sentiment": 0.5, "ml_growth_prob": 0.6})

    best_high = res_high["aggregated_recommendations"][0]
    best_low = res_low["aggregated_recommendations"][0]

    assert best_high["action"] == best_low["action"] == "купити"
    assert best_low["cf"] < best_high["cf"]
