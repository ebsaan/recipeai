"""
This file talks to the Spoonacular API (a big online recipe database).
We write small functions to:
1) Search recipes by the ingredients you already have.
2) Get full details for one recipe (steps, time, nutrition).

We keep API code here so other files stay clean and easy to read.
"""

import os
import requests
from urllib.parse import quote_plus
from dotenv import load_dotenv

# Load variables from .env file so we don't hardcode secrets in our code
load_dotenv()

# Read your API key from the environment (set in .env)
API_KEY = os.getenv("API_KEY")

# Base address for all Spoonacular API endpoints (URLs)
BASE_URL = "https://api.spoonacular.com"


def search_by_ingredients(ingredients, number=5, min_n=1, max_n=25):
    """
    Ask Spoonacular: "What recipes can I make with these ingredients?"
    ingredients: list[str] like ["eggs", "tomato", "rice"]
    number: how many results to return (we'll clamp it between min_n and max_n)
    min_n / max_n: safety bounds so we don't fetch too many

    It returns a list of dictionaries (Python objects) with basic info:
      id, title, image, usedIngredients, missedIngredients, etc.
    """
    if not API_KEY:
        raise ValueError("Missing API_KEY. Create a .env file with API_KEY=...")

    try:
        n = int(number)
    except (TypeError, ValueError):
        n = 5  # fallback if someone passes bad input
    n = max(min_n, min(max_n, n))  # clamp to [min_n, max_n]

    # Join list into one string: "eggs,tomato,rice"
    query = ",".join(i.strip() for i in ingredients)
    # Safe-encode the text for a URL (just good practice)
    query = quote_plus(query)

    # Build the final URL with our API key
    url = (
        f"{BASE_URL}/recipes/findByIngredients"
        f"?apiKey={API_KEY}&ingredients={query}&number={number}&ranking=1"
    )

    # Make the web request (ask the internet for data)
    response = requests.get(url, timeout=15)
    # If server says "not OK", raise an error so we know what went wrong
    response.raise_for_status()

    # Convert the JSON text from the server into Python objects (list/dicts)
    return response.json()


def get_recipe_details(recipe_id):
    """
    Ask Spoonacular for FULL info about one recipe:
    - steps to cook
    - time needed
    - servings
    - optional nutrition (if available) (like calories, protein, carbs etc.)

    We need the recipe's ID number to ask for details.
    """
    if not API_KEY:
        raise ValueError("Missing API_KEY. Create a .env file with API_KEY=...")

    url = (
        f"{BASE_URL}/recipes/{recipe_id}/information"
        f"?apiKey={API_KEY}&includeNutrition=true"
    )

    response = requests.get(url, timeout=15)
    response.raise_for_status()
    return response.json()
