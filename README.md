# 🍳 Smart Recipe Finder — “Leftover Optimizer”

Turn leftovers into dinners. Enter the ingredients you have, and this app finds and ranks recipes that best match what’s in your kitchen.

## ✨ Features
- Find recipes by the ingredients you already have
- Ranks results by **ingredient match** and **cook time** (longer recipes are gently penalized)
- Shows used vs. missing items and the time required
- Click a recipe to reveal step-by-step instructions
- `.env` kept out of Git for safety; `.env.example` included for setup

## 🛠 Stack
Python · Streamlit · Requests · python-dotenv

## 🚀 Quickstart

### 1) Clone & install
```bash
git clone https://github.com/ebsaan/recipeai.git
cd recipeai

# (optional) create venv
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt


---

### 5) Copy this (API key setup)
```markdown
### 2) API key
- Get a key from Spoonacular: https://spoonacular.com/food-api
- Create your local `.env` from the example:
```bash
# Windows
copy .env.example .env
# macOS/Linux
cp .env.example .env

API_KEY=YOUR_SPOONACULAR_KEY_HERE

---

### 6) Copy this (run commands)
```markdown
### 3) Run the web app
```bash
streamlit run app.py

---

### 7) Copy this (how ranking works)
```markdown
## 🧠 How the Ranking Works
Each recipe gets a **final score**:

final_score
= (w_used * used_ingredient_count)

(w_missed * missed_ingredient_count)

(w_time * time_penalty)


Defaults in `core/scoring.py`:
- `w_used = 1.0`
- `w_missed = 0.7`
- `w_time = 0.8`
- `time_penalty`: nonlinear value in **[0,1]** with a 60-min cap and curvature `gamma = 2.0`
  - 15 min → (15/60)² = **0.0625**
  - 30 min → **0.25**
  - 60+ min → **1.0**

## 📁 Project Structure
recipeai/
├─ app.py # Streamlit web app
├─ cli.py # Optional command-line interface
├─ core/
│ ├─ recipes.py # Spoonacular API client (search + details)
│ └─ scoring.py # Ranking/penalty logic
├─ .env.example # Sample env file (safe to commit)
├─ .gitignore # Keeps .env and local stuff out of Git
└─ requirements.txt

## 🧭 Roadmap
- “Pantry mode” (track what’s left after cooking)
- Diet filters (veg/halal/low-calorie/high-protein)
- Export **shopping list** for missing items
- Deploy to **Streamlit Community Cloud** (public demo link)

## 🔒 Security
- `.env` is **ignored** by Git; never commit your API key.
- If a key is ever pushed by mistake, **revoke/rotate** it in Spoonacular.

## 🙌 Acknowledgements
- Recipes & data via the **Spoonacular API**.

