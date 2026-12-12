# Chef Charles' Cookbook

## Running the Program
**Required libraries**
Install curses
```bash
pip install windows-curses
```
(Note: curses is already installed on macOS and Linux systems. Windows users must install curses)

**Run from Root Directory:**
```bash
python ./src/main.py
```

## Project Information
Created and designed by Jeb Holt, David Wallace, and Miguel Melchor
Github repository link: https://github.com/tntechcsc/csc-2310-semester-project-semester-project-group-5 

## Program Descripion

Our project is a Cookbook app with a shopping list element for the recipes included. It allows users to look at 
various recipes for different dishes. The program supports creating custom recipes, allowing the user to 
manually input a recipe and its information for future reference. Users can also create a shopping list, which 
will allow the user to select a recipe of their choice, then add all of its ingredients to a cohesive list for later use. 
Users can add ingredients from as many recipes as they want. The program will keep track of ingredient 
amounts and combine like ingredients for clarity. Users can edit a created shopping list by removing items as 
they purchase them. Users will also be able to sort recipes by parameters such as region, diet, nutritional 
information, and type of food. 
 
Users will be able to create a personal ‘pantry’ of ingredients they already have. Items can be added, edited to 
change amounts, and removed when they run out. When creating a shopping list, the pantry will be cross -
referenced for items already in possession, so they are not added if the user already has them. Users will also 
be able to create a meal plan based on the recipes included in the program. Users can set what days they will 
be making certain recipes and at what times.

### Features

 - Provide a list of recipes from various countries/regions 
 - Add, edit, and remove recipes 
 - View a created shopping list 
 - Add recipe ingredients to their shopping list 
 - Combine ingredient amounts in shopping list 
 - Edit and remove items from a shopping list 
 - Provide the necessary ingredients list and directions for chosen recipes 
 - Sort/filter recipes based on dietary restriction, country of origin, etc.  
 - Create a pantry of available items 
 - Add, edit, and remove items from pantry 
 - Cross-reference pantry when creating shopping list 
 - Create a meal plan based on recipes 
 - Set certain days that recipes will be made

The complete list of planned features is available in the `user_stories.md` document.

## Data

Our program uses data taken from user-generated and pre-installed food recipes. The dataset 
includes the name of the dish, what diet it belongs to, what region it comes from, ingredients 
needed, directions for creating the dish, and nutritional information. Data also includes a 
shopping list of ingredients and individual ingredients in a pantry.

### Cookbook and Recipe Excerpt

```json
{
  "cookbook": {
    "recipes": [
      {
        "recipe_id": 1,
        "name": "Greek Chicken Salad",
        "region": "Greece",
        "type_of_food": "Main Dish",
        "diet": [
          "Keto",
          "Gluten-Free"
        ],
        "servings": 2,
        "ingredients": [
          {
            "ingredient_id": 1,
            "name": "Chicken Breast",
            "quantity": 12,
            "measurement": "oz",
            "category": "Meat"
          },
          {
            "ingredient_id": 2,
            "name": "Olive Oil",
            "quantity": 2,
            "measurement": "tbsp",
            "category": "Oil"
          },
          {
            "ingredient_id": 3,
            "name": "Cucumber",
            "quantity": 1,
            "measurement": "cup",
            "category": "Produce"
          },
          {
            "ingredient_id": 4,
            "name": "Feta Cheese",
            "quantity": 0.5,
            "measurement": "cup",
            "category": "Dairy"
          }
        ],
        "directions": [
          "Season and cook the chicken until fully cooked.",
          "Chop the cucumber and other vegetables.",
          "Combine the vegetables, chicken, and feta cheese.",
          "Add olive oil and dressing ingredients before serving."
        ],
        "nutrition": {
          "calories_kcal": 510,
          "protein_g": 42.5,
          "fat_g": 35.4,
          "carbohydrates_g": 6.1,
          "fiber_g": 1.6,
          "sodium_mg": 840
        }
        
      }
    ]
  }
}
```

For the recipe data, each recipe contains general information such as name, region of origin, and 
directions. Also included is nutritional information from each of the ingredients included in the 
recipe.

### Shopping List Excerpt

