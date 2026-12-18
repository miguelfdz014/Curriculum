# =============================================================================
#  Workshop 6: Build a Kitchen Inventory Tracker
# =============================================================================


# -----------------------------------------------------------------------------
#  Step 1
# -----------------------------------------------------------------------------
# In this workshop, you will practice writing reusable Python functions and
# applying local and global scope to build a kitchen inventory tracker.
#
# To get started, you should define some basic data for your kitchen
# inventory.
#
# Task: Create three variables, available_eggs, available_flour and
# available_sugar, and assign them the values 1, 2 and 3 respectively.

# available_eggs = 1
# available_flour = 2
# available_sugar = 3


# -----------------------------------------------------------------------------
#  Step 2
# -----------------------------------------------------------------------------
# Time to create a function to check what you have in your kitchen. In
# Python, you define functions using the def keyword, followed by the function
# name, parentheses () and a colon (:). Here is an example of how to define a
# simple function:
#
#     def my_function():
#         pass
#
# Task: Define an empty function named check_kitchen_stock. Use the pass
# keyword inside the function body for now, so that Python does not raise a
# SyntaxError.
#
# Note: Remember that Python relies on indentation to define code blocks, so
# make sure to indent the function body.

# available_eggs = 1
# available_flour = 2
# available_sugar = 3


# def check_kitchen_stock():
#     pass


# -----------------------------------------------------------------------------
#  Step 3
# -----------------------------------------------------------------------------
# Functions have their own local scope. This means variables created inside a
# function are like ingredients kept in that kitchen's pantry: they can only
# be accessed inside that specific function.
#
# However, functions are not completely isolated. They can read global
# variables defined outside their scope. They can use those variables to
# perform calculations, make decisions or create new local variables.
#
# Task: Inside your check_kitchen_stock function, replace the pass keyword
# with a new variable named total_items and assign it the sum of
# available_eggs, available_flour and available_sugar.

# available_eggs = 1
# available_flour = 2
# available_sugar = 3


# def check_kitchen_stock():
#     total_items = available_eggs + available_flour + available_sugar


# -----------------------------------------------------------------------------
#  Step 4
# -----------------------------------------------------------------------------
# Now that you have calculated your total, you should display the inventory.
# Recall from prior lessons that you can use the print() function with
# f-strings to include variables in your output.
#
# Task: Inside your check_kitchen_stock function, below your total_items
# variable, add these exact four print statements:
#
#     print(f'The kitchen has {total_items} total items:')
#     print(f'- {available_eggs} eggs')
#     print(f'- {available_flour} flour')
#     print(f'- {available_sugar} sugar')

# available_eggs = 1
# available_flour = 2
# available_sugar = 3


# def check_kitchen_stock():
#     total_items = available_eggs + available_flour + available_sugar
#     print(f'The kitchen has {total_items} total items:')
#     print(f'- {available_eggs} eggs')
#     print(f'- {available_flour} flour')
#     print(f'- {available_sugar} sugar')


# -----------------------------------------------------------------------------
#  Step 5
# -----------------------------------------------------------------------------
# Python reads the def block and remembers the function, but it does not run
# the code inside it immediately. To execute the code and see your output, you
# need to call, or invoke, the function. Do this by typing the function's name
# followed by parentheses. For example:
#
#     my_function()
#
# Task: At the bottom of your code, outside of the function, call your
# check_kitchen_stock function.

# available_eggs = 1
# available_flour = 2
# available_sugar = 3


# def check_kitchen_stock():
#     total_items = available_eggs + available_flour + available_sugar
#     print(f'The kitchen has {total_items} total items:')
#     print(f'- {available_eggs} eggs')
#     print(f'- {available_flour} flour')
#     print(f'- {available_sugar} sugar')


# check_kitchen_stock()


# -----------------------------------------------------------------------------
#  Step 6
# -----------------------------------------------------------------------------
# Now that you know what's in your kitchen, you can use those items to cook.
# To do this, create a new function that accepts parameters. Think of
# parameters as placeholders for the data you pass into the function when
# calling it.
#
# Here is a function that accepts two parameters, a and b, and prints their
# sum to the terminal:
#
#     def calculate_sum(a, b):
#         print(a + b)
#
#     calculate_sum(3, 1)  # Output: 4
#
# Task: Below your check_kitchen_stock function, define an empty function
# named use_eggs that accepts two parameters: available_eggs and eggs_to_use,
# in that order.
#
# Note: If you give a parameter the exact same name as a global variable, the
# function will use its own local parameter available_eggs instead of the
# global one. This is known as name shadowing, since the local variable
# shadows the global one.

