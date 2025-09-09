"""
Simple, fixed scoring (no user time slider).

Principles:
- Prefer recipes that use more of your ingredients and need fewer new ones.
- Penalize long cook times with a gentle but clear nonlinear penalty.
"""

def _time_penalty_nonlinear(ready_in_minutes: int | None, cap: int = 60, gamma: float = 2.0) -> float:
    """
    Map minutes -> penalty in [0,1] with curvature.
      - Normalize t = minutes/cap (clamped to [0,1])
      - penalty = t**gamma (gamma > 1 makes long recipes penalized more)
    Examples (cap=60, gamma=2):
      15 min -> (0.25)^2 = 0.0625   (tiny penalty)
      30 min -> (0.50)^2 = 0.25     (modest)
      60 min -> (1.00)^2 = 1.0      (max)
    """
    if not ready_in_minutes or ready_in_minutes <= 0:
        return 0.0
    t = min(max(ready_in_minutes / cap, 0.0), 1.0)
    return t ** gamma


def scored_summary(
    item: dict,
    w_used: float = 1.0,      # reward for using your ingredients
    w_missed: float = 0.7,    # penalty for missing ingredients
    w_time: float = 0.8,      # strength of time penalty (fixed)
    time_cap: int = 60,       # minutes where penalty maxes
    gamma: float = 2.0        # curvature for the time penalty
) -> dict:
    """
    final_score = (w_used * used_count) - (w_missed * missed_count) - (w_time * time_penalty)

    - Ingredient match is primary.
    - Longer recipes lose points via a nonlinear penalty (t^gamma).
    """

    used_count = len(item.get("usedIngredients", []))
    missed_count = len(item.get("missedIngredients", []))
    ingredient_score = w_used * used_count - w_missed * missed_count

    ready_in = item.get("readyInMinutes") or item.get("ready_in_minutes")
    time_penalty = _time_penalty_nonlinear(ready_in_minutes=ready_in, cap=time_cap, gamma=gamma)
    time_score = - w_time * time_penalty

    final = ingredient_score + time_score

    return {
        "id": item.get("id"),
        "title": item.get("title"),
        "image": item.get("image"),
        "used": [u.get("name") for u in item.get("usedIngredients", [])],
        "missing": [m.get("name") for m in item.get("missedIngredients", [])],
        "ready_in_minutes": ready_in,
        "score_breakdown": {
            "ingredient_score": round(ingredient_score, 3),
            "time_penalty_0_to_1": round(time_penalty, 3),
            "time_score": round(time_score, 3),
        },
        "final_score": round(final, 3),
    }
