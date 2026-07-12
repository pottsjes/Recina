import pandas as pd

MEALS = [
    {
        "title": "Caesar Salad",
        "description": "A delicious Caesar salad with romaine lettuce and croutons.",
        "ingredients": [
            {"Ingredient": "Romaine Lettuce", "Quantity": 1, "Unit": "head"},
            {"Ingredient": "Croutons", "Quantity": 0.5, "Unit": "cup"},
        ]
    },
    {
        "title": "Beef Bulgogi Rice Bowl",
        "description": "A hearty bowl of beef Bulgogi with steamed rice.",
        "ingredients": [
            {"Ingredient": "Beef", "Quantity": 1, "Unit": "lb"},
            {"Ingredient": "Rice", "Quantity": 2, "Unit": "cups"},
        ]
    },
    {
        "title": "Chicken Fajitas",
        "description": "Delicious chicken fajitas with peppers and onions.",
        "ingredients": [
            {"Ingredient": "Chicken Breast", "Quantity": 1, "Unit": "lb"},
            {"Ingredient": "Bell Peppers", "Quantity": 2, "Unit": "count"},
            {"Ingredient": "Onions", "Quantity": 1, "Unit": "count"},
        ]
    },
    {
        "title": "Beef Stir Fry",
        "description": "A flavorful stir fry with beef and vegetables.",
        "ingredients": [
            {"Ingredient": "Beef", "Quantity": 1, "Unit": "lb"},
            {"Ingredient": "Broccoli", "Quantity": 1, "Unit": "head"},
        ]
    },
    {
        "title": "Paella",
        "description": "A traditional Spanish rice dish with saffron and seafood.",
        "ingredients": [
            {"Ingredient": "Rice", "Quantity": 2, "Unit": "cups"},
            {"Ingredient": "Saffron", "Quantity": 1, "Unit": "pinch"},
        ]
    }
]

MEAL_EVENTS = [
    {
        "title": "Caesar Salad",
        "start": "2026-07-05T00:00:00",
        "resourceId": "a",
    },
    {
        "title": "Beef Bulgogi Rice Bowl",
        "start": "2026-07-12T00:00:00",
        "resourceId": "b",
    },
    {
        "title": "Chicken Fajitas",
        "start": "2026-07-20T00:00:00",
        "resourceId": "c",
    },
    {
        "title": "Beef Bulgogi Rice Bowl",
        "start": "2026-07-26T00:00:00",
        "resourceId": "d",
    },
    {
        "title": "Beef Stir Fry",
        "start": "2026-08-02T00:00:00",
        "resourceId": "e",
    },
    {
        "title": "Paella",
        "start": "2026-08-09T00:00:00",
        "resourceId": "f",
    },
]

INGREDIENTS = pd.DataFrame([
    {"Ingredient": "Chicken Breast", "Quantity": 5, "Unit": "lbs"},
    {"Ingredient": "Rice", "Quantity": 2, "Unit": "lbs"},
    {"Ingredient": "Romaine Lettuce", "Quantity": 1, "Unit": "head"},
    {"Ingredient": "Tomatoes", "Quantity": 3, "Unit": "count"}
])
