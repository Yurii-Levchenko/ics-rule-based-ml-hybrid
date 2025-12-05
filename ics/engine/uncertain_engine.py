from __future__ import annotations
from typing import Dict, Any, List
import logging
import pandas as pd

from .engine import InvestmentRuleEngine
from .rules import load_rules

logger = logging.getLogger("ics.uncertain_engine")

class UncertainInvestmentRuleEngine:
    """Розширення rule-based рушія з підтримкою коефіцієнтів впевненості.

    Використовується як реалізація ЛР2, але тут інтегрується в гібридну ІКС (ЛР3–4).
    """

    def __init__(self, base_engine: InvestmentRuleEngine, rules_df: pd.DataFrame):
        self.base_engine = base_engine
        self.rules_df = rules_df.set_index("ID")

        attrs = set()
        for cond in self.rules_df["Умова"]:
            for name in [
                "price_change_day",
                "price_change_2d",
                "volume_change",
                "volatility_30d",
                "fundamental_rating",
                "sentiment",
                "investor_profile",
                "portfolio_drawdown",
                "equity_share",
                "ml_growth_prob",
                "ml_drop_prob",
                "undervalued_candidate",
            ]:
                if name in str(cond):
                    attrs.add(name)

        rule_attrs = {}
        for rid, row in self.rules_df.iterrows():
            cond = str(row["Умова"])
            used = {a for a in attrs if a in cond}
            rule_attrs[rid] = used
        self.rule_attributes = rule_attrs

    def infer(
        self,
        facts: Dict[str, Any],
        fact_confidence: Dict[str, float] | None = None,
    ) -> Dict[str, Any]:

        # ML-probability logic
        # 1. Використати значення з fact_confidence, якщо воно є
        if fact_confidence is None:
            fact_confidence = {}

        if fact_confidence.get("ml_growth_prob") is not None:
            facts["ml_growth_prob"] = fact_confidence["ml_growth_prob"]

        # 2. Якщо ml_growth_prob все ще None — дефолт
        if facts.get("ml_growth_prob") is None:
            facts["ml_growth_prob"] = 0.5

        # 3. Аналогічно для drop_prob: спочатку беремо з fact_confidence
        if fact_confidence.get("ml_drop_prob") is not None:
            facts["ml_drop_prob"] = fact_confidence["ml_drop_prob"]

        # 4. Якщо тепер None — робимо інверсію growth
        if facts.get("ml_drop_prob") is None:
            facts["ml_drop_prob"] = 1 - facts["ml_growth_prob"]

        base_res = self.base_engine.infer(facts.copy())
        conf_recs: Dict[str, Dict[str, Any]] = {}
        per_rule_conf: List[Dict[str, Any]] = []

        for iteration, rid in base_res["fired_rules"]:
            row = self.rules_df.loc[rid]
            rule_type = row["Тип висновку"]
            action_str = str(row["Дія / висновок"])
            priority = float(row["Пріоритет"])
            attrs = self.rule_attributes.get(rid, set())

            if attrs:
                cf_vals = [float(fact_confidence.get(a, 1.0)) for a in attrs]
                cf_antecedent = min(cf_vals)
            else:
                cf_antecedent = 1.0

            cf_rule = priority * cf_antecedent

            per_rule_conf.append(
                {
                    "iteration": iteration,
                    "rule_id": rid,
                    "action_raw": action_str,
                    "rule_type": rule_type,
                    "priority": priority,
                    "cf_antecedent": round(cf_antecedent, 3),
                    "cf_rule": round(cf_rule, 3),
                }
            )

            if rule_type != "фінальний":
                continue

            if ":=" in action_str:
                _, right = action_str.split(":=", 1)
                action_text = right.strip().strip("'\"")
            else:
                action_text = action_str

            cur = conf_recs.get(action_text)
            if cur is None or cf_rule > cur["cf"]:
                conf_recs[action_text] = {
                    "action": action_text,
                    "cf": cf_rule,
                    "from_rule": rid,
                    "priority": priority,
                    "cf_antecedent": cf_antecedent,
                }

        agg_list = sorted(conf_recs.values(), key=lambda d: d["cf"], reverse=True)

        return {
            "base_result": base_res,
            "per_rule_confidence": per_rule_conf,
            "aggregated_recommendations": agg_list,
        }

def create_default_uncertain_engine() -> UncertainInvestmentRuleEngine:
    from .engine import create_default_engine

    rules = load_rules()
    base_engine = create_default_engine()
    return UncertainInvestmentRuleEngine(base_engine, rules)
