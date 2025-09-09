import streamlit as st
from core.recipes import search_by_ingredients, get_recipe_details
from core.scoring import scored_summary

st.set_page_config(page_title="Smart Recipe Finder", page_icon="🍳")

st.title("🍳 Smart Recipe Finder")
st.caption("Turn leftovers into delicious meals! Type what you have — get the best matching recipes.")

ingredients_text = st.text_input("Ingredients (comma-separated)", "eggs, tomato, rice")

# Let the user choose how many results to fetch
k = st.slider("How many recipes do you want to see?", min_value=5, max_value=20, value=5)

# Optional hard filter by time
max_time = st.slider(
    "Max cooking time (minutes, 0 = no limit)",
    min_value=0, max_value=120, value=0, step=5
)

if st.button("Find recipes"):
    ingredients = [x.strip() for x in ingredients_text.split(",") if x.strip()]

    if not ingredients:
        st.warning("Please enter at least one ingredient.")
    else:
        with st.spinner("Searching…"):
            results = search_by_ingredients(ingredients, number=k)

            # Score + optional time filter (no time-importance slider anymore)
            scored = []
            for r in results:
                summary = scored_summary(r)  # uses fixed, reasonable weights
                if max_time > 0 and summary["ready_in_minutes"]:
                    if summary["ready_in_minutes"] > max_time:
                        continue
                scored.append(summary)

            ranked = sorted(scored, key=lambda x: x["final_score"], reverse=True)

        if not ranked:
            st.info("No recipes matched your filters. Try different ingredients or increase the time limit.")
        else:
            for rec in ranked:
                with st.container(border=True):
                    c1, c2 = st.columns([1, 3])

                    if rec["image"]:
                        c1.image(rec["image"])
                    else:
                        c1.write("No image")

                    c2.markdown(f"### {rec['title']}")
                    c2.write(
                        f"**Score:** {rec['final_score']}  &nbsp;&nbsp;|&nbsp;&nbsp; "
                        f"⏱️ **Time:** {rec['ready_in_minutes']} min"
                    )
                    c2.write(f"**Uses:** {', '.join(rec['used']) or '-'}")
                    c2.write(f"**Missing:** {', '.join(rec['missing']) or '-'}")

                    if st.button(f"Show steps for: {rec['title']}", key=f"btn_{rec['id']}"):
                        details = get_recipe_details(rec["id"])
                        st.write(
                            f"⏱️ Ready in: {details.get('readyInMinutes')} min  "
                            f"|  🍽️ Servings: {details.get('servings')}"
                        )

                        steps = []
                        if details.get("analyzedInstructions"):
                            steps = details["analyzedInstructions"][0].get("steps", [])

                        if not steps:
                            st.info("No structured steps found. You may check the source link if provided.")
                        else:
                            for s in steps:
                                st.write(f"{s.get('number')}. {s.get('step')}")