# available_eggs = 1
# available_flour = 2
# available_sugar = 3


# def check_kitchen_stock():
#     total_items = available_eggs + available_flour + available_sugar
#     print(f'The kitchen has {total_items} total items:')
#     print(f'- {available_eggs} eggs')
#     print(f'- {available_flour} flour')
#     print(f'- {available_sugar} sugar')


# check_kitchen_stock()


# def use_eggs(available_eggs, eggs_to_use):
#     pass


# -----------------------------------------------------------------------------
#  Step 7
# -----------------------------------------------------------------------------
# Inside your use_eggs function, you need to check if you have enough eggs to
# cook with. You can do this using an if statement.
#
# Task: Replace the pass keyword with an if statement that checks if
# eggs_to_use is greater than (>) available_eggs. Inside the if block, print
# the string The kitchen does not have enough eggs.

# available_eggs = 1
# available_flour = 2
# available_sugar = 3


# def check_kitchen_stock():
#     total_items = available_eggs + available_flour + available_sugar
#     print(f'The kitchen has {total_items} total items:')
#     print(f'- {available_eggs} eggs')
#     print(f'- {available_flour} flour')
#     print(f'- {available_sugar} sugar')


# check_kitchen_stock()


# def use_eggs(available_eggs, eggs_to_use):
#     if eggs_to_use > available_eggs:
#         print('The kitchen does not have enough eggs.')


# -----------------------------------------------------------------------------
#  Step 8
# -----------------------------------------------------------------------------
# If you don't have enough eggs, you shouldn't try to cook! You need a way to
# stop the function from running any further. You can use the return keyword
# for this.
#
# When a function hits a return statement, it stops executing immediately and
# passes the returned value back to where it was called. For example:
#
#     def cook_dish():
#         message = "The dish is ready to serve!"
#         return message
#         print("This line will never run.")
#
#     print(cook_dish())  # Output: The dish is ready to serve!
#
# Task: Inside your if block, below the print statement, use the return
# keyword to return the value of available_eggs.

# available_eggs = 1
# available_flour = 2
# available_sugar = 3


# def check_kitchen_stock():
#     total_items = available_eggs + available_flour + available_sugar
#     print(f'The kitchen has {total_items} total items:')
#     print(f'- {available_eggs} eggs')
#     print(f'- {available_flour} flour')
#     print(f'- {available_sugar} sugar')


# check_kitchen_stock()


# def use_eggs(available_eggs, eggs_to_use):
#     if eggs_to_use > available_eggs:
#         print('The kitchen does not have enough eggs.')
#         return available_eggs


# -----------------------------------------------------------------------------
#  Step 9
# -----------------------------------------------------------------------------
# If the if condition evaluates to False, meaning you do have enough eggs,
# the function will skip the if block and continue running the rest of the
# code. Now you need to process your data and return a new computed value.
#
# Task: Outside of your if block (at the same indentation level as the if
# keyword), use a print() call and an f-string to print
# f'{eggs_to_use} egg(s) used out of {available_eggs} available.' Then, on the
# next line, return the remaining number of eggs by subtracting eggs_to_use
# from available_eggs.

# available_eggs = 1
# available_flour = 2
# available_sugar = 3


# def check_kitchen_stock():
#     total_items = available_eggs + available_flour + available_sugar
#     print(f'The kitchen has {total_items} total items:')
#     print(f'- {available_eggs} eggs')
#     print(f'- {available_flour} flour')
#     print(f'- {available_sugar} sugar')


# check_kitchen_stock()


# def use_eggs(available_eggs, eggs_to_use):
#     if eggs_to_use > available_eggs:
#         print('The kitchen does not have enough eggs.')
#         return available_eggs
#
#     print(f'{eggs_to_use} egg(s) used out of {available_eggs} available.')
#     return available_eggs - eggs_to_use

# Expected output:
# The kitchen has 6 total items:
# - 1 eggs
# - 2 flour
# - 3 sugar


# -----------------------------------------------------------------------------
#  Step 10
# -----------------------------------------------------------------------------
# Now that your use_eggs function is complete, you can test it out. When
# calling a function that requires parameters, you pass the specific values
# inside the parentheses. These values are known as arguments. Here is an
# example of how to call a function with arguments:
#
#     def calculate_sum(a, b):
#         print(a + b)
#
#     calculate_sum(3, 1)  # Output: 4
#
# In this example, the first two lines are the function definition, where a and
# b are the parameters. The last line, calculate_sum(3, 1), is the function
# call. The values 3 and 1 are the arguments. They are matched to the
# parameters by position, so 3 is assigned to a and 1 is assigned to b.
#
# Task: At the bottom of your code, call your use_eggs function and pass it two
# arguments: the global available_eggs variable and the number 1, representing
# the number of eggs you want to use.

