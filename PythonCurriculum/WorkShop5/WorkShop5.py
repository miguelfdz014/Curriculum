# =============================================================================
#  Workshop 5: Build a Movie Ticket Booking Calculator
# =============================================================================


# -----------------------------------------------------------------------------
#  Step 1
# -----------------------------------------------------------------------------
# In this workshop, you will practice using booleans and conditional
# statements in Python by building a movie ticket booking calculator.
#
# Begin by declaring variables that store information about the user and the
# movie show.
#
# Task: Create a variable named base_price to store the base price of the
# movie ticket and set its value to 15. Create another variable named age to
# store the user's age and set its value to 21.

# base_price = 15
# age = 21


# -----------------------------------------------------------------------------
#  Step 2
# -----------------------------------------------------------------------------
# Now you need to store some string values about the movie ticket.
#
# Task: Create a variable named seat_type to store the type of seat the user
# has selected and set its value to the string Gold. Create another variable
# named show_time to store the show time of the movie and set its value to
# the string Evening.

# base_price = 15
# age = 21
# seat_type = 'Gold'
# show_time = 'Evening'


# -----------------------------------------------------------------------------
#  Step 3
# -----------------------------------------------------------------------------
# As you learned in previous lessons, an if statement in Python can be used to
# run code depending on whether a condition is true. An if statement consists
# of the if keyword followed by a condition and a colon. The code that runs
# when the condition is true must be indented, and it is called the body of
# the if statement:
#
#     if condition:
#         # code to execute if condition is true
#
# A condition is often a comparison between two values. The greater than
# operator (>) evaluates to True when the left value is greater than the right
# value, and to False otherwise:
#
#     score = 85
#     print(score > 70)  # True
#     print(score > 90)  # False
#
# Because a comparison returns True or False, you can use it directly as the
# condition of an if statement:
#
#     score = 85
#     if score > 70:
#         print('You passed')  # You passed
#
# In this step, you will check whether the user is eligible to book a movie
# ticket based on their age.
#
# Task: Create an if statement that checks whether age is greater than 17.
# Inside the body of the if statement, print User is eligible to book a
# ticket. This will print the message only when the user's age is greater
# than 17.
#
# Remember to indent the body of the if statement and to surround the message
# with single or double quotes inside the print() call.

# base_price = 15
# age = 21
# seat_type = 'Gold'
# show_time = 'Evening'
#
# if age > 17:
#     print('User is eligible to book a ticket')
#     # User is eligible to book a ticket


# -----------------------------------------------------------------------------
#  Step 4
# -----------------------------------------------------------------------------
# The greater than or equal operator (>=) checks whether the value on its left
# is greater than or equal to the value on its right. Unlike the greater than
# operator (>), >= also evaluates to True when the two values are equal:
#
#     score = 50
#     print(score > 50)   # False
#     print(score >= 50)  # True
#
# Now you will check whether the user is allowed to book an evening show
# based on their age.
#
# Task: Create an if statement to check whether age is greater than or equal
# to 21. Inside the body of the if statement, print User is eligible for
# Evening shows.

# base_price = 15
# age = 21
# seat_type = 'Gold'
# show_time = 'Evening'
#
# if age > 17:
#     print('User is eligible to book a ticket')
#     # User is eligible to book a ticket
#
# if age >= 21:
#     print('User is eligible for Evening shows')
#     # User is eligible for Evening shows


# -----------------------------------------------------------------------------
#  Step 5
# -----------------------------------------------------------------------------
# In the previous step, you checked a condition using an if statement. The
# else clause is used to handle the case when the condition is false. Here's
# the syntax of an if...else statement:
#
#     if condition:
#         # code to execute if condition is True
#     else:
#         # code to execute if condition is False
#
# Task: Add an else clause to your if statement and print User is not eligible
# for Evening shows inside the else body. This will print only when the
# condition in the if statement is false.

# base_price = 15
# age = 21
# seat_type = 'Gold'
# show_time = 'Evening'
#
# if age > 17:
#     print('User is eligible to book a ticket')
#     # User is eligible to book a ticket
#
# if age >= 21:
#     print('User is eligible for Evening shows')
#     # User is eligible for Evening shows
# else:
#     print('User is not eligible for Evening shows')


