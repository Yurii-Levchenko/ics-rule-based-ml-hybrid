from dataclasses import dataclass
from typing import Optional

@dataclass
class MarketFacts:
    """Схема вхідних даних для rule-based рушія та ML-сервісу."""
    price_change_day: float
    price_change_2d: float
    volume_change: float
    volatility_30d: float
    fundamental_rating: str
    sentiment: str
    investor_profile: str
    portfolio_drawdown: float
    equity_share: float
    ml_growth_prob: Optional[float] = None
    ml_drop_prob: Optional[float] = None

    def to_dict(self) -> dict:
        return self.__dict__.copy()