# available_eggs = 1
# available_flour = 2
# available_sugar = 3


# def check_kitchen_stock():
#     total_items = available_eggs + available_flour + available_sugar
#     print(f'The kitchen has {total_items} total items:')
#     print(f'- {available_eggs} eggs')
#     print(f'- {available_flour} flour')
#     print(f'- {available_sugar} sugar')


# check_kitchen_stock()


# def use_eggs(available_eggs, eggs_to_use):
#     if eggs_to_use > available_eggs:
#         print('The kitchen does not have enough eggs.')
#         return available_eggs
#
#     print(f'{eggs_to_use} egg(s) used out of {available_eggs} available.')
#     return available_eggs - eggs_to_use


# use_eggs(available_eggs, 1)


# -----------------------------------------------------------------------------
#  Step 11
# -----------------------------------------------------------------------------
# You just called use_eggs(available_eggs, 1). Recall from the scope lesson
# that a function's parameters are local variables, and returning a value does
# not automatically update the global variable passed as an argument. Predict
# the value of the global available_eggs variable after this call.
#
# Task: At the bottom of your code, use the print() function to print
# available_eggs and check your prediction.
#
# Note: The output is still 1 because you have not assigned the returned count
# back to the global variable. In the next few steps, you will use the returned
# value to update your inventory.

# available_eggs = 1
# available_flour = 2
# available_sugar = 3


# def check_kitchen_stock():
#     total_items = available_eggs + available_flour + available_sugar
#     print(f'The kitchen has {total_items} total items:')
#     print(f'- {available_eggs} eggs')
#     print(f'- {available_flour} flour')
#     print(f'- {available_sugar} sugar')


# check_kitchen_stock()


# def use_eggs(available_eggs, eggs_to_use):
#     if eggs_to_use > available_eggs:
#         print('The kitchen does not have enough eggs.')
#         return available_eggs
#
#     print(f'{eggs_to_use} egg(s) used out of {available_eggs} available.')
#     return available_eggs - eggs_to_use


# use_eggs(available_eggs, 1)
# print(available_eggs)  # 1


# -----------------------------------------------------------------------------
#  Step 12
# -----------------------------------------------------------------------------
# A function can call another function and use its returned value. For example:
#
#     def calculate_sum(a, b):
#         return a + b
#
#     def show_total(a, b):
#         total = calculate_sum(a, b)
#         print(total)
#
#     show_total(3, 4)  # 7
#
# Here, show_total calls calculate_sum, assigns its returned value to the local
# variable total and prints it.
#
# Next, you will create a function that checks whether an egg is available and
# calls use_eggs to use it.
#
# Task: Below your print(available_eggs) statement, define an empty function
# called make_fried_egg that takes available_eggs as its only parameter. Use
# the pass keyword inside the body for now.

# available_eggs = 1
# available_flour = 2
# available_sugar = 3


# def check_kitchen_stock():
#     total_items = available_eggs + available_flour + available_sugar
#     print(f'The kitchen has {total_items} total items:')
#     print(f'- {available_eggs} eggs')
#     print(f'- {available_flour} flour')
#     print(f'- {available_sugar} sugar')


# check_kitchen_stock()


# def use_eggs(available_eggs, eggs_to_use):
#     if eggs_to_use > available_eggs:
#         print('The kitchen does not have enough eggs.')
#         return available_eggs
#
#     print(f'{eggs_to_use} egg(s) used out of {available_eggs} available.')
#     return available_eggs - eggs_to_use


# use_eggs(available_eggs, 1)
# print(available_eggs)  # 1


# def make_fried_egg(available_eggs):
#     pass


# -----------------------------------------------------------------------------
#  Step 13
# -----------------------------------------------------------------------------
# Before making a fried egg, you first need to check if you have the required
# ingredients. You can do this by comparing the available amount of eggs to the
# amount needed for the recipe.
#
# Task: Inside your make_fried_egg function, replace the pass keyword with a
# variable named has_enough_eggs. Assign it the result of checking whether
# available_eggs is greater than or equal to (>=) 1.

# available_eggs = 1
# available_flour = 2
# available_sugar = 3


