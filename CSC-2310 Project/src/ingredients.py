"""
+---------------------------------------------------------------------------+
|   Class: Ingredients                                                      |
|   Author: Jeb Holt                                                        |
|   Last Updated: Monday, October 19th, 2026 11:07 PM CST                   |
|   Current Functionality:                                                  |
|       This class is able to create and maintain a key part of the program,|
|       the ingredients. The ingredients consists of three parts, the name, |
|       the quantity, and the measurement type. This class can return these |
|       values when called upon and can be edited as well.                  |
|   Next Update:                                                            |
|       No new major functions planned                                      |
+---------------------------------------------------------------------------+
"""
class Ingredients:
    def __init__(self, id, name, quantity, measurement, category):
        self.id = id
        self.name = name                                    #string
        self.quantity = quantity                            #float
        self.measurement = measurement                      #string
        self.category = category

    ##-- id --##
    def get_id(self):
        return self.id

    def set_id(self, new_id):
        self.id = new_id
    
    ##-- name --##
    def get_name(self):
        return self.name

    def set_name(self, new_name):
        self.name = new_name

    ##-- quantity --##    
    def get_quantity(self):
        return self.quantity                                #returns quantity

    def set_quantity(self, new_quantity):
        self.quantity = new_quantity
    
    ##-- measurement --##
    def get_measurement(self):
        return self.measurement                             #returns measurement type

    def set_measurement(self, new_measurement):
        self.measurement = new_measurement

    ##-- category --##
    def get_category(self):
        return self.category

    def set_category(self, new_category):
        self.category = new_category

    """
    +---------------------------------------------------------------------------+
    |   Function: Ingredients.edit                                              |
    |   Author: Jeb Holt                                                        |
    |   Last Updated: Monday, October 19th, 2026 10:56 PM CST                   |
    |   Current Functionality:                                                  |
    |       Within this function, you will be able to change the given values of|
    |       a given Ingredient object by entering in the new values as prompted |
    |   Next Update:                                                            |
    |       Plan to change it from requesting information in this function to   |
    |       requesting information in main and automatically setting it within  |
    |       this function, including parameters which guarentee that the        |
    |       function will retain the original information.                      |
    +---------------------------------------------------------------------------+
    """

    def edit(self):
        name = input("Please enter the new name: ")
        self.name = name
        value = input("Please enter the new quantity: ")
        self.quantity = float(value)
        measure = input("Please enter the new measure: ")
        self.measurement = measure