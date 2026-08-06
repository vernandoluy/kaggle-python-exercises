-- Lesson 2 : Basic BOOLEANS and CONDITIONAL exercises
-- Source : Kaggle learn 
####################################################################################################################################################
-- Exercise 1 
-- Objective :  define a function called sign which takes a numerical argument and returns -1 if it's negative, 1 if it's positive, and 0 if it's 0.

def sign (x):
    if x < 0:
        return -1
    elif x > 0:
        return 1
    else:
        return 0
#####################################################################################################################################################
-- Exercise 2
-- Objective : Display the correct singular or plural word based on the number of candies using a conditional expression.

print("Splitting", total_candies, "candy" if total_candies == 1 else "candies")
#####################################################################################################################################################
-- Exercise 3
-- Objective : Practice Boolean return values using conditional statements

def is_negative(number):
    if number < 0:
        return True
    else:
        return False
#####################################################################################################################################################
-- Exrcise 4
-- Objective : Practice logical AND operations by evaluating multiple Boolean conditions.

def wants_all_toppings(ketchup, mustard, onion):
    return  (ketchup and mustard and onion)
#####################################################################################################################################################
-- Exercise 5
-- Objective : Practice logical AND operations by evaluating multiple Boolean conditions.

def exactly_one_topping(ketchup, mustard, onion):
    return (int(ketchup) + int(mustard) + int(onion)) == 1
