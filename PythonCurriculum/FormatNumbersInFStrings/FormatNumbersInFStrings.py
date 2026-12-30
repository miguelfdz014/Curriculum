# =============================================================================
#  How Do You Format Numbers in F-Strings?
# =============================================================================
#
# Sometimes a number is fine for your calculation but looks a bit unfinished
# when you print it. If you are showing a price, for example, 12.50 may feel
# more natural than 12.5.
#
# An f-string lets you control how a number looks when displayed without
# changing the original value, so you can keep using it in calculations.


# -----------------------------------------------------------------------------
#  How Format Specifications Work
# -----------------------------------------------------------------------------
# The expression f"{value:.2f}" displays value with exactly two digits after
# the decimal point. Inside the braces, each character has a specific role:
#
#   :   introduces the format specification
#   .2  selects two decimal places
#   f   selects fixed-point presentation, which displays the number in
#       decimal notation
#
# That means print(f"{12.5:.2f}") produces 12.50, while still leaving the
# original value unchanged:

# value = 12.5

# print(f"{value:.2f}")  # 12.50
# print(value)           # 12.5

# The output shows 12.50 because the .2f format specification always displays
# two decimal places, so Python pads the result with a trailing zero. The
# value stored in value is still 12.5.


# -----------------------------------------------------------------------------
#  Rounding for Display
# -----------------------------------------------------------------------------
# Formatting a value like 12.3456 with .2f produces 12.35, because the number
# must be rounded for display:

# value = 12.3456

# print(f"{value:.2f}")  # 12.35
# print(value)           # 12.3456


# -----------------------------------------------------------------------------
#  Formatting with an F-String Produces a String
# -----------------------------------------------------------------------------
# An f-string always produces a string:

# value = 12.3456
# display = f"{value:.2f}"

# print(display)        # 12.35
# print(value)          # 12.3456

# print(type(display))  # <class 'str'>
# print(type(value))    # <class 'float'>

# This means you can save the resulting string separately and still use the
# original number in calculations.


# -----------------------------------------------------------------------------
#  How round() Differs from F-String Formatting
# -----------------------------------------------------------------------------
# An expression like round(value, 2) gives you a numeric result you can use
# in further calculations.
#
# Printing that result uses Python's usual number display, so trailing zeros
# are not guaranteed:

# value = 12.5

# rounded_value = round(value, 2)
# formatted_value = f"{value:.2f}"

# print(rounded_value)    # 12.5
# print(formatted_value)  # 12.50


# -----------------------------------------------------------------------------
#  Formatting Doesn't Change the Underlying Value
# -----------------------------------------------------------------------------
# As you saw earlier, some decimal numbers like 0.1 and 0.2 can only be
# approximated as floats. Therefore, their sum can look a little surprising
# when printed directly:

# total = 0.1 + 0.2

# print(total)           # 0.30000000000000004
# print(f"{total:.2f}")  # 0.30

# The f-string rounds the sum only for display. Any calculation that uses
# total still uses the same floating-point value.


# =============================================================================
#  Review Questions
# =============================================================================

# Q1: What is the key difference between using round(value, 2) and
#     f"{value:.2f}"?
# A:  round() returns a numeric value, while the f-string returns a string.

# Q2: Why does print(f"{0.1 + 0.2:.2f}") display 0.30 while
#     print(0.1 + 0.2) shows a long decimal?
# A:  The f-string rounds the sum only for display, leaving the value
#     unchanged.

# Q3: What does the expression f"{value:.2f}" do when formatting a number?
# A:  It displays the value with exactly two digits after the decimal point.


# =============================================================================
#  Mini Program: Price Tag
# =============================================================================
# This program prints a price tag. It proves that :.2f changes how a number
# looks, not the number itself, and shows how that differs from round().
#
# The code below is left uncommented so you can run this file.

price = 19.5

# round() returns a number, and Python hides the zero at the end.
print('With round():', round(price, 2))  # With round(): 19.5

# :.2f always shows two decimal places, so it looks like a real price.
price_tag = f'{price:.2f}'
print('With :.2f:', price_tag)  # With :.2f: 19.50

# The price tag is text, but the price is still a number.
print(type(price_tag))  # <class 'str'>
print(type(price))      # <class 'float'>

# So we keep using price for the math, and only format the final result.
total = price * 3
print(f'Total for 3: ${total:.2f}')  # Total for 3: $58.50

# Formatting also rounds long numbers, but only on the screen.
weight = 2.34567
print(f'Weight: {weight:.2f} kg')   # Weight: 2.35 kg
print('Real weight:', weight)       # Real weight: 2.34567
