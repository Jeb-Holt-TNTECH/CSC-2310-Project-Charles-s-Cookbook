"""Weekly meal plan. Original authors: Miguel Melchor, Jeb Holt, David Wallace."""


# +---------------------------------------------------------------------------+
# |   Class: MealPlan                                                        |
# |   Current Functionality:                                                 |
# |       Maintains a collection of recipes for each day of the week.        |
# +---------------------------------------------------------------------------+
class MealPlan:
    DAYS = ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday')

    def __init__(self):
        for day in self.DAYS:
            setattr(self, day.lower(), [])

    # +---------------------------------------------------------------------------+
    # |   Function: recipes_for                                                  |
    # |   Current Functionality:                                                 |
    # |       Returns the recipes assigned to the specified day.                 |
    # +---------------------------------------------------------------------------+
    def recipes_for(self, day):
        if day.lower() not in [d.lower() for d in self.DAYS]:
            raise ValueError('Invalid day')
        return getattr(self, day.lower())

    # +---------------------------------------------------------------------------+
    # |   Function: view_day                                                     |
    # |   Current Functionality:                                                 |
    # |       Returns the recipe names for the specified day.                    |
    # +---------------------------------------------------------------------------+
    def view_day(self, day):
        return [r.name for r in self.recipes_for(day)] or ['No meals planned.']

    # +---------------------------------------------------------------------------+
    # |   Function: view_week                                                    |
    # |   Current Functionality:                                                 |
    # |       Returns formatted information for the entire week.                 |
    # +---------------------------------------------------------------------------+
    def view_week(self):
        return [line for day in self.DAYS for line in [day+':', *self.view_day(day), '']]

    # +---------------------------------------------------------------------------+
    # |   Function: add_to_plan                                                  |
    # |   Current Functionality:                                                 |
    # |       Adds a recipe to the specified day.                                |
    # +---------------------------------------------------------------------------+
    def add_to_plan(self, day, recipe):
        self.recipes_for(day).append(recipe)

    # +---------------------------------------------------------------------------+
    # |   Function: remove_from_plan                                             |
    # |   Current Functionality:                                                 |
    # |       Removes a recipe using its index within the specified day.         |
    # +---------------------------------------------------------------------------+
    def remove_from_plan(self, day, recipe_index):
        items = self.recipes_for(day)
        if not 0 <= recipe_index < len(items):
            raise IndexError('Invalid recipe index')
        return items.pop(recipe_index)