# -----------------------------------------------------------------------------
#  Step 6
# -----------------------------------------------------------------------------
# Some information can only be true or false. As you have learned in previous
# lessons, this can be represented using boolean values.
#
# Task: Create a variable named is_member to indicate whether the user is a
# member and set its value to True. Below the is_member variable, create
# another variable named is_weekend to indicate whether the movie show is on a
# weekend and set its value to False. Do not surround the values with quotes.

# base_price = 15
# age = 21
# seat_type = 'Gold'
# show_time = 'Evening'
#
# if age > 17:
#     print('User is eligible to book a ticket')
#     # User is eligible to book a ticket
#
# if age >= 21:
#     print('User is eligible for Evening shows')
#     # User is eligible for Evening shows
# else:
#     print('User is not eligible for Evening shows')
#
# is_member = True
# is_weekend = False


# -----------------------------------------------------------------------------
#  Step 7
# -----------------------------------------------------------------------------
# The user qualifies for a membership discount if they are a member.
#
# Task: Create a variable named discount and set its value to 0. This will
# store the discount the user gets on the movie ticket.

# base_price = 15
# age = 21
# seat_type = 'Gold'
# show_time = 'Evening'
#
# if age > 17:
#     print('User is eligible to book a ticket')
#     # User is eligible to book a ticket
#
# if age >= 21:
#     print('User is eligible for Evening shows')
#     # User is eligible for Evening shows
# else:
#     print('User is not eligible for Evening shows')
#
# is_member = True
# is_weekend = False
#
# discount = 0


# -----------------------------------------------------------------------------
#  Step 8
# -----------------------------------------------------------------------------
# In Python, if conditions don't have to compare values explicitly to True or
# False. Instead, they rely on the truthiness of values. Truthy values
# evaluate to True in a boolean context, such as the condition of an if
# statement. These include non-zero numbers, non-empty strings, and the
# boolean value True:
#
#     if value:
#         print('value is truthy')
#
# Task: Create an if statement to check if is_member is truthy. Inside the
# body of the if statement, update the discount value to 3 and print User
# qualifies for membership discount to the terminal.

# base_price = 15
# age = 21
# seat_type = 'Gold'
# show_time = 'Evening'
#
# if age > 17:
#     print('User is eligible to book a ticket')
#     # User is eligible to book a ticket
#
# if age >= 21:
#     print('User is eligible for Evening shows')
#     # User is eligible for Evening shows
# else:
#     print('User is not eligible for Evening shows')
#
# is_member = True
# is_weekend = False
#
# discount = 0
# if is_member:
#     discount = 3
#     print('User qualifies for membership discount')
#     # User qualifies for membership discount


# -----------------------------------------------------------------------------
#  Step 9
# -----------------------------------------------------------------------------
# You should also handle the case when the user does not qualify for a
# membership discount.
#
# You also want to display the updated value of discount. Since it's an amount
# of money, it should be shown with two decimal places. As you learned in a
# previous lesson, you can do this with the .2f format specification inside
# an f-string. It works with integers too, so a value like 3 is displayed as
# 3.00.
#
# Task: Add an else clause to your if statement and print User does not
# qualify for membership discount inside the else body. Below the if...else
# statement, use an f-string to print Discount: followed by a space and
# discount formatted to two decimal places. Then check the output in the
# terminal.

# base_price = 15
# age = 21
# seat_type = 'Gold'
# show_time = 'Evening'
#
# if age > 17:
#     print('User is eligible to book a ticket')
#     # User is eligible to book a ticket
#
# if age >= 21:
#     print('User is eligible for Evening shows')
#     # User is eligible for Evening shows
# else:
#     print('User is not eligible for Evening shows')
#
# is_member = True
# is_weekend = False
#
# discount = 0
# if is_member:
#     discount = 3
#     print('User qualifies for membership discount')
#     # User qualifies for membership discount
# else:
#     print('User does not qualify for membership discount')
# print(f'Discount: {discount:.2f}')  # Discount: 3.00


# -----------------------------------------------------------------------------
#  Step 10
# -----------------------------------------------------------------------------
# In Python, the and operator is used to check if multiple conditions are
# true. Here's how you can use it to combine two conditions in an if
# statement:
#
#     if condition1 and condition2:
#         # code to execute if all conditions are True
#
# The membership discount should only apply to members if their age is
# greater than or equal to 21.
#
# Task: Update the condition of the if is_member: line by using the and
# operator to combine the existing condition with another condition checking
# if age is greater than or equal to 21.

