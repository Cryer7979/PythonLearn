# TESTEXAM

# This test exam is for preparation and is not graded.
# You will have 90min to answer the questions.
# Scoring:
# * Each question contains a score (for example 1 P).
# * No points are awarded if the program does not run at all.
# * Half the points if it runs but does not give the correct result.
# * Full points for correct processing.
# * As a guideline, you should have at least 13P out of 26 P.

# Task 1: Counting (1 P)
# Output the numbers 1 to 10 using a loop.


# Task  2: first name (4 P)
# Let as input the full name (e.g. *John Doe*) of the user.
# Then select the first name (i.e. up to the space) and store it in the variable `firstname`.
# Greet the user with "Hello `firstname` !".


# Task 3: Roots (4 P)
# Create a dictionary with all numbers from 1 to 100 and their respective roots. Output all values.


# Task 4: Guest list (4 P)
# Define a list of 3 guests that you would like to invite to dinner.
# Define a function that takes the guest list as an argument and displays individualized invitations on the screen (e.g. "Warmly invite Max, Warmly invite Emma, Warmly invite Maria").
# A person cancels, delete him from the list and add a new person instead. Issue the invitation again.


# Task 5: Restaurant (4 P)
# Take the order in a restaurant.
# Let the user input as many items as the user wants;
# until there is no further input (i.e. input = "").
# Summarize the order again by output (for example: "You have ordered cola, pizza, ice cream").


# Task 6: Driver's license (3 P)
# Your fellow student has developed a program for testing the driver's license.
# Unfortunately, errors have crept in.
# Correct them:

try
    age = input("Please state your age:")
catch:
    print("Error")
if age = 18:
    print("Congratulations on coming of age")
elseif age > 18:
    print("OK")
else
    print("You are not yet of age; do you already have a driver's license?")



# Task 7: Saving and Loading (6 P)
# Write a program that queries the username.
# Create the file "usernames.txt".
# Look in the file if the username is already listed. In this case greet the user with "Welcome back `username`".
# If the username is not already listed in the file, add it. Output "`username` created".
# Hint:
#import json
#with open("data.txt", "w") as f:
#    json.dump([1,2,3], f)
#f = open("data.txt")
#data = json.load(f)
#f.close()