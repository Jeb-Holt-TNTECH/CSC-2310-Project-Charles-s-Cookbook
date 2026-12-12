"""
+---------------------------------------------------------------------------+
|   Class: Pantry                                                           |
|   Author: David Wallace                                                   |
|   Last Updated: Tuesday, October 20th, 2026 9:27 AM CST                   |
|   Current Functionality:                                                  |
|       To keep track of what the user has in their pantry so that when they|
|       go to the store they don't need to repurchase ingredients unless    |
|       they are low on them. Also within this is all of the functions that | 
|       the user can use to see, edit, and add to the pantry.               |
|   Next Update:                                                            |
|       Correct formatting to match with current Ingredients.py file        |
|   Update 10/21/26:                                                        |
|       fixed formating issues as well as problems with original code       |
+---------------------------------------------------------------------------+
"""

import recipe, ingredients

class Pantry:
    def __init__(self, ingredients=None):
        if ingredients is None:
            self.ingredients = []
        else:
            self.ingredients = ingredients.copy()

    #function for having the user add ingredients to the pantry
    # +---------------------------------------------------------------------------+
    # |   Function: add_ingredient                                               |
    # |   Current Functionality:                                                 |
    # |       Adds an ingredient to the pantry.                                  |
    # +---------------------------------------------------------------------------+
    def add_ingredient(self, ingredient):
        self.ingredients.append(ingredient)

    #allows the user to view the pantry
    # +---------------------------------------------------------------------------+
    # |   Function: view_pantry                                                  |
    # |   Current Functionality:                                                 |
    # |       Displays the current pantry contents.                              |
    # +---------------------------------------------------------------------------+
    def view_pantry(self):
        if len(self.ingredients) == 0:
            print("Pantry is empty.")
            return

        print("Pantry:")
        for ingredient in self.ingredients:
            print(
                f"- {ingredient.name} "
            )

    #removes what ingredient the user wants to remove from the pantry
    # +---------------------------------------------------------------------------+
    # |   Function: remove_ingredient                                            |
    # |   Current Functionality:                                                 |
    # |       Removes an ingredient by name.                                     |
    # +---------------------------------------------------------------------------+
    def remove_ingredient(self, name):
        for ingredient in self.ingredients:
            if ingredient.name.lower() == name.lower():
                self.ingredients.remove(ingredient)
                return


    # +---------------------------------------------------------------------------+
    # |   Function: missing_ingredients                                          |
    # |   Current Functionality:                                                 |
    # |       Returns recipe ingredients whose names are absent from the         |
    # |       pantry.                                                            |
    # +---------------------------------------------------------------------------+
    def missing_ingredients(self, recipe):
        names = {i.name.strip().casefold() for i in self.ingredients}
        return [i for i in recipe.ingredients if i.name.strip().casefold() not in names]

    # +---------------------------------------------------------------------------+
    # |   Function: check_already_have                                           |
    # |   Current Functionality:                                                 |
    # |       Checks the pantry for ingredients required by a recipe.            |
    # +---------------------------------------------------------------------------+
    def check_already_have(self, recipe):
        return not self.missing_ingredients(recipe)

    # +---------------------------------------------------------------------------+
    # |   Function: fill_pantry                                                  |
    # |   Current Functionality:                                                 |
    # |       Transfers shopping list ingredients into the pantry.               |
    # +---------------------------------------------------------------------------+
    def fill_pantry(self, shopping_list):
        if not shopping_list.ingredients:
            return "Your shopping list is currently empty."
        self.ingredients.extend(shopping_list.ingredients)
        shopping_list.ingredients.clear()
        return "Shopping list ingredients moved to pantry."

    # +---------------------------------------------------------------------------+
    # |   Function: add_custom_item                                              |
    # |   Current Functionality:                                                 |
    # |       Creates and adds a custom pantry ingredient.                       |
    # +---------------------------------------------------------------------------+
    def add_custom_item(self, name, quantity, measurement, category="Other"):
        new_id = -1

        custom_item = ingredients.Ingredients(
            new_id,
            name,
            quantity,
            measurement,
            category
        )

        self.add_ingredient(custom_item)