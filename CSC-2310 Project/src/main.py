"""The Glossary of Charles — curses application.
Original authors: Miguel Melchor, Jeb Holt, David Wallace.
"""
import curses
import json
import math
from copy import deepcopy
from pathlib import Path
import recipe, ingredients, nutrients, pantry, shopping_list, cookbook, meal_plan, ui

DATA_FILE = Path(__file__).resolve().parent.parent / 'data' / 'cookbook_sample_data.json'


# +---------------------------------------------------------------------------+
# |   Function: text                                                         |
# |   Current Functionality:                                                 |
# |       Requests a nonempty string from the user.                          |
# +---------------------------------------------------------------------------+
def text(s, prompt):
    while True:
        value = ui.get_input(s, prompt)
        if value:
            return value
        ui.show_message(s, 'Please enter a value.')


# +---------------------------------------------------------------------------+
# |   Function: number                                                       |
# |   Current Functionality:                                                 |
# |       Requests a finite number that meets the minimum value.             |
# +---------------------------------------------------------------------------+
def number(s, prompt, integer=False, minimum=0):
    while True:
        try:
            value = (int if integer else float)(ui.get_input(s, prompt))
            if math.isfinite(value) and value >= minimum:
                return value
        except (ValueError, OverflowError):
            pass
        ui.show_message(s, f'Enter a valid number of at least {minimum}.')


# +---------------------------------------------------------------------------+
# |   Function: choose                                                       |
# |   Current Functionality:                                                 |
# |       Displays objects using their labels and returns the selected       |
# |       index.                                                             |
# +---------------------------------------------------------------------------+
def choose(s, title, objects, label):
    if not objects:
        ui.show_message(s, 'No items available.')
        raise ui.Cancelled()
    index = ui.display_menu(s, title, [label(x) for x in objects]+['Back'])
    if index is None or index == len(objects):
        raise ui.Cancelled()
    return index


# +---------------------------------------------------------------------------+
# |   Function: menu                                                         |
# |   Current Functionality:                                                 |
# |       Displays actions repeatedly and handles cancellation of an         |
# |       action.                                                            |
# +---------------------------------------------------------------------------+
def menu(s, title, actions):
    while True:
        index = ui.display_menu(s, title, [name for name, _ in actions]+['Back' if title != 'The Glossary of Charles' else 'Exit'])
        if index is None or index == len(actions):
            return
        try:
            actions[index][1]()
        except ui.Cancelled:
            pass


# +---------------------------------------------------------------------------+
# |   Function: ingredient_label                                             |
# |   Current Functionality:                                                 |
# |       Formats an ingredient with its quantity, measurement and           |
# |       category.                                                          |
# +---------------------------------------------------------------------------+
def ingredient_label(i):
    return f'{i.quantity} {i.measurement} {i.name} [{i.category}]'


# +---------------------------------------------------------------------------+
# |   Function: new_ingredient                                               |
# |   Current Functionality:                                                 |
# |       Requests ingredient information and creates an Ingredients         |
# |       object.                                                            |
# +---------------------------------------------------------------------------+
def new_ingredient(s):
    return ingredients.Ingredients(-1, text(s, 'Ingredient name:'), number(s, 'Quantity:', minimum=0.000001), text(s, 'Measurement:'), text(s, 'Category:'))


# +---------------------------------------------------------------------------+
# |   Function: edit_ingredient                                              |
# |   Current Functionality:                                                 |
# |       Collects replacement values before updating the existing           |
# |       ingredient.                                                        |
# +---------------------------------------------------------------------------+
def edit_ingredient(s, item):
    updated = new_ingredient(s)
    item.name, item.quantity, item.measurement, item.category = updated.name, updated.quantity, updated.measurement, updated.category


