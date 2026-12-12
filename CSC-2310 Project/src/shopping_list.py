"""
+---------------------------------------------------------------------------+
|   Class: Shopping List                                                    |
|   Author: Jeb Holt                                                        |
|   Last Updated: Tuesday, October 20th, 2026 8:06 AM CST                   |
|   Current Functionality:                                                  |
|       
|   Next Update:                                                            |
|       No new major functions planned                                      |
+---------------------------------------------------------------------------+
"""

from ingredients import Ingredients
from copy import deepcopy

class Shopping_List:
    def __init__(self,ingredients=None):
        if ingredients is None:
            self.ingredients = []
        else:
            self.ingredients = ingredients.copy()                               #list of ingredients

    # +---------------------------------------------------------------------------+
    # |   Function: view_list                                                    |
    # |   Current Functionality:                                                 |
    # |       Displays the ingredients currently in the shopping list.           |
    # +---------------------------------------------------------------------------+
    def view_list(self):
        if len(self.ingredients) == 0:
            print("Shopping list is empty.")
            return

        print("Shopping List:")
        for ingredient in self.ingredients:
            print(f"- {ingredient.quantity} {ingredient.measurement} {ingredient.name}")

    # +---------------------------------------------------------------------------+
    # |   Function: edit_ingredient                                              |
    # |   Current Functionality:                                                 |
    # |       Updates the matching ingredient with replacement values.           |
    # +---------------------------------------------------------------------------+
    def edit_ingredient(self, name, new_name, new_quantity, new_measurement):
        for ingredient in self.ingredients:
            if ingredient.name == name:
                ingredient.name = new_name
                ingredient.quantity = new_quantity
                ingredient.measurement = new_measurement
                return

    # +---------------------------------------------------------------------------+
    # |   Function: add_ingredient                                               |
    # |   Current Functionality:                                                 |
    # |       Adds an ingredient to the shopping list.                           |
    # +---------------------------------------------------------------------------+
    def add_ingredient(self,ingredient):
        self.ingredients.append(ingredient)

    # +---------------------------------------------------------------------------+
    # |   Function: remove_ingredient                                            |
    # |   Current Functionality:                                                 |
    # |       Removes an ingredient by name.                                     |
    # +---------------------------------------------------------------------------+
    def remove_ingredient(self, name):
        for ingredient in self.ingredients:
            if ingredient.name == name:
                self.ingredients.remove(ingredient)
                return
            
    # +---------------------------------------------------------------------------+
    # |   Function: add_recipe                                                   |
    # |   Current Functionality:                                                 |
    # |       Adds recipe ingredients while accounting for pantry ingredient     |
    # |       names.                                                             |
    # +---------------------------------------------------------------------------+
    def add_recipe(self, recipe, pantry=None):
        for ingredient in recipe.ingredients:

            already_have = False

            if pantry is not None:
                for pantry_item in pantry.ingredients:
                    if ingredient.name.lower().strip() == pantry_item.name.lower().strip():
                        already_have = True
                        break

            if not already_have:
                self.add_ingredient(deepcopy(ingredient))

    # +---------------------------------------------------------------------------+
    # |   Function: add_custom_item                                              |
    # |   Current Functionality:                                                 |
    # |       Creates and adds a custom ingredient.                              |
    # +---------------------------------------------------------------------------+
    def add_custom_item(self, name, quantity, measurement, category="Other"):
        new_id = -1
    
        custom_item = Ingredients(
            new_id,
            name,
            quantity,
            measurement,
            category
        )
    
        self.add_ingredient(custom_item)

    # +---------------------------------------------------------------------------+
    # |   Function: view_by_category                                             |
    # |   Current Functionality:                                                 |
    # |       Displays shopping list ingredients grouped by category.            |
    # +---------------------------------------------------------------------------+
    def view_by_category(self):
        if len(self.ingredients) == 0:
            print("Shopping list is empty.")
            return

        categories = {}

        for ingredient in self.ingredients:
            category = ingredient.get_category()

            if category not in categories:
                categories[category] = []

            categories[category].append(ingredient)

        for category in sorted(categories):
            print(f"\n{category}:")

            for ingredient in categories[category]:
                print(
                    f"- {ingredient.quantity} "
                    f"{ingredient.measurement} "
                    f"{ingredient.name}"
                )