# base_price = 15
# age = 21
# seat_type = 'Gold'
# show_time = 'Evening'
#
# if age > 17:
#     print('User is eligible to book a ticket')
#     # User is eligible to book a ticket
#
# if age >= 21:
#     print('User is eligible for Evening shows')
#     # User is eligible for Evening shows
# else:
#     print('User is not eligible for Evening shows')
#
# is_member = True
# is_weekend = False
#
# discount = 0
# if is_member and age >= 21:
#     discount = 3
#     print('User qualifies for membership discount')
#     # User qualifies for membership discount
# else:
#     print('User does not qualify for membership discount')
# print(f'Discount: {discount:.2f}')  # Discount: 3.00


# -----------------------------------------------------------------------------
#  Step 11
# -----------------------------------------------------------------------------
# Task: Change the value of the is_member variable to False, since the user is
# not a member. After that, you will see that the discount value now remains
# 0, because both conditions must be satisfied for the discount to apply.

# base_price = 15
# age = 21
# seat_type = 'Gold'
# show_time = 'Evening'
#
# if age > 17:
#     print('User is eligible to book a ticket')
#     # User is eligible to book a ticket
#
# if age >= 21:
#     print('User is eligible for Evening shows')
#     # User is eligible for Evening shows
# else:
#     print('User is not eligible for Evening shows')
#
# is_member = False
# is_weekend = False
#
# discount = 0
# if is_member and age >= 21:
#     discount = 3
#     print('User qualifies for membership discount')
# else:
#     print('User does not qualify for membership discount')
#     # User does not qualify for membership discount
# print(f'Discount: {discount:.2f}')  # Discount: 0.00


# -----------------------------------------------------------------------------
#  Step 12
# -----------------------------------------------------------------------------
# The equality operator (==) checks whether two values are equal and
# evaluates to True or False. It is different from the assignment operator
# (=), which stores a value in a variable:
#
#     color = 'red'               # assigns 'red' to color
#     print(color == 'red')       # True
#     print(color == 'blue')      # False
#
# Task: Create a variable named extra_charges and set it to 0. This will
# represent extra charges to apply to the movie ticket for evening shows.
# Then create an if statement to check if show_time is equal to the string
# Evening. Inside the body of the if statement, update the extra_charges
# value to 2 and print Extra charges will be applied to the terminal.

# base_price = 15
# age = 21
# seat_type = 'Gold'
# show_time = 'Evening'
#
# if age > 17:
#     print('User is eligible to book a ticket')
#     # User is eligible to book a ticket
#
# if age >= 21:
#     print('User is eligible for Evening shows')
#     # User is eligible for Evening shows
# else:
#     print('User is not eligible for Evening shows')
#
# is_member = False
# is_weekend = False
#
# discount = 0
# if is_member and age >= 21:
#     discount = 3
#     print('User qualifies for membership discount')
# else:
#     print('User does not qualify for membership discount')
#     # User does not qualify for membership discount
# print(f'Discount: {discount:.2f}')  # Discount: 0.00
#
# extra_charges = 0
# if show_time == 'Evening':
#     extra_charges = 2
#     print('Extra charges will be applied')
#     # Extra charges will be applied


# -----------------------------------------------------------------------------
#  Step 13
# -----------------------------------------------------------------------------
# Task: Add an else clause to your if statement and print No extra charges
# will be applied inside the else body. This will print the message only when
# the extra charges condition is false.
#
# Then, below the else clause, use an f-string to print Extra charges:
# followed by a space and extra_charges formatted to two decimal places. Then
# check the output in the terminal.

# base_price = 15
# age = 21
# seat_type = 'Gold'
# show_time = 'Evening'
#
# if age > 17:
#     print('User is eligible to book a ticket')
#     # User is eligible to book a ticket
#
# if age >= 21:
#     print('User is eligible for Evening shows')
#     # User is eligible for Evening shows
# else:
#     print('User is not eligible for Evening shows')
#
# is_member = False
# is_weekend = False
#
# discount = 0
# if is_member and age >= 21:
#     discount = 3
#     print('User qualifies for membership discount')
# else:
#     print('User does not qualify for membership discount')
#     # User does not qualify for membership discount
# print(f'Discount: {discount:.2f}')  # Discount: 0.00
#
# extra_charges = 0
# if show_time == 'Evening':
#     extra_charges = 2
#     print('Extra charges will be applied')
#     # Extra charges will be applied
# else:
#     print('No extra charges will be applied')
# print(f'Extra charges: {extra_charges:.2f}')  # Extra charges: 2.00


