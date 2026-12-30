# =============================================================================
#  What Are the Common Data Types in Python?
# =============================================================================
#
# Before working with Python variables, it's important to understand data
# types. A data type describes the kind of value a variable holds, for
# example a number or a piece of text. Programming languages use data types
# so they know how to store and work with different kinds of information.


# -----------------------------------------------------------------------------
#  Dynamic Typing
# -----------------------------------------------------------------------------
# Python is a dynamically typed language. This means you do not specify a
# variable's data type when you create it. Python determines the type from
# the value assigned to the variable.
#
# Here are some examples:

# name = 'John Doe'  # A string
# age = 25           # An integer

# A variable can later be assigned a value of a different type:

# age = 25
# age = 'Twenty-five'

# After the second assignment, `age` contains a string instead of an integer.


# -----------------------------------------------------------------------------
#  Four Core Data Types
# -----------------------------------------------------------------------------
# For now, focus on four data types that you will use throughout this module.

# Integer: A whole number without decimals, for example 10 or -5.

# my_integer_var = 10
# print('Integer:', my_integer_var)  # Integer: 10

# Float: A number with a decimal point, like 4.41 or -0.4.

# my_float_var = 4.50
# print('Float:', my_float_var)  # Float: 4.5

# String: A sequence of characters enclosed in single or double quotation
# marks, like 'Hello World'.

# my_string_var = 'hello'
# print('String:', my_string_var)  # String: hello

# Boolean: A true-or-false type, written as True or False.

# my_boolean_var = True
# print('Boolean:', my_boolean_var)  # Boolean: True


# =============================================================================
#  Review Questions
# =============================================================================

# Q1: What does it mean that Python is dynamically typed?
# A:  Python determines the data type based on the assigned value.

# Q2: What is the difference between the integer and float data types?
# A:  Integers are whole numbers without decimals, while floats are numbers
#     with decimal points.

# Q3: Which of the following is a true-or-false type in Python?
# A:  Boolean


# =============================================================================
#  Mini Program: Game Character Sheet
# =============================================================================
# This program describes a game character using the four core data types. At
# the end, one variable changes type to prove that Python is dynamically
# typed.
#
# The code below is left uncommented so you can run this file.

# We never tell Python the type. It works it out from each value.
character_name = 'Luna'  # String: text inside quotes
lives = 3                # Integer: a whole number
speed = 7.5              # Float: a number with a decimal point
has_shield = True        # Boolean: only True or False

print('Name:', character_name)    # Name: Luna
print('Lives:', lives)            # Lives: 3
print('Speed:', speed)            # Speed: 7.5
print('Has shield:', has_shield)  # Has shield: True

# Dynamic typing: the same variable can hold an integer now and a string
# later, and Python does not complain.
lives = 'Unlimited'
print('Lives now:', lives)  # Lives now: Unlimited