```json
"shopping_list": {
    "recipes": [
      "Greek Chicken Salad",
      "Spaghetti and Meat Sauce"
    ],
    "ingredients": [
      {
        "ingredient_id": 1,
        "name": "Chicken Breast",
        "quantity_needed": 12,
        "quantity_in_pantry": 0,
        "quantity_to_buy": 12,
        "measurement": "oz",
        "category": "Meat",
        "recipes": [
          "Greek Chicken Salad"
        ],
        "custom_item": false,
        "purchased": false
      },
      {
        "ingredient_id": 5,
        "name": "Spaghetti",
        "quantity_needed": 16,
        "quantity_in_pantry": 0,
        "quantity_to_buy": 16,
        "measurement": "oz",
        "category": "Grains",
        "recipes": [
          "Spaghetti and Meat Sauce"
        ],
        "custom_item": false,
        "purchased": false
      },
      {
        "ingredient_id": 6,
        "name": "Ground Beef",
        "quantity_needed": 1,
        "quantity_in_pantry": 0,
        "quantity_to_buy": 1,
        "measurement": "lb",
        "category": "Meat",
        "recipes": [
          "Spaghetti and Meat Sauce"
        ],
        "custom_item": false,
        "purchased": true
      }
    ]
  },
```

For the shopping list data, one list is composed of at least one Ingredient class item. Each ingredient has a quantity 
and recipe it is tied to. Shopping list items can be removed when the user deems them purchased

### Ingredients Excerpt

```json
"ingredients": [
      {
        "ingredient_id": 2,
        "name": "Olive Oil",
        "quantity": 10,
        "measurement": "tbsp",
        "category": "Oil"
      },
      {
        "ingredient_id": 3,
        "name": "Cucumber",
        "quantity": 2,
        "measurement": "cups",
        "category": "Produce"
      },
      {
        "ingredient_id": 4,
        "name": "Feta Cheese",
        "quantity": 1,
        "measurement": "cup",
        "category": "Dairy"
      }
]
```

Each ingredient contains an internal ID, along with name, quantity, measurement, and category

### Pantry Excerpt

```json
"pantry": {
    "ingredients": [
      {
        "ingredient_id": 2,
        "name": "Olive Oil",
        "quantity": 10,
        "measurement": "tbsp",
        "category": "Oil"
      },
      {
        "ingredient_id": 3,
        "name": "Cucumber",
        "quantity": 2,
        "measurement": "cups",
        "category": "Produce"
      },
      {
        "ingredient_id": 4,
        "name": "Feta Cheese",
        "quantity": 1,
        "measurement": "cup",
        "category": "Dairy"
      }
    ]
}
```

The  pantry  will  have  a  list  of  ingredient  objects  which  will  fill  the  pantry.  It  will  have  attributes  such  as  name, 
quantity, measurement, and category. These things will make it easier to sort through your list of items you have 
so that you can make sure you don’t repeat ingredients.

### Meal Plan Excerpt

```json
"meal_plan": {
    "week": [
      {
        "day": "Monday",
        "meals": [
          {
            "recipe_id": 3,
            "recipe": "Vegetable Stir Fry"
          }
        ]
      },
      {
        "day": "Wednesday",
        "meals": [
          {
            "recipe_id": 1,
            "recipe": "Greek Chicken Salad"
          }
        ]
      }
    ]
}
```

Lastly, we have a meal plan functionality. Within the meal plan, you will see the day and the meals in the given day. 
The meals in the given day will be a list of recipe objects chosen by the user. These pieces of information are designed to help 
with diet plans and general meal planning for life.

## Program Structure

![Charles' Class Diagram](./design/class_diagram.png)

Our program has 8 major classes. The Cookbook class is what the user will be interacting with in order to access 
their recipes. One cookbook is composed of at least one recipe. The Recipe class represents the different recipes the 
user can create in the program. Each recipe contains a list of Ingredient type objects and Nutrition class information 
gathered from the ingredients included. The Nutrition class represents information such as calories and protein 
content. Recipes contain the total nutritional value of all its ingredients put together. Individual ingredients contain 
their own nutrition information. The Ingredient class represents the ingredients being used. Ingredients can belong 
to a recipe as a list of ingredients, a shopping list, and a pantry. The Pantry class represents the collection of 
ingredients the user already has. A pantry is composed of multiple ingredients, which can be added, edited, and 
removed by the user. The Shopping_List class represents a list of ingredients the user can create to use when 
purchasing ingredients. Shopping lists are composed of ingredients, which can be correlated with ingredients 
already in the user’s pantry to prevent purchasing items the user already has. The Meal_Plan class represents 
weekly meal plans the user can create to plan out their meals. Meal plans can be edited to whatever day and time 
the user chooses. The Meal_Plan pulls recipe information from recipes and includes them on specific days.