# -----------------------------------------------------------------------------
#  Step 14
# -----------------------------------------------------------------------------
# The or operator is used to check whether at least one of two conditions is
# true. Here's how you can use it with a comparison in an if statement:
#
#     day = 'Sunday'
#     is_raining = False
#
#     if day == 'Sunday' or is_raining:
#         print('Stay at home')  # Stay at home
#
# In the example above, Stay at home is printed because the first condition
# is true, even though is_raining is false.
#
# Extra charges should also apply on weekends.
#
# Task: Update the condition of the if show_time == 'Evening': line by using
# the or operator to combine the existing condition with a second condition
# checking if is_weekend is truthy.

# base_price = 15
# age = 21
# seat_type = 'Gold'
# show_time = 'Evening'
#
# if age > 17:
#     print('User is eligible to book a ticket')
#     # User is eligible to book a ticket
#
# if age >= 21:
#     print('User is eligible for Evening shows')
#     # User is eligible for Evening shows
# else:
#     print('User is not eligible for Evening shows')
#
# is_member = False
# is_weekend = False
#
# discount = 0
# if is_member and age >= 21:
#     discount = 3
#     print('User qualifies for membership discount')
# else:
#     print('User does not qualify for membership discount')
#     # User does not qualify for membership discount
# print(f'Discount: {discount:.2f}')  # Discount: 0.00
#
# extra_charges = 0
# if show_time == 'Evening' or is_weekend:
#     extra_charges = 2
#     print('Extra charges will be applied')
#     # Extra charges will be applied
# else:
#     print('No extra charges will be applied')
# print(f'Extra charges: {extra_charges:.2f}')  # Extra charges: 2.00


# -----------------------------------------------------------------------------
#  Step 15
# -----------------------------------------------------------------------------
# Now you will check if the user satisfies the conditions to book a movie
# ticket. Users aged 21 or above can always book tickets without any
# restrictions.
#
# Task: Create an if statement to check if age is greater than or equal to
# 21. Inside the body of the if statement, print Ticket booking condition
# satisfied to the terminal. Then add an else clause to your if statement and
# print Ticket booking failed due to restrictions inside the else body.

# base_price = 15
# age = 21
# seat_type = 'Gold'
# show_time = 'Evening'
#
# if age > 17:
#     print('User is eligible to book a ticket')
#     # User is eligible to book a ticket
#
# if age >= 21:
#     print('User is eligible for Evening shows')
#     # User is eligible for Evening shows
# else:
#     print('User is not eligible for Evening shows')
#
# is_member = False
# is_weekend = False
#
# discount = 0
# if is_member and age >= 21:
#     discount = 3
#     print('User qualifies for membership discount')
# else:
#     print('User does not qualify for membership discount')
#     # User does not qualify for membership discount
# print(f'Discount: {discount:.2f}')  # Discount: 0.00
#
# extra_charges = 0
# if show_time == 'Evening' or is_weekend:
#     extra_charges = 2
#     print('Extra charges will be applied')
#     # Extra charges will be applied
# else:
#     print('No extra charges will be applied')
# print(f'Extra charges: {extra_charges:.2f}')  # Extra charges: 2.00
#
# if age >= 21:
#     print('Ticket booking condition satisfied')
#     # Ticket booking condition satisfied
# else:
#     print('Ticket booking failed due to restrictions')


