from __future__ import annotations
from typing import Dict

def simple_ml_model(features: Dict) -> Dict[str, float]:
    """Проста евристична «ML-модель» для навчальної ЛР3.

    Використовує комбінацію добового падіння/зростання, фундаменталу
    та волатильності, щоб зімітувати прогноз.
    """
    price_change_day = float(features.get("price_change_day", 0.0))
    volatility_30d = float(features.get("volatility_30d", 0.2))
    fundamental_rating = str(features.get("fundamental_rating", "середній"))

    base_growth = 0.5

    if price_change_day <= -5:
        base_growth += 0.2
    elif price_change_day >= 5:
        base_growth -= 0.1

    if fundamental_rating == "високий":
        base_growth += 0.15
    elif fundamental_rating == "низький":
        base_growth -= 0.15

    if volatility_30d > 0.4:
        base_growth -= 0.1

    base_growth = max(0.0, min(1.0, base_growth))
    ml_growth_prob = base_growth
    ml_drop_prob = 1.0 - ml_growth_prob

    return {
        "ml_growth_prob": ml_growth_prob,
        "ml_drop_prob": ml_drop_prob,
    }
