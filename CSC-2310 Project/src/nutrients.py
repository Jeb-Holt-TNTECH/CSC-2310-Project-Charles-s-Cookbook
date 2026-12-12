"""
+---------------------------------------------------------------------------+
|   Class: Nutrition                                                        |
|   Author: Jeb Holt                                                        |
|   Last Updated: Tuesday, October 20th, 2026 9:08 AM CST                   |
|   Current Functionality:                                                  |
|       The class currently sets all of the attributes associated with      |
|       Nutrition, allows each attribute to be called upon, and can change  |
|       value by setting it to a new thing.                                 |
|   Next Update:                                                            |
|       No new major functions planned                                      |
+---------------------------------------------------------------------------+
"""

nutrition_attributes = {
    "Calories" : "cal",
    "Protein" : "prot",
    "Fat" : "fat",
    "Saturated Fat" : "sfat",
    "Carbohydrates" : "carb",
    "Total Carbs" : "tcarb",
    "Fiber" : "fib",
    "Net Carbs" : "ncarb",
    "Sodium" : "sod",
    "Omega 3" : "omega",
    "Calcium" : "calc",
    "Vitamin D" : "vitd",
    "Vitamin B12" : "vitb12",
}
nut_att_2 = {
    "calories_kcal": "cal",
    "protein_g": "prot",
    "fat_g": "fat",
    "saturated_fat_g": "sfat",
    "carbohydrates_g": "carb",
    "total_carbs_g": "tcarb",
    "fiber_g": "fib",
    "net_carbs_g": "ncarb",
    "sodium_mg": "sod",
    "omega_3_g": "omega",
    "calcium_mg": "calc",
    "vitamin_d_mcg": "vitd",
    "vitamin_b12_mcg": "vitb12"
}

class Nutrition:
    def __init__(self, cal = 0 ,prot = 0 ,fat = 0,sfat = 0 , carb = 0, tcarb = 0, fib = 0, ncarb = 0, sod = 0, omega = 0, calc = 0, vitd = 0, vitb12 = 0):
        self.cal = cal
        self.prot = prot
        self.fat = fat
        self.sfat = sfat
        self.carb = carb
        self.tcarb = tcarb
        self.fib = fib
        self.ncarb = ncarb
        self.sod = sod
        self.omega = omega
        self.calc = calc
        self.vitd = vitd
        self.vitb12 = vitb12

    # +---------------------------------------------------------------------------+
    # |   Function: get_nut                                                      |
    # |   Current Functionality:                                                 |
    # |       Returns the value of the requested nutrition attribute.            |
    # +---------------------------------------------------------------------------+
    def get_nut(self, name):
        return getattr(self, name)

    # +---------------------------------------------------------------------------+
    # |   Function: set_nut                                                      |
    # |   Current Functionality:                                                 |
    # |       Updates the value of the requested nutrition attribute.            |
    # +---------------------------------------------------------------------------+
    def set_nut(self, name, value):
        return setattr(self,name,value)