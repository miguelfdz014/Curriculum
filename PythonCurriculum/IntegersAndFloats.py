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

# my_int_1 = 56
# my_int_2 = 12

# div_ints = my_int_1 / my_int_2
# print('Division:', div_ints)  # Division: 4.666666666666667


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


# -----------------------------------------------------------------------------
#  Working with Floats
# -----------------------------------------------------------------------------
# Floats are numbers with a decimal point (floating-point numbers), such as
# 3.14, -0.5, or 0.0:

# my_float_1 = -12.0
# my_float_2 = 4.9

# print(type(my_float_1))  # <class 'float'>
# print(type(my_float_2))  # <class 'float'>


# -----------------------------------------------------------------------------
#  Float Addition  (+)
# -----------------------------------------------------------------------------
# Here's how to perform an addition operation with floats:

# my_float_1 = 5.4
# my_float_2 = 12.0

# float_addition = my_float_1 + my_float_2
# print('Float Addition:', float_addition)  # Float Addition: 17.4


# -----------------------------------------------------------------------------
#  Float Subtraction  (-)
# -----------------------------------------------------------------------------
# Here's how to perform a subtraction operation with floats:

# my_float_1 = 5.4
# my_float_2 = 12.0

# float_subtraction = my_float_2 - my_float_1
# print('Float Subtraction:', float_subtraction)  # Float Subtraction: 6.6


# -----------------------------------------------------------------------------
#  Float Multiplication  (*)
# -----------------------------------------------------------------------------
# Here's how to perform a multiplication operation with floats.
# Note: the ...01 at the end is a small rounding error (see "Floating Point
# Representation and Rounding Errors" below).

# my_float_1 = 5.4
# my_float_2 = 12.0

# float_multiplication = my_float_2 * my_float_1
# print('Float Multiplication:', float_multiplication)  # Float Multiplication: 64.80000000000001


# -----------------------------------------------------------------------------
#  Float Division  (/)
# -----------------------------------------------------------------------------
# And here's how to perform a division operation with floats:

# my_float_1 = 5.4
# my_float_2 = 12.0

# float_division = my_float_2 / my_float_1
# print('Float Division:', float_division)  # Float Division: 2.222222222222222


# -----------------------------------------------------------------------------
#  Floating Point Representation and Rounding Errors
# -----------------------------------------------------------------------------
# Sometimes, you might notice that the result of an operation involving
# floats has more decimal digits than expected. For example, the sum
# 0.1 + 0.2 equals 0.30000000000000004 instead of 0.3.
#
# This happens because numbers are stored in binary format, and some
# fractions cannot be represented exactly in binary. As a result, they are
# stored as finite approximations, in the same way the fraction 1/3 cannot
# be represented with a finite number of digits in decimal and is truncated
# after a certain number of its infinite digits (0.33333...).
#
# This leads to small rounding errors.

# print(0.1 + 0.2)  # 0.30000000000000004


# -----------------------------------------------------------------------------
#  Mixing Integers and Floats
# -----------------------------------------------------------------------------
# If you add an integer and a float, the result is automatically converted
# to a float:

# my_int = 56
# my_float = 5.4

# sum_int_and_float = my_int + my_float

# print(sum_int_and_float)        # 61.4
# print(type(sum_int_and_float))  # <class 'float'>

# The same is true for the other basic arithmetic operations (subtraction,
# multiplication, and division): if you mix integers and floats, Python
# returns a float as the result.


# =============================================================================
#  Performing Complex Arithmetic Operations
# =============================================================================
# You can also perform more complex calculations with both integers and
# floats, such as:
#   - getting the remainder of two numbers with the modulo operator  (%)
#   - floor division                                                 (//)
#   - exponentiation                                                 (**)


# -----------------------------------------------------------------------------
#  Modulo  (%)
# -----------------------------------------------------------------------------
# The modulo operator returns the remainder when the value on the left is
# divided by the value on the right:

# my_int_1 = 56
# my_int_2 = 12

# my_float_1 = 5.4
# my_float_2 = 12.0

# mod_ints = my_int_1 % my_int_2
# mod_floats = my_float_2 % my_float_1

# print('Integer Modulo:', mod_ints)    # Integer Modulo: 8
# print('Float Modulo:', mod_floats)    # Float Modulo: 1.1999999999999993


# -----------------------------------------------------------------------------
#  Floor Division  (//)
# -----------------------------------------------------------------------------
# Floor division divides two numbers and returns the greatest integer less
# than or equal to the result. With floats, the answer is still a float
# (2.0, not 2).

# my_int_1 = 56
# my_int_2 = 12

# my_float_1 = 5.4
# my_float_2 = 12.0

# floor_div_ints = my_int_1 // my_int_2
# floor_div_floats = my_float_2 // my_float_1

# print('Integer Floor Division:', floor_div_ints)    # Integer Floor Division: 4
# print('Float Floor Division:', floor_div_floats)    # Float Floor Division: 2.0


# -----------------------------------------------------------------------------
#  Exponentiation  (**)
# -----------------------------------------------------------------------------
# Exponentiation raises a number to the power of another:

my_int_1 = 56
my_int_2 = 12

my_float_1 = 5.4
my_float_2 = 12.0

exp_ints = my_int_1 ** my_int_2
exp_floats = my_float_1 ** my_float_2

print('Integer Exponentiation:', exp_ints)    # Integer Exponentiation: 951166013805414055936
print('Float Exponentiation:', exp_floats)    # Float Exponentiation: 614787626.1765089
