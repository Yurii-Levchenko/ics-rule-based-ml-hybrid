# Інтелектуальна комп'ютерна система (ІКС)  
## Лабораторні роботи №3–4  
### Гібридна система: rule-based рушій + ML через REST API, з тестуванням і логуванням

---

## 📌 Опис проєкту

Проєкт реалізує **гібридну інтелектуальну систему**, яка поєднує:

- 📘 **rule-based продукційний рушій** (експертні правила),
- 🤖 **ML-сервіс через REST API** (FastAPI),
- 📉 **обробку невизначеності** через коефіцієнти впевненості,
- 🧪 **unit-тести та інтеграційні тести** (pytest + coverage),
- 📝 **логування всіх ключових етапів** роботи системи.

Система будує рекомендацію «купити / продати / утримувати» на основі:
- ринкових фактів,
- правил експерта,
- прогнозу ML-моделі.

---

## 🏗 Архітектура

```
Користувач
   │
   ▼
Rule-based Engine ──────────────► ML Client ────────► FastAPI ML Service
   │                                     ▲
   ▼                                     │
Uncertain Engine (CF) ◄──────────────────┘
   │
   ▼
Фінальна рекомендація
```

---

## 📂 Структура проєкту

- `ics/` – логіка інтелектуальної системи  
  - `engine/` – rule-based рушій  
    - `engine.py` – пряме логічне виведення  
    - `uncertain_engine.py` – коефіцієнти впевненості  
    - `rules.py` – база правил  
    - `facts_schema.py` – структура фактів  
  - `ml_client/` – клієнт REST API  
  - `utils/logging_conf.py` – налаштування логування  

- `ml_service/` – FastAPI ML-сервіс  
  - `main.py` – endpoint `/ml/predict`  
  - `model_stub.py` – проста евристична модель  

- `tests/` – unit- та інтеграційні тести  
  - `test_engine.py`  
  - `test_uncertain_engine.py`  
  - `test_ml_client.py`  
  - `test_integration.py`  

---

## 🚀 Запуск проєкту

### 1. Встановлення залежностей
```bash
pip install -r requirements.txt
```

---

### 2. Запуск ML-сервісу (FastAPI)
```bash
uvicorn ml_service.main:app --reload
```

Сервіс доступний за адресою:  
👉 http://127.0.0.1:8000/docs

---

### 3. Інтеграційний приклад (Rule-engine + ML)

```python
from ics.ml_client.client import MLClient
from ics.engine.uncertain_engine import create_default_uncertain_engine

client = MLClient("http://127.0.0.1:8000")
engine = create_default_uncertain_engine()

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
}

ml_pred = client.predict(facts)
facts.update(ml_pred)

result = engine.infer(facts)
print(result["best_recommendation"])
```

---

## 📝 Логування

Увімкнення логування:

```python
from ics.utils.logging_conf import setup_logging
setup_logging()
```

Приклад логів:

```
2025-12-05 02:45:10 [INFO] ics.ml_client: Виклик ML-сервісу
2025-12-05 02:45:10 [INFO] ics.engine: Ітерація 1: спрацьовує правило R1
2025-12-05 02:45:10 [INFO] ics.engine: Ітерація 1: спрацьовує правило R12
```

---

## 🧪 Запуск тестів

```bash
pytest --cov=ics
```

Тести перевіряють:

- спрацьовування правил rule-engine  
- обробку невизначеності (CF-механізм)  
- роботу ML-клієнта  
- коректність інтеграції rule-engine + ML API  

---

## ✔ Результат

На виході отримуємо **повноцінну експертну систему**, здатну:

- працювати з нечіткістю,
- комбінувати логічні правила з ML,
- робити інвестиційні рекомендації,
- тестувати свою поведінку,
- давати логи роботи для аналізу.
