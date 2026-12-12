"""
Class: cookbook
Author: Miguel Melchor
Last updated: 11-12-2026
Purpose: This is the cookbook class which the user will use to interact with the recipes.
"""

import ingredients, nutrients, recipe
from copy import deepcopy

# +---------------------------------------------------------------------------+
# |   Class: Cookbook                                                        |
# |   Current Functionality:                                                 |
# |       Maintains the collection of recipes and provides cookbook          |
# |       operations.                                                        |
# +---------------------------------------------------------------------------+
class Cookbook():
    def __init__(self, recipes):
        self.recipes = recipes  #this is a list of Recipe type objects
    
    """
    Function Name: display_recipes
    Purpose: Print out the names of every recipe in the cookbook in a numbered order
    Returns: VOID
    """
    # +---------------------------------------------------------------------------+
    # |   Function: display_recipes                                              |
    # |   Current Functionality:                                                 |
    # |       Prints the names of recipes in the cookbook.                       |
    # +---------------------------------------------------------------------------+
    def display_recipes(self):
        print("Here are all of the recipes in your cookbook: ")

        ##-- printing recipe names --##
        index = 1
        for recipe in self.recipes:
            print(f"{index}. {recipe.get_name()}")
            index += 1


    """
    Function Name: select_recipe
    Purpose: Allows the user to view a specific recipe's full information
    Returns: VOID
    """
    # +---------------------------------------------------------------------------+
    # |   Function: select_recipe                                                |
    # |   Current Functionality:                                                 |
    # |       Prompts the user to select a recipe by its displayed number.       |
    # +---------------------------------------------------------------------------+
    def select_recipe(self):

        user_input = input(f"\nSelect a recipe to view (1-{len(self.recipes)}) OR enter its name: ")

        ##-- checking if integer --##
        if user_input.isdigit():
            if int(user_input) <= len(self.recipes) and int(user_input) >= 1:     #checking if input is in the range of the recipes list

                self.recipes[int(user_input) - 1].view_recipe()     #grabbing the desired recipe object from the list, then calling its view method to print info

            else:
                print("No recipe with that index found in recipes list.")

        else:
            ##-- looping through recipe names --##
            found_match = False
            for recipe in self.recipes:
                if recipe.get_name() == user_input:
                    recipe.view_recipe()
                    found_match = True

            if found_match == False:
                print("\nNo recipe with that name found in recipes list.")

    
    """
    Function Name: sort_by
    Purpose: Displays recipes by user-entered parameters such as diet, nutritional info, and region
    Returns: VOID
    """
    # +---------------------------------------------------------------------------+
    # |   Function: sort_by                                                      |
    # |   Current Functionality:                                                 |
    # |       Provides recipe filtering using the requested attribute.           |
    # +---------------------------------------------------------------------------+
    def sort_by(self, filter):

        match filter.lower():

            case "region":
                user_input = input("What region would you like to search for? ")

                found = False

                for recipe in self.recipes:
                    if recipe.get_region().lower() == user_input.lower():
                        print(recipe.get_name())
                        found = True

                if found == False:
                    print("No recipes found from that region.")


            case "diet":
                user_input = input("What diet would you like to search for? ")

                found = False

                for recipe in self.recipes:
                    for diet in recipe.diet:
                        if diet.lower() == user_input.lower():
                            print(recipe.get_name())
                            found = True

                if found == False:
                    print("No recipes found for that diet.")


            case _:
                print("Invalid sorting option.")


    """
    Function Name: adjust_servings
    Purpose: Shows the user a recipe of their choosing with ingredient amounts adjusted for a chosen number of people. The user selects a recipe and enters the number
    of people they are cooking for. Function then changes ingredient amounts based on number of people entered without altering the original recipe.
    Returns: VOID
    """
    # +---------------------------------------------------------------------------+
    # |   Function: adjust_servings                                              |
    # |   Current Functionality:                                                 |
    # |       Allows the user to adjust ingredient amounts for a serving count.  |
    # +---------------------------------------------------------------------------+
    def adjust_servings(self):

        ###--- Selecting a Recipe ---###
        self.display_recipes()

        user_input = input(f"Which recipe would you like to see? Enter 1-{len(self.recipes)}): ")
        new_serving_size = int(input("How many servings do you want to make this recipe for? Enter an integer: "))     #getting new servings to adjust for
        
        recipe = deepcopy(self.recipes[int(user_input) - 1])     #grabbing the desired recipe object from the list

        ###--- Changing Ingredient Amounts ---###
        for ingredient in recipe.get_ingredients():

            new_quantity = ingredient.get_quantity() * new_serving_size / recipe.servings     #ingredient amounts will be multiplied by (serving size you want / base serving size)
            ingredient.set_quantity(new_quantity)

        ###--- Printing Updated Recipe ---###
        recipe.servings = new_serving_size
        recipe.view_recipe()

        #what if I added a multiplier to the recipe's ingredients and this function only changed the multiplier???????
            #put a pin on this maybe^


    """
    Function Name: create_recipe
    Purpose: Allows the user to create a custom recipe to add to the cookbook. User is asked for the recipe's attributes, then attributes are used to create
    a Recipe type object which is appended to the self.recipes list
    Returns: VOID
    """
    # +---------------------------------------------------------------------------+
    # |   Function: create_recipe                                                |
    # |   Current Functionality:                                                 |
    # |       Collects information and constructs a new recipe.                  |
    # +---------------------------------------------------------------------------+
    def create_recipe(self):
        ###--- ID ---###
        recipe_id = (len(self.recipes) + 1)

        ###--- Name ---###
        name = input("Enter the name of the recipe: ")

        ###--- Region ---###
        region = input("\nEnter the recipe's region of origin: ")

        ###--- Food Type ---###
        food_type = input("\nEnter what type of food this dish is (entree, appetizer, etc): ")

        ###--- Diet ---###
        diet = input("\nEnter the diet this recipe belongs to (Keto, Vegetarian, etc): ")

        ###--- Servings ---###
        servings = int(input("\nEnter the number of servings this recipe feeds: "))

        ###--- Ingredients ---###
        ingredient_list = []
        entering_ingredients = True
        print("ENTERING INGREDIENTS:\n")

        ##-- entering ingredients --##
        while entering_ingredients:

            ##-- creating new ingredient --##
            ingredient_name = input("Enter the ingredient's name: ")
            measurement = input("Enter ingredient measurement (ex. cup(s), oz, tbsp): ")    #asking for measurement first so it makes more sense
            quantity = input("Enter ingredient quantity as an int or float (ex. 1, 0.5): ")

            new_ingredient = ingredients.Ingredients(-1, ingredient_name, float(quantity), measurement, "Other")
            ingredient_list.append(new_ingredient)

            user_input = input("Add another ingredient? (y/n): ")   #asking to continue entering

            if user_input.lower() != 'y':       #loop ends when user does not enter y
                entering_ingredients = False

        ###--- Directions ---###
        steps_list = []  #empty list for directions
        
        user_input = input("Enter the first step for this recipe: ")
        steps_list.append(user_input)    #user must input at least one step to begin with

        ##-- entering steps loop --##
        while user_input != "STOP":

            user_input = input("Enter the next step in the recipe (or type STOP to stop): ")
            if user_input != "STOP":
                steps_list.append(user_input)

        ###--- Nutrition ---###

        ##-- making nutrition object --##
        nutrition_facts = nutrients.Nutrition()

        ###--- Creating Recipe Object ---###
        new_recipe = recipe.Recipe(recipe_id, name, region, food_type, [d.strip() for d in diet.split(",") if d.strip()], servings, ingredient_list, steps_list, nutrition_facts)
        self.recipes.append(new_recipe)