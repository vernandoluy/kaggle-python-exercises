-- Lesson 3 
-- Source : Kaggle Learn
#####################################################################################################################
-- Exercise 1
-- Objective : Practice list iteration and conditional logic using a for loop.

def has_lucky_number(nums):
    for num in nums:
        if num % 7 == 0:
            return True

    return False
######################################################################################################################
-- Exercise 2
-- Objective : Compare each element in a list against a threshold and return the comparison results as Boolean values.

def elementwise_greater_than(L, thresh):
    Result = []
    for i in L :
         if i> thresh:
            Result.append (True)   
         else:
            Result.append (False)
    return Result
######################################################################################################################
-- Exercise 3
-- Objective : Practice list indexing and iteration by detecting repeated consecutive values.

def menu_is_boring(meals):
    for i in range(len(meals)-1):
        if meals[i] == meals[i+1]:
            return True
    return False
