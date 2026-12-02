# =============================================================================
#  Workshop 4: Build a Bill Splitter
# =============================================================================


# -----------------------------------------------------------------------------
#  Step 1
# -----------------------------------------------------------------------------
# In this workshop, you will practice working with numbers and mathematical
# operations to build a bill splitter. This tool will calculate how much each
# person owes after adding meal costs and a tip.
#
# To start, you need a way to keep track of the total amount as costs are
# added.
#
# Task: Create a variable named running_total and assign it the value 0.

# running_total = 0


# -----------------------------------------------------------------------------
#  Step 2
# -----------------------------------------------------------------------------
# Next, you need to account for the number of people sharing the bill. Store
# this value in a variable, as you did in the previous step.
#
# Task: Create a variable named num_of_friends and assign it the value 4. This
# will be used later in the workshop to calculate the final split.

# running_total = 0
# num_of_friends = 4


# -----------------------------------------------------------------------------
#  Step 3
# -----------------------------------------------------------------------------
# Each course has a cost. You need to store these amounts in variables to use
# them later. Since these amounts include cents, you will use the float type.
#
# Task: Create four variables: appetizers set to 37.89, main_courses set to
# 57.34, desserts set to 39.39, and drinks set to 64.11.

# running_total = 0
# num_of_friends = 4
# appetizers = 37.89
# main_courses = 57.34
# desserts = 39.39
# drinks = 64.11


# -----------------------------------------------------------------------------
#  Step 4
# -----------------------------------------------------------------------------
# Now that you have stored the individual costs, you can calculate the total.
# Recall that the += operator adds a value to an existing variable and updates
# it at the same time. For example:
#
#     total = 10
#     total += 2 + 2 + 1
#     print(total)  # 15
#
# Task: Use the += operator once to add appetizers, main_courses, desserts and
# drinks to running_total. Then use print() to display the string
# Total bill so far: followed by a space and the value of running_total.
#
# Note: You might notice that the output has more decimal digits than
# expected. As you learned in a previous lesson, this happens because numbers
# are stored in binary, and many decimal values cannot be represented exactly
# in that format, which leads to rounding errors. You will clean up how this
# value is displayed in the next step.

# running_total = 0
#
# num_of_friends = 4
#
# appetizers = 37.89
# main_courses = 57.34
# desserts = 39.39
# drinks = 64.11
#
# running_total += appetizers + main_courses + desserts + drinks
# print('Total bill so far:', running_total)
# # Total bill so far: 198.73000000000002


# -----------------------------------------------------------------------------
#  Step 5
# -----------------------------------------------------------------------------
# The total is correct, but money is usually shown with exactly two decimal
# places. You can control how a number is displayed by using a format
# specifier inside an f-string, as you learned in a previous lesson.
#
# Task: Update your print() call so it uses an f-string to display
# Total bill so far: followed by a space and running_total formatted to two
# decimal places.

# running_total = 0
# num_of_friends = 4
# appetizers = 37.89
# main_courses = 57.34
# desserts = 39.39
# drinks = 64.11
# running_total += appetizers + main_courses + desserts + drinks
# print(f'Total bill so far: {running_total:.2f}')  # Total bill so far: 198.73


# -----------------------------------------------------------------------------
#  Step 6
# -----------------------------------------------------------------------------
# The service was excellent, so the group decides to leave a 25% tip. To
# calculate a percentage in Python, you can multiply the total by the decimal
# equivalent of the percentage. For example, to find 10% of a value, you would
# multiply it by 0.10 using the * operator:
#
#     tax = total * 0.10
#
# Task: Create a variable named tip and assign it the result of multiplying
# running_total by 0.25. Then use an f-string to print Tip amount: followed by
# a space and tip formatted to two decimal places.

# running_total = 0
# num_of_friends = 4
# appetizers = 37.89
# main_courses = 57.34
# desserts = 39.39
# drinks = 64.11
# running_total += appetizers + main_courses + desserts + drinks
# tip = running_total * 0.25
# print(f'Total bill so far: {running_total:.2f}')  # Total bill so far: 198.73
# print(f'Tip amount: {tip:.2f}')                   # Tip amount: 49.68


# -----------------------------------------------------------------------------
#  Step 7
# -----------------------------------------------------------------------------
# Task: Use the += operator to add tip to running_total. Then use an f-string
# to print Total with tip: followed by a space and running_total formatted to
# two decimal places.

