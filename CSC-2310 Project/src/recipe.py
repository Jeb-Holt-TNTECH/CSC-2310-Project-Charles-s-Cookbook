"""
Class: recipe
Author: Miguel Melchor
Last updated: 10-22-2026
Purpose: This is where the recipe class is defined. Each recipe contains a list of ingredients, instructions, food type, nutrition information, name, region,
and serving size
"""

import ingredients, nutrients

# +---------------------------------------------------------------------------+
# |   Class: Recipe                                                          |
# |   Current Functionality:                                                 |
# |       Maintains recipe information, ingredients, directions and          |
# |       nutrition.                                                         |
# +---------------------------------------------------------------------------+
class Recipe():
    def __init__(self, id, name, region, food_type, diet, servings, ingredients, directions, nutrition):
        self.id = id
        self.name = name
        self.ingredients = ingredients  #this is a list of Ingredient type objects
        self.directions = directions    #this is a list of strings with every step in the recipe
        self.type = food_type
        self.servings = servings
        self.nutrition = nutrition  #this is a Nutrition type object
        self.diet = diet    #this is a list of strings with the names of the diets (if any)
        self.region = region

    ###--- getters and setters ---###
     ##-- name --##
    def get_id(self):
        return self.id
    
    def set_id(self, new_id):
        self.id = new_id

    ##-- name --##
    def get_name(self):
        return self.name

    def set_name(self, new_name):
        self.name = new_name

    ##-- ingredients --##
    def get_ingredients(self):
        return self.ingredients

    ##-- directions --##
    def get_directions(self):
        return self.directions

    def set_directions(self, new_steps):
        self.directions = new_steps

    ##-- food type --##
    def get_type(self):
        return self.type

    def set_type(self, new_type):
        self.type = new_type

    ##-- servings --##
    def get_servings(self):
        return self.servings

    def set_servings(self, new_servings):
        self.servings = new_servings

    ##-- nutrition --##
    def get_nutrition(self):
        return self.nutrition

    def set_nutrition(self):
        #calling self.nutrition.edit() method to change individual nutrition facts
        print("workin on it")

    ##-- diet --##
    def get_diets(self):
        return self.diet

    def set_diets(self, new_diets):
        self.diet = new_diets

    ##-- region --##
    def get_region(self):
        return self.region

    def set_region(self, new_region):
        self.region = new_region

    
    """
    Function Name: view_recipe
    Purpose: Prints out a recipe's information.
    Returns: VOID
    """
    # +---------------------------------------------------------------------------+
    # |   Function: view_recipe                                                  |
    # |   Current Functionality:                                                 |
    # |       Prints the details of the recipe using the original console        |
    # |       interface.                                                         |
    # +---------------------------------------------------------------------------+
    def view_recipe(self):

        print("----------------------------------")
        print(f"Name: {self.name} \nRegion: {self.region} \nType: {self.type}")
        print(f"Serving size: {self.servings}")

        ##-- printing diets --##
        diet_string = "Diets: "
        count = 0
        for diet in self.diet:
            diet_string += diet
            count += 1
            if count != len(self.diet):
                diet_string += ", "
        
        print(diet_string)

        ##-- printing nutritional info --##
        print("\nNutrition:")
        for nutrient, value in vars(self.nutrition).items():
            if value != 0:
                print(f"  -{nutrient}: {value}")

        ##-- printing ingredients --##
        print("\nINGREDIENTS:")
        for ingredient in self.ingredients:
            print(f"  -{ingredient.get_name()} ({ingredient.get_quantity()} {ingredient.get_measurement()})")

        ##-- printing directions --##
        index = 1
        print("\nDIRECTIONS:")
        for step in self.directions:
            print(f"{index}. {step}")
            index += 1

    """
    Function Name: edit_recipe
    Purpose: Allows the user to change recipe details of their choosing.
    Returns: VOID
    """
    # +---------------------------------------------------------------------------+
    # |   Function: edit_recipe                                                  |
    # |   Current Functionality:                                                 |
    # |       Allows the user to edit recipe fields using the original console   |
    # |       interface.                                                         |
    # +---------------------------------------------------------------------------+
    def edit_recipe(self):

        print("What would you like to edit?")
        print("1. Name")
        print("2. Ingredients")
        print("3. Directions")
        print("4. Food type")
        print("5. Servings")
        print("6. Nutritional information:")
        print("7. Region")

        match_input = input("Enter your choice (1-7): ")

        ###--- match case for user input ---###
        match match_input:

            ###--- changing name ---###
            case "1":
                new_name = input("Please enter the new name for this recipe: ")

                self.set_name(new_name)     #calls setter function to update name
                print("Successfully updated name.")

            ###--- editing ingredients ---###
            case "2":
                user_input = input("Would you like to add a new ingredient or update an existing one?\n1. Add new ingredient\n2. Update ingredient\nEnter 1-2: ")

                ##-- Adding new ingredient --##
                if user_input == "1":

                    #- creating new ingredient -#
                    name = input("Enter the ingredient's name: ")
                    measurement = input("Enter ingredient measurement (ex. cup(s), oz, tbsp): ")    #asking for measurement first so it makes more sense
                    quantity = input("Enter ingredient quantity as an int or float (ex. 1, 0.5): ")

                    new_ingredient = ingredients.Ingredients(name, quantity, measurement)
                    self.ingredients.append(new_ingredient)

                ##-- updating existing ingredient --##
                elif user_input == "2":

                    ##-- printing out current ingredients --##
                    self.get_ingredients()
                    user_input = input(f"Which ingredient would you like to change? Enter 1-{len(self.ingredients)}: ")

                    ##-- getting chosen ingredient --##
                    ingredient = self.ingredients[int(user_input)]

                    print(f"What would you like to do with {ingredient.get_name()}?")   #grabbing ingredient's name
                    print("1. Edit ingredient")
                    print("2. Remove ingredient")
                    edit_choice = input("Enter 1-2: ")

                    if edit_choice == "1":
                        ingredient.edit()   #calling ingredient's edit method to change properties

                    elif edit_choice ==  "2":
                        self.ingredients.pop(self.ingredients.index(ingredient))    #grabs the index number of the ingredient, pops it from the list

            ###--- editing directions ---###
            case "3":
                new_steps = []  #empty list for new steps

                user_input = input("Enter the first step for this recipe: ")
                new_steps.append(user_input)    #user must input at least one step to begin with

                ##-- entering steps loop --##
                while user_input != "STOP":

                    user_input = input("Enter the next step in the recipe (or type STOP to stop): ")
                    if user_input != "STOP":
                        new_steps.append(user_input)

                ##-- updating changes --##
                self.set_directions(new_steps)  #passes new list of steps to setter function

            ###--- editing food type ---###
            case "4":
                new_type = input("Please enter the new food type for this recipe: ")
                
                self.set_type(new_type)
                print("Successfully updated food type.")

            ###--- editing servings ---###
            case "5":
                new_servings = input("Please enter the new serving size for this recipe: ")
                                
                self.set_servings(int(new_servings))    #passes new_servings as an integer
                print("Successfully updated serving size.")


            ###--- editing nutritional info ---###
            case "6":
                print("NUTRITION FACTS:\ncal (Calories)\npro (Protein)\nfat (Fat)\ncarb (Carbohydrates)\nfib (Fiber)\nsod (Sodium)")
                #would be very nice to have a function in Nutrition that prints out all the facts and their values
                fact_to_change = input("Which type of nutrition data would you like to change?")
                new_amount = input (f"Please enter the new {fact_to_change} amount: ")

                self.nutrition.set_nut(fact_to_change, int(new_amount))

            ###--- editing region ---###
            case "7":
                new_region = input("Please enter the new region of origin for this recipe: ")
                                
                self.set_region(new_region)
                print("Successfully updated recipe region.")
                