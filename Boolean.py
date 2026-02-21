"""
Boolean
"""

favorite_drink = input("What is your favorite drink? ")
like_coffee = False
like_tea = False

if favorite_drink == "coffee":
    like_coffee = True
    like_tea = False
    print("You like coffee!")
elif favorite_drink == "tea":
    like_tea = True
    like_coffee = False
    print("You like tea!")
else:
    like_coffee = False
    like_tea = False
    print("You don't like coffee or tea.")
    print("You like " + favorite_drink + " instead.")

print(type(like_coffee) == bool)