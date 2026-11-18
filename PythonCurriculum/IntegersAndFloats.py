# =============================================================================
#  How Do You Work with Integers and Floating Point Numbers?
# =============================================================================
#
# Integers and floats are the primary numeric data types in Python. With
# them, you can store numeric data and perform mathematical operations.
#
# Let's look at what integers and floats are, how to perform arithmetic
# calculations with them, and at several built-in functions Python provides
# for working with both.


# -----------------------------------------------------------------------------
#  Working with Integers
# -----------------------------------------------------------------------------
# Integers are whole numbers without decimal points, including positive
# numbers, negative numbers, and zero:

# my_int_1 = 56
# my_int_2 = -4

# print(type(my_int_1))  # <class 'int'>
# print(type(my_int_2))  # <class 'int'>


# -----------------------------------------------------------------------------
#  Addition  (+)
# -----------------------------------------------------------------------------
# Here's how to perform an addition operation with integers:

# my_int_1 = 56
# my_int_2 = 12

# sum_ints = my_int_1 + my_int_2
# print('Integer Addition:', sum_ints)  # Integer Addition: 68


# -----------------------------------------------------------------------------
#  Subtraction  (-)
# -----------------------------------------------------------------------------
# Here's how to perform a subtraction operation with integers:

# my_int_1 = 56
# my_int_2 = 12

# diff_ints = my_int_1 - my_int_2
# print('Integer Subtraction:', diff_ints)  # Integer Subtraction: 44


# -----------------------------------------------------------------------------
#  Multiplication  (*)
# -----------------------------------------------------------------------------
# Here's how to perform a multiplication operation with integers:

# my_int_1 = 12
# my_int_2 = 4

# product_ints = my_int_1 * my_int_2
# print('Integer Multiplication:', product_ints)  # Integer Multiplication: 48


# -----------------------------------------------------------------------------
#  Division  (/)
# -----------------------------------------------------------------------------
# And here's how to perform a division operation with integers.
# Note: dividing two integers with / always gives you a float.

my_int_1 = 56
my_int_2 = 12

div_ints = my_int_1 / my_int_2
print('Division:', div_ints)  # Division: 4.666666666666667


# -----------------------------------------------------------------------------
#  Side Note: Comma Style vs. f-strings in print()
# -----------------------------------------------------------------------------
# Why does the print above have no f, with only the text in quotes?
#
# print('Division:', div_ints) passes TWO separate arguments, split by the
# comma:
#     1. 'Division:'  -> a string (text inside quotes)
#     2. div_ints     -> a variable (no quotes, so Python uses its value)
#
# print() shows each argument with a space between them.
# If you wrote 'div_ints' in quotes, it would print the word, not the number.
#
# The f-string version gives the same output using ONE string:
#
#     print(f'Division: {div_ints}')  # Division: 4.666666666666667
#
# The f lets you put variables inside {} and Python fills in their values.
#
#   - Comma style:    quick, and adds the space for you.
#   - f-string style: better for values in the middle of a sentence, and lets
#                     you format numbers:
#
#     print(f'Division: {div_ints:.2f}')  # Division: 4.67
#
# Single quotes '...' and double quotes "..." mean the same thing in Python.
# Use double quotes when the text has an apostrophe: "It's fine"