# def check_kitchen_stock():
#     total_items = available_eggs + available_flour + available_sugar
#     print(f'The kitchen has {total_items} total items:')
#     print(f'- {available_eggs} eggs')
#     print(f'- {available_flour} flour')
#     print(f'- {available_sugar} sugar')


# check_kitchen_stock()


# def use_eggs(available_eggs, eggs_to_use):
#     if eggs_to_use > available_eggs:
#         print('The kitchen does not have enough eggs.')
#         return available_eggs
#
#     print(f'{eggs_to_use} egg(s) used out of {available_eggs} available.')
#     return available_eggs - eggs_to_use


# use_eggs(available_eggs, 1)
# print(available_eggs)  # 1


# def make_fried_egg(available_eggs):
#     has_enough_eggs = available_eggs >= 1


# -----------------------------------------------------------------------------
#  Step 14
# -----------------------------------------------------------------------------
# The earlier call to use_eggs returned the remaining number of eggs, but you
# did not assign that result to a variable. This time, you will use the
# returned value to update the local egg count in make_fried_egg.
#
# To actually update your inventory, you need to capture that returned value by
# assigning it to a variable.
#
# Task: Inside your make_fried_egg function, use an if/else statement to check
# the has_enough_eggs variable. If has_enough_eggs is True, reassign your
# available_eggs variable to the result of use_eggs(available_eggs, 1) and
# print the message Made a fried egg. Yummy! Otherwise, within an else block,
# print the message Could not make a fried egg. Not enough eggs!

# available_eggs = 1
# available_flour = 2
# available_sugar = 3


# def check_kitchen_stock():
#     total_items = available_eggs + available_flour + available_sugar
#     print(f'The kitchen has {total_items} total items:')
#     print(f'- {available_eggs} eggs')
#     print(f'- {available_flour} flour')
#     print(f'- {available_sugar} sugar')


# check_kitchen_stock()


# def use_eggs(available_eggs, eggs_to_use):
#     if eggs_to_use > available_eggs:
#         print('The kitchen does not have enough eggs.')
#         return available_eggs
#
#     print(f'{eggs_to_use} egg(s) used out of {available_eggs} available.')
#     return available_eggs - eggs_to_use


# use_eggs(available_eggs, 1)
# print(available_eggs)  # 1


# def make_fried_egg(available_eggs):
#     has_enough_eggs = available_eggs >= 1
#
#     if has_enough_eggs:
#         available_eggs = use_eggs(available_eggs, 1)
#         print('Made a fried egg. Yummy!')
#     else:
#         print('Could not make a fried egg. Not enough eggs!')


# -----------------------------------------------------------------------------
#  Step 15
# -----------------------------------------------------------------------------
# Your make_fried_egg function now checks whether an egg is available and
# updates its local egg count when one is used. Next, return that count so it
# can be used outside the function.
#
# Task: At the bottom of your make_fried_egg function, use the return keyword
# to return your available_eggs variable. Make sure this line is not indented
# inside the if or else block.

# available_eggs = 1
# available_flour = 2
# available_sugar = 3


# def check_kitchen_stock():
#     total_items = available_eggs + available_flour + available_sugar
#     print(f'The kitchen has {total_items} total items:')
#     print(f'- {available_eggs} eggs')
#     print(f'- {available_flour} flour')
#     print(f'- {available_sugar} sugar')


# check_kitchen_stock()


# def use_eggs(available_eggs, eggs_to_use):
#     if eggs_to_use > available_eggs:
#         print('The kitchen does not have enough eggs.')
#         return available_eggs
#
#     print(f'{eggs_to_use} egg(s) used out of {available_eggs} available.')
#     return available_eggs - eggs_to_use


# use_eggs(available_eggs, 1)
# print(available_eggs)  # 1


# def make_fried_egg(available_eggs):
#     has_enough_eggs = available_eggs >= 1
#
#     if has_enough_eggs:
#         available_eggs = use_eggs(available_eggs, 1)
#         print('Made a fried egg. Yummy!')
#     else:
#         print('Could not make a fried egg. Not enough eggs!')
#
#     return available_eggs


# -----------------------------------------------------------------------------
#  Step 16
# -----------------------------------------------------------------------------
# You have updated the local egg count and returned it from make_fried_egg.
# Now, assign the returned value to the global variable to update your
# inventory.
#
# Remember that function parameters are local variables. When you pass the
# global available_eggs to make_fried_egg, its local parameter initially refers
# to the same integer. The assignment available_eggs = use_eggs(available_eggs,
# 1) reassigns only that local parameter to the returned count. It does not
# reassign the global variable, which still refers to 1.
#
# To update your actual kitchen inventory, overwrite the global available_eggs
# variable with the new number of eggs returned by your make_fried_egg
# function.
#
# Task: At the very bottom of your code, call the make_fried_egg function,
# passing available_eggs as the argument, and assign the result back to the
# global available_eggs variable.

