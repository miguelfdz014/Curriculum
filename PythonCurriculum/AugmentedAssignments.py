# =============================================================================
#  How Do Augmented Assignments Work?
# =============================================================================
#
# You have already used augmented assignment with strings. Now let's look at
# how it works with numbers.
#
# An augmented assignment applies an operation and stores the result back in
# the same variable, all in one step.


# -----------------------------------------------------------------------------
#  Syntax
# -----------------------------------------------------------------------------
# The basic syntax of an augmented assignment looks like this:

# variable <operator>= value

# For numeric variables, this is a shorter way to write the following
# assignment:

# variable = variable <operator> value


# -----------------------------------------------------------------------------
#  Why Use Augmented Assignment?
# -----------------------------------------------------------------------------
# Augmented assignment gives you a concise, readable way to update a
# variable's value without repeating the variable name. In turn, this reduces
# potential errors that might come from a typo or something similar.

# Arithmetic and bitwise operators both have augmented assignment forms.
# Let's look at the arithmetic ones.


# -----------------------------------------------------------------------------
#  Addition Assignment  (+=)
# -----------------------------------------------------------------------------
# Adds the right operand to the left variable and stores the sum back in the
# left variable:

# my_var = 10
# my_var += 5
# print(my_var)  # 15


# -----------------------------------------------------------------------------
#  Subtraction Assignment  (-=)
# -----------------------------------------------------------------------------
# Subtracts the right operand from the left variable and stores the
# difference back in the left variable:

# count = 14
# count -= 3
# print(count)  # 11


# -----------------------------------------------------------------------------
#  Multiplication Assignment  (*=)
# -----------------------------------------------------------------------------
# Multiplies the left variable by the right operand and stores the product
# back in the left variable:

# product = 65
# product *= 7
# print(product)  # 455


# -----------------------------------------------------------------------------
#  Division Assignment  (/=)
# -----------------------------------------------------------------------------
# Divides the left variable by the right operand and stores the result back
# in the left variable. The result is always a float:

# price = 100
# price /= 4
# print(price)  # 25.0


# -----------------------------------------------------------------------------
#  Floor Division Assignment  (//=)
# -----------------------------------------------------------------------------
# Floor-divides the left variable by the right operand and stores the result
# back in the left variable:

# total_pages = 23
# total_pages //= 5
# print(total_pages)  # 4


# -----------------------------------------------------------------------------
#  Modulo Assignment  (%=)
# -----------------------------------------------------------------------------
# Computes the remainder of the left variable divided by the right operand
# and stores it back in the left variable:

# bits = 35
# bits %= 2
# print(bits)  # 1


# -----------------------------------------------------------------------------
#  Exponentiation Assignment  (**=)
# -----------------------------------------------------------------------------
# Raises the left variable to the power of the right operand and stores the
# result back in the left variable:

# power = 2
# power **= 3
# print(power)  # 8


# =============================================================================
#  Review Questions
# =============================================================================

# Q1: What is the main advantage of using augmented assignment operators?
# A:  They update a variable without repeating the variable name.

# Q2: Which statement is equivalent to count -= 1?
# A:  count = count - 1

# Q3: Which augmented assignment operator raises a variable to a power and
#     stores the result back in the variable?
# A:  **=
