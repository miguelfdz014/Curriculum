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

# name = 'John Doe'
# age = 26

# name_and_age = f'My name is {name} and I am {age} years old'
# print(name_and_age)  # My name is John Doe and I am 26 years old

# num1 = 5
# num2 = 10
# print(f'The sum of {num1} and {num2} is {num1 + num2}')
# The sum of 5 and 10 is 15

# Notice that you don't need to convert non-string types with str(). In the
# examples above, the values of the `age`, `num1`, and `num2` variables are
# converted into strings under the hood during interpolation.


# =============================================================================
#  Review Questions
# =============================================================================

# Q1: What operator can you use to concatenate strings in Python?
# A:  The + operator.

# Q2: What does the str() function do?
# A:  It returns a string version of the given value.

# Q3: What is string interpolation?
# A:  The process of inserting variables and expressions into a string.


# =============================================================================
#  Mini Program: Name Tag Maker
# =============================================================================
# This program builds a name tag in different ways. It proves that + joins
# strings, * repeats them, and an f-string does the same job with less work.
#
# The code below is left uncommented so you can run this file.

first_name = 'Alex'
last_name = 'Rivers'
age = 30

# The * operator repeats a string, which is handy for drawing lines.
line = '=' * 20
print(line)  # ====================

# The + operator joins strings. We add the space ourselves with ' '.
full_name = first_name + ' ' + last_name
print(full_name)  # Alex Rivers

# age is a number, so str() turns it into text before we join it.
age_text = 'Age: ' + str(age)
print(age_text)  # Age: 30

# += adds more text to the end of the same variable.
age_text += ' years'
print(age_text)  # Age: 30 years

# An f-string puts the values straight inside {}. No + or str() needed.
print(f'Hi, I am {full_name} and I am {age}')
# Hi, I am Alex Rivers and I am 30

# You can even do math inside the braces.
print(f'Next year I will be {age + 1}')  # Next year I will be 31
print(line)  # ====================
