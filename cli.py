"""
CLI (Command Line Interface) for Smart Recipe Finder.

What it does:
  1) Asks you for ingredients and how many results you want.
  2) Calls the Spoonacular API (through core/recipes.py).
  3) Scores and sorts recipes (through core/scoring.py).
  4) Shows a short list; lets you pick one to see the steps.
"""

from core.recipes import search_by_ingredients, get_recipe_details
from core.scoring import scored_summary


def ask_for_int(prompt: str, default: int, lo: int, hi: int) -> int:
    """
    Safely read an integer from the user.
    If they press Enter or type something invalid, use the default.
    Also clamp the value to [lo, hi].
    """
    raw = input(prompt).strip()
    if raw == "":
        return default
    try:
        n = int(raw)
    except ValueError:
        print(f"That wasn't a number. Using {default}.")
        return default
    if n < lo or n > hi:
        print(f"Please choose a number between {lo} and {hi}. Using {default}.")
        return default
    return n


def main():
    # 1) Ask for ingredients
    raw = input("Enter ingredients (comma-separated, e.g., eggs, tomato, rice): ")
    ingredients = [x.strip() for x in raw.split(",") if x.strip()]
    if not ingredients:
        print("Please enter at least one ingredient next time. Bye!")
        return

    # 2) Ask how many recipes to fetch (we recommend 5–15)
    num = ask_for_int("How many recipes do you want to see (5–15)? [default 5]: ", default=5, lo=5, hi=15)

    # 3) Optional: how much to prefer faster recipes (time weight)
    #    0.0 means "ignore time", 1.5 means "time is very important".
    time_weight = ask_for_int("Time importance (0–15, where 6 ≈ 0.6): [default 6] ", default=6, lo=0, hi=15) / 10.0

    print("\nSearching recipes...")

    # 4) Call the API to get raw results (basic info)
    results = search_by_ingredients(ingredients, number=num)

    # 5) Score each recipe so we can sort them
    scored = [scored_summary(r, w_time=time_weight) for r in results]

    # 6) Sort from best score to worst
    ranked = sorted(scored, key=lambda x: x["final_score"], reverse=True)

    if not ranked:
        print("No recipes found. Try different ingredients.")
        return

    # 7) Show the list
    to_show = min(num, len(ranked))
    print(f"\nTop {to_show} recipe(s):")
    for i, rec in enumerate(ranked[:to_show], 1):
        print(f"\n[{i}] {rec['title']}  |  Score={rec['final_score']}")
        print(f"   Uses:    {', '.join(rec['used']) or '-'}")
        print(f"   Missing: {', '.join(rec['missing']) or '-'}")
        print(f"   Time:    {rec['ready_in_minutes']} min")

    # 8) Let the user choose one recipe to see steps
    pick = ask_for_int("\nPick a recipe number for steps (1–{}): ".format(to_show), default=1, lo=1, hi=to_show)
    chosen = ranked[pick - 1]

    print("\nFetching full details...")
    full = get_recipe_details(chosen["id"])

    print(f"\nSteps for: {full.get('title')}")
    print(f"Ready in:  {full.get('readyInMinutes')} min")
    print(f"Servings:  {full.get('servings')}")

    # Spoonacular usually puts steps in analyzedInstructions[0].steps
    steps = []
    if full.get("analyzedInstructions"):
        steps = full["analyzedInstructions"][0].get("steps", [])

    if not steps:
        print("\n(No structured steps found. Check the source link if provided.)")
    else:
        print("\nInstructions:")
        for s in steps:
            print(f"  {s.get('number')}. {s.get('step')}")


if __name__ == "__main__":
    main()
