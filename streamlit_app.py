from datetime import datetime

import pandas as pd
import streamlit as st
from streamlit_calendar import calendar

from calendar_options import CALENDAR_OPTIONS
from constants import INGREDIENTS, MEALS, MEAL_EVENTS

if "ingredients" not in st.session_state:
    st.session_state.ingredients = INGREDIENTS
if "meals" not in st.session_state:
    st.session_state.meals = MEALS
if "meal_events" not in st.session_state:
    st.session_state.meal_events = MEAL_EVENTS
if "order_meals" not in st.session_state:
    st.session_state.order_meals = []
if "selected_calendar_event" not in st.session_state:
    st.session_state.selected_calendar_event = None
# Initialize calendar state to force a re-render when tabs change
if "calendar_key" not in st.session_state:
    st.session_state.calendar_key = 0

st.set_page_config(page_title="Recina", page_icon="🥗")

st.title("Recina")
st.write(
    "Automating meal prep to grocery shopping"
)

def get_required_ingredients(meal, available_ingredients):
    required_ingredients = []
    available_ingredient_names = available_ingredients["Ingredient"].tolist()
    for ing in meal["ingredients"]:
        if ing["Ingredient"] not in available_ingredient_names:
            required_ingredients.append(ing)
    return required_ingredients


def get_event_identifier(event):
    return event.get("id") or f"{event.get('title', '')}::{event.get('start', '')}"


def create_calendar_event(meal_title, event_date):
    event_start = datetime.combine(event_date, datetime.min.time()).strftime("%Y-%m-%dT00:00:00")
    st.session_state.meal_events.append({
        "id": f"{meal_title}-{len(st.session_state.meal_events)}",
        "title": meal_title,
        "start": event_start,
        "resourceId": str(len(st.session_state.meal_events) + 1),
    })


def remove_calendar_event(event):
    st.session_state.meal_events = [
        item for item in st.session_state.meal_events
        if get_event_identifier(item) != get_event_identifier(event)
    ]
    if st.session_state.selected_calendar_event and get_event_identifier(st.session_state.selected_calendar_event) == get_event_identifier(event):
        st.session_state.selected_calendar_event = None


def remove_selected_calendar_event():
    if st.session_state.selected_calendar_event:
        remove_calendar_event(st.session_state.selected_calendar_event)
        st.rerun()


if st.button("Start Order"):
    st.session_state.order_meals = []
    st.switch_page("pages/start_order.py")

section = st.radio(
    "View",
    ["Meals", "Calendar", "Pantry"],
    horizontal=True,
    label_visibility="collapsed",
)

@st.dialog("Create a New Meal")
def createMeal():
    name = st.text_input("Meal Name")
    description = st.text_input("Description")
    meal_ingredients = st.data_editor(pd.DataFrame(columns=["Ingredient", "Quantity", "Unit"]), num_rows="dynamic")
    if st.button("Create"):
        st.session_state.meals.append({
            "title": name,
            "description": description,
            "ingredients": meal_ingredients.to_dict("records")
        })
        st.rerun()

@st.dialog("Edit Meal")
def editMeal(meal):
    name = st.text_input("Meal Name", value=meal["title"])
    description = st.text_input("Description", value=meal["description"])
    meal_ingredients = st.data_editor(pd.DataFrame(meal["ingredients"]), num_rows="dynamic")
    if st.button("Save"):
        meal.update({
            "title": name,
            "description": description,
            "ingredients": meal_ingredients.to_dict("records")
        })
        st.rerun()
    if st.button("Delete"):
        st.session_state.meals.remove(meal)
        st.rerun()

if section == "Meals":
    # new meal button and grid of meal options
    with st.container(horizontal=True):
        if st.button("+ Create Meal"):
            createMeal()
        for m in st.session_state.meals:
            if st.button(m["title"]):
                editMeal(m)
elif section == "Calendar":
    calendar_result = calendar(
        options=CALENDAR_OPTIONS,
        events=st.session_state.meal_events,
        key=f"cal_{st.session_state.calendar_key}",
    )
    if isinstance(calendar_result, dict):
        clicked_event = calendar_result.get("eventClick")
        if isinstance(clicked_event, dict):
            if "event" in clicked_event and isinstance(clicked_event["event"], dict):
                st.session_state.selected_calendar_event = clicked_event["event"]
            elif clicked_event.get("title"):
                st.session_state.selected_calendar_event = clicked_event

    if st.session_state.selected_calendar_event:
        selected_event = st.session_state.selected_calendar_event
        st.write(f"**Selected Meal:** {selected_event.get('title', 'Untitled')}")
        st.write(f"Date: {selected_event.get('start', 'Unknown')[:10]}")
        if st.button("Remove Selected"):
            remove_selected_calendar_event()
    else:
        st.caption("Click an event in the calendar to select it.")

    st.subheader("Add Event")
    with st.form("add_calendar_event"):
        meal_choice = st.selectbox("Meal", [meal["title"] for meal in st.session_state.meals])
        event_date = st.date_input("Date")
        submitted = st.form_submit_button("Add")
        if submitted:
            create_calendar_event(meal_choice, event_date)
            st.rerun()
else:
    st.title("Pantry")
    st.write("Manage your pantry items here.")
    # button to add new pantry items
    if st.button("Add Item"):
        pass
    # list of ingredients user has using cookie-based login using streamlit-authenticator
    edited_ingredients = st.data_editor(st.session_state.ingredients, key="edited_ingredients", num_rows="dynamic")