# -----------------------------------------------------------------------------
#  Step 16
# -----------------------------------------------------------------------------
# Users who are at least 18 years old but younger than 21 can book tickets,
# but only when show_time is not Evening.
#
# The inequality operator (!=) checks whether two values are not equal. It
# evaluates to True when the values are different, and False when they are
# the same:
#
#     day = 'Monday'
#     print(day != 'Sunday')  # True
#     print(day != 'Monday')  # False
#
# When and and or are used in the same expression, and has a higher
# precedence than or. This means the conditions joined with and are grouped
# together as if they were inside parentheses. Precedence determines
# grouping, while short-circuiting determines whether the right operand needs
# to be evaluated:
#
#     has_key = True
#     knows_code = False
#     is_daytime = False
#
#     print(has_key or knows_code and is_daytime)  # True
#
# In the example above, the expression is grouped as
# has_key or (knows_code and is_daytime). Since has_key is True, or
# short-circuits: Python skips knows_code and is_daytime, and the result is
# True.
#
# Task: Update the condition of the if age >= 21: line. Use the and operator
# to build an expression checking if age is greater than or equal to 18 and
# show_time is not Evening. Then use the or operator to combine that
# expression with the existing condition. Do not create new variables.

# base_price = 15
# age = 21
# seat_type = 'Gold'
# show_time = 'Evening'
#
# if age > 17:
#     print('User is eligible to book a ticket')
#     # User is eligible to book a ticket
#
# if age >= 21:
#     print('User is eligible for Evening shows')
#     # User is eligible for Evening shows
# else:
#     print('User is not eligible for Evening shows')
#
# is_member = False
# is_weekend = False
#
# discount = 0
# if is_member and age >= 21:
#     discount = 3
#     print('User qualifies for membership discount')
# else:
#     print('User does not qualify for membership discount')
#     # User does not qualify for membership discount
# print(f'Discount: {discount:.2f}')  # Discount: 0.00
#
# extra_charges = 0
# if show_time == 'Evening' or is_weekend:
#     extra_charges = 2
#     print('Extra charges will be applied')
#     # Extra charges will be applied
# else:
#     print('No extra charges will be applied')
# print(f'Extra charges: {extra_charges:.2f}')  # Extra charges: 2.00
#
# if age >= 21 or age >= 18 and show_time != 'Evening':
#     print('Ticket booking condition satisfied')
#     # Ticket booking condition satisfied
# else:
#     print('Ticket booking failed due to restrictions')


# -----------------------------------------------------------------------------
#  Step 17
# -----------------------------------------------------------------------------
# There is one more exception to the booking rules: users who are at least 18
# years old but younger than 21 can book Evening shows if they are members.
#
# As you saw in the previous step, and has a higher precedence than or, so
# conditions joined with and are grouped together as if they were wrapped in
# parentheses. You can use parentheses () to change how conditions are
# grouped:
#
#     if condition1 and (condition2 or condition3):
#         # code to execute if the conditions evaluate to True
#     else:
#         # code to execute if the conditions evaluate to False
#
# Task: Update the condition of the
# if age >= 21 or age >= 18 and show_time != 'Evening': line to add another
# condition, using the or operator, that checks if is_member is truthy. Use
# parentheses () to group the show_time != 'Evening' and is_member conditions
# together, as shown in the example above.

# base_price = 15
# age = 21
# seat_type = 'Gold'
# show_time = 'Evening'
#
# if age > 17:
#     print('User is eligible to book a ticket')
#     # User is eligible to book a ticket
#
# if age >= 21:
#     print('User is eligible for Evening shows')
#     # User is eligible for Evening shows
# else:
#     print('User is not eligible for Evening shows')
#
# is_member = False
# is_weekend = False
#
# discount = 0
# if is_member and age >= 21:
#     discount = 3
#     print('User qualifies for membership discount')
# else:
#     print('User does not qualify for membership discount')
#     # User does not qualify for membership discount
# print(f'Discount: {discount:.2f}')  # Discount: 0.00
#
# extra_charges = 0
# if show_time == 'Evening' or is_weekend:
#     extra_charges = 2
#     print('Extra charges will be applied')
#     # Extra charges will be applied
# else:
#     print('No extra charges will be applied')
# print(f'Extra charges: {extra_charges:.2f}')  # Extra charges: 2.00
#
# if age >= 21 or age >= 18 and (show_time != 'Evening' or is_member):
#     print('Ticket booking condition satisfied')
#     # Ticket booking condition satisfied
# else:
#     print('Ticket booking failed due to restrictions')


