# Лабораторні роботи №3–4 – гібридна ІКС з ML через REST API, тестами та логуванням

## Структура проєкту

- `ics/` – логіка інтелектуальної системи:
  - `engine/` – rule-based рушій та рушій з невизначеністю:
    - `rules.py` – база продукційних правил;
    - `engine.py` – клас `InvestmentRuleEngine` з прямим виведенням;
    - `uncertain_engine.py` – клас `UncertainInvestmentRuleEngine` з коефіцієнтами впевненості;
    - `facts_schema.py` – схема вхідних фактів `MarketFacts`.
  - `ml_client/` – клієнт для звернення до ML-сервісу через REST API.
  - `utils/logging_conf.py` – налаштування логування (ЛР4).

- `ml_service/` – простий ML-сервіс на FastAPI (ЛР3):
  - `main.py` – REST API з ендпоінтом `/ml/predict`;
  - `model_stub.py` – евристична модель, що імітує прогноз зростання/падіння.

- `tests/` – unit-тести та інтеграційні тести (ЛР4):
  - `test_engine.py` – перевірка роботи rule-based рушія;
  - `test_uncertain_engine.py` – перевірка врахування невизначеності;
  - `test_ml_client.py` – перевірка клієнта ML-сервісу;
  - `test_integration.py` – інтеграційний сценарій «рушій + ML-сервіс».

## Запуск ML-сервісу (ЛР3)

```bash
pip install -r requirements.txt
uvicorn ml_service.main:app --reload
```

Далі ML-сервіс буде доступний за адресою `http://localhost:8000`, а документація – за `/docs`.

## Приклад використання rule-based рушія з ML-прогнозом

1. Отримати факти від користувача або з ринку.
2. Надіслати їх до ML-сервісу (`/ml/predict`) і додати `ml_growth_prob`, `ml_drop_prob` до фактів.
3. Передати розширені факти до `InvestmentRuleEngine` або `UncertainInvestmentRuleEngine`.
4. Отримати фінальну рекомендацію з урахуванням правил та ML-прогнозу.

## Запуск тестів (ЛР4)

```bash
pytest --cov=ics
```

У результаті буде перевірено:
- коректність логічного виведення;
- роботу механізму невизначеності;
- інтеграцію з FastAPI ML-сервісом.