# +---------------------------------------------------------------------------+
# |   Function: pick_recipe                                                  |
# |   Current Functionality:                                                 |
# |       Allows the user to select a recipe from the cookbook.              |
# +---------------------------------------------------------------------------+
def pick_recipe(s, book):
    return book.recipes[choose(s, 'Select recipe', book.recipes, lambda r: r.name)]


# +---------------------------------------------------------------------------+
# |   Function: recipe_lines                                                 |
# |   Current Functionality:                                                 |
# |       Formats recipe details, directions and nutrition for display.      |
# +---------------------------------------------------------------------------+
def recipe_lines(r):
    return [f'Region: {r.region}', f'Food type: {r.type}', f'Diets: {", ".join(r.diet)}', f'Servings: {r.servings}', '', 'Ingredients:', *[ingredient_label(i) for i in r.ingredients], '', 'Directions:', *[f'{i}. {step}' for i, step in enumerate(r.directions, 1)], '', 'Nutrition (as recorded):', *[f'{label}: {r.nutrition.get_nut(key)}' for label,key in nutrients.nutrition_attributes.items()]]


# +---------------------------------------------------------------------------+
# |   Function: view_recipe                                                  |
# |   Current Functionality:                                                 |
# |       Displays the selected recipe in a scrollable list.                 |
# +---------------------------------------------------------------------------+
def view_recipe(s, r):
    ui.display_list(s, r.name, recipe_lines(r))


# +---------------------------------------------------------------------------+
# |   Function: directions                                                   |
# |   Current Functionality:                                                 |
# |       Collects directions until the user enters STOP or a blank value.   |
# +---------------------------------------------------------------------------+
def directions(s):
    steps = [text(s, 'First direction:')]
    while True:
        step = ui.get_input(s, 'Next direction (blank or STOP to finish):')
        if not step or step.upper() == 'STOP':
            return steps
        steps.append(step)


# +---------------------------------------------------------------------------+
# |   Function: diets                                                        |
# |   Current Functionality:                                                 |
# |       Converts comma separated diet information into a list.             |
# +---------------------------------------------------------------------------+
def diets(s):
    return [x.strip() for x in ui.get_input(s, 'Diets (comma separated, blank for none):').split(',') if x.strip()]


# +---------------------------------------------------------------------------+
# |   Function: edit_nutrition                                               |
# |   Current Functionality:                                                 |
# |       Allows the user to select and update individual nutrition values.  |
# +---------------------------------------------------------------------------+
def edit_nutrition(s, n):
    keys = list(nutrients.nutrition_attributes)
    while True:
        i = ui.display_menu(s, 'Nutrition', [f'{k}: {n.get_nut(nutrients.nutrition_attributes[k])}' for k in keys]+['Back'])
        if i is None or i == len(keys):
            return
        n.set_nut(nutrients.nutrition_attributes[keys[i]], number(s, f'New {keys[i]} amount:'))


# +---------------------------------------------------------------------------+
# |   Function: ingredient_menu                                              |
# |   Current Functionality:                                                 |
# |       Allows the user to view, add, edit and remove recipe ingredients.  |
# +---------------------------------------------------------------------------+
def ingredient_menu(s, items):
    ##-- Returns the index of a selected ingredient --##
    def pick():
        return choose(s, 'Select ingredient', items, ingredient_label)
    menu(s, 'Ingredients', [('View ingredients', lambda: ui.display_list(s, 'Ingredients', map(ingredient_label, items))), ('Add ingredient', lambda: items.append(new_ingredient(s))), ('Edit ingredient', lambda: edit_ingredient(s, items[pick()])), ('Remove ingredient', lambda: items.pop(pick()))])