# available_eggs = 1
# available_flour = 2
# available_sugar = 3


# def check_kitchen_stock():
#     total_items = available_eggs + available_flour + available_sugar
#     print(f'The kitchen has {total_items} total items:')
#     print(f'- {available_eggs} eggs')
#     print(f'- {available_flour} flour')
#     print(f'- {available_sugar} sugar')


# check_kitchen_stock()


# def use_eggs(available_eggs, eggs_to_use):
#     if eggs_to_use > available_eggs:
#         print('The kitchen does not have enough eggs.')
#         return available_eggs
#
#     print(f'{eggs_to_use} egg(s) used out of {available_eggs} available.')
#     return available_eggs - eggs_to_use


# use_eggs(available_eggs, 1)
# print(available_eggs)  # 1


# def make_fried_egg(available_eggs):
#     has_enough_eggs = available_eggs >= 1
#
#     if has_enough_eggs:
#         available_eggs = use_eggs(available_eggs, 1)
#         print('Made a fried egg. Yummy!')
#     else:
#         print('Could not make a fried egg. Not enough eggs!')
#
#     return available_eggs


# available_eggs = make_fried_egg(available_eggs)


# -----------------------------------------------------------------------------
#  Step 17
# -----------------------------------------------------------------------------
# It is time for the moment of truth! You have successfully updated the global
# available_eggs variable with the new value returned by your make_fried_egg
# function.
#
# Check your kitchen inventory one last time to verify that the number of eggs
# has actually decreased.
#
# Task: At the very end of your code, call the check_kitchen_stock() function
# again. When you run the code, you should see that the kitchen now has 0 eggs!
#
# Congratulations on successfully completing the kitchen inventory tracker
# workshop!


# =============================================================================
#  Final solution (uncommented so you can run this file)
# =============================================================================

# --- Starting inventory ---
# These are global variables: they are created outside any function, so every
# function in this file can read them.
available_eggs = 1
available_flour = 2
available_sugar = 3


# --- Show what is in the kitchen ---
# No parameters here: this function reads the global variables directly.
def check_kitchen_stock():
    # total_items is local: it only exists while this function is running.
    total_items = available_eggs + available_flour + available_sugar
    # The f before the quotes makes an f-string: {name} becomes its value.
    print(f'The kitchen has {total_items} total items:')
    print(f'- {available_eggs} eggs')
    print(f'- {available_flour} flour')
    print(f'- {available_sugar} sugar')


# Defining a function does not run it. This line calls it.
check_kitchen_stock()


# --- Use some eggs and return how many are left ---
# The available_eggs parameter is local. It shadows (hides) the global
# variable with the same name while the function is running.
def use_eggs(available_eggs, eggs_to_use):
    if eggs_to_use > available_eggs:
        print('The kitchen does not have enough eggs.')
        # return stops the function here, so the lines below are skipped.
        return available_eggs

    # Python only gets here when there are enough eggs.
    print(f'{eggs_to_use} egg(s) used out of {available_eggs} available.')
    return available_eggs - eggs_to_use


# The returned value is not saved, so the global count does not change.
use_eggs(available_eggs, 1)
print(available_eggs)  # Still 1


# --- Make a fried egg if there is an egg available ---
def make_fried_egg(available_eggs):
    # A comparison gives a boolean: True or False.
    has_enough_eggs = available_eggs >= 1

    if has_enough_eggs:
        # Save the returned value to update the local egg count.
        available_eggs = use_eggs(available_eggs, 1)
        print('Made a fried egg. Yummy!')
    else:
        print('Could not make a fried egg. Not enough eggs!')

    # Outside the if/else, so it runs in both cases.
    return available_eggs


# --- Update the inventory and check it again ---
# Assigning the returned value to the global variable is what updates it.
available_eggs = make_fried_egg(available_eggs)

check_kitchen_stock()

# Expected output:
# The kitchen has 6 total items:
# - 1 eggs
# - 2 flour
# - 3 sugar
# 1 egg(s) used out of 1 available.
# 1
# 1 egg(s) used out of 1 available.
# Made a fried egg. Yummy!
# The kitchen has 5 total items:
# - 0 eggs
# - 2 flour
# - 3 sugar
