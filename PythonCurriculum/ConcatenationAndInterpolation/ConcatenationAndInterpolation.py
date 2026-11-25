# =============================================================================
#  What Are String Concatenation and String Interpolation?
# =============================================================================
#
# When working with strings, combining different pieces of text together is
# a common operation you'll often find yourself dealing with.


# -----------------------------------------------------------------------------
#  Concatenating Strings
# -----------------------------------------------------------------------------
# In Python, you can combine multiple strings with the plus (+) operator.
# This process is called string concatenation. Here's how to concatenate two
# strings with the plus operator:

# my_str_1 = 'Hello'
# my_str_2 = "World"
#
# str_plus_str = my_str_1 + ' ' + my_str_2
# print(str_plus_str)  # Hello World


# -----------------------------------------------------------------------------
#  Repeating Strings
# -----------------------------------------------------------------------------
# You can repeat a string by multiplying it by an integer using the *
# operator. The string is repeated the specified number of times:

# sound = 'ha'
# repeated_sound = sound * 3
# print(repeated_sound)  # hahaha


# -----------------------------------------------------------------------------
#  Concatenating Strings with Numbers
# -----------------------------------------------------------------------------
# Concatenation only works with strings. If you try to concatenate a string
# with a number, you'll get a TypeError:

# name = 'John Doe'
# age = 26
#
# name_and_age = name + age
# # TypeError: can only concatenate str (not "int") to str

# This happens because Python does not automatically convert other data
# types, like integers, into strings when you concatenate them. To fix that,
# convert the number into a string with the built-in str() function, which
# returns the string representation of the given value without modifying the
# original value:

# name = 'John Doe'
# age = 26
#
# name_and_age = name + str(age)
# print(name_and_age)  # John Doe26


# -----------------------------------------------------------------------------
#  The Augmented Assignment Operator (+=)
# -----------------------------------------------------------------------------
# You can also use the augmented assignment operator for concatenation. It is
# written as a plus and equals sign (+=), and it performs both concatenation
# and assignment in one step. Here it is in action:

# name = 'John Doe'
# age = 26
#
# name_and_age = name        # Start with the name
# name_and_age += str(age)   # Append the age as a string
#
# print(name_and_age)  # John Doe26


# -----------------------------------------------------------------------------
#  String Interpolation (f-strings)
# -----------------------------------------------------------------------------
# The process of inserting variables and expressions into a string is called
# interpolation. Python has a kind of string called an f-string (short for
# formatted string literal), which lets you handle interpolation with a
# compact and readable syntax. Here's an example:

name = 'John Doe'
age = 26

name_and_age = f'My name is {name} and I am {age} years old'
print(name_and_age)  # My name is John Doe and I am 26 years old

num1 = 5
num2 = 10
print(f'The sum of {num1} and {num2} is {num1 + num2}')
# The sum of 5 and 10 is 15

# Notice that you don't need to convert non-string types with str(). In the
# examples above, the values of the `age`, `num1`, and `num2` variables are
# converted into strings under the hood during interpolation.


# =============================================================================
#  Review Questions
# =============================================================================

# Q: What operator can you use to concatenate strings in Python?
# A: The + operator.

# Q: What does the str() function do?
# A: It returns a string version of the given value.

# Q: What is string interpolation?
# A: The process of inserting variables and expressions into a string.