# +---------------------------------------------------------------------------+
# |   Function: edit_recipe                                                  |
# |   Current Functionality:                                                 |
# |       Displays the available fields that can be edited in a recipe.      |
# +---------------------------------------------------------------------------+
def edit_recipe(s, r):
    menu(s, f'Edit {r.name}', [('Name', lambda: r.set_name(text(s, 'New name:'))), ('Ingredients', lambda: ingredient_menu(s, r.ingredients)), ('Directions', lambda: r.set_directions(directions(s))), ('Food type', lambda: r.set_type(text(s, 'New food type:'))), ('Servings', lambda: r.set_servings(number(s, 'New servings:', True, 1))), ('Nutrition', lambda: edit_nutrition(s, r.nutrition)), ('Region', lambda: r.set_region(text(s, 'New region:'))), ('Diets', lambda: r.set_diets(diets(s)))])


# +---------------------------------------------------------------------------+
# |   Function: create_recipe                                                |
# |   Current Functionality:                                                 |
# |       Collects recipe information and adds a new recipe with a unique    |
# |       ID.                                                                |
# +---------------------------------------------------------------------------+
def create_recipe(s, book):
    name = text(s, 'Recipe name:')
    region = text(s, 'Region:')
    kind = text(s, 'Food type:')
    diet = diets(s)
    servings = number(s, 'Servings:', True, 1)
    items = [new_ingredient(s)]
    while ui.display_menu(s, 'Add another ingredient?', ['Yes', 'No']) == 0:
        items.append(new_ingredient(s))
    steps = directions(s)
    nutrition = nutrients.Nutrition()
    if ui.display_menu(s, 'Enter nutrition now?', ['Yes', 'No']) == 0:
        edit_nutrition(s, nutrition)
    book.recipes.append(recipe.Recipe(max((r.id for r in book.recipes), default=0)+1, name, region, kind, diet, servings, items, steps, nutrition))
    ui.show_message(s, 'Recipe created.')


# +---------------------------------------------------------------------------+
# |   Function: adjust_servings                                              |
# |   Current Functionality:                                                 |
# |       Scales ingredient quantities on a copy of the selected recipe.     |
# +---------------------------------------------------------------------------+
def adjust_servings(s, book):
    r = deepcopy(pick_recipe(s, book))
    if r.servings <= 0:
        ui.show_message(s, 'Original serving count must be positive.')
        return
    count = number(s, 'Desired servings:', True, 1)
    ratio = count / r.servings
    for item in r.ingredients:
        item.quantity = round(item.quantity * ratio, 4)
    r.servings = count
    view_recipe(s, r)


# +---------------------------------------------------------------------------+
# |   Function: recipe_menu                                                  |
# |   Current Functionality:                                                 |
# |       Provides access to the cookbook operations.                        |
# +---------------------------------------------------------------------------+
def recipe_menu(s, book, shopping, pantry_obj):
    ##-- Filters recipes by region or diet and displays a selected match --##
    def filter_recipes():
        mode = ui.display_menu(s, 'Filter recipes by', ['Region', 'Diet', 'Back'])
        if mode not in (0, 1):
            return
        values = sorted({v for r in book.recipes for v in ([r.region] if mode == 0 else r.diet)})
        value = values[choose(s, 'Choose filter', values, str)]
        matches = [r for r in book.recipes if value in ([r.region] if mode == 0 else r.diet)]
        view_recipe(s, matches[choose(s, 'Matching recipes', matches, lambda r: r.name)])
    ##-- Finds recipes containing the entered name fragment --##
    def search():
        query = text(s, 'Recipe name contains:').casefold()
        matches = [r for r in book.recipes if query in r.name.casefold()]
        view_recipe(s, matches[choose(s, 'Search results', matches, lambda r: r.name)])
    ##-- Adds ingredients from a selected recipe to the shopping list --##
    def add_recipe():
        r = pick_recipe(s, book)
        shopping.add_recipe(deepcopy(r), pantry_obj)
        ui.show_message(s, 'Missing ingredients added to shopping list.')
    menu(s, "Charles' Recipes", [('View all recipes', lambda: ui.display_list(s, 'Recipes', [r.name for r in book.recipes])), ('Select a recipe', lambda: view_recipe(s, pick_recipe(s, book))), ('Sort / filter recipes', filter_recipes), ('Edit a recipe', lambda: edit_recipe(s, pick_recipe(s, book))), ('Create a recipe', lambda: create_recipe(s, book)), ('Adjust servings', lambda: adjust_servings(s, book)), ('Search recipes', search), ('Add recipe to shopping list', add_recipe)])