# -----------------------------------------------------------------------------
#  Step 18
# -----------------------------------------------------------------------------
# In Python, an if statement can also be placed inside the body of another if
# statement. This is called a nested if statement. A nested if statement lets
# you check an additional condition only after the first condition has
# already been satisfied: the inner if statement runs only if the outer if
# condition is true.
#
#     if condition1:
#         # code to execute if condition1 is True
#         if condition2:
#             # code to execute if both conditions are True
#
# Now you will calculate service charges based on the type of seat the user
# has selected.
#
# Task: Inside the body of the last if statement, below the
# print('Ticket booking condition satisfied') line, create a variable named
# service_charges and set it to 0. Make sure to indent your code by four
# spaces to keep it inside the outer if statement body.
#
# Then create a nested if statement to check if seat_type is equal to
# Premium. Inside the body of the nested if statement, update the
# service_charges value to 5.

# base_price = 15
# age = 21
# seat_type = 'Gold'
# show_time = 'Evening'
#
# if age > 17:
#     print('User is eligible to book a ticket')
#     # User is eligible to book a ticket
#
# if age >= 21:
#     print('User is eligible for Evening shows')
#     # User is eligible for Evening shows
# else:
#     print('User is not eligible for Evening shows')
#
# is_member = False
# is_weekend = False
#
# discount = 0
# if is_member and age >= 21:
#     discount = 3
#     print('User qualifies for membership discount')
# else:
#     print('User does not qualify for membership discount')
#     # User does not qualify for membership discount
# print(f'Discount: {discount:.2f}')  # Discount: 0.00
#
# extra_charges = 0
# if show_time == 'Evening' or is_weekend:
#     extra_charges = 2
#     print('Extra charges will be applied')
#     # Extra charges will be applied
# else:
#     print('No extra charges will be applied')
# print(f'Extra charges: {extra_charges:.2f}')  # Extra charges: 2.00
#
# if age >= 21 or age >= 18 and (show_time != 'Evening' or is_member):
#     print('Ticket booking condition satisfied')
#     # Ticket booking condition satisfied
#     service_charges = 0
#     if seat_type == 'Premium':
#         service_charges = 5
# else:
#     print('Ticket booking failed due to restrictions')


# -----------------------------------------------------------------------------
#  Step 19
# -----------------------------------------------------------------------------
# Task: Still inside the body of the outer if statement, add an else clause
# to the nested if seat_type == 'Premium': statement and update the
# service_charges value to 1 inside the else body. Make sure to keep the else
# indented by four spaces so it stays inside the outer if statement body.

# base_price = 15
# age = 21
# seat_type = 'Gold'
# show_time = 'Evening'
#
# if age > 17:
#     print('User is eligible to book a ticket')
#     # User is eligible to book a ticket
#
# if age >= 21:
#     print('User is eligible for Evening shows')
#     # User is eligible for Evening shows
# else:
#     print('User is not eligible for Evening shows')
#
# is_member = False
# is_weekend = False
#
# discount = 0
# if is_member and age >= 21:
#     discount = 3
#     print('User qualifies for membership discount')
# else:
#     print('User does not qualify for membership discount')
#     # User does not qualify for membership discount
# print(f'Discount: {discount:.2f}')  # Discount: 0.00
#
# extra_charges = 0
# if show_time == 'Evening' or is_weekend:
#     extra_charges = 2
#     print('Extra charges will be applied')
#     # Extra charges will be applied
# else:
#     print('No extra charges will be applied')
# print(f'Extra charges: {extra_charges:.2f}')  # Extra charges: 2.00
#
# if age >= 21 or age >= 18 and (show_time != 'Evening' or is_member):
#     print('Ticket booking condition satisfied')
#     # Ticket booking condition satisfied
#     service_charges = 0
#     if seat_type == 'Premium':
#         service_charges = 5
#     else:
#         service_charges = 1
# else:
#     print('Ticket booking failed due to restrictions')


# -----------------------------------------------------------------------------
#  Step 20
# -----------------------------------------------------------------------------
# The if...elif...else statement is used to check multiple conditions in
# order. Python checks each condition from top to bottom and runs the body of
# the first one that is True:
#
#     if condition1:
#         # code to execute if condition1 is True
#     elif condition2:
#         # code to execute if condition1 is False and condition2 is True
#     else:
#         # code to execute if all conditions are False
#
# Task: Still inside the body of the outer if statement, add an elif clause
# between the if seat_type == 'Premium': and else: lines, and check if
# seat_type is equal to Gold. Inside the body of the elif clause, update the
# value of service_charges to 3.
#
# Below the nested if...elif...else statement, use an f-string to print
# Service charges: followed by a space and service_charges formatted to two
# decimal places. Then check the output in the terminal.