# running_total = 0
# num_of_friends = 4
# appetizers = 37.89
# main_courses = 57.34
# desserts = 39.39
# drinks = 64.11
# running_total += appetizers + main_courses + desserts + drinks
# tip = running_total * 0.25
# running_total += tip
# print(f'Tip amount: {tip:.2f}')                   # Tip amount: 49.68
# print(f'Total with tip: {running_total:.2f}')     # Total with tip: 248.41


# -----------------------------------------------------------------------------
#  Step 8
# -----------------------------------------------------------------------------
# With the tip now included, you have the final amount for the entire group.
# Now you have to determine how much each person owes by dividing the total
# bill by the number of friends. In Python, you use the forward slash / to
# perform division. For example:
#
#     half = 10 / 2
#
# Task: Create a variable named final_bill and assign it the result of
# dividing running_total by num_of_friends. Then use an f-string to print
# Bill per person: followed by a space and final_bill formatted to two decimal
# places.

# running_total = 0
#
# num_of_friends = 4
#
# appetizers = 37.89
# main_courses = 57.34
# desserts = 39.39
# drinks = 64.11
#
# running_total += appetizers + main_courses + desserts + drinks
# print(f'Total bill so far: {running_total:.2f}')  # Total bill so far: 198.73
#
# tip = running_total * 0.25
# print(f'Tip amount: {tip:.2f}')                   # Tip amount: 49.68
#
# running_total += tip
# print(f'Total with tip: {running_total:.2f}')     # Total with tip: 248.41
#
# final_bill = running_total / num_of_friends
# print(f'Bill per person: {final_bill:.2f}')       # Bill per person: 62.10


# -----------------------------------------------------------------------------
#  Step 9
# -----------------------------------------------------------------------------
# The :.2f format specifier you've been using only changes how numbers are
# displayed. The values themselves still have all their decimal places. To get
# a number that is actually rounded and can be used in further calculations,
# you can use the round() function.
#
# In an earlier lesson, you learned that the round() function takes two
# arguments: the number you want to round and the number of decimal places to
# keep. Here's an example:
#
#     num = 4.815162342
#     round(num, 3)  # 4.815
#
# Task: Use the round() function to round final_bill to two decimal places and
# assign the result to a new variable named each_pays. Then use print() to
# display the string Each person pays: followed by a space and your each_pays
# variable. Don't format the number this time.

# running_total = 0
#
# num_of_friends = 4
#
# appetizers = 37.89
# main_courses = 57.34
# desserts = 39.39
# drinks = 64.11
#
# running_total += appetizers + main_courses + desserts + drinks
# print(f'Total bill so far: {running_total:.2f}')  # Total bill so far: 198.73
#
# tip = running_total * 0.25
# print(f'Tip amount: {tip:.2f}')                   # Tip amount: 49.68
#
# running_total += tip
# print(f'Total with tip: {running_total:.2f}')     # Total with tip: 248.41
#
# final_bill = running_total / num_of_friends
# print(f'Bill per person: {final_bill:.2f}')       # Bill per person: 62.10
#
# each_pays = round(final_bill, 2)
# print(f'Each person pays: {each_pays}')           # Each person pays: 62.1


# -----------------------------------------------------------------------------
#  Step 10
# -----------------------------------------------------------------------------
# Notice that each_pays was displayed as 62.1 instead of 62.10. That's because
# round() returns a float, and Python doesn't print trailing zeros for floats.
#
# This is where number formatting helps. round() gives you a number you can
# keep calculating with, and the :.2f format specifier controls how that
# number is displayed.
#
# Task: Update your last print() call so it uses an f-string to display
# Each person pays: followed by a space and each_pays formatted to two decimal
# places.
#
# With that, the bill splitter workshop is complete!
#
# The final solution below is left uncommented so you can run this file.

running_total = 0

num_of_friends = 4

appetizers = 37.89
main_courses = 57.34
desserts = 39.39
drinks = 64.11

running_total += appetizers + main_courses + desserts + drinks
print(f'Total bill so far: {running_total:.2f}')  # Total bill so far: 198.73

tip = running_total * 0.25
print(f'Tip amount: {tip:.2f}')                   # Tip amount: 49.68

running_total += tip
print(f'Total with tip: {running_total:.2f}')     # Total with tip: 248.41

final_bill = running_total / num_of_friends
print(f'Bill per person: {final_bill:.2f}')       # Bill per person: 62.10

each_pays = round(final_bill, 2)
print(f'Each person pays: {each_pays:.2f}')       # Each person pays: 62.10
