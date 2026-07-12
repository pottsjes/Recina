import streamlit as st

from constants import INGREDIENTS, MEALS

if "ingredients" not in st.session_state:
    st.session_state.ingredients = INGREDIENTS
if "meals" not in st.session_state:
    st.session_state.meals = MEALS
if "order_meals" not in st.session_state:
    st.session_state.order_meals = []

st.title("Start Order")
st.write("Build your meal order and see the ingredients you still need.")


def get_required_ingredients(meal, available_ingredients):
    required_ingredients = []
    available_ingredient_names = available_ingredients["Ingredient"].tolist()
    for ing in meal["ingredients"]:
        if ing["Ingredient"] not in available_ingredient_names:
            required_ingredients.append(ing)
    return required_ingredients

with st.container(horizontal=True):
    for meal in st.session_state.meals:
        if st.button(meal["title"], key=f"add_{meal['title']}"):
            if meal["title"] not in [item["title"] for item in st.session_state.order_meals]:
                meal_ingredients = get_required_ingredients(meal, st.session_state.ingredients)
                order_meal = meal.copy()
                order_meal["ingredients"] = meal_ingredients
                st.session_state.order_meals.append(order_meal)
                st.rerun()

st.divider()
st.subheader("Selected Meals")

for idx, meal in enumerate(st.session_state.order_meals):
    if st.button(f"Remove {meal['title']}", key=f"remove_{idx}_{meal['title']}"):
        st.session_state.order_meals = [
            item for item in st.session_state.order_meals if item["title"] != meal["title"]
        ]
        st.rerun()

st.divider()
st.subheader("Required Ingredients")
for meal in st.session_state.order_meals:
    for ing in meal["ingredients"]:
        st.write(f"- {ing['Quantity']} {ing['Unit']} {ing['Ingredient']}")

if st.button("Back to Home"):
    st.switch_page("streamlit_app.py")