# base_price = 15
# age = 21
# seat_type = 'Gold'
# show_time = 'Evening'
#
# if age > 17:
#     print('User is eligible to book a ticket')
#     # User is eligible to book a ticket
#
# if age >= 21:
#     print('User is eligible for Evening shows')
#     # User is eligible for Evening shows
# else:
#     print('User is not eligible for Evening shows')
#
# is_member = False
# is_weekend = False
#
# discount = 0
# if is_member and age >= 21:
#     discount = 3
#     print('User qualifies for membership discount')
# else:
#     print('User does not qualify for membership discount')
#     # User does not qualify for membership discount
# print(f'Discount: {discount:.2f}')  # Discount: 0.00
#
# extra_charges = 0
# if show_time == 'Evening' or is_weekend:
#     extra_charges = 2
#     print('Extra charges will be applied')
#     # Extra charges will be applied
# else:
#     print('No extra charges will be applied')
# print(f'Extra charges: {extra_charges:.2f}')  # Extra charges: 2.00
#
# if age >= 21 or age >= 18 and (show_time != 'Evening' or is_member):
#     print('Ticket booking condition satisfied')
#     # Ticket booking condition satisfied
#     service_charges = 0
#     if seat_type == 'Premium':
#         service_charges = 5
#     elif seat_type == 'Gold':
#         service_charges = 3
#     else:
#         service_charges = 1
#     print(f'Service charges: {service_charges:.2f}')
#     # Service charges: 3.00
# else:
#     print('Ticket booking failed due to restrictions')


# -----------------------------------------------------------------------------
#  Step 21
# -----------------------------------------------------------------------------
# In this final step, you will calculate the final price of the movie ticket
# using the values calculated in the previous steps.
#
# The final ticket price is calculated by adding the extra charges and service
# charges to the base price, and then subtracting the discount. To subtract
# one number from another, you can use the subtraction operator (-). You can
# also combine it with the + operator in the same expression:
#
#     total_cost = 50
#     shipping = 5
#     coupon = 10
#
#     amount_due = total_cost + shipping - coupon
#     print(amount_due)  # 45
#
# Task: Inside the body of the last if statement, below the line that prints
# the service charges, calculate the final price of the ticket and store it in
# a variable named final_price.
#
# Finally, use an f-string to print Final price of ticket: followed by a space
# and final_price formatted to two decimal places.


# =============================================================================
#  Final solution (uncommented so you can run this file)
# =============================================================================

# --- Ticket and user info ---
base_price = 15
age = 21
seat_type = 'Gold'
show_time = 'Evening'

# --- Age eligibility ---
if age > 17:
    print('User is eligible to book a ticket')

if age >= 21:
    print('User is eligible for Evening shows')
else:
    print('User is not eligible for Evening shows')

# --- Membership discount ---
is_member = False
is_weekend = False

discount = 0
if is_member and age >= 21:
    discount = 3
    print('User qualifies for membership discount')
else:
    print('User does not qualify for membership discount')
print(f'Discount: {discount:.2f}')

# --- Extra charges (evening or weekend shows) ---
extra_charges = 0
if show_time == 'Evening' or is_weekend:
    extra_charges = 2
    print('Extra charges will be applied')
else:
    print('No extra charges will be applied')
print(f'Extra charges: {extra_charges:.2f}')

# --- Booking check, service charges and final price ---
if age >= 21 or age >= 18 and (show_time != 'Evening' or is_member):
    print('Ticket booking condition satisfied')

    service_charges = 0
    if seat_type == 'Premium':
        service_charges = 5
    elif seat_type == 'Gold':
        service_charges = 3
    else:
        service_charges = 1
    print(f'Service charges: {service_charges:.2f}')

    final_price = base_price + extra_charges + service_charges - discount
    print(f'Final price of ticket: {final_price:.2f}')
else:
    print('Ticket booking failed due to restrictions')

# Expected output:
# User is eligible to book a ticket
# User is eligible for Evening shows
# User does not qualify for membership discount
# Discount: 0.00
# Extra charges will be applied
# Extra charges: 2.00
# Ticket booking condition satisfied
# Service charges: 3.00
# Final price of ticket: 20.00
