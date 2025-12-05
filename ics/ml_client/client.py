from __future__ import annotations
from typing import Dict, Any, Optional
import logging

import requests

logger = logging.getLogger("ics.ml_client")

class MLClient:
    """Клієнт для звернення до ML-сервісу через REST API.

    У навчальному проєкті (ЛР3) сервіс приймає ринкові ознаки
    та повертає ймовірності зростання/падіння.
    """

    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url.rstrip("/")

    def predict(self, features: Dict[str, Any]) -> Dict[str, float]:
        url = f"{self.base_url}/ml/predict"
        logger.info("Виклик ML-сервісу: %s", url)
        try:
            resp = requests.post(url, json=features, timeout=5)
            resp.raise_for_status()
            data = resp.json()
            logger.debug("Відповідь ML-сервісу: %s", data)
            return {
                "ml_growth_prob": float(data.get("ml_growth_prob", 0.5)),
                "ml_drop_prob": float(data.get("ml_drop_prob", 0.5)),
            }
        except Exception as e:
            logger.error("Помилка звернення до ML-сервісу: %s", e)
            # fall-back: нейтральні ймовірності
            return {"ml_growth_prob": 0.5, "ml_drop_prob": 0.5}
