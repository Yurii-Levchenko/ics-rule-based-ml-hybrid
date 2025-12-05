from __future__ import annotations
from typing import Dict, Any, List, Tuple
import logging
import pandas as pd

from .rules import load_rules

logger = logging.getLogger("ics.engine")

class InvestmentRuleEngine:
    """Простий продукційний рушій з прямим виведенням.

    Використовується в ЛР3–4 як «символічна» частина гібридної ІКС.
    """

    def __init__(self, rules: pd.DataFrame):
        self.rules = rules.set_index("ID")

    def _eval_condition(self, cond: str, ctx: Dict[str, Any]) -> bool:
        try:
            return bool(eval(cond, {}, ctx))
        except Exception as e:
            logger.error("Помилка при оцінці умови '%s': %s", cond, e)
            return False

    def _apply_action(self, action: str, ctx: Dict[str, Any]) -> None:
        if ':=' in action:
            left, right = action.split(':=', 1)
            name = left.strip()
            value_expr = right.strip()
            if (value_expr.startswith('"') and value_expr.endswith('"')) or (
                value_expr.startswith("'") and value_expr.endswith("'")
            ):
                value = value_expr.strip("'\"")
            else:
                try:
                    value = eval(value_expr, {}, ctx)
                except Exception:
                    value = value_expr
            logger.debug("Застосування дії: %s = %r", name, value)
            ctx[name] = value

    def infer(self, facts: Dict[str, Any]) -> Dict[str, Any]:
        ctx = facts.copy()
        fired_rules: List[Tuple[int, str]] = []
        recommendations: List[Dict[str, Any]] = []

        iteration = 0
        while True:
            iteration += 1
            fired_this_iter = False

            for rid, row in self.rules.iterrows():
                if rid in [r for _, r in fired_rules]:
                    continue  # правило не запускається вдруге
                else:
                    cond = str(row["Умова"])
                    if not cond or self._eval_condition(cond, ctx):
                        logger.info("Ітерація %d: спрацьовує правило %s", iteration, rid)
                        fired_rules.append((iteration, rid))
                        fired_this_iter = True
                        self._apply_action(str(row["Дія / висновок"]), ctx)

                        if row["Тип висновку"] == "фінальний":
                            action_str = str(row["Дія / висновок"])
                            if ':=' in action_str:
                                _, right = action_str.split(':=', 1)
                                action_text = right.strip().strip("'\"")
                            else:
                                action_text = action_str
                            recommendations.append(
                                {
                                    "rule_id": rid,
                                    "group": row["Група"],
                                    "action": action_text,
                                    "priority": float(row["Пріоритет"]),
                                }
                            )

            if not fired_this_iter:
                break

        best_rec = None
        if recommendations:
            best_rec = max(recommendations, key=lambda r: r["priority"])

        return {
            "final_context": ctx,
            "fired_rules": fired_rules,
            "recommendations": recommendations,
            "best_recommendation": best_rec,
        }

def create_default_engine() -> InvestmentRuleEngine:
    from ics.utils.logging_conf import setup_logging
    setup_logging("ics.log")

    return InvestmentRuleEngine(load_rules())