# +---------------------------------------------------------------------------+
# |   Function: categorized                                                  |
# |   Current Functionality:                                                 |
# |       Groups ingredients by category for display.                        |
# +---------------------------------------------------------------------------+
def categorized(s, title, items):
    lines = []
    for category in sorted({i.category for i in items}):
        lines.extend([category+':', *[ingredient_label(i) for i in items if i.category == category], ''])
    ui.display_list(s, title, lines)


# +---------------------------------------------------------------------------+
# |   Function: shopping_menu                                                |
# |   Current Functionality:                                                 |
# |       Provides access to shopping list operations.                       |
# +---------------------------------------------------------------------------+
def shopping_menu(s, shopping, book, pantry_obj):
    items = shopping.ingredients
    ##-- Returns the index of a selected ingredient --##
    def pick():
        return choose(s, 'Select ingredient', items, ingredient_label)
    ##-- Adds ingredients from a selected recipe to the shopping list --##
    def add_recipe():
        shopping.add_recipe(deepcopy(pick_recipe(s, book)), pantry_obj)
        ui.show_message(s, 'Missing ingredients added.')
    menu(s, 'Shopping List', [('View shopping list', lambda: ui.display_list(s, 'Shopping List', map(ingredient_label, items))), ('Add ingredient / custom item', lambda: shopping.add_ingredient(new_ingredient(s))), ('Remove ingredient', lambda: items.pop(pick())), ('Edit ingredient', lambda: edit_ingredient(s, items[pick()])), ('View by category', lambda: categorized(s, 'Shopping by category', items)), ('Add recipe', add_recipe)])


# +---------------------------------------------------------------------------+
# |   Function: pantry_menu                                                  |
# |   Current Functionality:                                                 |
# |       Provides access to pantry operations.                              |
# +---------------------------------------------------------------------------+
def pantry_menu(s, pantry_obj, shopping, book):
    items = pantry_obj.ingredients
    ##-- Returns the index of a selected ingredient --##
    def pick():
        return choose(s, 'Select pantry item', items, ingredient_label)
    ##-- Confirms and transfers shopping list items into the pantry --##
    def fill():
        if ui.display_menu(s, 'Move all shopping items to pantry?', ['Yes', 'No']) == 0:
            ui.show_message(s, pantry_obj.fill_pantry(shopping))
    ##-- Checks which ingredient names are missing for a selected recipe --##
    def check():
        r = pick_recipe(s, book)
        missing = pantry_obj.missing_ingredients(r)
        ui.display_list(s, r.name, ['Missing ingredients (by name):', *map(ingredient_label, missing)] if missing else ['All required ingredient names are present.'])
    menu(s, 'Pantry', [('View pantry', lambda: ui.display_list(s, 'Pantry', map(ingredient_label, items))), ('Add ingredient', lambda: pantry_obj.add_ingredient(new_ingredient(s))), ('Remove ingredient', lambda: items.pop(pick())), ('Fill pantry from shopping list', fill), ('Check already have', check), ('Edit ingredient', lambda: edit_ingredient(s, items[pick()])), ('View by category', lambda: categorized(s, 'Pantry by category', items)), ('View available recipes', lambda: ui.display_list(s, 'Available recipes (by ingredient name)', [r.name for r in book.recipes if not pantry_obj.missing_ingredients(r)]))])


