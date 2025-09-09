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