# +---------------------------------------------------------------------------+
# |   Function: meal_plan_menu                                               |
# |   Current Functionality:                                                 |
# |       Provides access to weekly and daily meal planning operations.      |
# +---------------------------------------------------------------------------+
def meal_plan_menu(s, plan, book):
    ##-- Allows the user to select a day of the week --##
    def day():
        return plan.DAYS[choose(s, 'Select day', plan.DAYS, str)]
    ##-- Displays full recipe information for meals planned on a selected day --##
    def view_day():
        d = day()
        recipes = plan.recipes_for(d)

        if not recipes:
            ui.show_message(s, 'No meals planned.')
            return

        lines = []

        for index, r in enumerate(recipes, start=1):
            lines.append(f'Recipe {index}: {r.name}')
            lines.extend(recipe_lines(r))
            lines.extend(['', '-' * 30, ''])

        ui.display_list(s, d, lines)
    ##-- Adds a selected recipe to the chosen day --##
    def add():
        d = day()
        plan.add_to_plan(d, pick_recipe(s, book))
    ##-- Removes a selected recipe from the chosen day --##
    def remove():
        d = day()
        index = choose(s, d, plan.recipes_for(d), lambda r: r.name)
        plan.remove_from_plan(d, index)
    menu(s, 'Meal Plan', [('View week', lambda: ui.display_list(s, 'Weekly Meal Plan', plan.view_week())), ('View day', view_day), ('Add recipe to plan', add), ('Remove recipe from day', remove)])


# +---------------------------------------------------------------------------+
# |   Function: main_menu                                                    |
# |   Current Functionality:                                                 |
# |       Provides access to the four main sections of the program.          |
# +---------------------------------------------------------------------------+
def main_menu(s, book, shopping, pantry_obj, plan):
    menu(s, 'The Glossary of Charles', [('Recipes', lambda: recipe_menu(s, book, shopping, pantry_obj)), ('Shopping List', lambda: shopping_menu(s, shopping, book, pantry_obj)), ('Pantry', lambda: pantry_menu(s, pantry_obj, shopping, book)), ('Meal Plan', lambda: meal_plan_menu(s, plan, book))])


# +---------------------------------------------------------------------------+
# |   Function: load_cookbook                                                |
# |   Current Functionality:                                                 |
# |       Reads the JSON dataset and creates recipe, ingredient and          |
# |       nutrition objects.                                                 |
# +---------------------------------------------------------------------------+
def load_cookbook():
    with DATA_FILE.open(encoding='utf-8') as file:
        data = json.load(file)
    recipes = []
    for d in data['cookbook']['recipes']:
        items = [ingredients.Ingredients(i['ingredient_id'], i['name'], i['quantity'], i['measurement'], i['category']) for i in d['ingredients']]
        n = nutrients.Nutrition()
        for key, value in d['nutrition'].items():
            if key in nutrients.nut_att_2:
                n.set_nut(nutrients.nut_att_2[key], value)
        recipes.append(recipe.Recipe(d['recipe_id'], d['name'], d['region'], d['type_of_food'], d['diet'], d['servings'], items, d['directions'], n))
    return cookbook.Cookbook(recipes)


# +---------------------------------------------------------------------------+
# |   Function: main                                                         |
# |   Current Functionality:                                                 |
# |       Initializes curses and the application objects before opening the  |
# |       main menu.                                                         |
# +---------------------------------------------------------------------------+
def main(stdscr):
    try:
        curses.curs_set(0)
    except curses.error:
        pass
    stdscr.keypad(True)
    book = load_cookbook()
    shopping = shopping_list.Shopping_List([ingredients.Ingredients(0, 'Flour', 4, 'Cups', 'None')])
    pantry_obj = pantry.Pantry([ingredients.Ingredients(0, name, qty, unit, 'None') for name, qty, unit in [('Chicken Breast', 12, 'oz'), ('Olive Oil', 2, 'tbsp'), ('Cucumber', 1, 'cup'), ('Feta Cheese', .5, 'cup')]])
    main_menu(stdscr, book, shopping, pantry_obj, meal_plan.MealPlan())


if __name__ == '__main__':
    curses.wrapper(main)
